## 2026-07-21 - Canvas Performance Optimization
**Learning:** In tight O(N^2) animation loops like particle connections, calculating `Math.sqrt` for every pair is a severe performance bottleneck.
**Action:** Use squared distances (`distSq = dx*dx + dy*dy`) and compare against the squared threshold (`maxDistSq`). Only calculate the square root if the distance is within the threshold and the exact value is needed (e.g., for opacity calculations).
