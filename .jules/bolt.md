## 2024-11-28 - Avoid Math.sqrt() in O(N^2) loops
**Learning:** Computing `Math.sqrt()` unconditionally inside nested tight loops (like O(N^2) particle collision or connection checks) is a classic performance bottleneck. Most particle pairs are far apart, meaning the expensive square root calculation is wasted.
**Action:** When working on physics or canvas animations, always calculate and compare the squared distance first (`dx*dx + dy*dy < radius*radius`). Only compute `Math.sqrt()` if the exact distance is required for logic after the threshold is met.
