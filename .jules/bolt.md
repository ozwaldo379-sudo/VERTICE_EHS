## 2025-07-20 - Math.sqrt in Canvas O(N^2) Loops
**Learning:** The particle canvas animation in `index.html` has an $O(N^2)$ distance calculation that runs every frame. Calling `Math.sqrt()` inside this nested loop is a significant bottleneck.
**Action:** When calculating distances in tight animation loops, compare squared distances (`dx^2 + dy^2 < radius^2`) first to avoid expensive `Math.sqrt()` calls unless absolutely necessary.
