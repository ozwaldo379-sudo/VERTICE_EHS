## 2025-02-12 - Squared Distance in Canvas O(N^2) Loops
**Learning:** Found an O(N^2) particle animation loop calculating `Math.sqrt` for every pair on every frame. This is a common codebase-specific anti-pattern for canvas backgrounds.
**Action:** Always check canvas loops for `Math.sqrt` and replace with squared distance (`distSq < radius * radius`) to defer the expensive root operation only to particles within range.
