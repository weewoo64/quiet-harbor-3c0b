# Working on this site

A small static company website: a home page, one app page (Night Night), support, privacy policy and contact.

## Rules that must hold

- **No company details in this repository.** The company name, brand, domain, address, registration number, email and
  the name story come from repository variables at build time (`COMPANY`, `BRAND`, `DOMAIN`, `ADDRESS`, `KVK`, `EMAIL`,
  `NAME_STORY`). Pages use `{{PLACEHOLDER}}`s and `<!--if:KEY-->…<!--end-->` blocks; `build.py` fills them. Never write
  those values into a file here, including this one. `brand/` holds files with the name and is ignored by git.
- **Contact details only on the contact page.** No address, registration number or email anywhere else.
- **Nothing is indexable.** `robots.txt` disallows everything and every page has `noindex, nofollow`.
- **Don't say where the company is based** in page text.
- **Static HTML and CSS only.** No JavaScript, no web fonts, no third-party requests, no cookies. The privacy policy
  says so, and it has to stay true.

## Identity

The company is the dawn; the app is the night.

- The company's name means a beginning, so its mark is **a sun rising over a horizon**: a gold half disc on a line
  (`--sun`, `#ffd07a`). It is the header logo, the browser icon, the large animated sun on the home page and the small
  disc at the end of the line under each inner page's title.
- Night Night belongs to **the night and the moon**: the pale moon (`--moon`), a near-black sky, the stars and the app's
  own light blue (`--night`), used for links. Headings use the system sans, like the app. Its score is
  a phase of the moon. Its moon is never gold, and the company's sun is never pale.
- The page background runs from night at the top to dusk at the bottom, with the sun on the horizon line between.
- In text, use the words of the day's cycle where they fit naturally: dawn, first light, sunrise, day, night, moon.
  One image per sentence at most. Plain statements come first; a reader must still learn at once that this is a small
  software company and what the app does.
- Motion is slow and quiet (rays that turn over minutes, rings that drift outward, a glow that breathes) and stops under
  `prefers-reduced-motion`.

## Writing

Write for app users and for a reviewer checking that the company is real. Short sentences, no technical explanation of
how the app works inside, no marketing superlatives. Names of buttons and settings match the app exactly and are wrapped
in `<b class="ui">`.

## Layout

- `src/styles.css` is the only stylesheet. When it changes, raise the `?v=` number on the stylesheet link in every page.
- Each page top (`.hero`, or `.product` on the app page) ends in the horizon line. Sections are a title on the left and
  the text on the right, stacked on narrow screens.
- Check both 1280 px and 390 px widths after a change.

## Build and publish

`python3 build.py` writes the site to `docs/` (ignored by git) from `src/` and the variables above. Pushing to `main`
runs `.github/workflows/publish.yml`, which builds with the repository variables and publishes to GitHub Pages.
