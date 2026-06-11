
## 2023-11-20 - Layout Thrashing in High-Frequency Events
**Learning:** Reading layout properties like `document.documentElement.scrollHeight` forces synchronous layout calculation. Doing this inside a high-frequency event listener like `scroll` causes "layout thrashing" and severely degrades performance.
**Action:** When properties like scroll height only change on window resize, compute and cache them in a `resize` listener, and use the cached value inside `requestAnimationFrame` for scroll/animation events.
