# SOP-MSS-006: Building the v6 site prototype and publishing it to Stage

| | |
|---|---|
| **Purpose** | Rebuild the MSS v6 site prototype from its build script and put it on Stage for review |
| **Operator** | Os (or a Claude session on his request) |
| **Verified** | 2026-12-18 (build, export and `npm run build` run end to end; Plausible snippet in place; pageview, `Start click` and `Start form submitted` captured in Chrome from the built site with the real script and `captureOnLocalhost`, requests blocked; not yet deployed). 2026-10-13 (build, viewport audit and Stage publish run end to end, twice; stills step not needed) |
| **Systems touched** | `01_mss/website/prototype-v6/` (worktree `mss-v6-copy`), the Pi (`pi@192.168.1.106`, Stage engagement `mss-v6-site`), mainstagestudio.co.uk and puremed.uk (read only, for screenshots) |
| **Canon doc** | `01_mss/strategy/mss-v6-build-plan.md` (step 11) |

## When this runs

After any change to the prototype's copy, layout or images, and whenever Os wants the latest version on Stage to review.

## Prerequisites

- `ffmpeg` and `cwebp` (Homebrew). This ffmpeg has no WebP encoder, which is why `cwebp` does the encoding.
- Playwright, installed under `~/workspace/scripts` (used by `work-shots.js` and `scripts/viewport-audit.js`).
- Network access, because `work-shots.js` screenshots the live demo journeys and puremed.uk.
- SSH key access to the Pi as `pi`. No password is needed.
- The tool recordings in `01_mss/website/tools/clips/out-v6/` (SOP-MSS-004) and the Sable files in `01_mss/portfolio/sable/brand/`.

## Routine operation

1. `cd ~/workspace/.worktrees/mss-v6-copy/01_mss/website/prototype-v6`
2. Only if images changed: `bash make-stills.sh`. You should see a list of `assets/still-*.webp` files (27 as of 12 Oct).
3. `python3 build-site.py`. You should see `built:` followed by every page. Edit this script, never the HTML.
4. Audit each changed page: `node ~/workspace/scripts/viewport-audit.js <page>.html`. The expected verdict is `PASS_WITH_WARNINGS`. The one standing warning is the closed mobile menu's links.
5. `python3 stage-publish.py --dry-run` to check the staging copy, then `python3 stage-publish.py`. You should see `manifest: updated, +N copy, +M images` and then `published: https://mss-review.duckdns.org/prototype/mss-v6-site`.
6. Commit on `mss-v6-copy`, staging `01_mss/website/prototype-v6` by name.

## Exporting to the live site

The live site is the same pages, exported by `export-site.py` into `01_mss/website/site/public/`. Everything that belongs to production only is added there, so Stage previews carry no analytics and no production URLs (site review, `01_mss/website/mss-site-review-2026-12.md`).

1. `python3 build-site.py && python3 export-site.py`. You should see `exported 21 pages, N assets to ../site/public`.
2. `cd ../site && npm run build`. `dist/` should hold `robots.txt`, `sitemap.xml`, `assets/fonts/` (4 woff2) and `assets/og/` (one card per page).
3. Ship with `make ship TARGET=mss-prod CONFIRM=deploy` (SOP-OPS-002), then purge Varnish in the Cloudways console.

What the export adds to each page: canonical, Open Graph and Twitter tags, a share card, JSON-LD (studio on every page, Person on /about, Service on product pages), the self-hosted fonts in place of Google Fonts, hero poster preloads on home, an 800w `srcset` for the lineup thumbnails on phones, and Plausible.

- **Share cards** (`make-og.py`): rendered by headless Chrome from each page's H1 and meta description, saved in `og/` and committed. The file name carries a hash of the text, so a changed headline gets a new URL and LinkedIn shows the new card. To restyle every card, edit the template and bump `TEMPLATE_V`. To refresh a LinkedIn preview of an unchanged URL, use LinkedIn's Post Inspector.
- **Plausible**: the snippet is `plausible-snippet.html` beside the script, pasted unchanged from the Plausible dashboard (site settings, General, Site installation). No file, no analytics. The site's own events (`EVENTS` in `export-site.py`) are `Start click` (props `product`, `from`) and `Start form submitted` (props `needs`; it means the email app opened, not that the email was sent). Each needs a custom-event goal of the same name in the dashboard, with custom properties `product`, `from` and `needs` added, or the events don't show. Outbound links are a dashboard toggle. Set 18 Dec 2026: outbound links on, file downloads and form submissions off (the site sends its own form event), goals and the three properties created. The script ignores localhost; to test locally, change `plausible.init()` to `plausible.init({captureOnLocalhost:true})` in a scratch copy of `dist/`, never in the source.
- **Assets**: the export keeps any `assets/v6` file the previous export used, so a page Varnish still serves keeps its films for one more deploy. The deploy after that removes them.
- **Fonts**: `fonts/` holds Archivo (variable, width and weight) and Geist Mono, latin and latin-ext subsets, from Google Fonts (both SIL Open Font Licence). If `build-site.py` changes its Google Fonts link, update `GOOGLE_FONTS` in `export-site.py` to match: the export stops with an error until it matches.

## Checks

- On the Pi: `ls stage/engagements/mss-v6-site/assets/still-* | wc -l` matches the local count.
- The pages served from `stage/engagements/mss-v6-site/prototype/*.html` reference `/assets/mss-v6-site/still-…` and contain no relative links. `stage-publish.py` prints a WARNING if any are left.

## When it breaks

| Symptom | Likely cause | Fix |
|---|---|---|
| Images load locally but not on Stage | An asset is in a subfolder. Stage serves `/assets/<engagement>/<file>` flat and rewrites every image `src` to its bare filename | Keep every asset flat in `assets/` |
| `build-site.py` exits with "stills missing" | `make-stills.sh` has not run | Run step 2 |
| A replaced image still shows the old version on Stage | Stage serves assets with a one-day browser cache (`max-age=86400`), so a file swapped under the same name stays stale | Give the new file a new name (e.g. a `-oct26` suffix) in `build-site.py`, `git rm` the old copy in `assets/`, rebuild and publish |
| `make-stills.sh` fails in `work-shots.js` | A live demo or puremed.uk is down, or there's no network | Retry later. The existing stills stay valid |
| Audit FAIL `image-collapsed` | An image is loaded inside a container hidden at that width | Hide the `img` itself at that breakpoint, not only its parent |
| Export stops with "Google Fonts block not found" | `build-site.py`'s font link changed | Copy the new link into `GOOGLE_FONTS` in `export-site.py`, and re-download the fonts if the families or axes changed |
| Plausible shows visits but no Start events | The goals don't exist in the dashboard, or the names differ | Add custom-event goals named exactly `Start click` and `Start form submitted` |
| A page is missing from Stage's page switcher | It isn't in `PAGES` in `stage-publish.py` | Add it and republish |

Escalation: Stage's own code is `~/stage/server.js` and `public/live-edit.js` on the Pi. Change it only through a patch in `scripts/stage-patches/`, with Os's OK.

## Boundaries

- The publish script is append-only for manifest ids, because comments hang off them. Remove an entry only after checking that nothing under `~/stage` references it, and back up `manifest.json` first.
- This publishes to Stage only. The live site is step 12 (Astro), shipped with `make ship`, never from here.
- The engagement is admin-only (no client login). Do not add a client to it.

## Change log

- 2026-12-18: production export section added (site review): share cards, JSON-LD, self-hosted fonts, Plausible, robots and sitemap, asset retention. Privacy and Terms pages added to the build and to Stage's page list.

- 2026-10-12: `build-site.py` now copies the cue films (`FILMS`, SOP-MSS-007) from `tools/clips/out-v6/` with the founder portrait; films replace the stills on the product pages and the lineup. Build, audit and publish run as written after each film.
- 2026-10-12: added the stale-image row (founder portrait swap).
- 2026-10-12: created. Stills replace the clips (`make-stills.sh`, `work-shots.js`), and the asset rsync now recurses.
