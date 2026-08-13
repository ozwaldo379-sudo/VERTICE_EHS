## 2026-08-13 - Squared Distance Optimization in Canvas
**Learning:** Found an O(N^2) loop calculating particle connections using expensive Math.sqrt() on every iteration, which is a common bottleneck in unoptimized canvas animations.
**Action:** Replaced Math.sqrt() with squared distance comparisons (distSq < radius^2) for early exit, avoiding the square root entirely for most particles.
