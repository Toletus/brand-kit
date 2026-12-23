# Toletus · Brand System

Toletus brand assets: full logo, symbol, wordmark, product wordmarks and print sheet, in SVG, PNG and vector PDF.

`index.html` is the brand system page (in Portuguese), with usage rules, measured contrast, tokens and every download. It is live at https://toletus.github.io/brand-system/.

---

## Color concept

The symbol carries the color and the wordmark carries the name. Toletus has a single brand color, orange, and it works as a signal: it is the LED that lights up when access is granted. The name sits in a dark neutral so the symbol stays the point of light.

The neutral is not pure black. It is a **graphite** `#343336`, softer, and close to the metal of the equipment.

| Role | Color | Meaning |
|---|---|---|
| Orange | `#F04C23` | energy and passage: the signal |
| Graphite | `#343336` | engineering and sturdiness: the structure |
| Carbon | `#0B0B0C` | technology and focus: the stage |
| White | `#FFFFFF` | reverse / paper |

Core rule: **the symbol lights up, the structure holds.**

---

## Structure

```
brand-system/
├── index.html   Brand system (full page)
├── logo/        Full lockup (symbol + wordmark), vertical and horizontal
├── wordmark/    Name only, no symbol
├── symbol/      Symbol only, app icon and .ico favicons
├── products/    Product wordmarks (LiteNet 4)
├── pcb/         One-ink marks for PCB silkscreen (Brazil flag)
├── print/       Multi-page PDF ready for print vendors
├── wallpapers/  Wallpapers (coming soon)
└── social/      Social media templates (coming soon)
```

### logo/ · full lockup

| File | Use |
|---|---|
| `toletus-logo-vertical-on-light` | Orange symbol above the graphite name. **Default.** |
| `toletus-logo-vertical-on-dark` | Orange symbol above the white name, for carbon or dark photos. |
| `toletus-logo-horizontal-on-light` | Symbol beside the graphite name. Headers and wide spaces. |
| `toletus-logo-horizontal-on-dark` | Symbol beside the white name. Website, terminal display, video. |
| `toletus-logo-mono-graphite` | All graphite (1 ink), on light backgrounds. Laser engraving, one-color silk screen. |
| `toletus-logo-mono-white` | All white (1 ink), on dark backgrounds or on the enclosure. |

### wordmark/ · name only

| File | Color | Use |
|---|---|---|
| `toletus-wordmark-graphite` | `#343336` | Primary, on light backgrounds. Contrast 12.55:1. |
| `toletus-wordmark-white` | `#FFFFFF` | Reverse, on carbon. Contrast 19.67:1. |
| `toletus-wordmark-orange` | `#F04C23` | Large campaign pieces only. Contrast 3.64:1 on white. |

### symbol/ · symbol only

The symbol alone, without the name, for favicons, app icons, avatars and small spaces.

| File | Use |
|---|---|
| `toletus-symbol-orange` | Orange. Works on light or dark backgrounds. Default. |
| `toletus-symbol-graphite` | Single-color `#343336`, on light backgrounds. |
| `toletus-symbol-white` | Single-color white, on dark backgrounds. |
| `toletus-app-icon` | Orange symbol on carbon with rounded corners (1024 px). |

Each symbol version ships a multi-resolution `.ico` (16 to 256 px). The generic `favicon.ico` uses the app icon. Usage: `<link rel="icon" href="favicon.ico">`.

### products/litenet4/ · LiteNet 4 wordmark

| File | Use |
|---|---|
| `litenet4-wordmark-on-light` | Graphite name, orange "4". Light backgrounds. **Default.** |
| `litenet4-wordmark-on-dark` | White name, orange "4". Carbon or dark photos. |
| `litenet4-wordmark-mono-graphite` | All graphite (1 ink), on light backgrounds. |
| `litenet4-wordmark-mono-white` | All white (1 ink), on dark backgrounds. |
| `litenet4-wordmark-silk-graphite` | Simplified "4", all graphite. Silkscreen, laser and small sizes on light surfaces. |
| `litenet4-wordmark-silk-white` | Simplified "4", all white. Silkscreen, laser and small sizes on dark surfaces. |

- Only the "4" takes orange (`#F04C23`). The name "LiteNet" stays graphite or white.
- Use the `silk` files for PCB silkscreen, laser engraving and any use under 240 px wide.
- Minimum silkscreen width: **12 mm**.

---

### pcb/ · one-ink marks for boards

| File | Use |
|---|---|
| `brazil-flag-silk-white` | Brazil flag in one ink, white. PCB silkscreen on dark solder mask. |
| `brazil-flag-silk-graphite` | Same drawing in graphite, for light surfaces and laser engraving. |

- Official proportions (20 × 14 modules): filled rectangle, open rhombus, filled disc and open band. **No stars and no motto**: they do not survive at silkscreen sizes.
- Built for **10 × 7 mm** (band gap of 0.25 mm). Do not go smaller; check the vendor's minimum silkscreen gap.
- SVG only, in the same path format as the logos (absolute `M`, `L`, `Z`), so a board's `tools/logo.py` reads it as is. `genbandeira.py` regenerates the white file.
- First used on the Toletus Power 12 (back side, between the site and the input/output lines).

---

## Quick rules

- The logo is always a flat color: orange, graphite or white. **Never a gradient.**
- The wordmark never goes in light gray, and goes in orange only on large campaign pieces.
- Orange may appear as light around or behind the logo (a halo, or a glow on carbon), never as a gradient fill.
- On equipment operation screens, orange covers at most about 10% of the surface.
- On graphite, orange only reaches 3.45:1. On the enclosure, prefer the laser-engraved mono version.

---

## Download

The whole kit in one file: [toletus-brand-kit.zip](https://github.com/Toletus/brand-system/releases/latest/download/toletus-brand-kit.zip). It is rebuilt automatically on every change to `main` and holds `logo/`, `wordmark/`, `symbol/`, `products/`, `print/` and this README.

## Formats

- **SVG**: vector, for web and screens. Transparent background.
- **PNG**: bitmap with transparency, 4096 px on the longest side.
- **PDF**: outlined vector, for print (`logo/`, `wordmark/` and `products/` folders).
- **ICO**: multi-resolution favicon, 16 to 256 px.

## Print

`print/toletus-print-sheet.pdf` holds the 11 outlined pieces, one per page, plus the color table.

| Color | HEX | Pantone (approx.) | CMYK |
|---|---|---|---|
| Orange | `#F04C23` | 172 C | 0 · 68 · 85 · 6 |
| Graphite | `#343336` | 447 C | 4 · 6 · 0 · 79 |
| Carbon | `#0B0B0C` | Black 6 C | 8 · 8 · 0 · 95 |
| White | `#FFFFFF` | paper | 0 · 0 · 0 · 0 |

> Files are RGB. Pantone values are visual approximations and CMYK values are a direct mathematical conversion from RGB, with no ICC profile applied. Before any print run, approve the Pantone against a physical swatch book and export PDF/X with the vendor's profile.

---

## Tokens (CSS)

```css
:root {
  /* Brand */
  --brand-orange:   #F04C23;   /* energy & passage · the signal */
  --brand-graphite: #343336;   /* engineering & sturdiness · the structure */
  --brand-carbon:   #0B0B0C;   /* technology & focus · the stage */
  --brand-white:    #FFFFFF;

  /* Wordmark */
  --brand-wordmark:         #343336;   /* primary · graphite */
  --brand-wordmark-reverse: #FFFFFF;   /* reverse on carbon */

  /* Light: orange as glow, the logo always solid */
  --brand-halo: drop-shadow(0 0 28px rgb(240 76 35 / .55));
  --brand-glow: radial-gradient(rgb(240 76 35 / .55), transparent 70%);

  /* Display P3 (modern screens) */
  --brand-orange-p3:   color(display-p3 0.8701 0.3472 0.2073);
  --brand-graphite-p3: color(display-p3 0.2032 0.2001 0.2108);

  /* Typography */
  --font-display: "Jura", system-ui, sans-serif;
}
```
