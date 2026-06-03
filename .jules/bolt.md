## 2024-06-03 - [Unthrottled Scroll Event Listeners]
**Learning:** Found a direct DOM manipulation attached directly to a `scroll` event listener in `index.html`. This pattern leads to layout thrashing and scroll jank, especially on complex pages with animations.
**Action:** Always wrap scroll-based DOM updates in `requestAnimationFrame` with a `ticking` variable to debounce events.
