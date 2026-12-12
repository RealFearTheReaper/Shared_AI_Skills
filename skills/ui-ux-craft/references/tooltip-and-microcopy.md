# Tooltip, Contextual Help & Microcopy Engineering

Ground-truth synthesis of Nielsen Norman Group (NN/g), W3C WCAG 2.2 SC 1.4.13, WAI-ARIA APG, Radix/Base UI, and Emil Kowalski's interaction patterns.

## 1. Decision Matrix: Inline Help vs. Tooltip vs. Popover

Choose the right disclosure mechanism before adding a tooltip:

| Need | Pattern | Why |
| :--- | :--- | :--- |
| Vital instructions, format rules, destructive caveats | **Visible Inline Helper Text** | Users must not rely on working memory or hover discovery to complete a task. |
| Icon-only label, keyboard shortcut, truncated text, disabled reason, brief definition | **Tooltip (`role="tooltip"`)** | Non-interactive, lightweight contextual clarity triggered on hover and keyboard focus. |
| Rich help with links, buttons, copyable code, or touch-friendly `?` info | **Click-Triggered Popover / Non-Modal Dialog** | Tooltips cannot hold focusable elements and do not work reliably on touchscreens. |
| Multi-step onboarding or complex feature tour | **Progressive / Staged Disclosure** | Tooltips are strictly user-triggered microcontent, never unsolicited popups. |

## 2. Where Tooltips Belong (and Where They Do Not)

### Always Include Tooltips For
- **Icon-only controls**: Every toolbar icon, close button, sort toggle, or status indicator. Include the shortcut when one exists: `Refresh Index (Ctrl+R)`.
- **Truncated content**: Ellipsized filenames, file paths, FormIDs, commit hashes, or table cells so users can inspect the full string without resizing columns.
- **Disabled controls**: Explain *why* the button is inactive and *how* to enable it (e.g., `Select at least two plugins to run conflict analysis`). Wrap disabled buttons in a focusable container or use `aria-disabled="true"` so keyboard and pointer users can still trigger the tooltip.
- **Dense metrics, badges, and jargon**: Abbreviated headers, status pills, or technical toggles where a 1-sentence plain-English explanation prevents guesswork.

### Never Use Tooltips For
- **Redundant labels**: Do not put a tooltip saying "Close modal" on a button visibly labeled "Close".
- **Critical task requirements**: Password rules, required field formats, or irreversible action warnings must stay visible on screen.
- **Interactive content**: Never put clickable links or buttons inside a hover tooltip.

## 3. WCAG 2.2 SC 1.4.13 & WAI-ARIA APG Contract

Every custom tooltip must satisfy all four rules:

1. **Keyboard & Pointer Parity**: Opens on both mouse hover and keyboard `:focus-visible`. Focus stays on the trigger element; the tooltip itself never receives focus.
2. **Dismissible**: Pressing `Escape` immediately hides the tooltip without moving pointer or keyboard focus.
3. **Hoverable**: Moving the pointer from the trigger onto the tooltip content keeps it open (use a small invisible bridge or safe hover tolerance so users with screen magnifiers can read it).
4. **Persistent**: Remains visible until the user moves pointer away, blurs focus, presses `Escape`, or activates the trigger. Never auto-dismiss on a timer.
5. **ARIA Wiring**:
   - Tooltip container: `role="tooltip"` with a unique `id`.
   - Trigger element: `aria-describedby="<tooltip-id>"` when open (or `aria-labelledby` if the tooltip supplies the primary accessible name of an icon-only button, though an explicit `aria-label` on the button plus `aria-describedby` for extra context is cleaner).

## 4. Timing & Motion Polish (Emil Kowalski + Radix/Base UI)

- **Initial warm-up delay**: `300-400ms` for standard controls so moving the cursor across a screen does not trigger distracting flashes. Use `150-200ms` for dense icon toolbars where users actively hunt for icons.
- **Group skip-delay (`skipDelayDuration: 300ms`)**: Once any tooltip in a toolbar/group is open, hovering an adjacent control opens its tooltip with `0ms` delay AND `0ms` transition duration (`data-instant`). This makes scanning a row of icons feel instant and native.
- **Entrance animation**: `125-150ms` `ease-out`, `opacity: 0 -> 1` + `transform: scale(0.97) -> scale(1)` with `transform-origin` anchored toward the trigger.
- **Exit animation**: Slightly faster (`100ms` `ease-out`) or instant when switching between sibling triggers.
- **Reduced motion**: Under `@media (prefers-reduced-motion: reduce)`, fade opacity only (`80ms`) or show immediately with zero scale/translate.

## 5. Modern CSS Implementation Pattern (Anchor Positioning + Popover API)

When targeting modern Chromium/Edge/Safari/Firefox or Tauri v2 WebView2, prefer native CSS Anchor Positioning + Top Layer to avoid z-index and `overflow: hidden` clipping bugs (or wrap with Radix UI / Base UI / Floating UI in React):

```css
.tooltip-trigger {
  anchor-name: --tip-anchor;
}

.tooltip-surface {
  position: fixed;
  position-anchor: --tip-anchor;
  position-area: top center;
  margin-bottom: 6px;
  position-try-fallbacks: flip-block, flip-inline;
  max-width: 260px;
  padding: 6px 10px;
  font-size: 12px;
  line-height: 1.4;
  border-radius: 6px;
  pointer-events: auto; /* WCAG 1.4.13 hoverable */
  transition: opacity 125ms ease-out, transform 125ms ease-out;
  transform-origin: bottom center;
}

@starting-style {
  .tooltip-surface:popover-open {
    opacity: 0;
    transform: scale(0.97);
  }
}

.tooltip-surface[data-instant] {
  transition-duration: 0ms;
}
```

## 6. Microcopy Rules (Vercel Web Interface Guidelines + NN/g)

- **Concise**: 1 short phrase (ideally 2-8 words) for labels/shortcuts; at most 1-2 short sentences (under 140 chars) for explanatory tooltips.
- **Active voice & action-oriented**: Write `Export conflict report (Ctrl+E)` rather than `This button will export the conflict report`.
- **Keyboard shortcuts**: Render shortcuts in a styled `<kbd>` pill inside the tooltip, separated cleanly from the action label.
- **Error messages guide the exit**: State what happened AND the exact next step (`API key expired. Generate a new key in Settings.`).
- **Typography details**: Use real ellipsis (`…`), non-breaking spaces between numbers and units (`12&nbsp;MB`), and consistent capitalization (Title Case for button/action tooltips, Sentence case for explanatory descriptions).
