## 2024-05-22 - [Headless RAF Stalling]
**Learning:** In headless Playwright, `requestAnimationFrame` loops (like `animateTunnel`) may stall or not fire if the page is not considered "active" or "visible", causing state variables dependent on the loop (like `currentDepth`) to not update even if input events (`wheel`) are dispatched. This makes testing scroll-driven animations tricky without forcing time or visibility.
**Action:** When verifying animation-dependent logic, do not rely solely on state changes in a short sleep window. Use explicit event polling or ensure the page context is active.

## 2024-05-22 - [Decoupled Scroll UI Pattern]
**Learning:** The app uses a "passive: false" wheel listener to drive a target value (`targetDepth`), while a separate RAF loop interpolates the actual value (`currentDepth`). UI updates (`updateHUD`) must be tied to the *interpolated* value in the RAF loop, not the event listener, to prevent visual stutter and ensure the UI matches the camera frame.
**Action:** Always decouple heavy DOM updates from high-frequency input events (wheel/touchmove) and place them in the render loop with dirty-checking and caching.
