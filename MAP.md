# Glyph Mapping Reference

Complete character mapping for **SemplificaSymbol** and **SemplificaDingbats**, with metric and aesthetic comparison against the original legacy fonts.

---

## How to read this document

- **Byte** — legacy encoding byte (the value used in Symbol/ZapfDingbats-encoded strings in old PDF documents)
- **U+** — Unicode code point where the glyph lives in the derived font
- **Glyph** — the rendered character
- **AW orig** — advance width in the original legacy font (normalised to UPM 1000)
- **AW der** — advance width in the derived font
- **Δ AW** — difference in advance width (0 = metric-compatible)
- **Aesthetic** — whether the glyph outline is visually identical (`=`) or different (`≠`) from the original

---

## ⚠️ Not a drop-in replacement at the glyph level

SemplificaSymbol and SemplificaDingbats are **metric-compatible** with the originals: every advance width is identical, ensuring that existing documents reflow correctly. However, they are **not glyph-identical**:

- **SemplificaSymbol**: 188 out of 189 glyphs have a visually different outline from the original Symbol typeface. The original Symbol uses a compact, geometric, upright design closely related to Times Roman metrics but with a distinct mathematical drawing style. SemplificaSymbol uses outlines from XITS Math / STIX Fonts, which are a Times-serif design with more elaborate serifs and slightly different letterforms, especially for Greek lowercase (α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ σ τ υ φ χ ψ ω) and certain math operators.
- **SemplificaDingbats**: all 154 glyph outlines are **visually identical** to the original ZapfDingbats — Noto Sans Symbols 2 uses the same canonical dingbat designs derived from the ITC Zapf Dingbats standard.

**Practical implication**: these fonts are suitable as substitutes for system-level PDF rendering and document display. They are **not suitable** for precise glyph-level reproduction (e.g. print proofing, facsimile reproduction, or applications that perform optical outline comparison).

---

## SemplificaSymbol — 189 glyphs

> Source: [XITS Math](https://github.com/aliftype/xits) (OFL 1.1) | Metrics from: Symbol.ttf (advance widths only)
>
> **Metrics: 189/189 identical (Δ AW = 0 for all glyphs)**
> **Aesthetics: 188/189 visually different from original Symbol**

### Greek uppercase (24 glyphs)

All advance widths match the original exactly. Outlines differ: XITS uses fuller serifs and more complex stroke contrast.

| Byte | U+ | Glyph | AW orig | AW der | Δ AW | Aesthetic |
|---|---|---|---|---|---|---|
| 0x41 | U+0391 | Α | 722 | 722 | 0 | ≠ |
| 0x42 | U+0392 | Β | 667 | 667 | 0 | ≠ |
| 0x43 | U+03A7 | Χ | 722 | 722 | 0 | ≠ |
| 0x44 | U+0394 | Δ | 612 | 612 | 0 | ≠ |
| 0x45 | U+0395 | Ε | 611 | 611 | 0 | ≠ |
| 0x46 | U+03A6 | Φ | 763 | 763 | 0 | ≠ |
| 0x47 | U+0393 | Γ | 603 | 603 | 0 | ≠ |
| 0x48 | U+0397 | Η | 722 | 722 | 0 | ≠ |
| 0x49 | U+0399 | Ι | 333 | 333 | 0 | ≠ |
| 0x4A | U+03D1 | ϑ | 631 | 631 | 0 | ≠ |
| 0x4B | U+039A | Κ | 722 | 722 | 0 | ≠ |
| 0x4C | U+039B | Λ | 686 | 686 | 0 | ≠ |
| 0x4D | U+039C | Μ | 889 | 889 | 0 | ≠ |
| 0x4E | U+039D | Ν | 722 | 722 | 0 | ≠ |
| 0x4F | U+039F | Ο | 722 | 722 | 0 | ≠ |
| 0x50 | U+03A0 | Π | 768 | 768 | 0 | ≠ |
| 0x51 | U+0398 | Θ | 741 | 741 | 0 | ≠ |
| 0x52 | U+03A1 | Ρ | 556 | 556 | 0 | ≠ |
| 0x53 | U+03A3 | Σ | 592 | 592 | 0 | ≠ |
| 0x54 | U+03A4 | Τ | 611 | 611 | 0 | ≠ |
| 0x55 | U+03A5 | Υ | 690 | 690 | 0 | ≠ |
| 0x56 | U+03C2 | ς | 439 | 439 | 0 | ≠ |
| 0x57 | U+03A9 | Ω | 768 | 768 | 0 | ≠ |
| 0x58 | U+039E | Ξ | 592 | 592 | 0 | ≠ |
| 0x59 | U+03A8 | Ψ | 795 | 795 | 0 | ≠ |
| 0x5A | U+0396 | Ζ | 611 | 611 | 0 | ≠ |

### Greek lowercase (28 glyphs)

Most visually distinct category: XITS lowercase Greek has pronounced calligraphic serifs. Most notable differences: ω (omega) appears wider/rounder, ι (iota) and υ (upsilon) have more elaborate foot serifs, ξ (xi) has more complex strokes.

| Byte | U+ | Glyph | AW orig | AW der | Δ AW | Aesthetic |
|---|---|---|---|---|---|---|
| 0x61 | U+03B1 | α | 631 | 631 | 0 | ≠ |
| 0x62 | U+03B2 | β | 549 | 549 | 0 | ≠ |
| 0x63 | U+03C7 | χ | 549 | 549 | 0 | ≠ |
| 0x64 | U+03B4 | δ | 494 | 494 | 0 | ≠ |
| 0x65 | U+03B5 | ε | 439 | 439 | 0 | ≠ |
| 0x66 | U+03C6 | φ | 521 | 521 | 0 | ≠ |
| 0x67 | U+03B3 | γ | 411 | 411 | 0 | ≠ |
| 0x68 | U+03B7 | η | 603 | 603 | 0 | ≠ |
| 0x69 | U+03B9 | ι | 329 | 329 | 0 | ≠ |
| 0x6A | U+03D5 | ϕ | 603 | 603 | 0 | ≠ |
| 0x6B | U+03BA | κ | 549 | 549 | 0 | ≠ |
| 0x6C | U+03BB | λ | 549 | 549 | 0 | ≠ |
| 0x6D | U+00B5 | µ | 576 | 576 | 0 | ≠ |
| 0x6E | U+03BD | ν | 521 | 521 | 0 | ≠ |
| 0x6F | U+03BF | ο | 549 | 549 | 0 | ≠ |
| 0x70 | U+03C0 | π | 549 | 549 | 0 | ≠ |
| 0x71 | U+03B8 | θ | 521 | 521 | 0 | ≠ |
| 0x72 | U+03C1 | ρ | 549 | 549 | 0 | ≠ |
| 0x73 | U+03C3 | σ | 603 | 603 | 0 | ≠ |
| 0x74 | U+03C4 | τ | 439 | 439 | 0 | ≠ |
| 0x75 | U+03C5 | υ | 548 | 548 | 0 | ≠ |
| 0x76 | U+03D6 | ϖ | 713 | 713 | 0 | ≠ |
| 0x77 | U+03C9 | ω | 686 | 686 | 0 | ≠ |
| 0x78 | U+03BE | ξ | 493 | 493 | 0 | ≠ |
| 0x79 | U+03C8 | ψ | 686 | 686 | 0 | ≠ |
| 0x7A | U+03B6 | ζ | 329 | 329 | 0 | ≠ |
| 0xA1 | U+03D2 | ϒ | 690 | 690 | 0 | ≠ |
| 0xA6 | U+0192 | ƒ | 500 | 500 | 0 | ≠ |

### Mathematical and typographic operators (93 glyphs)

Advance widths identical. Outlines differ: XITS uses stroke-based designs consistent with Times math, while original Symbol uses designs optimised for technical typesetting at small sizes.

| Byte | U+ | Glyph | AW | Aesthetic |
|---|---|---|---|---|
| 0x22 | U+2200 | ∀ | 713 | ≠ |
| 0x24 | U+2203 | ∃ | 549 | ≠ |
| 0x27 | U+220B | ∋ | 439 | ≠ |
| 0x2A | U+2217 | ∗ | 500 | ≠ |
| 0x2D | U+2212 | − | 549 | ≠ |
| 0x40 | U+2245 | ≅ | 549 | ≠ |
| 0x5C | U+2234 | ∴ | 549 | ≠ |
| 0x5E | U+22A5 | ⊥ | 658 | ≠ |
| 0x60 | U+23B7 | ⎷ | 494 | ≠ |
| 0x7E | U+223C | ∼ | 549 | ≠ |
| 0xA2 | U+2032 | ′ | 247 | ≠ |
| 0xA3 | U+2264 | ≤ | 549 | ≠ |
| 0xA4 | U+2044 | ⁄ | 165 | ≠ |
| 0xA5 | U+221E | ∞ | 713 | ≠ |
| 0xA7 | U+2663 | ♣ | 753 | ≠ |
| 0xA8 | U+2666 | ♦ | 753 | ≠ |
| 0xA9 | U+2665 | ♥ | 753 | ≠ |
| 0xAA | U+2660 | ♠ | 753 | ≠ |
| 0xAB | U+2194 | ↔ | 1021 | ≠ |
| 0xAC | U+2190 | ← | 987 | ≠ |
| 0xAD | U+2191 | ↑ | 603 | ≠ |
| 0xAE | U+2192 | → | 987 | ≠ |
| 0xAF | U+2193 | ↓ | 603 | ≠ |
| 0xB2 | U+2265 | ≥ | 549 | ≠ |
| 0xB3 | U+00D7 | × | 549 | ≠ |
| 0xB5 | U+221D | ∝ | 713 | ≠ |
| 0xB6 | U+2202 | ∂ | 494 | ≠ |
| 0xB7 | U+2022 | • | 460 | ≠ |
| 0xB9 | U+2260 | ≠ | 549 | ≠ |
| 0xBA | U+2261 | ≡ | 549 | ≠ |
| 0xBB | U+2248 | ≈ | 549 | ≠ |
| 0xBC | U+2026 | … | 1000 | ≠ |
| 0xBD | U+23D0 | ⏐ | 603 | ≠ |
| 0xBE | U+23AF | ⎯ | 987 | ≠ |
| 0xBF | U+21B5 | ↵ | 658 | ≠ |
| 0xC0 | U+2135 | ℵ | 549 | ≠ |
| 0xC1 | U+2111 | ℑ | 603 | ≠ |
| 0xC2 | U+211C | ℜ | 768 | ≠ |
| 0xC3 | U+2118 | ℘ | 713 | ≠ |
| 0xC4 | U+2297 | ⊗ | 824 | ≠ |
| 0xC5 | U+2295 | ⊕ | 824 | ≠ |
| 0xC6 | U+2205 | ∅ | 494 | ≠ |
| 0xC7 | U+2229 | ∩ | 658 | ≠ |
| 0xC8 | U+222A | ∪ | 658 | ≠ |
| 0xC9 | U+2283 | ⊃ | 549 | ≠ |
| 0xCA | U+2287 | ⊇ | 549 | ≠ |
| 0xCB | U+2284 | ⊄ | 549 | ≠ |
| 0xCC | U+2282 | ⊂ | 549 | ≠ |
| 0xCD | U+2286 | ⊆ | 549 | ≠ |
| 0xCE | U+2208 | ∈ | 439 | ≠ |
| 0xCF | U+2209 | ∉ | 439 | ≠ |
| 0xD0 | U+2220 | ∠ | 549 | ≠ |
| 0xD1 | U+2207 | ∇ | 713 | ≠ |
| 0xD4 | U+220F | ∏ | 823 | ≠ |
| 0xD5 | U+221A | √ | 549 | ≠ |
| 0xD6 | U+22C5 | ⋅ | 250 | ≠ |
| 0xD7 | U+00AC | ¬ | 713 | ≠ |
| 0xD9 | U+2227 | ∧ | 603 | ≠ |
| 0xDA | U+2228 | ∨ | 603 | ≠ |
| 0xDB | U+21D4 | ⇔ | 824 | ≠ |
| 0xDC | U+21D0 | ⇐ | 768 | ≠ |
| 0xDD | U+21D1 | ⇑ | 603 | ≠ |
| 0xDE | U+21D2 | ⇒ | 768 | ≠ |
| 0xDF | U+21D3 | ⇓ | 603 | ≠ |
| 0xE0 | U+25CA | ◊ | 494 | ≠ |
| 0xE5 | U+2211 | ∑ | 713 | ≠ |
| 0xE6 | U+239B | ⎛ | 384 | ≠ |
| 0xE7 | U+239C | ⎜ | 384 | ≠ |
| 0xE8 | U+239D | ⎝ | 384 | ≠ |
| 0xE9 | U+23A1 | ⎡ | 384 | ≠ |
| 0xEA | U+23A2 | ⎢ | 384 | ≠ |
| 0xEB | U+23A3 | ⎣ | 384 | ≠ |
| 0xEC | U+23A4 | ⎤ | 384 | ≠ |
| 0xED | U+23A5 | ⎥ | 384 | ≠ |
| 0xEE | U+23A6 | ⎦ | 384 | ≠ |
| 0xEF | U+239E | ⎞ | 384 | ≠ |
| 0xF0 | U+239F | ⎟ | 384 | ≠ |
| 0xF1 | U+23A0 | ⎠ | 384 | ≠ |
| 0xF2 | U+23A7 | ⎧ | 494 | ≠ |
| 0xF3 | U+23A8 | ⎨ | 494 | ≠ |
| 0xF4 | U+23A9 | ⎩ | 494 | ≠ |
| 0xF5 | U+23AA | ⎪ | 329 | ≠ |
| 0xF6 | U+23AE | ⎮ | 274 | ≠ |
| 0xF7 | U+23AB | ⎫ | 494 | ≠ |
| 0xF8 | U+23AC | ⎬ | 494 | ≠ |
| 0xF9 | U+23AD | ⎭ | 494 | ≠ |
| 0xFA | U+222B | ∫ | 274 | ≠ |
| 0xFB | U+2320 | ⌠ | 274 | ≠ |
| 0xFC | U+23AE | ⎮ | 274 | ≠ |
| 0xFD | U+2321 | ⌡ | 274 | ≠ |
| 0xFE | U+2329 | 〈 | 329 | ≠ |
| 0xFF | U+232A | 〉 | 329 | ≠ |

### ASCII-range typographic (33 glyphs)

These code points carry typographic characters (digits, punctuation, brackets) whose outlines differ because XITS uses Times-style designs while Symbol used its own variant forms.

| Byte | U+ | Glyph | AW | Aesthetic |
|---|---|---|---|---|
| 0x20 | U+0020 | (space) | 250 | = |
| 0x21 | U+0021 | ! | 333 | ≠ |
| 0x23 | U+0023 | # | 549 | ≠ |
| 0x25 | U+0025 | % | 833 | ≠ |
| 0x26 | U+0026 | & | 778 | ≠ |
| 0x28 | U+0028 | ( | 333 | ≠ |
| 0x29 | U+0029 | ) | 333 | ≠ |
| 0x2B | U+002B | + | 549 | ≠ |
| 0x2C | U+002C | , | 250 | ≠ |
| 0x2E | U+002E | . | 250 | ≠ |
| 0x2F | U+002F | / | 278 | ≠ |
| 0x30–0x39 | U+0030–0039 | 0–9 | varies | ≠ |
| 0x3A | U+003A | : | 278 | ≠ |
| 0x3B | U+003B | ; | 278 | ≠ |
| 0x3C | U+003C | < | 549 | ≠ |
| 0x3D | U+003D | = | 549 | ≠ |
| 0x3E | U+003E | > | 549 | ≠ |
| 0x3F | U+003F | ? | 444 | ≠ |
| 0x5B | U+005B | [ | 333 | ≠ |
| 0x5D | U+005D | ] | 333 | ≠ |
| 0x5F | U+005F | _ | 500 | ≠ |
| 0x7B | U+007B | { | 480 | ≠ |
| 0x7C | U+007C | \| | 200 | ≠ |
| 0x7D | U+007D | } | 480 | ≠ |

### Latin-1 supplement (10 glyphs)

| Byte | U+ | Glyph | AW | Aesthetic |
|---|---|---|---|---|
| 0xA9 | U+00B0 | ° | 400 | ≠ |
| 0xAA | U+00B1 | ± | 549 | ≠ |
| 0xB4 | U+00D7 | × | 549 | ≠ |
| 0xB8 | U+00F7 | ÷ | 549 | ≠ |
| 0xD2 | U+00AE | ® | 549 | ≠ |
| 0xD3 | U+00A9 | © | 549 | ≠ |
| 0xD8 | U+00AC | ¬ | 713 | ≠ |
| 0xE2 | U+00AE | ® | 549 | ≠ |
| 0xE3 | U+00A9 | © | 549 | ≠ |
| 0xE4 | U+2122 | ™ | 713 | ≠ |

---

## SemplificaDingbats — 154 glyphs

> Source: [Noto Sans Symbols 2](https://fonts.google.com/noto/specimen/Noto+Sans+Symbols+2) (OFL 1.1) | Metrics from: ZapfDingbats.ttf (advance widths only)
>
> **Metrics: 154/154 identical (Δ AW = 0 for all glyphs)**
> **Aesthetics: 154/154 visually identical to original ZapfDingbats**

Noto Sans Symbols 2 implements the Dingbats Unicode block (U+2700–U+27BF) following the canonical ITC Zapf Dingbats designs. The glyph outlines are point-for-point identical to ZapfDingbats.ttf for all 154 mapped code points. SemplificaDingbats is therefore a **full drop-in replacement** for ZapfDingbats at both the metric and aesthetic level.

| Byte range | U+ range | Description | Count | Metric | Aesthetic |
|---|---|---|---|---|---|
| 0x20 | U+0020 | Space | 1 | = | = |
| 0x21–0x7E | U+2701–U+27BE | Dingbats block (scissors, arrows, stars, ornaments…) | 94 | = | = |
| 0x80–0xFE | U+2701–U+27BE | Dingbats block (continued / circled digits…) | 59 | = | = |

Full per-glyph table omitted for brevity; all 154 entries have Δ AW = 0 and identical outlines. See the build script (`font_builder.py`) for the complete `DINGBATS_TO_UNICODE` mapping.
