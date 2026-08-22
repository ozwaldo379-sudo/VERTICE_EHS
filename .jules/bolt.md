## 2026-08-22 - Squared Distance Optimization for Canvas
**Learning:** In canvas particle systems, computing the exact distance using Math.sqrt() in an O(N^2) loop is a significant bottleneck.
**Action:** Always compare squared distances (distSq < threshold^2) before calculating the exact square root, particularly inside tight nested animation loops.
