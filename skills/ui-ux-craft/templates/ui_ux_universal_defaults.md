---
trigger: always_on
---
# Universal UI/UX, Reading Ergonomics & Attention-Span Defaults

Apply these standing defaults to every web app, desktop tool, userscript, HTML archive, PDF, report, dashboard, and UI component unless explicitly overridden:

1. **Low Visual Density, Short Eye Travel & Anti-Wall-of-Text Momentum**: Cap long-form prose at `60-68ch` (`65ch` default) with `1.65-1.68` line-height and generous paragraph spacing (`13-15pt` / `1.05em`). Never open with a wall of text: keep hero/intro prose before KPIs or visual proof to `<= 60` words (target `<= 45`), pair `65ch` desktop prose with Dual-Coding diagrams or stat rails (zero `> 30%` empty right-hand gutter voids), lead deep sections with 1-line TL;DRs + progressive disclosures (auto-expanded in print), and never leave `> 1.5` consecutive desktop screens (`1,350px`) without a visual or interactive anchor.
2. **Dark Mode by Default**: Default screen-viewed interfaces, archives, and screen-shared PDFs to calm dark slate OKLCH surfaces with soft off-white body text (avoid harsh pure-white-on-black halation).
3. **Grayscale & Black-Toner Printability (Secondary, Never Broken)**: Printable artifacts must include a clean `@media print` override or Light Print option tuned for black-toner grayscale printers (white paper, dark ink, auto-expanded disclosures, and color-independent hierarchy using solid vs. dashed borders, weights, icons, and text labels).
4. **Platform-Scoped Viewport & Input Defaults**:
   - **Web Apps, HTML Reports & Public Tools**: Fluid responsive layouts (`clamp()`, single-column reflow, `>= 44x44px` touch targets under `@media (pointer: coarse)`, touch-friendly gestures, and zero horizontal overflow down to `390x844` mobile viewports).
   - **Desktop-Only Native Apps (e.g., Tauri/Rust desktop tools with a fixed `MIN_WINDOW_WIDTH`)**: Skip `390x844` mobile and `@media (pointer: coarse)` touch audits; verify the app's minimum supported desktop window width (e.g., `960x720` or half-screen snap) plus standard desktop (`1280x900`) instead.
5. **Mandatory 6-Gate Pre-Ship Verification**: Before declaring any UI done, enforce all 6 gates in `ui-ux-craft` — (1) Universal Pointer Hit-Test (`elementFromPoint`), (2) Dense-Data & Narrow-Viewport Scroll/Overflow, (3) Real Pointer Clicks, (4) Site-Wide WCAG 2.2 SC 1.4.13 Custom Tooltips (`0` native `title=`), (5) Visual Screenshot Critique & Before/After Diff, and (6) Adversarial Attention-Span & Visual Momentum Audit (`<= 60`-word hero hook, `<= 1,350px` max dead zone, interactive SVG charts, and 1-tap filter pills with counts replacing `<= 7`-option `<select>` menus).
