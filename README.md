# genustechsol.com – website

Premium, content-managed company website for **Genus Tech Solutions**.
Hosting is free (GitHub Pages) and so is the editing panel (Pages CMS). Domain and DNS stay on GoDaddy, and email stays on Microsoft 365.

## How it works

```
You edit content (Pages CMS or GitHub)  ->  data/*.json changes
GitHub Actions runs scripts/build.py     ->  builds 14 HTML pages
GitHub Pages publishes the result        ->  live in about 1–2 minutes
```

| Folder / file | What it is | Edit it? |
|---|---|---|
| `data/site.json` | Company details, home banner slides, stats, about text, process, industries, FAQ | **Yes** (through Pages CMS) |
| `data/services.json` | The 7 service pages: titles, summaries, offerings, bullet points | **Yes** |
| `data/oems.json` | OEM brands, categories and optional logos | **Yes** |
| `assets/uploads/` | Images you upload through the CMS (brand logos and so on) | Through the CMS |
| `assets/logo.png` | Company logo (replace with a high-res PNG of the same name) | Occasionally |
| `assets/styles.css`, `assets/site.js` | Design and interactions | Only for design changes |
| `scripts/build.py` | Page templates and site builder | Only for layout changes |
| `.github/workflows/deploy.yml` | Automatic build and deploy | No |
| `.pages.yml` | Editing forms for Pages CMS | No |
| `CNAME` | Your domain | No |

---

## One-time setup (about 45 min, free)

### 1. Upload to GitHub
1. Create or open a **public** repository, for example `genustechsol-website`.
2. **If the repository already has the old website**, delete the old `.html` files, `styles.css` and `sitemap.xml`/`robots.txt` from the root first, or simply create a fresh repository.
3. Unzip the package. **Hidden folders matter:** `.github` and `.pages.yml` start with a dot.
   - **Windows** shows them normally. **Mac:** press Cmd+Shift+. in Finder to show them.
   - Drag the **whole contents** (including `.github`, `.pages.yml`, `data`, `assets` and `scripts`) into **Add file → Upload files**, then **Commit**.
   - Check that `.github/workflows/deploy.yml` appears in the repository. If it doesn't, create it with **Add file → Create new file**, type `.github/workflows/deploy.yml` as the name, and paste in the file's contents.

### 2. Switch Pages to "GitHub Actions"
1. Repository → **Settings → Pages**.
2. Under **Build and deployment → Source**, choose **GitHub Actions**. Not "Deploy from a branch".
3. Under **Custom domain**, enter `www.genustechsol.com` → **Save**.
4. Go to the **Actions** tab, open "Build and deploy website" and click **Run workflow** once. A green tick means the site is live.

### 3. GoDaddy DNS (skip if already done)
| Type | Name | Value |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | YOURGITHUBUSERNAME.github.io |

Don't touch the Microsoft 365 records: MX, SPF TXT, autodiscover, DKIM selector1/selector2, `_dmarc` and the MS= TXT.
When **Settings → Pages** shows "DNS check successful", tick **Enforce HTTPS**.

### 4. Activate the contact form
Submit one test enquiry on the live Contact page. FormSubmit sends an **Activate** email to info@genustechsol.com. Click it. If it doesn't arrive, check Junk or the M365 quarantine.

### 5. Connect the editing panel (Pages CMS)
1. Go to **app.pagescms.org** → **Sign in with GitHub**.
2. Install the Pages CMS GitHub App on your account and allow access to the website repository.
3. Open the repository. You'll see three sections in the sidebar:
   - **Company details & home page**
   - **Services (7 service pages)**
   - **OEM partners / brands**
4. Edit and click **Save**. Pages CMS commits to GitHub, and the site updates in about 1–2 minutes. You can watch progress in the repository's **Actions** tab.
5. To let a colleague edit too, invite them by email from Pages CMS.

---

## Everyday edits

| I want to… | Where |
|---|---|
| Change phone, email, address or hours | CMS → Company details → Company details. Updates every page. |
| Change home page banner text | CMS → Company details → Home page banner slides |
| Add or remove an OEM brand | CMS → OEM partners / brands → add item → pick a category |
| Show a brand logo instead of its name | OEM entry → **Logo** → upload a PNG or SVG (transparent background, about 300×120) |
| Add a bullet under a service | CMS → Services → pick service → Offerings → Bullet points |
| Add an FAQ | CMS → Company details → FAQ |
| Change Google title or description | CMS → Company details → Google search |

**Adding a whole new service page:** add a new item under Services with a unique *Page file name* (for example `data-center`). The page, menu entry, footer link, sitemap and form option are all created automatically.

**OEM categories** (Hardware, Software, Cloud, Cyber Security and so on) come from the list in `.pages.yml`. To add a new category, edit that file's two `values:` lists.

## Preview on your own computer (optional)
```
python3 scripts/build.py
cd _site && python3 -m http.server 8000
```
Then open http://localhost:8000

## If something goes wrong
| Problem | Fix |
|---|---|
| A change isn't showing | Check the **Actions** tab. A red ✗ means the build failed; open it to see why (usually a broken edit in a JSON file), fix it, and save again. |
| The site shows the old design | Settings → Pages → Source must be **GitHub Actions**. |
| 404 on the whole site after switching to Actions | Run the workflow once from the Actions tab. |
| Enforce HTTPS is greyed out | Wait up to an hour after DNS changes. |
| Email stopped working | An M365 DNS record was changed. Restore it. |

---

## SSL / HTTPS (free, automatic)
- GitHub Pages issues and renews a free SSL certificate (Let's Encrypt) for www.genustechsol.com and genustechsol.com. **There's nothing to buy, install or renew.**
- The only step is to tick **Settings → Pages → Enforce HTTPS** once DNS is pointing to GitHub.
- Don't buy an SSL certificate from GoDaddy for this site, because GitHub can't use it.
- If the certificate ever shows an error, remove the custom domain in Settings → Pages, save, add it again, and wait about 30 minutes.

## Old website (default.aspx)
- The old site was an ASP.NET site on paid Windows hosting. It stopped working because that hosting is no longer serving it.
- **Cancel any old GoDaddy hosting plan** if it's still being billed; the new site doesn't need it. **Keep the domain registration**, and keep Microsoft 365 email.
- Old links that Google or customers may still have (default.aspx, aboutus.aspx, contactus.aspx and so on) automatically forward to the matching new page.
