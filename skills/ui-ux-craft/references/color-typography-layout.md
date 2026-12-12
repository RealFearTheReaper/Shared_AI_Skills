# Perceptual Color, Typography, Layout & Anti-Slop System

Ground-truth synthesis of OKLCH perceptual color (Evil Martians / CSS Color 4), APCA + WCAG 2.2 contrast, Impeccable design system principles, Josh Comeau's shadows, and modern layout rhythm.

## 1. Perceptual Color with OKLCH

Prefer `oklch(L C H)` over `hex`, `rgb()`, or `hsl()` for design tokens because OKLCH tracks human perceived lightness linearly across all hues:

- **Predictable contrast**: Holding `L` constant across hues keeps perceived brightness identical, making accessible semantic badges (success, warning, danger, info) look balanced instead of neon-yellow vs dark-blue.
- **Relative color state shifts**: Derive hover, active, and subtle surface states directly from tokens:
  ```css
  :root {
    --accent: oklch(0.62 0.19 250);
    --accent-hover: oklch(from var(--accent) calc(l + 0.06) c h);
    --accent-active: oklch(from var(--accent) calc(l - 0.05) c h);
  }
  ```
- **Color Roles, Not Random Swatches**: Define explicit semantic layers:
  - Canvas background, elevated surface (cards/panels), recessed surface (inputs/tracks), and floating surface (tooltips/popovers/menus).
  - Primary text, secondary/muted text, and disabled text.
  - Hairline borders (subtle default, stronger hover/focus).
  - Primary action, focus ring, selection highlight.
  - Semantic status (success, warning, danger, info) - always paired with text or icon cues, never color alone.
- **Dark Mode Discipline**: Do not mechanically invert a light palette. Build dark elevation through 3-4 distinct lightness steps (e.g., `L: 0.14 -> 0.18 -> 0.22 -> 0.26`) with crisp low-opacity 1px borders (`oklch(1 0 0 / 0.08)` to `0.14`) and slightly reduced chroma on accents so text does not vibrate.

## 2. Dual Contrast Standard: WCAG 2.2 AA + APCA

- **Normative WCAG 2.2 AA (Required Floor)**:
  - Normal text: `>= 4.5:1`
  - Large text (`>= 24px` regular or `>= 18.66px` bold), UI borders, icons, and focus rings (SC 1.4.11): `>= 3:1`
- **Perceptual APCA Cross-Check (Future-Proofing)**:
  - Body text: `Lc >= 60`
  - Dense UI / small labels (`12-14px`): `Lc >= 75`
  - Large headings: `Lc >= 45`
- **State-Aware Verification**: Check contrast in **rest, hover, active, focus, and selected** states (especially colored text on tinted badges).

## 3. Typography & Optical Polish

- **Intentional Type Hierarchy**: Choose a clear, legible sans-serif (or editorial serif for Read/Persuade modes) paired with a crisp monospace for code, paths, FormIDs, and metrics. Avoid cramped line-heights or flat weight scales.
- **Tabular Numerals**: Always apply `font-variant-numeric: tabular-nums;` to tables, KPI counters, timers, progress percentages, and price/metric columns so numbers align vertically and never jitter during live updates.
- **Readable Measure & Floor**:
  - Long-form prose: `60-75ch` max width, line-height `1.5-1.65`.
  - Dense operational UI: body `13-14px`, hard floor `11px` for secondary metadata tags (never smaller).
- **Optical Alignment**: Icons paired with text often need `1-2px` vertical optical nudging; play icons/chevrons inside circles need slight horizontal optical centering.
- **Tidy Wrapping**: Use `text-wrap: balance` on headings and `text-wrap: pretty` on short body paragraphs to prevent awkward single-word orphans.

## 4. Depth, Shadows & Visual Hierarchy

- **Layered Shadows (Josh Comeau)**: On light surfaces, combine 2-3 layered shadows (tight contact shadow + soft ambient shadow) tinted slightly with the surface hue rather than muddy pure black.
- **Borders vs. Shadows**: In dense operational tools and dark mode, crisp 1px borders + surface lightness steps communicate hierarchy cleaner than heavy drop shadows. Reserve shadows for true floating layers (popovers, dropdowns, modals, tooltips).
- **Information Density vs. Clutter**: Power users prefer high information density *when hierarchy is crystal clear* (Linear/Raycast pattern). Use consistent 4px/8px spacing grids, Gestalt proximity (tighter gap inside a group, wider gap between groups), and clear visual anchors instead of boxing every item inside a heavy bordered card.

## 5. Anti-Slop Checklist (What to Eliminate)

Reject these telltale generic AI UI patterns before shipping:

- Unrequested purple/indigo-to-cyan gradients or glowing neon drop shadows on dark backgrounds.
- Card-inside-card-inside-card nesting (flatten using whitespace, dividers, and subtle surface shifts).
- Placeholder-only form inputs without visible `<label>` elements.
- Generic 3-column feature grids with centered icons and vague marketing buzzwords.
- Decorative "BETA" / "AI-Powered" pills or fake decorative charts that convey no real data.
- Identical visual weight for primary, secondary, and destructive buttons (enforce one clear primary CTA per region).
