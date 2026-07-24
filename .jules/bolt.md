## 2024-05-14 - Canvas O(N^2) Math.sqrt Optimization
**Learning:** Found an O(N^2) loop calculating particle distances using `Math.sqrt()` unconditionally in `index.html`. This is a classic canvas performance bottleneck that can cause frame drops on complex animations.
**Action:** Always check distance calculation logic in tight O(N^2) animation loops and replace `Math.sqrt()` with a squared threshold comparison (e.g., `distSq < thresholdSq`) when exact distances aren't needed until inside the threshold.
