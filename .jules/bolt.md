## 2024-05-18 - Math.sqrt in Canvas O(N^2) Loops
**Learning:** Checking squared distances against a squared radius threshold (`distSq < r * r`) is a highly effective, low-risk way to eliminate expensive `Math.sqrt` calls from `O(N^2)` canvas drawing loops (like particle connection systems).
**Action:** When inspecting canvas animation loops (especially nested collision or connection loops), proactively look for `Math.sqrt` and refactor to use squared distance thresholding.
