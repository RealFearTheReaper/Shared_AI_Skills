---
name: ui-ux-craft
description: Enforces high-craft UI/UX design, dark-first low-density reading ergonomics (60-68ch measure), anti-wall-of-text attention-span and visual momentum pacing, two-layer plain-English and scope-preserving microcopy, grayscale-safe printability, cross-device desktop/tablet/mobile responsiveness, accessible tooltips, perceptual color (OKLCH/APCA), micro-interaction physics, keyboard-first workflows, host-page CSS/DOM injection safety, automated browser hit-test/dense-data/mobile/tooltip/attention-span audits, and visual screenshot critique passes across all web apps, desktop tools, userscripts, browser extensions, HTML archives, PDFs, dashboards, interactive Canvas apps, and UI feature specs. Use whenever building, redesigning, reviewing, auditing, or polishing any user interface, userscript or script that injects/modifies visible DOM elements, badges, tooltips, or CSS, export, report, app, tool, component, modal, toolbar, settings panel, or frontend code.
---
# UI/UX Craft & Interaction Engineering

Build distinctive, accessible, high-velocity interfaces and readable artifacts across desktop, tablet, and mobile. Combine dark-first low-density reading ergonomics, attention-span and visual momentum engineering, grayscale-safe printability, disciplined tooltip engineering, perceptual color systems, natural motion physics, power-user ergonomics, host-page injection safety, automated structural verification gates, and visual screenshot critique passes while eliminating generic AI-generated UI slop.

## When to Use

- Building or editing any web app, Tauri/desktop tool, native GUI (such as Rust/`egui`), userscript, browser extension, bookmarklet, HTML archive, PDF/report layout, dashboard, HTML/React Canvas app, or UI component.
- Injecting or modifying visible DOM elements, badges, stacked cells, tooltips, or CSS on third-party host pages (never treat DOM/CSS-injecting scripts as backend or regex-only work — load this skill on Turn 1 before writing code).
- Designing UI feature specs or handoff briefs for coding agents.
- Adding tooltips, contextual help, command palettes, or keyboard navigation.
- Auditing, critiquing, or polishing an existing interface for visual hierarchy, attention-span engagement, reading comfort, mobile responsiveness, print legibility, or accessibility.

## Step 1: Establish Design Intent & Universal Defaults Before Writing Code

Every artifact created under this skill inherits **five standing universal defaults** unless the user explicitly overrides them:

- **Low Visual Density, Short Eye Travel & Anti-Wall-of-Text Momentum**: Cap long-form prose at `60-68ch` (default `65ch`), use generous line-height (`1.65-1.68`) and paragraph spacing (`13-15pt` / `1.05em`), and pair prose with Dual-Coding visuals, TL;DR-first progressive disclosure, and scannable anchors so users never hit >1.5 consecutive screens of uninterrupted text walls. See `references/attention-and-visual-momentum.md`.
- **Dark Mode by Default**: Default all screen-viewed outputs (apps, dashboards, HTML archives, screen-shared PDFs) to calm dark slate OKLCH surfaces with soft off-white body text (avoiding pure `#ffffff` on `#000000` halation).
- **Grayscale & Black-Toner Printability (Secondary, Never Broken)**: Any printable artifact (HTML archives, reports, PDFs, reference sheets) must include a clean `@media print` override or Light Print option tuned for black-toner grayscale printers: white paper, dark ink, and color-independent hierarchy (distinct solid vs. dashed borders, font weights, icons, and text labels).
- **Two-Layer Plain-English & Scope Preservation**: Keep technical depth intact without burying the reader in jargon walls. **Layer 1 (Entry)** - Hero copy, repo About lines, README intros, and the opening sentence of every section must state the problem and payoff in plain English (`<= 22` words/sentence average, max 2-word noun stacks, plain-English gloss on first technical acronym). **Layer 2 (Depth)** - Put full specs, algorithms, CLI flags, FormIDs, and architecture details in structured tables, diagrams, and reference sections below. **Scope Preservation** - Never narrow universal or tool-agnostic scope into a bare list of examples that implies exclusivity (write "works with any setup - MO2, Vortex, Creations, or manual installs", never "works with MO2 and Vortex").
- **Cross-Device Seamlessness (Desktop, Tablet, Mobile)**: Build fluid responsive layouts (`clamp()` scaling, single-column reflow, `>= 44x44px` touch targets under `@media (pointer: coarse)`, touch-friendly gestures such as tap-and-hold, and zero horizontal overflow down to a `390x844` mobile viewport).

Alongside those defaults, define four project decisions before writing code:

1. **Surface Mode** (choose per screen, not per project):
   - **Operate**: Daily-use tools, dashboards, editors, desktop apps (prioritize speed, structured information density, keyboard shortcuts, clear state).
   - **Read**: Documentation, articles, changelogs, archives, reference explorers (prioritize `60-68ch` typographic measure, Layer-Cake scannability, TL;DR-first progressive disclosure, calm dark-first contrast).
   - **Persuade**: Landing pages, showcases, onboarding (prioritize clear focal anchor, 5-second visual proof above the fold, crisp CTA hierarchy).
   - **Experience**: Interactive galleries, creative sandboxes, 3D/canvas workspaces (prioritize spatial immersion and minimal chrome).
2. **Visual Point of View**: Name the aesthetic direction, color temperature, and primary accent role so the UI has deliberate character instead of defaulting to generic templates.
3. **All Five UI States**: Plan **Empty**, **Loading/Skeleton** (matching final layout geometry to prevent shift), **Error** (with actionable recovery), **Sparse**, and **Dense** states up front.
4. **Anti-Slop Guardrails**: Ban generic AI clichés unless explicitly requested: unprompted purple-blue neon gradients, nested card-inside-card boxes, centered pill-badge + headline + 3-equal-card grids, fake sparklines, placeholder-only inputs with no `<label>`, and decorative floating badges.

## Step 2: Tooltip & Contextual Help Engineering (Site-Wide)

Audit **every** view in the app (not just the single screen being edited) following NN/g, W3C WCAG 2.2 SC 1.4.13, and WAI-ARIA APG standards. Read `references/tooltip-and-microcopy.md` for full specs and code patterns.

- **Always add tooltips to**:
  - Every icon-only button or toolbar action (include the keyboard shortcut, e.g., `Toggle Sidebar (Ctrl+B)`).
  - Truncated text, paths, hashes, or FormIDs (show full untruncated value).
  - Disabled controls (explain *why* it is disabled and what unlocks it).
  - Technical settings, filter checkboxes, jargon headers, badges, or metrics whose meaning is not self-evident (add `tabindex="0"` on non-interactive badges/headers that carry tooltips so keyboard users can trigger them).
- **Never hide in tooltips**:
  - Information vital to task completion, form validation rules, or destructive warnings (keep those visible inline).
  - Interactive controls (links, buttons, inputs) - use a click-triggered Popover or non-modal dialog instead.
  - Redundant text that merely repeats an already clear visible label.
- **Interaction & Accessibility Contract**:
  - Trigger on both pointer hover and keyboard focus (`focus-visible`).
  - **WCAG 1.4.13**: Must be **Dismissible** (`Escape` closes without moving focus), **Hoverable** (pointer can move onto tooltip without it vanishing), and **Persistent** (stays open until blur/leave/Escape; never auto-timeout).
  - **Timing**: Warm-up delay `260-400ms` on first hover; once one tooltip in a group is open, switch to adjacent tooltips with `0ms` delay and `0ms` transition (`skipDelayDuration: 300ms` / `data-instant`) so scanning a toolbar feels instantaneous.
  - **Semantics**: `role="tooltip"` linked via `aria-describedby` (never rely solely on native HTML `title` attributes, which fail touch, keyboard, and styling requirements).
  - **Closed-State Safety**: Closed tooltips, popovers, and hover bridges MUST enforce `pointer-events: none` (and `display: none` or `visibility: hidden`) so they never intercept clicks. Avoid keeping `will-change: transform` on an ancestor of `position: fixed` tooltips at rest, as it creates a containing block that traps fixed coordinates.

## Step 3: Color, Typography, Layout, Print & Attention Momentum

Consult `references/color-typography-layout.md`, `references/motion-and-desktop-ux.md`, and `references/attention-and-visual-momentum.md` when authoring tokens, CSS, or components:

- **Perceptual Color (OKLCH + Contrast)**: Define palettes in `oklch(L C H)` for perceptually uniform lightness ramps and predictable state shifts (`oklch(from var(--bg) calc(l + 0.06) c h)`). Verify WCAG 2.2 AA contrast (`>= 4.5:1` body text, `>= 3:1` large text, icons, and focus rings) and cross-check perceptual legibility with APCA (`Lc >= 60` body, `Lc >= 75` small dense UI). Never rely on color alone for status - pair with text, border style, or iconography so it remains legible in grayscale.
- **Dark Mode Default & Elevation**: Default to dark mode using subtle OKLCH lightness steps and crisp 1px borders (`oklch` low-opacity white/tint) rather than mechanically inverting a light theme or dropping heavy black shadows. Provide a clean grayscale-safe `@media print` or Light Print theme for printable documents.
- **Typography, Low-Density Measure & Data Precision**: Cap prose measure at `60-68ch` (`65ch` default) with `1.65-1.68` line-height and clear paragraph gaps to reduce eye travel. Apply `font-variant-numeric: tabular-nums` to all live counters, tables, timers, and numeric columns so digits align vertically and never jitter. Keep functional UI text at `>= 12px` (hard floor `11px` for dense metadata tags).
- **Attention-Span & Visual Momentum Pacing**: Put concrete KPIs, live status, or visual proof *above* introductory prose (cap hero setup copy at `<= 60` words, target `<= 45` words). Never waste `350-450px` of empty right-hand gutter next to `65ch` prose inside full-width desktop cards - pair prose with Dual-Coding diagrams or stat rails. Use TL;DR-first progressive disclosure (auto-expanded in `@media print`), replace `<= 7`-option `<select>` menus on exploration views with 1-tap filter pills + live counts, make SVG charts hover/keyboard interactive, and add a subtle `2px` top scroll-progress bar on multi-screen pages.
- **Hit Targets, Cross-Device Layout & Scroll Safety**: Enforce WCAG 2.2 SC 2.5.8 (`>= 24x24px` minimum pointer target, `>= 44x44px` for touch under `@media (pointer: coarse)`) and SC 2.4.11 (focused elements never obscured by sticky headers/footers; set `scroll-margin-top`). Ensure responsive reflow down to `390x844` mobile screens with zero horizontal overflow. Never leave inactive `hidden="until-found"` panels stacked in CSS Grid (`grid-area: 1 / 1`) with `pointer-events: auto`, and never trap full-page data tables inside arbitrary fixed-height vertical scroll boxes.
- **Host-Page CSS & Flex-Row Injection Safety (Userscripts & Extensions)**: When injecting UI into third-party host pages, isolate multi-line or stacked blocks in `<div>` containers with explicit `!important` flex-column rules so host `<span>` or float rules cannot flatten or clip them. Never apply `width: 100%` inside shared flex/action rows (use `width: auto !important; flex-shrink: 0 !important`), hide replaced sibling nodes cleanly so original and injected values never duplicate, and exclude containers holding `<button>` or `<svg>` action icons from full-container replacement so interactive controls are never obscured.
- **Motion Physics**: Keep standard UI transitions under `300ms` (`100-150ms` micro-feedback, `125-200ms` tooltips/popovers, `200-300ms` modals/drawers). Use `ease-out` for entrances/exits (never `ease-in` for UI popups) or natural springs. Animate only compositor properties (`transform`, `opacity`), scale popovers subtly from `0.97` with `transform-origin`, and honor `@media (prefers-reduced-motion: reduce)` at the component level.
- **Power-User & Desktop Ergonomics**: Meet the Doherty Threshold (`< 400ms` visual feedback; use optimistic updates where safe). Provide a keyboard layer (`Cmd/Ctrl+K` command palette for multi-view tools, arrow-key navigation in lists/menus, visible shortcut badges in tooltips). For Tauri/desktop webviews, suppress accidental text selection on UI chrome (`user-select: none` on controls, keeping data/logs selectable), eliminate layout flicker, and keep cursor rules consistent.

## Step 4: Mandatory Automated Verification & Visual Critique Gates

Before shipping or handing off any UI, run BOTH the severity checklist in `references/critique-and-audit-checklist.md` AND these six verification gates (Gates 1-4 & 6 for web/DOM harnesses; Gate 5 for **every** web and native desktop UI):

1. **Universal Pointer Hit-Test Gate (`elementFromPoint`)**: On every route, every tabpanel, and every expanded disclosure/diff, scroll every visible interactive control (`a[href]`, `button:not([disabled])`, `input`, `select`, `textarea`, `summary`, `[role="tab"]`) to center and assert `document.elementFromPoint(cx, cy)` hits that control (or its descendant/label) directly, hard-failing with the exact intercepting overlay on any mismatch.
2. **Dense-Data & Mobile (`390x844`) Scroll/Overflow Gate**: Never test tables/lists/tabpanels with toy 3-5 row fixtures alone. Populate with realistic dense data (`100+` rows + long unbroken strings) and assert on BOTH desktop (`1280x900`) and mobile (`390x844`) viewports that row #1 and row #N are unclipped and naturally scrollable into view with zero horizontal document overflow.
3. **Real Pointer Interaction Gate**: Exercise every distinct link/button class inside every tab and panel with real Playwright/Chromium pointer clicks (never `force=True`), verifying actual navigation or state mutation (plus touch tap-and-hold/gesture interactions where applicable).
4. **Site-Wide Tooltip Coverage Gate**: Verify every view containing technical badges, filter checkboxes, jargon headers, icon-only actions, truncated values, or disabled controls has working WCAG 1.4.13 custom tooltips (hover + `:focus-visible` + `Escape` + viewport bounds + zero native `title=`).
5. **Visual Screenshot Critique & Before/After Diff Gate (Web & Native Desktop)**: Passing DOM or unit checks only proves the structural floor. Capture real rendered PNG screenshots of every primary view, modal, and dense/empty state (Playwright `1280x900` + `390x844` for web/Tauri; headless `egui_kittest` or native window captures at standard + compact sizes for native desktop GUIs). Inspect the actual rendered pixels with a code-blind visual rubric (focal hierarchy, whitespace rhythm, optical alignment, chrome-to-content ratio, state clarity, and click-count friction on the primary task), run at least one critique-and-refine pass on any P0/P1/P2 visual defects found, and compare before-and-after screenshots before declaring the UI done.
6. **Adversarial Attention-Span & Visual Momentum Gate**: Audit every primary view at `1280x900` from the perspective of an impatient, short-attention-span reader: assert hero intro prose before KPIs/visual proof is `<= 60` words (target `<= 45`), no consecutive visual/interactive dead zone exceeds `1,350px` (`1.5` screens), zero SVG charts are passive-only (must support hover/keyboard inspection), `<select>` dropdowns with `<= 7` options on exploration views are replaced by 1-tap filter pills with counts, full-width `65ch` prose cards do not waste `> 30%` empty right-hand gutter void, and Layer-1 entry prose meets Two-Layer Plain-English (`<= 22` words/sentence average) with zero scope-narrowing examples. See `references/attention-and-visual-momentum.md`.

## Gotchas

- `hidden="until-found"` sets `content-visibility: hidden`, NOT `display: none`. When stacked on `grid-area: 1 / 1`, inactive later siblings stretch over the active panel and swallow all hover/click events unless `[hidden] { pointer-events: none; z-index: 0; }` and `:not([hidden]) { position: relative; z-index: 2; }` are enforced.
- `will-change: transform` or `transform` on a fixed container creates a new containing block for `position: fixed` descendants (such as Shadow DOM tooltips), pushing viewport-calculated tooltips off-screen. Apply `will-change: transform` only during active drag/animation frames.
- On third-party host pages (userscripts/extensions), host `flex` rows often pack timestamps, metadata, and icon buttons (`<button>`/`<svg>`) as adjacent siblings; injecting `width: 100%` or replacing a parent container pushes or covers adjacent action icons. Always scope replacements to the target text/sibling nodes, preserve `width: auto !important; flex-shrink: 0 !important`, and guard against containers with interactive controls.
- Never use native HTML `title="..."` attributes as a substitute for accessible custom tooltips; they cannot be triggered by keyboard focus, cannot be styled, have unpredictable delays, and fail WCAG 1.4.13.
- Do not overload every labeled button with a redundant tooltip ("Save" -> "Click to save"). Reserve tooltips for genuine added value: shortcuts, full values, technical context, disabled reasons, and icon-only controls.
- When querying deeper UI/UX patterns, check the user's `UI/UX Design & Interaction Engineering Reference` Gemini Notebook first if available.
