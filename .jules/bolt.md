## 2026-01-31 - Decoupling UI from Input Events
**Learning:** In applications with custom scroll interpolation (like 3D tunnels), binding UI updates directly to scroll events causes jank and synchronization issues. The UI updates at the mouse poll rate (erratic) while the scene renders at 60fps.
**Action:** Always decouple UI updates from input handlers. Cache DOM elements and update them in the `requestAnimationFrame` loop using dirty-checking (`Math.abs(current - last) > threshold`) to minimize layout thrashing.
