# Reference effects and what is delivered

## Delivered by the effects edition

The effects edition needs a viewer built from agentop main at [`7004029`](https://github.com/lulurun/agentop/commit/7004029) or a descendant. The deployed viewer was verified at [`6005b19`](https://github.com/lulurun/agentop/commit/6005b19d64960c0aa92883a493981c156155120f). Save the [raw effects JSON](https://raw.githubusercontent.com/lulurun/agentop-theme-aurora/main/aurora-inspired-effects.json), then open **Settings → Import theme…**, choose the file and press **Confirm** within 15 seconds. Use **Appearance** to switch between Dark and Light.

| Reference cue | Delivered | Remaining gap |
| --- | --- | --- |
| Animated Gradient Button: pink, violet and blue fill | Selected tab accent, blue to pink (`#3b82f6`→`#ec4899` dark, `#2563eb`→`#db2777` light), and an embedded blue/violet/pink/indigo/teal gradient behind dialogs and drawers | The stripe is 3 px high and 76% of the tab. Neither gradient moves. Buttons and fills stay solid |
| Cosmic Burst and Gradient Motion: indigo to violet | Violet focus color, indigo and violet halos, indigo and violet areas in the backdrop | No diagonal gradient on controls, no hover scale, no overlay pulse |
| Neon Glow: inset violet-pink glow on hover | `glow: bright` on a keyboard-focused Select: violet inset halo, 8 px, 24% | Focus only, shared Selects only, one color, no hover. It is faint beside the focus outline |
| Glowing Effect: outer glow with pulsing opacity | Larger, stronger static halos on dialogs (48 px), menus and popovers (28–30 px, dark) | Static. No outer glow on buttons |
| Pulse Button: repeating scale pulse | `pulse: gentle`: one 4.8 s opacity cycle of a halo on the composer's busy dot | 13 px wide, only while checking or clearing, plays once, no scale. No pulse on tabs or session rows |
| SPACE moving gradient border, modal blur | Gradient behind the modal | No gradient border and no backdrop blur |

The gaps are limits of the schema-2 contract; a theme file cannot close them. With reduced motion or `motion: none` the halo does not animate. In forced-colors mode the tab accent, glow and pulse are off.

## Reference measurements

The examples below were inspected on [Aurora UI’s Buttons page](https://auroraui.vercel.app/components/buttons) in light and dark. Measurements came from Chromium computed styles and animation inspection. The page’s served bundle provided the timing of examples that updated through inline frame styles.

| Reference | Effect observed | Schema-1 edition | Missing in schema 1 |
| --- | --- | --- | --- |
| Neon Glow | An inset horizontal violet `#a855f7` to pink `#ec4899` layer with 24px blur. Hover raises opacity from 0 to 0.7 over 500ms. The base black shadow has 6px and 4px blur with −1px and −2px spread. | Static violet dialog and indigo menu halos. Dark dialog blur is 38px and light is 34px. Neither depends on hover. | A named hover/focus accent layer for controls with bounded paint, blur and opacity. Keep the keyboard focus ring separate. |
| Glowing Effect | Teal glow extends 4px outside the control with 12px blur. It uses `#2dd4bf` in light and `#14b8a6` in dark, with opacity 0.5 → 0.8 → 0.5 every 1.5s. Hover scales the button to 1.05. | One shadow per supported surface, with zero spread and fixed alpha. | An independent glow layer on named controls or selected surfaces, and an opacity-pulse preset. Keep control dimensions and text steady. |
| Pulse Button and Cosmic Burst | Pulse Button scales 1 → 1.03 → 1 every 1.5s with ease-in-out. Cosmic Burst uses a 2s opacity loop on a 20% white (light) or indigo `#818cf8` (dark) overlay, with a 700ms hover fade. | Static active session and tab fills. The lively preset extends existing transitions to 200ms. The app's existing reception indicator has its own pulse. | A reduced-motion-aware active-state hook for the current tab and session row. Pulse a decorative highlight or edge while retaining a constant selected fill and static state indicator. Restrict motion to selected elements and explicit interaction. |
| Cosmic Burst and Animated Gradient Button | Cosmic Burst goes diagonally from indigo to violet, `#4f46e5` → `#9333ea` in light and `#3730a3` → `#6b21a8` in dark. Animated Gradient Button shifts a 200%-wide pink/violet/blue fill from 0% → 100% → 0% every 3s, linearly. Light stops are `#ec4899`, `#a855f7`, `#3b82f6`. Dark stops are `#be185d`, `#7e22ce`, `#1d4ed8`. Gradient Motion has a fixed blue-to-violet fill with a hover scale. | Solid indigo action color and alpha-tinted selected surfaces. | Bounded gradient stops and direction on named surfaces, with solid fallback and contrast checked across the gradient. An optional motion preset could drive background position on a decorative accent. Keep a static gradient when reduced motion is enabled. |
| SPACE and the Simple Modal | SPACE pairs a multicolor moving border with a dark inner fill and pink/violet light blooms at 32px blur. Simple Modal dims the background 50% and blurs it by 4px. | Dialog and drawer dimming via `backdrop` and `scrim`. One colored dialog shadow. | Separate border and fill layers for any gradient-border effect. Backdrop blur would need a separate bounded renderer effect. |
