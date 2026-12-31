# Quality and verification report

Edition: 1.0. Prepared: 29 December 2026.

This report separates what was actually checked from what remains unverified. It is not an academic endorsement, security audit, accessibility certification, or guarantee of zero defects.

## Educational-content checks

The structured source contains 16 phases, 64 lessons, 192 quiz questions with explanations, 64 four-step maps, 231 glossary terms, 24 templates, 4 fictional cases, 40 defense prompts, and 27 resource records. Approximate content count: 45,806 words, including exercises, answers, glossary and templates.

Programmatic checks verified lesson numbering and phase mapping; four explanatory sections per lesson; three questions with valid answer indices per lesson; map structure; source-ID resolution; definitions for every lesson vocabulary term; example table dimensions; template files; case links; runtime asset paths; self-contained standalone scripts/styles; and a JavaScript-free reading edition.

These checks do not establish that every sentence is correct, that every source is equally suitable for a particular thesis, or that a topic is original. University-specific rules were not supplied. The book labels its chapter structure and timeline as provisional. Fictional examples and simulated data are not reported as real studies.

## Numerical checks actually run

`node tests/math.test.cjs` passed 22 test groups covering:

- Numeric parsing, malformed input, non-finite values, and the 200-value limit.
- Mean, odd/even median, sample standard deviation, constant data, negative values, empty input, and single-value edge cases.
- A starting/final mean comparison and its range checks.
- Classification accuracy, precision, recall, F1, zero denominators, imbalanced classes, and invalid counts.
- Seeded simulation reproducibility, changing seeds, interval count, coverage-count consistency, sample-size/width scaling, and invalid parameters.

The included Python practice analysis was run with simulated values 2, 4, and 6 and returned count 3, mean 4, median 4, and sample standard deviation 2. It uses only the standard library. No participant data were analyzed.

## Browser checks actually run

See `BROWSER_TEST_RESULTS.json` for the exact browser version and the 23 passed regression-check groups. The suite used Python Playwright with Chromium and rendered the standalone document through `set_content`.

It checked all 64 lesson views, quiz scoring and retry feedback, bookmarks and self-reported progress, note escaping, concept-map controls, vocabulary buttons, full-text search, workbook draft retrieval, glossary filtering and flashcards, all eight default lab screens, invalid inputs, confidence interval tables, feasibility gates, timeline presets, qualitative draft fields, defense prompts and timer, an actual JSON backup download, malformed-backup rejection, confirmed import, import field validation, and HTML/prototype safety for the tested inputs.

Save/load serialization across a fresh document was checked using an explicitly labeled in-memory Storage test double. The native storage-unavailable path was also checked and correctly showed a warning while retaining work in the current session.

Eight representative screens were checked at 320, 390, 768, and 1440 CSS-pixel widths with no horizontal page overflow observed. Mobile navigation visibility and focus exclusion for its hidden links were checked. Screenshots of the overview, Lesson 1, and comparison lab were visually inspected during development. The static complete reading edition was also checked with scripting disabled at widths 320, 390, 768, and 1440, with no horizontal page overflow after long source URLs were given wrapping rules. The light-theme orange text color was darkened after a contrast calculation found the earlier shade too light for small text on its tinted background; this limited check is not a formal accessibility audit. Dark theme and reading text-size controls were exercised.

The tested standalone session generated no external requests and no JavaScript page errors. A search-dialog Escape-key issue found during testing was corrected and the regression suite rerun successfully.

## Important environment limitation

The managed Chromium environment blocked file and HTTP URL navigation. Consequently, **native `file://` opening, real browser-origin storage persistence, and actual GitHub Pages deployment were not end-to-end verified here**. Testing an embedded self-contained document establishes rendering and application behavior in that mode, not every distribution path.

The package deliberately uses classic scripts and relative local paths, with no fetch-based content loading, to support direct-file use. This is an implementation property, not a substitute for testing on the user's actual browser. The backup/export path and the warning for unavailable storage are important safeguards.

## What has not been established

- Safari, Firefox, or physical-phone behavior.
- Native cross-session persistence on the user's browser or file location.
- Actual publication in a GitHub account or successful deployment of a live site.
- A formal WCAG audit, screen-reader audit, or independent security audit.
- Print output in every browser or printer. A print stylesheet and a complete static reading edition are supplied, but no generated PDF is included.
- Independent academic peer review, educational effectiveness, or suitability for a particular university's marking rubric.
- A valid research gap, ethics approval, genuine participant data, or genuine thesis results.
- Availability of every linked third-party page in every location after the check date.

## Recommended acceptance checks on your own device

Open the HTML, complete one quiz, save a harmless note, export it, close/reopen the page, and verify whether native saving works. Restore the backup in a separate browser location. Check the book at your usual zoom and with your keyboard. After publishing, open GitHub's reported address and repeat the basic checks. Obtain your actual university handbook and review the research plan with your supervisor before any participant activity.
