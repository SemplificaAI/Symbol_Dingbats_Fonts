# Copyright 2025 Semplifica s.r.l. (https://semplifica.ai)
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from fontTools import ttLib
import copy
import json
from pathlib import Path
from maps import SYMBOL_TO_UNICODE, DINGBATS_TO_UNICODE

def get_cmap_and_hmtx(font: ttLib.TTFont) -> tuple[dict[int, str], dict[str, tuple[int, int]]]:
    cmap = font.getBestCmap() or {}
    hmtx = font["hmtx"].metrics
    return cmap, hmtx

def scale_width(width: int, from_upm: int, to_upm: int) -> int:
    if from_upm == to_upm:
        return width
    return round(width * to_upm / from_upm)

def build_legacy_width_map(legacy_font: ttLib.TTFont, mapping: dict[int, int]) -> dict[int, int]:
    legacy_upm = legacy_font["head"].unitsPerEm
    hmtx = legacy_font["hmtx"].metrics
    glyph_order = legacy_font.getGlyphOrder()

    # Unione di tutte le cmap (incluse PUA/CUS che getBestCmap() esclude)
    full_cmap: dict[int, str] = {}
    for t in legacy_font["cmap"].tables:
        for cp, name in t.cmap.items():
            if cp not in full_cmap:
                full_cmap[cp] = name

    width_map: dict[int, int] = {}
    for legacy_byte, unicode_cp in mapping.items():
        glyph_name = full_cmap.get(unicode_cp)
        if not glyph_name:
            glyph_name = full_cmap.get(legacy_byte)
        if not glyph_name:
            glyph_name = full_cmap.get(0xF000 + legacy_byte)

        # Fallback positionale sull'ordine dei glifi
        if not glyph_name and legacy_byte < len(glyph_order):
            fallback_name = glyph_order[legacy_byte]
            if fallback_name in hmtx:
                glyph_name = fallback_name

        if glyph_name and glyph_name in hmtx:
            aw, _ = hmtx[glyph_name]
            width_map[unicode_cp] = scale_width(aw, legacy_upm, 1000)

    return width_map

def inject_legacy_aliases(font: ttLib.TTFont, mapping: dict[int, int]) -> int:
    """Aggiunge alias nella cmap (3,1): per ogni byte ASCII (0x20-0x7E) che nel
    mapping Symbol punta a un code point diverso dal byte stesso (es. A->Alpha),
    aggiunge U+byte -> stesso glifo di U+unicode_cp nella cmap (3,1).
    Questo fa sì che il font mostri i glifi corretti anche quando il testo è
    codificato in ASCII, replicando il comportamento del font Symbol originale."""

    # Costruisce la cmap corrente (3,1)
    unicode_cmap: dict[int, str] = {}
    for t in font["cmap"].tables:
        if t.platformID == 3 and t.platEncID == 1:
            unicode_cmap = dict(t.cmap)
            break

    aliases_added = 0
    for byte, unicode_cp in mapping.items():
        if byte > 0x7E:
            continue
        if unicode_cp == byte:
            continue
        glyph_name = unicode_cmap.get(unicode_cp)
        if glyph_name and byte not in unicode_cmap:
            unicode_cmap[byte] = glyph_name
            aliases_added += 1

    # Aggiorna la subtable (3,1)
    for t in font["cmap"].tables:
        if t.platformID == 3 and t.platEncID == 1:
            t.cmap = unicode_cmap
            break
    # Aggiorna anche (0,3) se presente
    for t in font["cmap"].tables:
        if t.platformID == 0 and t.platEncID == 3:
            t.cmap = unicode_cmap
            break

    return aliases_added


def inject_symbol_cmap(font: ttLib.TTFont, mapping: dict[int, int]) -> int:
    """Aggiunge/sostituisce la cmap (platformID=3, platEncID=0) Symbol-encoding.
    Mappa ogni legacy_byte (0x20-0xFF) al gliph ID del unicode_cp corrispondente.
    Restituisce il numero di entry inserite."""
    from fontTools.ttLib.tables import _c_m_a_p

    # Costruisce il dizionario byte -> glyph_name usando la cmap Unicode esistente
    unicode_cmap: dict[int, str] = {}
    for t in font["cmap"].tables:
        for cp, name in t.cmap.items():
            if cp not in unicode_cmap:
                unicode_cmap[cp] = name

    symbol_cmap: dict[int, str] = {}
    for legacy_byte, unicode_cp in mapping.items():
        glyph_name = unicode_cmap.get(unicode_cp)
        if glyph_name:
            # Nei font Symbol-encoded i byte sono offsettati di 0xF000
            symbol_cmap[0xF000 + legacy_byte] = glyph_name

    if not symbol_cmap:
        return 0

    # Rimuove eventuale cmap (3,0) precedente
    font["cmap"].tables = [t for t in font["cmap"].tables
                           if not (t.platformID == 3 and t.platEncID == 0)]

    # Crea una nuova subtable formato 4 (BMP) per platformID=3, platEncID=0
    new_subtable = _c_m_a_p.cmap_format_4(4)
    new_subtable.platformID = 3
    new_subtable.platEncID = 0
    new_subtable.language = 0
    new_subtable.cmap = symbol_cmap
    font["cmap"].tables.append(new_subtable)

    return len(symbol_cmap)


def copy_glyph_with_new_width(src_font: ttLib.TTFont, src_glyph_name: str, target_advance_width: int, scale_factor: float = 1.0) -> tuple[object, int]:
    src_upm = src_font["head"].unitsPerEm
    is_cff = "CFF " in src_font or "CFF2" in src_font
    if is_cff:
        glyph = copy.deepcopy(src_font["CFF "].cff.topDictIndex[0].CharStrings[src_glyph_name])
    else:
        glyph = copy.deepcopy(src_font["glyf"][src_glyph_name])
    return glyph, target_advance_width

def build_derived_font(
    legacy_font_path: str | None,
    source_ofl_font_path: str,
    mapping: dict[int, int],
    output_path: str,
    font_family_name: str,
    font_style_name: str = "Regular",
    use_legacy_metrics: bool = True,
    metric_blend_factor: float = 1.0,
    inject_aliases: bool = False,
) -> dict:
    print(f"\n{'='*60}")
    print(f"Building: {font_family_name} {font_style_name}")
    print(f"Source OFL: {source_ofl_font_path}")
    print(f"Legacy metrics: {legacy_font_path or 'non disponibile'}")
    print(f"Metric blend: {metric_blend_factor:.0%} legacy")
    print(f"{'='*60}")

    from fontTools import subset as ft_subset

    # Subset del font OFL: mantiene solo i glifi del mapping + .notdef
    unicode_cps = {cp for cp in mapping.values()}
    options = ft_subset.Options()
    options.layout_features = []
    options.name_IDs = [1, 2, 3, 4, 6]
    options.retain_gids = False
    options.notdef_outline = True
    subs = ft_subset.Subsetter(options=options)
    src_font_for_subset = ttLib.TTFont(source_ofl_font_path)
    subs.populate(unicodes=unicode_cps)
    subs.subset(src_font_for_subset)
    src_font = src_font_for_subset

    src_upm = src_font["head"].unitsPerEm
    src_cmap, src_hmtx = get_cmap_and_hmtx(src_font)
    is_cff = "CFF " in src_font

    legacy_width_map: dict[int, int] = {}
    if legacy_font_path and Path(legacy_font_path).exists():
        legacy_font = ttLib.TTFont(legacy_font_path)
        legacy_width_map = build_legacy_width_map(legacy_font, mapping)
        print(f"  Metriche legacy caricate: {len(legacy_width_map)} glifi")
    else:
        print("  Font legacy non disponibile: uso metriche OFL pure")

    new_font = copy.deepcopy(src_font)

    # Rimuove tabelle opzionali che possono causare rifiuto da Windows
    # dopo il subset (riferimenti a glifi non più esistenti, lookup vuoti, ecc.)
    for optional_tag in ['GSUB', 'GPOS', 'GDEF', 'morx', 'kern', 'fpgm', 'cvt ', 'prep', 'gasp', 'MATH']:
        if optional_tag in new_font:
            del new_font[optional_tag]

    # Raccoglie i copyright originali dal file sorgente OFL (prima del subset)
    ofl_copyrights = []
    _raw_src = ttLib.TTFont(source_ofl_font_path)
    for rec in _raw_src["name"].names:
        if rec.nameID == 0 and rec.platformID == 3:
            try:
                txt = rec.toUnicode().strip()
                if txt and "copyright" in txt.lower() and txt not in ofl_copyrights:
                    ofl_copyrights.append(txt)
            except Exception:
                pass

    ofl_copyright_str = " | ".join(ofl_copyrights) if ofl_copyrights else ""

    copyright_notice = (
        f"Copyright 2025 Semplifica s.r.l. (https://semplifica.ai). "
        f"Derived from OFL-licensed font(s): {ofl_copyright_str}. "
        f"Glyph outlines from OFL sources; advance widths from legacy font metrics."
    )

    ofl_license = (
        "This Font Software is licensed under the SIL Open Font License, "
        "Version 1.1. This Font Software is distributed on an \"AS IS\" BASIS, "
        "WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. "
        "See the SIL Open Font License for the specific language, permissions and "
        "limitations governing your use of this Font Software."
    )

    name_table = new_font["name"]
    name_records = {
        1: font_family_name,
        2: font_style_name,
        3: f"{font_family_name}-{font_style_name}",
        4: f"{font_family_name} {font_style_name}",
        6: f"{font_family_name}-{font_style_name}",
        0: copyright_notice,
        13: ofl_license,
        14: "http://scripts.sil.org/OFL",
    }
    # Imposta i record solo per platformID=3 (Windows Unicode)
    for name_id, value in name_records.items():
        name_table.setName(value, name_id, 3, 1, 0x0409)
    # Rimuove record delle altre piattaforme per i nameID modificati
    name_table.names = [
        r for r in name_table.names
        if r.nameID not in name_records or (r.platformID == 3 and r.platEncID == 1)
    ]

    # Corregge OS/2 e hhea per compatibilità Windows e metriche corrette
    os2 = new_font["OS/2"]
    os2.achVendID = "SMPL"
    os2.fsType = 0
    os2.fsSelection = (os2.fsSelection & ~0x01FF) | 0x0040  # solo REGULAR (bit 6)

    # Copia metriche verticali dal font legacy scalate all'UPM del derivato
    if legacy_font_path and Path(legacy_font_path).exists():
        leg = ttLib.TTFont(legacy_font_path)
        leg_upm = leg["head"].unitsPerEm
        leg_os2 = leg["OS/2"]
        leg_hhea = leg["hhea"]

        def sv(val: int) -> int:
            return round(val * src_upm / leg_upm)

        os2.sTypoAscender  = sv(leg_os2.sTypoAscender)
        os2.sTypoDescender = sv(leg_os2.sTypoDescender)
        os2.sTypoLineGap   = sv(leg_os2.sTypoLineGap)
        os2.usWinAscent    = sv(leg_os2.usWinAscent)
        os2.usWinDescent   = sv(leg_os2.usWinDescent)

        hhea = new_font["hhea"]
        hhea.ascent    = sv(leg_hhea.ascent)
        hhea.descent   = sv(leg_hhea.descent)
        hhea.lineGap   = sv(leg_hhea.lineGap)

        os2.xAvgCharWidth = sv(leg_os2.xAvgCharWidth)

        print(f"  📏 Metriche verticali da legacy: ascent={hhea.ascent} descent={hhea.descent} winAsc={os2.usWinAscent} winDesc={os2.usWinDescent} xAvgCW={os2.xAvgCharWidth}")

    report = {
        "covered": [],
        "missing_in_ofl": [],
        "metrics_from_legacy": [],
        "metrics_from_ofl": [],
        "blend_applied": [],
    }

    hmtx_table = new_font["hmtx"]

    for legacy_byte, unicode_cp in mapping.items():
        glyph_name = src_cmap.get(unicode_cp)

        if not glyph_name:
            report["missing_in_ofl"].append({
                "legacy_byte": f"0x{legacy_byte:02X}",
                "unicode": f"U+{unicode_cp:04X}",
                "char": chr(unicode_cp) if unicode_cp < 0x10FFFF else "?",
            })
            continue

        report["covered"].append(unicode_cp)

        if glyph_name not in hmtx_table.metrics:
            continue

        ofl_aw, ofl_lsb = hmtx_table.metrics[glyph_name]

        legacy_aw_1000 = legacy_width_map.get(unicode_cp)

        if legacy_aw_1000 is not None and use_legacy_metrics:
            legacy_aw_scaled = scale_width(legacy_aw_1000, 1000, src_upm)

            if metric_blend_factor == 1.0:
                final_aw = legacy_aw_scaled
                report["metrics_from_legacy"].append(unicode_cp)
            elif metric_blend_factor == 0.0:
                final_aw = ofl_aw
                report["metrics_from_ofl"].append(unicode_cp)
            else:
                final_aw = round(legacy_aw_scaled * metric_blend_factor + ofl_aw * (1.0 - metric_blend_factor))
                report["blend_applied"].append({
                    "unicode": f"U+{unicode_cp:04X}",
                    "legacy_aw": legacy_aw_scaled,
                    "ofl_aw": ofl_aw,
                    "final_aw": final_aw,
                })

            hmtx_table.metrics[glyph_name] = (final_aw, ofl_lsb)
        else:
            report["metrics_from_ofl"].append(unicode_cp)

    if inject_aliases:
        n_aliases = inject_legacy_aliases(new_font, mapping)
        print(f"  🔤 Alias ASCII->glifo iniettati: {n_aliases} entry")

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Double-save: prima in buffer (forza ricalcolo checksum/offset),
    # poi ricarica e salva su file per massima compatibilità Windows
    from io import BytesIO
    buf = BytesIO()
    new_font.save(buf, reorderTables=True)
    buf.seek(0)
    clean_font = ttLib.TTFont(buf)
    clean_font.save(str(output_file))

    print(f"\n  ✅ Glifi coperti:              {len(report['covered'])}/{len(mapping)}")
    print(f"  📐 Metriche da legacy:         {len(report['metrics_from_legacy'])}")
    print(f"  📐 Metriche da OFL:            {len(report['metrics_from_ofl'])}")
    print(f"  🔀 Metriche blended:           {len(report['blend_applied'])}")
    print(f"  ❌ Mancanti in OFL:            {len(report['missing_in_ofl'])}")
    if report["missing_in_ofl"]:
        for m in report["missing_in_ofl"]:
            print(f"     {m['legacy_byte']} -> {m['unicode']} ({m['char']})")
    print(f"\n  → Salvato: {output_path}")

    return report

if __name__ == "__main__":
    report_symbol = build_derived_font(
        legacy_font_path="fonts/original/Symbol.ttf",
        source_ofl_font_path="fonts/ofl/XITSMath-Regular.otf",
        mapping=SYMBOL_TO_UNICODE,
        output_path="fonts/derived/SemplificaSymbol-Regular.ttf",
        font_family_name="SemplificaSymbol",
        use_legacy_metrics=True,
        metric_blend_factor=1.0,
        inject_aliases=True,
    )

    report_dingbats = build_derived_font(
        legacy_font_path="fonts/original/ZapfDingbats.ttf",
        source_ofl_font_path="fonts/ofl/NotoSansSymbols-Merged.ttf",
        mapping=DINGBATS_TO_UNICODE,
        output_path="fonts/derived/SemplificaDingbats-Regular.ttf",
        font_family_name="SemplificaDingbats",
        use_legacy_metrics=True,
        metric_blend_factor=1.0,
    )

    with open("fonts/derived/metrics_report.json", "w", encoding="utf-8") as f:
        json.dump(
            {"symbol": report_symbol, "dingbats": report_dingbats},
            f,
            indent=2,
            ensure_ascii=False,
        )
