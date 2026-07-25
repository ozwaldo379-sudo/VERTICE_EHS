## 2026-07-25 - Squared Distance Canvas Animation Optimization
**Learning:** In canvas applications with tight O(N^2) animation loops (like connecting particles), executing `Math.sqrt()` for every pair is a common bottleneck. This codebase's particle animation previously evaluated actual distances for all connections before discarding them.
**Action:** When evaluating distances in tight loops, always compare the squared distance (e.g., `dx*dx + dy*dy < threshold*threshold`) first, to bypass expensive `Math.sqrt()` operations entirely when points are out of range.
