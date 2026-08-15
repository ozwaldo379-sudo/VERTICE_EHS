## 2024-05-18 - Math.sqrt() Bottleneck in Canvas Animation
**Learning:** Found a tight $O(N^2)$ loop (`drawConnections`) in `index.html` calculating distance between elements using Euclidean distance `Math.sqrt(dx^2 + dy^2)` on every frame, which can severely bottleneck performance as the number of elements increases.
**Action:** When implementing distance-based culling in animations, always compare squared distances `distSq < radius^2` rather than computing the expensive `Math.sqrt()` for all pairs.
