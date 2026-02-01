# Bolt's Journal ⚡

## 2024-05-22 - Decoupling High-Frequency Scroll Events
**Learning:** When `wheel` or `touchmove` listeners are non-passive (to control scroll physics), performing DOM queries or updates directly inside them causes significant main-thread blocking and jank.
**Action:** Always decouple UI updates from these events. Update a state variable (e.g., target scroll position) in the event handler, but perform the actual DOM updates (HUD, transforms) in the `requestAnimationFrame` loop, ideally with dirty-checking to skip unnecessary work.
