# Hub Studenti: product website

Static site (no framework, no build step needed to host). Italian and English. Light and dark theme. Not part of the main repository (`product-site/` is in its `.gitignore`).

## Files
- `index.html` (EN), `it/index.html` (IT): **generated** by `build.py`. Edit text in `build.py`, then run `python3 build.py`.
- `config.js`: the only file you edit for settings (survey link, QR image, contact e-mail, GitHub repo for feedback issues).
- `style.css`, `app.js`: design and interactions (calendar, vending and assembly demos, pilot planner, feedback form, survey QR).
- `assets/`: screenshots (from `node scripts/e2e.js` in the app repository), `qrcode.js` (MIT, Kazuhiko Arase), icon.

## Survey and QR code
Open `config.js`:
- `SURVEY_URL: "https://..."` : the QR code is generated from it, in the browser, and a button opens the link.
- or `QR_IMAGE: "assets/survey-qr.png"` : put your own QR image in `assets/` and it is shown instead.
Leave both empty and the survey card is hidden; the feedback form stays.

The feedback form works on a static host: it prepares an e-mail (to `CONTACT_EMAIL`) or a GitHub issue (public). It stores nothing and sends nothing by itself.

## Publish with GitHub Pages
1. Create a separate repository for the site (for example `hub-studenti-site`) and put the **contents** of this folder at its root.
2. Settings, Pages, Source: *GitHub Actions* (the included `.github/workflows/pages.yml` deploys on every push to `main`), or *Deploy from a branch* (`main`, `/ (root)`).
3. Custom domain (optional): add a `CNAME` file with the domain, set DNS, tick *Enforce HTTPS*.
All links are relative, so it works under `https://user.github.io/repo/` as well as on a custom domain.

## Before going public
- Replace `contact@your-domain.tld` in `config.js` with the real project e-mail.
- Set `SURVEY_URL` or `QR_IMAGE`.
- Check the status line in `build.py` still matches reality (pilot preparation, release before May 2027).
- Add privacy information for the survey tool you choose, and keep minors in mind.
