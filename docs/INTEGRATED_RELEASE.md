# Integrated release - 2026-12-31

- Preserved original curriculum, embedded book and printable edition byte-for-byte.
- Integrated study planner and literature studio as linked local pages; added nine guided capstone stages and two calculators (paired descriptive statistics and AI confusion matrix).
- Fixed collision between original notes/completion handlers and Ultimate track handlers. Updated standalone build script to include all modules.
- Tests: 22 numerical, 12 workspace and 8 capstone assertions; content inventory; 23 original Chromium regression checks; planner and literature browser suites; capstone navigation/calculation/state check.
- Browser file navigation was blocked by environment; standalone tests use injected HTML, original tests use mock storage, capstone tests use in-session state. No live deployment or cross-browser verification.
- Specialist stages are guided introductions, not comprehensive advanced courses. Qualitative/mixed/engineering/education/defense stages use guided notes and existing labs rather than new dedicated simulators. Backups remain separate. The linked workspaces require the extracted ZIP; standalone HTML alone does not contain them. External resources not reverified. No GitHub writes.
