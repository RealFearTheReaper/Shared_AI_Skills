# Motion Physics, Keyboard-First UX & Desktop Native Feel

Ground-truth synthesis of Emil Kowalski's animation engineering, Laws of UX (Doherty Threshold, Fitts's Law, Hick's Law), Linear/Raycast command-driven UX, and Tauri v2 / web-stack desktop craft.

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

## 3. Keyboard-First & Command-Driven UX

Build a coherent keyboard layer rather than bolting shortcuts on at the end:

- **Command Palette (`Cmd/Ctrl+K`)**: For any multi-view tool or power-user app, provide a fast, fuzzy-searchable, context-aware command palette that surfaces actions relevant to the current selection.
- **Teach shortcuts silently**: Display shortcut badges inside tooltips and menu items (`Run Audit  Ctrl+Shift+A`) so mouse users naturally learn the faster path.
- **Full keyboard operability**:
  - `Tab` / `Shift+Tab` moves across landmarks and controls with visible `:focus-visible` rings.
  - Arrow keys navigate inside toolbars, tabs, menus, tree views, and listboxes (roving `tabindex`).
  - `Escape` closes the topmost layer (tooltip -> popover/menu -> modal/drawer) without side effects.
  - Suppress global single-key shortcuts whenever focus is inside `<input>`, `<textarea>`, `<select>`, or `[contenteditable]`.
- **Safe Destructive Actions**: Require explicit confirmation (or provide a clear Undo toast window) for irreversible deletes, overwrites, or resets. Never make the destructive button the auto-focused default on `Enter`.

## 4. Native Desktop Feel (Tauri v2 / Electron / Web-Stack Apps)

When building desktop apps rendered in a WebView (e.g., Tauri v2 + React/Vite):

- **Selective text selection**: Set `user-select: none` on window chrome, sidebars, toolbars, tabs, and buttons so dragging does not highlight the UI; keep logs, code blocks, IDs, paths, and copyable data explicitly `user-select: text`.
- **Cursor discipline**: Desktop controls (buttons, tabs, list rows) traditionally use the default arrow cursor (`cursor: default`), reserving `cursor: pointer` for true web links (`<a>`) - or keep cursor rules strictly consistent across the app.
- **Bounded scroll regions**: Lock the root app shell to `100vh` (`overflow: hidden`) and scroll individual panes independently so the whole window never bounces or drags like a webpage.
- **Zero view flicker**: Pre-resolve theme (light/dark) before first paint and avoid mounting/unmounting heavy panels without stable dimensions.
- **Custom titlebars & window chrome**: When using `decorations: false` in Tauri v2, reserve a clear `data-tauri-drag-region`, preserve standard minimize/maximize/close affordances (with tooltips!), and test window resize edge cases.
