# Working on this site

A small static company website: a home page, one app page (Night Night), support, privacy policy and contact.

## Rules that must hold

- **No company details in this repository.** The company name, brand, domain, address, registration number and email
  come from repository variables at build time (`COMPANY`, `BRAND`, `DOMAIN`, `ADDRESS`, `KVK`, `EMAIL`). Pages use
  `{{PLACEHOLDER}}`s and `<!--if:KEY-->…<!--end-->` blocks; `build.py` fills them. Never write those values into a file
  here, including this one. `brand/` holds files with the name and is ignored by git.
- **Contact details only on the contact page.** No address, registration number or email anywhere else.
- **Nothing is indexable.** `robots.txt` disallows everything and every page has `noindex, nofollow`.
- **Don't say where the company is based** in page text.
- **Static HTML and CSS only.** No JavaScript, no web fonts, no third-party requests, no cookies. The privacy policy
  says so, and it has to stay true.

## Design

The site looks like the Night Night app. Copy from the app instead of inventing something for the web.

- Colours, type and rows come from the app's `Theme.swift`: a flat near-black background, grey groups with thin lines
  between rows, light blue for links and sleep, amber for awake. No gradients, stars or animation.
- The home page shows the moon and ring from the app's Tonight screen. `moon.webp` is cut from a real screenshot.
- The header links look like the app's tab bar.
- The company's mark is a small gold sun, in the header and browser icon only. The site doesn't explain it.

## Writing

Write the way you would explain it to a friend. Say what the app does and what it can't do. No slogans, no imagery about
dawn or night, no brand story. Support is a list of questions people ask. Names of buttons and settings match the app
exactly and are wrapped in `<b>`.

## Layout

- `src/styles.css` is the only stylesheet. When it changes, raise the `?v=` number on the stylesheet link in every page.
- Check both 1280 px and 390 px widths after a change.

## Build and publish

`python3 build.py` writes the site to `docs/` (ignored by git) from `src/` and the variables above. Pushing to `main`
runs `.github/workflows/publish.yml`, which builds with the repository variables and publishes to GitHub Pages.
