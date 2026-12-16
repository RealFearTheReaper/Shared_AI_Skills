# UI/UX Critique & Pre-Ship Audit Checklist

Use this severity-tiered checklist (inspired by Impeccable's `critique` and `audit` workflows + WCAG 2.2 AA + NN/g eye-tracking research) together with the 7 mandatory verification gates to review any new or existing interface before shipping.

## Severity Tiers

- **P0 (Ship-Blocker)**: Accessibility failure, broken workflow, pointer/overlay interception, clipped data, hidden required info, or data-loss hazard. Fix immediately.
- **P1 (Usability Gap)**: Cognitive overload, wall-of-text density / visual dead zones (`> 1.5` screens), unclear hierarchy, missing state handling, mobile overflow, incomplete site-wide tooltip coverage, or inconsistent interaction patterns. Fix before release.
- **P2 (Craft & Polish)**: Optical alignment, timing nuance, microcopy sharpening, or subtle visual refinement.

## 0. Mandatory Automated Verification & Visual Critique Gates

Never rely on DOM-presence checks or toy 3-row fixtures alone. Every UI audit spec and E2E test suite MUST enforce Gates 1-4, 6 & 7 (for web/DOM apps) and Gate 5 (for all web and native desktop UIs):

- [ ] **P0 - Gate 1 (Universal Pointer Hit-Test Sweep)**: Across every route, every tabpanel, and every expanded disclosure/diff, scroll every visible interactive control (`a[href]`, `button:not([disabled])`, `input:not([disabled]):not([type="hidden"])`, `select:not([disabled])`, `textarea:not([disabled])`, `summary`, `[role="tab"]`) to viewport center and assert `document.elementFromPoint(cx, cy)` resolves to the element, a descendant, or its `<label>`. Explicitly verify closed overlays (`[role="tabpanel"][hidden]`, closed tooltips/hover-bridges, closed toasts/popovers, closed `<dialog>`s, `.skip-link`, sticky headers) never intercept clicks.
- [ ] **P0 - Gate 2 (Dense-Data & Mobile `390x844` Scroll/Overflow Gate)**: Populate list/table/tabpanel views with realistic dense data (`100+` rows + long unbroken filenames/paths) and assert on BOTH desktop (`1280x900`) and mobile (`390x844`) viewports that row #1 and row #N are both unclipped and naturally scrollable into view (no accidental fixed-height inner vertical scroll traps on full-page data tables; zero horizontal document overflow).
- [ ] **P0 - Gate 3 (Real Pointer Click & Navigation Gate)**: Click every distinct action link/button class inside every tab, panel, and table with real pointer events (never `force=True`), verifying actual navigation or DOM state mutation (plus touch gestures where applicable).
- [ ] **P1 - Gate 4 (Site-Wide Tooltip Coverage Gate)**: Inventory **every** route in the app (not just the single screen being edited) for icon-only buttons, disabled controls, truncated hashes/paths, technical checkboxes/toggles, and domain-jargon badges/headers. Assert custom WCAG 1.4.13 tooltips work on hover + `:focus-visible`, stay within viewport bounds, dismiss on `Escape`, and leave zero native `title=` substitutes.
- [ ] **P1 - Gate 5 (Visual Screenshot Critique & Before/After Diff)**: Capture real rendered PNG screenshots of every primary view, modal, and dense/empty state (Playwright `1280x900` + `390x844` for web/Tauri; headless `egui_kittest` or native window captures at standard + compact sizes for native desktop GUIs). Inspect the rendered pixels directly against six perceptual criteria (focal hierarchy, whitespace rhythm, optical alignment, chrome-to-content ratio, state clarity, and primary-task click-count), complete at least one critique-and-refine pass, and verify fixes in the updated after-screenshots before sign-off.
- [ ] **P1 - Gate 6 (Adversarial Attention-Span & Visual Momentum Audit)**: Audit every primary view at `1280x900` from the perspective of an impatient, short-attention-span reader (`references/attention-and-visual-momentum.md`):
  - Hero/intro copy before the first KPI, chart, or interactive hook is `<= 60` words (target `<= 45`), with primary visual proof starting at `y <= 500px`.
  - No consecutive visual/interactive dead zone exceeds `1,350px` (`1.5` desktop viewports) without a diagram, chart, KPI strip, interactive pill bar, data table, or interactive widget.
  - Zero passive-only SVG charts (every chart exposes hover/keyboard focus inspection).
  - Primary exploration filters with `<= 7` options use 1-tap filter pills with live counts instead of `<select>` dropdowns.
  - Full-width `65ch` prose cards do not leave `> 30%` empty right-hand horizontal void on desktop (pair with Dual-Coding diagrams or stat rails).
- [ ] **P1 - Gate 7 (Multi-Page Pagination Ergonomics Gate)**: Every paginated view (`> 1` page) renders top + bottom bars with `Showing A-B of N` and `Page X of Y`, `First`/`Prev`/`Next`/`Last`, and an editable page-jump form with unique IDs per bar; hides intermediate numeric page pills below `640px` with zero horizontal overflow at `390x844`; and passes automated pagination scanner checks.

## 1. Accessibility & WCAG 2.2 AA Audit

- [ ] **P0 - Form Labels**: Every input has a persistent `<label>` (never placeholder-only). Error messages link via `aria-describedby` and explain how to fix the issue.
- [ ] **P0 - Icon-Only Controls**: Every icon-only button has an accessible name (`aria-label`) AND a custom tooltip (including shortcut if applicable).
- [ ] **P0 - Contrast & Grayscale Independence**: Body text `>= 4.5:1`; large text, icons, borders, and focus rings `>= 3:1` (cross-check APCA `Lc >= 60/75`) across rest, hover, active, and selected states. Status and speaker/section distinctions never rely on color alone (legible in pure grayscale / black toner).
- [ ] **P0 - Keyboard & Focus**: Full Tab + Arrow + Escape navigation works; no keyboard traps; `:focus-visible` ring is clearly visible and never obscured by sticky bars (SC 2.4.11).
- [ ] **P0 - Target Size**: Interactive pointer targets are `>= 24x24px` (or spaced accordingly per SC 2.5.8); touch targets are `>= 44x44px` under `@media (pointer: coarse)`.
- [ ] **P0 - Tooltip Contract (SC 1.4.13)**: Tooltips open on hover AND focus, are hoverable, stay persistent, dismiss on `Escape`, never block pointer events when closed, and never rely solely on HTML `title`.

## 2. Universal Reading, Dark-First, Print & Cross-Device Standards

- [ ] **P1 - Low Visual Density & Short Eye Travel**: Long-form prose is capped at `60-68ch` (`65ch` default) with `1.65-1.68` line-height, generous paragraph spacing (`13-15pt` / `1.05em`), and clear section/speaker anchors to eliminate wall-of-text fatigue.
- [ ] **P1 - Dark Mode Default**: Screen-viewed apps, archives, dashboards, and screen-shared PDFs default to calm dark slate OKLCH surfaces with soft off-white body text (no harsh pure-white-on-black halation).
- [ ] **P1 - Grayscale & Black-Toner Printability**: Printable artifacts provide a clean `@media print` override or Light Print option with white paper, dark ink, and distinct border/weight/label cues that read cleanly on black-and-white printers (auto-expanding progressive disclosures in print).
- [ ] **P1 - Cross-Device Seamlessness**: Layout reflows cleanly across desktop, tablet, and `390x844` mobile viewports with zero horizontal clipping and touch-safe controls.

## 3. State Completeness & Resilience

- [ ] **P1 - Five UI States**: Empty (helpful next step, not a blank void), Loading (layout-matched skeleton or stable button spinner), Error (clear cause + retry/recovery action), Sparse, and Dense (100+ rows, natural scroll, truncation + tooltips) are all designed and tested.
- [ ] **P1 - Destructive Guardrails**: Irreversible actions require confirmation or offer Undo; destructive buttons are visually distinct and never accidentally auto-focused.
- [ ] **P1 - Text & Data Resilience**: Long filenames, narrow viewports, and zero-result filters degrade gracefully without breaking layout or clipping buttons.

## 4. Hierarchy, Anti-Slop & Visual Craft

- [ ] **P1 - Clear Focal Hierarchy**: Primary action is unmistakable; no competing accent colors or card-inside-card clutter.
- [ ] **P1 - Anti-Slop Scan**: Zero unrequested purple-blue AI gradients, fake metrics, redundant tooltips on clearly labeled buttons, or generic 3-card filler blocks.
- [ ] **P2 - Numeric & Typographic Polish**: `tabular-nums` applied to tables/counters; headings use `text-wrap: balance`; proper ellipsis and non-breaking spaces for units/shortcuts.
- [ ] **P2 - Motion & Reduced Motion**: Transitions `< 300ms` with `ease-out`, tooltip group instant-skip works, compositor-only transforms, and `prefers-reduced-motion` is respected.
- [ ] **P2 - Native Desktop Feel (if Tauri/Desktop)**: UI chrome is non-selectable, data/logs are selectable, independent pane scrolling works cleanly, and keyboard shortcuts are discoverable in tooltips/menus.
