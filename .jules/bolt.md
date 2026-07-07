## 2025-02-18 - Native lazy loading strategy
**Learning:** Adding the `loading="lazy"` attribute to below-the-fold `<img>` tags provides a simple, dependency-free, and cross-browser-compatible method to conserve initial bandwidth without requiring third-party libraries or breaking existing styling.
**Action:** Always verify image positions within the DOM before proposing lazy-loading to ensure above-the-fold images remain eagerly loaded.
