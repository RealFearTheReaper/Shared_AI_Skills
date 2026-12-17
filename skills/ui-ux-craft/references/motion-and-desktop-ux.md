# Motion Physics, Dual-Audience Architecture & Desktop Native Feel

Ground-truth synthesis of Emil Kowalski's animation engineering, Jon Yablonski's Laws of UX (`Paradox of the Active User`, `Postel's Law`, `Tesler's Law`, `Jakob's Law`, `Mental Model`, `Doherty Threshold`, `Fitts's Law`, `Hick's Law`, `Serial Position Effect`, `Peak-End Rule`), Linear/Raycast command-driven UX, and Tauri v2 / native desktop craft.

## 1. Motion Duration & Easing Rules

Motion must communicate spatial continuity and state changes, never decorate or slow down frequent tasks.

| Element Type | Target Duration | Easing |
| :--- | :--- | :--- |
| Micro-feedback (button press, toggle, hover color) | `100-150ms` | `ease-out` |
| Tooltips & small popovers | `125-200ms` (`0ms` on group skip) | `ease-out` |
| Dropdowns, selects, context menus | `150-250ms` | `ease-out` |
| Modals, drawers, side sheets | `200-300ms` (up to `400ms` for full-height sheets) | `ease-out` or critically damped spring |

- **Never use `ease-in` for UI entrances/exits**: `ease-in` starts slow and feels sluggish. `ease-out` (e.g., `cubic-bezier(0.16, 1, 0.3, 1)` or `cubic-bezier(0.2, 0, 0, 1)`) starts fast and settles smoothly, improving perceived responsiveness.
- **Exit faster than enter**: Exit transitions can be ~20% shorter than entrance transitions.
- **Compositor-only properties**: Animate `transform` and `opacity` (plus `clip-path` when needed). Avoid animating `width`, `height`, `top`, `left`, or `margin` to prevent layout thrashing.
- **Subtle scale from origin**: Popovers and menus should animate from `scale(0.97)` + `opacity: 0` with `transform-origin` pointing to the trigger, never from `scale(0)`.
- **Component-level `prefers-reduced-motion`**: Replace spatial travel/zoom with crisp opacity cross-fades or instant state swaps; preserve essential loading/progress indicators without spinning or bouncing motion.

## 2. Speed, Latency & Perceived Performance (Doherty Threshold)

- **Sub-400ms feedback**: Every user action must show visual feedback within `400ms` (ideally `< 100ms` for local UI state).
- **Optimistic UI**: Update toggles, stars, selections, and local mutations immediately; reconcile or roll back with a clear toast if the backend fails.
- **Loading buttons**: Keep the button's width and original label visible while showing a subtle inline spinner and `aria-busy="true"` so the layout never jumps.
- **Layout-matched skeletons**: When fetching async views, render skeletons matching the exact dimensions of the final content to eliminate Cumulative Layout Shift (CLS).

## 3. 3-Layer Dual-Audience Architecture (Novice Clarity + Power-User Velocity)

Serve first-time visitors and high-velocity power users on the same interface without hiding power behind clunky "Advanced Mode" walls:

### Layer 1: Novice First-5-Second Path (`Paradox of the Active User` + `Mental Model`)
- Users skip manuals and act immediately. Make the primary task self-explanatory within 5 seconds of first paint.
- Provide safe pre-loaded defaults or a 1-click consequence-free sample state so empty screens still demonstrate immediate value.
- Match labels to domain mental models in Two-Layer Plain English and place short inline format hints directly beside inputs (`e.g., 0x00012345, plugin.esm:012345, or C:\path\file`).

### Layer 2: System-Absorbed Complexity & Forgiving Input (`Tesler's Law` + `Postel's Law`)
- Absorb parsing, cross-referencing, and derived math in software rather than making humans pre-format inputs.
- Auto-trim whitespace and quotes, normalize flexible pasted formats (forward/backslash paths, `0x`-prefixed or bare hex IDs, full URLs vs. slugs) on blur or submit, and never swallow or block keystrokes mid-typing.

### Layer 3: Power-User Accelerator & Batch-Action Lane (`Jakob's Law` + `Fitts's Law` + `Serial Position` + `Peak-End Rule`)
- **Command & Filter Entry (`Cmd/Ctrl+K` or `/`)**: Provide instant keyboard entry into search, filtering, or a fuzzy-searchable command palette, suppressing single-key `/` whenever focus is inside `<input>`, `<textarea>`, `<select>`, or `[contenteditable]`.
- **Teach Shortcuts Silently**: Surface shortcut badges inside tooltips and menu items (`Run Audit  Ctrl+Shift+A`, `150-200ms` toolbar warm-up, `0ms` adjacent group skip) so mouse users discover accelerators organically.
- **Batch-Action & Range Selection**: On operational tables or queues with `> 10` actionable items, support `Shift+Click` contiguous range selection + select-all checkboxes paired with a **sticky bulk-action bar** showing live selection count, primary batch actions, `Clear` (`Escape`), and confirmation/Undo on destructive operations. Offer an optional **compact density toggle** on data-heavy tables.
- **Start/End Action Anchoring (`Serial Position Effect`)**: Place primary filter/entry controls at the leading edge and primary commit/export/summary controls at the trailing edge of toolbars and flows.
- **Verified End-State Completion (`Peak-End Rule`)**: Conclude builds, exports, syncs, and batch mutations with a verified end-state summary (exact count, destination/version confirmed, error status) and 1-click **Copy**, **Open**, or **Undo** actions.
- **Full Keyboard Operability**: `Tab` / `Shift+Tab` with clear `:focus-visible` rings, roving-`tabindex` arrow navigation inside toolbars/tabs/menus/lists, `Escape` closing the topmost transient layer without side effects, and destructive buttons never auto-focused on `Enter`.

## 4. Native Desktop Feel & Platform-Scoped Viewports (Tauri v2 / Rust `egui` / Engineering Web Workbenches)

When building desktop-only native binaries, WebView2 desktop apps, or declared Desktop-Only engineering web workbenches:

- **Desktop-Only Native App & Engineering Web Workbench Viewport Exemption (`>= 960px` Floor)**: Desktop-only native apps (`MIN_WINDOW_WIDTH >= 960px`), offline desktop browser compilers, and authenticated or specialized data-dense engineering, diffing, or reverse-engineering web workbenches whose `AGENTS.md` or `DESIGN.md` declares Desktop-Only (`>= 960px`) skip `390x844` mobile viewports, `@media (pointer: coarse)` `44x44px` touch gates, and Gate 7 `< 640px` mobile pill-hiding assertions. Design and run Gate 2 / Gate 5 audits for `>= 24x24px` WCAG 2.2 SC 2.5.8 desktop pointer targets and `0` horizontal overflow across the Desktop Viewport Matrix (`960x900` half-screen snap + `1280x900`/`1440x900` + `1920x1080` where applicable), keep a non-blocking `< 960px` horizontal-scroll fallback on browser workbenches, and keep companion public/shared link viewers `390x844` responsive.
- **Selective text selection**: Set `user-select: none` on window chrome, sidebars, toolbars, tabs, and buttons so dragging does not highlight the UI; keep logs, code blocks, IDs, paths, and copyable data explicitly `user-select: text`.
- **Cursor discipline**: Desktop controls (buttons, tabs, list rows) traditionally use the default arrow cursor (`cursor: default`), reserving `cursor: pointer` for true web links (`<a>`) - or keep cursor rules strictly consistent across the app.
- **Bounded scroll regions**: Lock the root app shell to `100vh` (`overflow: hidden`) and scroll individual panes independently so the whole window never bounces or drags like a webpage.
- **Zero view flicker**: Pre-resolve theme (light/dark) before first paint and avoid mounting/unmounting heavy panels without stable dimensions.
- **Custom titlebars & window chrome**: When using `decorations: false` in Tauri v2, reserve a clear `data-tauri-drag-region`, preserve standard minimize/maximize/close affordances (with tooltips!), and test window resize and close-to-tray lifecycle edge cases.
