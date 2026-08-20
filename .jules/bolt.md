## 2026-08-20 - Squared Distance for Canvas Particles
**Learning:** In O(N^2) animation loops calculating distance (e.g. `drawConnections()`), using `Math.sqrt()` on every iteration is a significant performance bottleneck.
**Action:** Always use squared distances (`distSq < threshold^2`) to bypass expensive `Math.sqrt()` calculations for particles outside the threshold range.
