## 2023-10-27 - [Scroll Event Layout Thrashing]
**Learning:** Found a performance bottleneck specific to how the application handles scroll events for the progress bar without any throttling or requestAnimationFrame, which causes layout thrashing and blocks the main thread. Also caching DOM elements outside of frequently triggered event listeners significantly improves performance.
**Action:** Always verify if high-frequency events like scroll, resize, or mousemove have debouncing/throttling and caching implemented.
