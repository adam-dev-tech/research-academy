# Publish your thesis learning book on GitHub Pages

You can read the supplied HTML offline without doing any of this. These instructions are for making a public learning website.

## Before publishing

Make a separate public-project folder. Do not add private notebook exports, student records, consent forms, personal information, credentials, or confidential institutional documents. A private repository does not necessarily make a Pages website private. Check both repository and site visibility.

## Browser upload route

1. Sign in to your GitHub account and create a new repository, for example `thesis-zero-to-hero`. Public repositories are a common option for a public Pages site; availability for other visibility settings depends on your plan and organization.
2. Extract the project ZIP on your computer.
3. In the repository, select **Add file -> Upload files**. Upload the contents of the extracted `thesis-academy` folder. Keep the folder structure inside `assets`, `data`, and the other directories.
4. Verify that `index.html` is at the repository root, not hidden inside a second `thesis-academy` folder. A ZIP is an archive, not the website entry page.
5. Enter a descriptive commit message and complete the upload/commit or proposed-change flow shown by GitHub. Branch protection can change the available actions. The browser uploader currently allows up to 100 files per upload and 25 MiB per file; this project is below those limits when its supplied source tree is uploaded without extra files.
6. Open **Settings -> Pages**.
7. Under **Build and deployment**, choose **Deploy from a branch**.
8. Select the branch that contains the uploaded files, usually **main**, and select **/(root)**. Save.
9. Check GitHub's deployment status. Open the published address GitHub reports when deployment has succeeded.
10. Check a lesson, a quiz, a graph, and the mobile-sized layout. Do not assume deployment succeeded solely because the upload finished.

No account action or publishing operation was performed automatically by this project.

## What the root should look like

```text
repository-root/
  index.html
  standalone.html
  book-print.html
  assets/
  data/
  templates/
  docs/
  tools/
  tests/
  README.md
  LICENSE
  .nojekyll
```

`.nojekyll` is an empty file included to signal that a Jekyll content build is unnecessary. Some file pickers hide dotfiles; verify its presence, or create an empty file with that name in GitHub. The application itself has no dependency on Jekyll.

## Troubleshooting

**The site returns 404.** Check that the selected branch exists, the source is the repository root, `index.html` is there with exact lowercase spelling, and the deployment workflow succeeded. Open the exact address shown by Pages, including the repository segment where applicable.

**The page has no design or interactivity.** Verify that `assets/style.css`, `assets/book.js`, `assets/math.js`, and `assets/app.js` were uploaded at those exact relative paths. Extract the ZIP before uploading. The separate `standalone.html` does not need those companion files.

**My notes disappeared after publishing.** The offline file and the hosted site are different browser storage locations. Open the old location, export a backup, then import it through Settings on the new location. If the old browser data was cleared without a backup, this app has no cloud copy to recover.

**Pages settings are unavailable.** Check account permissions, repository visibility, plan support, organization restrictions, and branch policies using GitHub's current documentation.

**A private export was uploaded accidentally.** Remove it and follow your institution's incident process. Deleting a current file does not necessarily erase Git history or copies others already downloaded. Do not treat `.gitignore` as a security system or a way to remove previously committed secrets.

## Official documentation checked on 29 December 2026

- Creating a Pages site: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- Publishing-source configuration: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- Browser upload and limits: https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository
- Browser storage behavior: https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage

GitHub may change labels, permissions, and limits. Follow the current official page when its interface differs from this guide.
