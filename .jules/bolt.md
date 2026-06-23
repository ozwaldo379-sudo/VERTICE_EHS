## 2025-02-23 - Scroll Event Optimization and Layout Thrashing
**Learning:** Caching `scrollHeight` without `ResizeObserver` causes bugs when elements lazily load or change sizes dynamically. The optimal pattern is caching document height with a `ResizeObserver` on `document.body` and using `requestAnimationFrame` on scroll events to avoid layout thrashing.
**Action:** Always use `ResizeObserver` to cache dimensions for scroll-linked animations, combined with `requestAnimationFrame` throttling.
