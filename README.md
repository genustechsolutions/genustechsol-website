# genustechsol.com – website

Content-managed website for Genus Tech Solutions. Hosting is free (GitHub Pages), and so is the editing panel (Pages CMS at app.pagescms.org).

**Every file sits in the top level of the repository, with no folders.** The only folder is `.github/workflows/deploy.yml`.

| File | What it is |
|---|---|
| site.json | Company details, home page, about, FAQ (edit in Pages CMS) |
| services.json | The 7 service pages (edit in Pages CMS) |
| oems.json | OEM brands (edit in Pages CMS) |
| logo.png, favicon.svg | Logo and browser icon |
| styles.css, site.js | Design and interactions |
| build.py, icons.json | Site builder (don't edit) |
| .pages.yml | Pages CMS editing forms (don't edit) |
| CNAME | Your domain (don't edit) |
| .github/workflows/deploy.yml | Builds and publishes the site on every change |

The site rebuilds itself on every change, and the result shows up within about 2 minutes under the repository's **Actions** tab.
SSL is free and automatic: go to Settings → Pages and tick **Enforce HTTPS**.
