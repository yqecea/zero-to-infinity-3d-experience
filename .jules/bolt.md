## 2026-02-05 - [Scroll Loop Decoupling]
**Learning:** UI elements driven by scroll position (HUD, depth indicators) were causing layout thrashing inside blocking 'wheel' handlers.
**Action:** Decoupled UI updates from input events. Cache DOM elements and update style/classes inside the 'requestAnimationFrame' loop with dirty-checking. This ensures updates are synced with the render cycle and input handling remains responsive.
