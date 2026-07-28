## 2024-07-28 - Optimize Particle System Performance
**Learning:** Found an O(N^2) particle collision loop performing redundant `Math.sqrt()` operations. In performance-sensitive canvas animations, computing actual distances using `Math.sqrt` on every frame for every particle pair is an unnecessary bottleneck when threshold matching is all that is required.
**Action:** Replace `Math.sqrt(distSq) < radius` checks with `distSq < radius^2` for particle distance checks, dramatically reducing floating point complexity inside tight rendering loops.
