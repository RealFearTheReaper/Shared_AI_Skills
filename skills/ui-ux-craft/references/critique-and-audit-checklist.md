# UI/UX Critique & Pre-Ship Audit Checklist

Use this severity-tiered checklist (inspired by Impeccable's `critique` and `audit` workflows + Laws of UX + WCAG 2.2 AA + NN/g eye-tracking research) together with the 7 mandatory verification gates to review any new or existing interface before shipping.

## Severity Tiers

- **P0 (Ship-Blocker)**: Accessibility failure, broken workflow, pointer/overlay interception, clipped data, hidden required info, or data-loss hazard. Fix immediately.
- **P1 (Usability Gap)**: Cognitive overload, missing first-5-second novice path, brittle/unforgiving inputs, wall-of-text density / visual dead zones (`> 1.5` screens), unclear hierarchy, missing state handling, narrow-viewport overflow, incomplete site-wide tooltip coverage, missing multi-page pagination controls, or inconsistent interaction patterns. Fix before release.
- **P2 (Craft & Polish)**: Optical alignment, timing nuance, microcopy sharpening, or subtle visual refinement.

## 0. Mandatory Automated Verification & Visual Critique Gates

Never rely on DOM-presence checks or toy 3-row fixtures alone. Every UI audit spec and E2E test suite MUST enforce Gates 1-4, 6 & 7 (for web/DOM apps) and Gate 5 (for all web and native desktop UIs):

- [ ] **P0 - Gate 1 (Universal Pointer Hit-Test Sweep)**: Across every route, every tabpanel, and every expanded disclosure/diff, scroll every visible interactive control (`a[href]`, `button:not([disabled])`, `input:not([disabled]):not([type="hidden"])`, `select:not([disabled])`, `textarea:not([disabled])`, `summary`, `[role="tab"]`) to viewport center and assert `document.elementFromPoint(cx, cy)` resolves to the element, a descendant, or its `<label>`. Explicitly verify closed overlays (`[role="tabpanel"][hidden]`, closed tooltips/hover-bridges, closed toasts/popovers, closed `<dialog>`s, `.skip-link`, sticky headers) never intercept clicks.
- [ ] **P0 - Gate 2 (Dense-Data & 3-Tier Viewport Scroll/Overflow Gate)**: Populate list/table/tabpanel views with realistic dense data (`100+` rows + long unbroken filenames/paths) and assert on desktop (`1280x900`) PLUS the narrowest supported viewport (`390x844` mobile for responsive web views & shared viewers; minimum supported desktop width `>= 960px` / `960x900` half-screen snap for Desktop-Only native apps & engineering web workbenches) that row #1 and row #N are both unclipped and naturally scrollable into view (no accidental fixed-height inner vertical scroll traps on full-page data tables; `0` root-document horizontal overflow via `documentElement.scrollWidth <= window.innerWidth`, while whitelisted `[data-fidelity-island]` / table / diagram / `<pre>` scroll wrappers at `390x844` allow contained local horizontal scroll with `>= 12px` functional font size and `0` hidden or dropped columns).
- [ ] **P0 - Gate 3 (Real Pointer Click & Navigation Gate)**: Click every distinct action link/button class inside every tab, panel, and table with real pointer events (never `force=True`; for `aria-disabled="true"` controls where Playwright `page.click` rejects disabled actionability, assert inertness or disabled tooltips using real `mouse.click` at bounding-box center), verifying actual navigation or DOM state mutation (plus touch gestures on web/responsive apps and `Shift+Click` range selection where batch actions exist).
- [ ] **P1 - Gate 4 (Site-Wide Tooltip Coverage Gate)**: Inventory **every** route in the app (not just the single screen being edited) for icon-only buttons, disabled controls, truncated hashes/paths, technical checkboxes/toggles, and domain-jargon badges/headers. Assert custom WCAG 1.4.13 tooltips work on hover + `:focus-visible`, stay within viewport bounds, dismiss on `Escape`, and leave zero native `title=` substitutes.
- [ ] **P1 - Gate 5 (Visual Screenshot Critique & Before/After Diff)**: Capture real rendered PNG screenshots of every primary view, modal, and dense/empty state (Playwright `1280x900` + `390x844` for responsive web apps; `1280x900`/`1440x900` + `>= 960px` half-screen snap + `1920x1080` widescreen where applicable for Desktop-Only native GUIs & engineering web workbenches). Inspect the rendered pixels directly against perceptual criteria (focal hierarchy, first-5-second novice clarity, whitespace rhythm, optical alignment, chrome-to-content ratio, state clarity, and primary-task click-count), complete at least one critique-and-refine pass, and verify fixes in the updated after-screenshots before sign-off.
- [ ] **P1 - Gate 6 (Adversarial Attention-Span & Visual Momentum Audit)**: Audit every primary view at `1280x900` from the perspective of an impatient, short-attention-span reader (`references/attention-and-visual-momentum.md`):
  - Hero/intro copy before the first KPI, chart, or interactive hook is `<= 60` words (target `<= 45`), with primary visual proof starting at `y <= 500px`.
  - No consecutive visual/interactive dead zone exceeds `1,350px` (`1.5` desktop viewports) without a diagram, chart, KPI strip, interactive pill bar, data table, or interactive widget.
  - Zero passive-only SVG charts (every chart exposes hover/keyboard focus inspection).
  - Primary exploration filters with `<= 7` options use 1-tap filter pills with live counts instead of `<select>` dropdowns.
  - Full-width `65ch` prose cards do not leave `> 30%` empty right-hand horizontal void on desktop (pair with Dual-Coding diagrams or stat rails).
  - Layer-1 entry copy obeys Two-Layer Plain-English (`<= 22` words/sentence average) with zero scope-narrowing examples.
- [ ] **P1 - Gate 7 (Multi-Page Pagination Ergonomics Gate)**: Every paginated view (`> 1` page) renders top + bottom bars with `Showing A-B of N` and `Page X of Y`, `First`/`Prev`/`Next`/`Last`, and an editable page-jump form with unique IDs per bar; on responsive web views hides intermediate numeric page pills below `640px` with zero horizontal overflow at `390x844` (skipping `< 640px` / `390x844` checks on Desktop-Only `>= 960px` apps/workbenches while enforcing `0` overflow at `960x900+`); and passes automated pagination scanner checks.

## 1. Accessibility & WCAG 2.2 AA Audit

- [ ] **P0 - Form Labels & Inline Format Examples**: Every input has a persistent `<label>` (never placeholder-only) plus visible inline format examples where specific syntax is accepted. Error messages link via `aria-describedby` and explain how to fix the issue.
- [ ] **P0 - Icon-Only Controls**: Every icon-only button has an accessible name (`aria-label`) AND a custom tooltip (including shortcut if applicable).
- [ ] **P0 - Contrast & Grayscale Independence**: Body text `>= 4.5:1`; large text, icons, borders, and focus rings `>= 3:1` (cross-check APCA `Lc >= 60/75`) across rest, hover, active, and selected states. Status and speaker/section distinctions never rely on color alone (legible in pure grayscale / black toner).
- [ ] **P0 - Keyboard & Focus**: Full Tab + Arrow + Escape navigation works; no keyboard traps; `:focus-visible` ring is clearly visible and never obscured by sticky bars (SC 2.4.11).
- [ ] **P0 - Target Size**: Interactive pointer targets are `>= 24x24px` (or spaced accordingly per SC 2.5.8); touch targets on web/responsive apps are `>= 44x44px` under `@media (pointer: coarse)`.
- [ ] **P0 - Tooltip Contract (SC 1.4.13)**: Tooltips open on hover AND focus, are hoverable, stay persistent, dismiss on `Escape`, never block pointer events when closed, and never rely solely on HTML `title`.

## 2. Universal Reading, Dark-First, Print & Platform-Scoped Viewport Standards

- [ ] **P1 - Low Visual Density & Short Eye Travel**: Long-form prose is capped at `60-68ch` (`65ch` default) with `1.65-1.68` line-height, generous paragraph spacing (`13-15pt` / `1.05em`), and clear section/speaker anchors to eliminate wall-of-text fatigue.
- [ ] **P1 - Dark Mode Default**: Screen-viewed apps, archives, dashboards, and screen-shared PDFs default to calm dark slate OKLCH surfaces with soft off-white body text (no harsh pure-white-on-black halation).
- [ ] **P1 - Grayscale & Black-Toner Printability**: Printable artifacts provide a clean `@media print` override or Light Print option with white paper, dark ink, and distinct border/weight/label cues that read cleanly on black-and-white printers (auto-expanding progressive disclosures in print).
- [ ] **P1 - Platform-Scoped 3-Tier Viewport Seamlessness**: Responsive web shells (`60-68ch` prose, headings, nav, filter pills, CTAs) reflow cleanly to `390x844` with `>= 44x44px` coarse-pointer targets and `0` root horizontal overflow; high-density Fidelity Islands (`>= 4`-column tables, architectural SVGs/Mermaid/charts, `<pre>` code/prompts) preserve `560px-880px` intrinsic `min-width`, `>= 12px` text, and `0` dropped columns inside `[data-fidelity-island]` scroll wrappers (`overflow-x: auto`, `overscroll-behavior-x: contain`, edge affordance, 1-tap diagram zoom/pan); Desktop-Only native apps (`MIN_WINDOW_WIDTH >= 960px`) and declared Desktop-Only engineering web workbenches skip `390x844` mobile/touch gates and verify `>= 960px` / `960x900` half-screen snap + `1280x900+` / `1440x900` / `1920x1080` with `>= 24x24px` SC 2.5.8 targets.

## 3. Dual-Audience Architecture, State Completeness & Resilience

- [ ] **P1 - Layer 1 Novice First-5-Second Path (`Paradox of the Active User` + `Mental Model`)**: Primary action is self-explanatory within 5 seconds without external docs; safe pre-loaded defaults or a consequence-free sample state are available immediately; labels match user mental models in Two-Layer Plain English.
- [ ] **P1 - Layer 2 System-Absorbed Complexity & Forgiving Input (`Tesler's Law` + `Postel's Law`)**: Inputs auto-trim whitespace/quotes, flexibly normalize pasted paths/FormIDs/hex/URLs, never block keystrokes mid-typing, and auto-compute derived values.
- [ ] **P1 - Layer 3 Power-User Accelerator & Batch-Action Lane (`Jakob's Law` + `Serial Position` + `Peak-End Rule`)**: Supports `Cmd/Ctrl+K` or `/` filter/command focus, shortcut hints in tooltips, `Shift+Click` range selection + sticky bulk-action bar (live count + `Clear`/`Undo`) on multi-item operational lists, optional compact density toggle on data-heavy views, start/end action anchoring, and a verified end-state summary with 1-click copy/open/undo.
- [ ] **P1 - Five UI States**: Empty (helpful next step or 1-click sample, not a blank void), Loading (layout-matched skeleton or stable button spinner), Error (clear cause + retry/recovery action), Sparse, and Dense (100+ rows, natural scroll, truncation + tooltips) are all designed and tested.
- [ ] **P1 - Destructive Guardrails**: Irreversible actions require confirmation or offer Undo; destructive buttons are visually distinct and never accidentally auto-focused.
- [ ] **P1 - Text & Data Resilience**: Long filenames, narrow viewports, and zero-result filters degrade gracefully without breaking layout or clipping buttons.

## 4. Hierarchy, Anti-Slop & Visual Craft

- [ ] **P1 - Clear Focal Hierarchy**: Primary action is unmistakable; no competing accent colors or card-inside-card clutter.
- [ ] **P1 - Anti-Slop Scan**: Zero unrequested purple-blue AI gradients, fake metrics, redundant tooltips on clearly labeled buttons, or generic 3-card filler blocks.
- [ ] **P2 - Numeric & Typographic Polish**: `tabular-nums` applied to tables/counters; headings use `text-wrap: balance`; proper ellipsis and non-breaking spaces for units/shortcuts.
- [ ] **P2 - Motion & Reduced Motion**: Transitions `< 300ms` with `ease-out`, tooltip group instant-skip works, compositor-only transforms, and `prefers-reduced-motion` is respected.
- [ ] **P2 - Native Desktop Feel (if Tauri/Desktop)**: UI chrome is non-selectable, data/logs are selectable, independent pane scrolling works cleanly, and keyboard shortcuts are discoverable in tooltips/menus.
