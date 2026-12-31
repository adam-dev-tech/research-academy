# Thesis From Zero to Hero

### A visual field guide for your first research journey

An original, offline-first interactive e-book for a **Bachelor's / S1 student in Informatics & Computer Engineering Education**, written in **simple English** for a **3-6 month planning horizon**.

**Start here:** extract this project folder and open **`index.html`** in a modern browser. No installation, API key, sign-in, npm, or internet connection is needed for the included learning material. External source links need internet access.

## What is inside

| Component | Included |
|---|---:|
| Learning phases | 16 |
| Substantive lessons | 64 |
| Conceptual, four-step visual maps | 64 |
| Multiple-choice questions with explanations | 192 |
| Interactive practice labs | 8 |
| Editable research templates | 24 |
| Plain-English glossary definitions | 231 |
| Fictional worked research cases | 4 |
| Defense-practice questions | 40 |
| Selected source resources | 27 |
| Approximate authored content | 45,800 words |

The word count includes lessons, questions, examples, templates, glossary entries, cases, and resource descriptions. It is not a page count or a claim that every topic in research is covered exhaustively.

## Three ways to read

**Interactive website:** open `index.html`, keeping the `assets/` folder beside it.

**One-file interactive edition:** open `standalone.html`. Its HTML, CSS, JavaScript, diagrams, and book content are embedded in one file.

**No-JavaScript reading edition:** open `book-print.html`. It includes the complete lessons, answer explanations, glossary, cases, templates, and source index. Use the browser's Print command to print or save as PDF. No PDF file is bundled.

In the interactive app, Learning path also has a **Read / print the whole book** option. Printed reading material excludes your private notes and drafts.

## Begin your study

1. Open **Lesson 01: What is research? What is a thesis?**
2. Read the explanations and the example; select the steps in the visual map.
3. Try the exercise before revealing its model response.
4. Answer all three quiz questions and review the feedback.
5. Write your homework in your own words, then export a notebook backup.

Progress is self-reported. A reviewed lesson or a quiz score is not an official assessment, supervisor approval, or proof that a research design is valid. Lessons remain available even when an earlier quiz is incomplete.

## The eight labs

- Fair comparisons: starting means, final means, and differences in changes.
- Descriptive statistics: count, mean, median, sample standard deviation, and dot plot.
- Confidence intervals: repeatable normal-model simulations with known population standard deviation.
- Confusion matrix: accuracy, precision, recall, F1, and undefined denominators.
- Topic feasibility: an explicit weighted self-rating plus permission/access checks.
- Research timeline: illustrative overlapping workstreams across 12-24 weeks.
- Qualitative coding: fictional excerpts, possible codes, and an analytic memo.
- Defense rehearsal: 40 prompts, a timer, and reflective notes.

These are limited teaching tools. They are not a validated research analysis service. All supplied numerical data and cases are simulated or fictional; do not present them as your own findings.

## Your notes are private to your browser, not synced

The app uses `localStorage` when available. It does not send notes to GitHub or to an AI service. There is no cloud sync, analytics, external font, advertisement, or third-party JavaScript dependency.

**Export often:** Settings & backup -> Export full backup. A JSON backup can restore the saved notebook in another browser location. A Markdown export gives you readable notes and edited templates.

**Import replaces, rather than merges, the current notebook.** The app validates the file and asks for confirmation. Export the current notebook before restoring another one.

Browser storage is not encrypted research storage. Do not put participant identities, raw private interviews, grades, credentials, consent documents, or confidential institutional records into this app. Store such material only in an approved research environment.

Storage behavior for local `file:` URLs varies by browser. Clearing browser data, private browsing, changing devices, moving the HTML file, or changing from the offline file to a hosted website can remove or separate saved work. If saving is unavailable, a warning appears and the app retains work only for the current session. Export before closing. See resource R22 and `docs/SOURCES.md`.

## Publish on GitHub Pages

Read **`docs/GITHUB_PAGES.md`**, or open **Publish on GitHub** in the app.

The essential steps are: create a repository, upload the **extracted project contents**, keep `index.html` at the repository root, then choose **Settings -> Pages -> Deploy from a branch -> main -> /(root)** and save. Account permissions and current GitHub policies apply.

Do not upload a ZIP and expect it to become a website automatically. Do not upload private notebook backups or protected research records. This project has **not** been automatically uploaded or deployed for you.

## Project structure

```text
index.html             Modular interactive website entry point
standalone.html        Same interactive book in one self-contained file
book-print.html        Complete reading edition, without JavaScript
assets/
  style.css            Responsive light/dark interface and print styles
  book.js              Generated content used by the browser
  math.js              Small, testable numerical functions
  app.js               Navigation, lessons, quizzes, labs, and notebook
data/
  book.json            Human-editable structured educational content
templates/            24 individual Markdown templates
docs/                 Guides, source index, inventory, and QA records
tools/                Original content modules, build script, practice script
tests/                Numerical, content, and browser regression tests
```

## Editing and rebuilding (optional)

You do not need a build step to read or publish the supplied files.

The original authored content is in `tools/content_01.py` through `tools/content_08.py`, with the shared structure in `content_base.py` and the glossary, templates, cases, and defense prompts in `extras.py`.

From the project folder:

```bash
python3 tools/build.py
```

On a Windows installation with the Python launcher:

```text
py tools/build.py
```

To edit `data/book.json` instead of the authoring modules, use:

```bash
python3 tools/build.py --from-json
```

Choose one content source. Running the default build after editing only the JSON replaces those JSON edits with the authoring-module version. The build regenerates `assets/book.js`, both complete HTML editions, the source index, inventory, and individual templates. It does not change a user's local notebook.

The supplied validation checks expect the current 64-lesson edition. Update those assertions and interface counts deliberately when extending the curriculum.

### Optional local server

A local server can provide a stable browser origin when direct-file storage is unreliable:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Then visit `http://127.0.0.1:8000/` on that same computer. This basic server is for local reading, not public deployment. Keep the terminal open while using it. A new origin needs a notebook backup import to carry over work from another location.

## Tests and honest limits

Run the dependency-free numerical and content checks with:

```bash
node tests/math.test.cjs
python3 tests/content_test.py
python3 tools/practice_analysis.py
```

The optional browser regression suite uses the Python Playwright package and a Chromium executable:

```bash
python3 tests/browser_test.py --chromium /path/to/chromium --report docs/BROWSER_TEST_RESULTS.json
```

The build environment passed **22 numerical test groups** and **23 browser regression check groups**, plus the content-structure checks. The browser checks cover all 64 lesson screens, quiz grading, labs, search, workbook drafts, backup download/import, unsafe input handling, theme controls, and representative widths from 320 to 1440 pixels. No external requests or JavaScript page errors were observed during that standalone test session.

**Important limitation:** the managed test browser blocked file/HTTP URL navigation. Browser testing used the standalone HTML embedded in a browser document. The unavailable-native-storage path was tested, and the save/load contract was tested with a clearly labeled in-memory Storage test double. Native file opening, native cross-session persistence, actual GitHub deployment, physical phones, other browser engines, and formal accessibility conformance were not established by those tests. Read `docs/QUALITY_REPORT.md` for details.

## Academic boundaries

Your university handbook, supervisor, ethics process, and AI-use policy take priority. This book does not establish a genuine gap for your chosen topic, approve participant research, supply authentic results, or guarantee a mistake-free thesis or a successful defense. Obtain the actual local requirements and keep an evidence trail.

The resource index distinguishes official HTML, landing-page, and abstract-level verification. It is a learning library, not your eventual thesis bibliography. The full project has not undergone an independent academic peer review or a classroom effectiveness evaluation.

## License

Original code and teaching content are supplied under the included MIT license. Third-party resources are linked, not relicensed; their authors and publishers retain their own rights. No font files or third-party article copies are included.

## Version 2 studios
Open **Version 2 studios** in the sidebar. See [release notes](docs/V2_RELEASE.md) for scope and testing limits.

## Version 3.0 increment 1
Open **Version 3 thesis workspace** in the sidebar. See [release notes](docs/V3_RELEASE.md). Existing lessons and studios are preserved. Workspace backup is separate.

## Ultimate edition
Open Ultimate learning tracks in the sidebar. See docs/ULTIMATE_RELEASE.md for scope and limitations. Existing backups remain separate.

## Integrated release
Open index.html from the extracted project (or serve the folder locally). Choose Integrated capstone in the sidebar. See docs/INTEGRATED_RELEASE.md for scope and tests. Standalone HTML requires the extracted companion directories for the linked workspaces.
