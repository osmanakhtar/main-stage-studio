# mainstagestudio.co.uk: visibility, analytics and performance review

**Reviewed:** 18 Dec 2026
**Target:** live site (v6, 20 pages), source `01_mss/website/prototype-v6/build-site.py` → `export-site.py` → `site/public`
**Method:** source read of every exported page, live header checks (throttled), Lighthouse 12 mobile run on the live homepage.
**Supersedes:** nothing. `mss-site-ux-review.md` (5 Aug) is the v5 design review and is now historical.

---

## Status

**Built 18 Dec 2026 on branch `mss-site-visibility`, merged to main (206cb3f) and deployed to production 18 Dec 21:05 (workflow run 50388279281, success).** Live checks after deploy: canonical, share tags, Plausible snippet and self-hosted fonts on cached pages; robots.txt, sitemap, share cards and 800w thumbnails return 200; `Cache-Control: public, max-age=300` on HTML plus nosniff, referrer policy and HSTS; `make review` PASS_WITH_WARNINGS (footer tap-target warning at 390, pre-existing). Done: 0.1 asset retention and 0.2 HTML cache header; 1.1 to 1.4; 1.6 drafted (Privacy and Terms, awaiting Os); 1.9; 2 done (Plausible trial set up 18 Dec: snippet in `prototype-v6/plausible-snippet.html`, goals `Start click` and `Start form submitted`, properties `product`, `from`, `needs`, outbound links on; check the plan includes custom properties before the 30-day trial ends); 3.1 to 3.4 and 3.6. Corrections to the findings below: 1.6, the booking prototype already had `noindex`; 3.2, four of the old font files are used by Sable's demo site (`/work/sable/site/`), so only the ten unused ones were deleted.

Local Lighthouse (mobile, home, unthrottled local server, so compression and cache audits don't apply): performance 90, accessibility 100, best practices 100, SEO 100; FCP 1.1 s (was 3.0 s live). LCP stays about 3.5 s: the hero is held by the opening light sequence (`lights-pre`, about 1.5 s), a design choice, not a loading problem.

Reviews run: copy-reviewer (must-fixes applied), design-reviewer (ship; footer tap-target warning pre-exists), data-protection-reviewer (notice fixes applied; open items below).

**Open, for Os before the Privacy page and Plausible go live:**
1. Legal entity: sole trader or limited company. Sets the "Who is responsible" line and, for a company, the name, number and registered office on the site.
2. ICO data protection fee: liable or exempt (a qualified person's call: MSS also runs systems holding client data).
3. What else reads hello@ (e.g. the Claude Gmail connector, any CRM). Every one must be named in the notice.
4. Retention: two years for unconverted enquiries (and something must actually delete them: a Workspace rule or a routine); server log retention from Cloudways; client records.
5. VAT: say in Terms whether prices include or exclude VAT.
6. Processor agreements accepted: Google Workspace, Cloudways, Plausible.
7. PECR: the `mss-lights` sessionStorage item and Plausible's device reads. A qualified person to confirm, or remove the storage question by replaying the intro only for visitors arriving from another site.
8. Booking engine demo still loads Google Fonts (the notice says so). Self-host its fonts to remove the exception.

## 0. Live defect, fix today

**The homepage is serving a stale copy with a broken hero.** Varnish is holding the homepage HTML from before today's rebuild (age about 4.6 hours at check time). That HTML points at `hero-cue-v2-dc3797`, `hero-cue-v2-4x5-c5c608`, `campaign-cue-ef2baa` and `platform-cue-42fd64`, which the export deleted when it wrote the new hashes. All four return 404 on the live site. The origin is correct: `/?v=<timestamp>` gets the new HTML with `hero-cue-v2-cf00eb`, which returns 200.

- **Now (Os):** purge Varnish in the Cloudways console for the MSS app.
- **So it can't recur:** two changes, both small.
  1. `export-site.py` deletes every asset no page uses. Keep the previous generation for one deploy (or stop the delete for `assets/v6` entirely; the folder is 12 MB). A cached page then still finds its films.
  2. Give HTML a short cache life so Varnish and browsers revalidate: in `site/public/.htaccess` (the app runs the Hybrid stack since 17 Dec, so `.htaccess` now works), `Cache-Control: public, max-age=300` for `text/html`. Assets keep their one-year cache; their names are hashed.
  3. Add "purge Varnish" to the deploy checklist in SOP-OPS-002 as a hard step, not a note.

---

## 1. Visibility: can new clients find and share it?

The site is built for people who already have the link. Search engines and LinkedIn get very little to work with.

| # | Finding | Effect | Fix |
|---|---|---|---|
| 1.1 | No `robots.txt` (404) and no `sitemap.xml` (404) | Google discovers pages only by crawling links; nothing tells it what exists or what changed | Generate both in `export-site.py` from `ROUTES` |
| 1.2 | No `rel="canonical"` on any page | Query-string variants (`/start/?p=identity`, LinkedIn's tracking params) can be indexed as separate pages | One line in the `page()` head template |
| 1.3 | No Open Graph or Twitter card tags on any page | **Every LinkedIn post linking the site shows a bare grey card, no image, guessed title.** This matters now, with the LinkedIn launch and seed posts next | `og:title`, `og:description`, `og:url`, `og:image` (1200×630 still per page, the hero poster for home), `twitter:card=summary_large_image` |
| 1.4 | No structured data | Google can't tie the site to a business, a founder or a price | JSON-LD: `ProfessionalService` (name, url, logo, founder, areaServed GB, email) on every page; `Person` on /about; `Service` + `Offer` with GBP prices on each product page |
| 1.5 | The copy never says where you are or who it's for in searchable words | Nobody searches "Run the show". People search "small business website UK", "branding for solicitors", "website for aesthetics clinic". No page says UK, a region, or a sector | Keep the voice; add the plain words where they're natural: the `<title>` and meta description of each product page, one line under each H1, and the footer ("Studio based in [town], working across the UK"). Product H1s are one word ("Campaign."), so the title tag has to carry the search terms |
| 1.6 | Footer "Privacy · Terms" is plain text, not links, and neither page exists | Trust signal for regulated buyers; also a legal gap: the Start form already takes names and project details by email | Write both pages. Also needed before any analytics goes in (section 2). If MSS trades as a limited company, the company name, number and registered office must appear on the site |
| 1.7 | No Google Search Console, no Bing Webmaster Tools, no Google Business Profile | No view of what people search to find you, which pages are indexed, or crawl errors | **Os:** verify the domain in Search Console (DNS TXT record at the registrar), submit the sitemap, then claim a Business Profile (service-area business, no public address needed) |
| 1.8 | Start form is a `mailto:` hand-off | Desktop visitors who use webmail (most of them) click Send and nothing happens, or an unconfigured Mail app opens. Every lost one is invisible | A real form post (Cloudways PHP mailer, or Formspree-type service) with a thank-you page. This also gives analytics a true conversion to count |
| 1.9 | Lighthouse: one link with non-descriptive text ("START" in the header) | Minor SEO and accessibility point | `aria-label="Start a project"` |

What's already right: one H1 per page, unique titles and descriptions on 19 of 20 pages (the booking prototype has none, add `noindex` to it), HTTPS forced, `www` now 301s to the bare domain, clean trailing-slash routes, old `/work/intake` URLs redirected.

---

## 2. Analytics

Nothing is installed today.

### Recommendation

**Plausible Analytics** (EU-hosted, no cookies, no personal data stored).

- No cookie banner needed, so the v6 design stays clean and the data isn't skewed by people declining.
- One script tag in the `page()` head template.
- Goals that map to the sales funnel: Start clicks (by product, from the `?p=` value), product page views, pricing page views, case study views, outbound clicks to puremed.uk.
- UTM tags on LinkedIn posts show which posts send people.
- Cost: paid, small monthly fee (check current pricing at sign-up). Self-hosting is possible later on the Pi if wanted.

Alternatives considered:

- **GA4:** free and deeper, but sets cookies, so under PECR it needs a consent banner before it loads. The banner changes the first impression, and most declines mean the numbers undercount. Not worth it for a 20-page studio site.
- **Cloudflare Web Analytics:** free and cookieless, but page views only, no goals worth having.
- **Server logs / Cloudways:** no funnel, no referrers worth reading.

Whatever is chosen, **Search Console (1.7) is separate and essential**: it is the only source of search queries.

### Prerequisites

1. Privacy page live (1.6), naming the analytics provider and what it does and does not collect.
2. Run `make datamap` / the data-protection gate (SOP-OPS-006) over the change, as for any build that touches visitor data.
3. **Os:** create the Plausible account and add the domain; I wire the script and goals into `build-site.py`.

---

## 3. Performance

Lighthouse 12, mobile, live homepage, 18 Dec:

| Category | Score |
|---|---|
| Performance | 88 |
| Accessibility | 100 |
| Best practices | 96 (the 404s in section 0) |
| SEO | 90 (no canonical, plus 1.9) |

| Metric | Value |
|---|---|
| First / largest contentful paint | 3.0 s / 3.1 s (LCP element is the hero lede text) |
| Total blocking time | 0 ms |
| Layout shift | 0 |
| Page weight | 1.36 MB (1.06 MB of it is one film) |
| Server response (desktop curl, Varnish hit) | 0.09 s |

The page is light and stable. Almost all the lost time is fonts.

| # | Finding | Est. saving | Fix |
|---|---|---|---|
| 3.1 | Google Fonts CSS is render-blocking and on a second and third origin (fonts.googleapis.com, fonts.gstatic.com) | About 2 s of the 3 s FCP on mobile | Self-host Archivo (variable, latin subset) and Geist Mono as woff2 in `/assets/fonts/`, `@font-face` inline in the existing `<style>`, `<link rel="preload">` for the Archivo file. Also removes a GDPR point: visitor IPs currently go to Google on every page view |
| 3.2 | `public/fonts/` holds 14 old-brand files (Cormorant, DM Sans, Playfair, Plus Jakarta) | Nothing loads them; dead weight in deploys | Delete |
| 3.3 | Lineup thumbnails are 1600px WebPs shown at about 350px on phones | 120–180 KB | `srcset` with a 640w and 1600w version; `make-stills.sh` can emit both |
| 3.4 | Hero poster is not preloaded | Small, it isn't the LCP element now, but becomes it once fonts are fast | `<link rel="preload" as="image" href="hero poster" fetchpriority="high">` (desktop and 4:5 versions via `media`) |
| 3.5 | Below-fold films each start a ~1 MB download when scrolled into view | Data use on phones | Fine as is (`preload="none"`). Optional: a 720p cut for under-700px screens, as the hero already does |
| 3.6 | No security headers (HSTS, `X-Content-Type-Options`, `Referrer-Policy`) | Best-practice and trust, small | Add to the same `.htaccess` as 0.2 |

Expected after 3.1 to 3.4: mobile FCP/LCP about 1.2–1.5 s, performance in the high 90s. This is an estimate; re-run Lighthouse after deploy to confirm.

---

## 4. Not covered here

- Copy quality and brand fit (copy-reviewer and design-reviewer own those; the v6 copy already passed both).
- Backlinks and directory listings (Clutch, Sortlist, local chamber, Companies House profile links). Worth a separate pass once Search Console data exists.
- Content strategy for search (articles or guides). Only worth doing once 1.1 to 1.5 are in.

---

## 5. Proposed order of work

| Step | What | Who | Size |
|---|---|---|---|
| 1 | Purge Varnish | Os | 1 min |
| 2 | Search Console + Bing verification, Business Profile | Os (DNS, accounts) | 30 min |
| 3 | Pick analytics provider, create account | Os | 10 min |
| 4 | Build: robots, sitemap, canonical, OG + images, JSON-LD, noindex on the prototype, aria-label, asset-retention + HTML cache header + security headers, self-hosted fonts, preload, srcset, delete old fonts | Claude, on a branch | one session |
| 5 | Privacy and Terms pages (draft; Os approves wording) | Claude drafts, Os signs off | half session |
| 6 | Analytics script + goals, data-protection gate | Claude | short |
| 7 | Title/description/one-line copy for search terms (1.5), via copy-reviewer | Claude drafts, Os approves | short |
| 8 | Real form instead of mailto (1.8) | Decide approach first | short to medium |
| 9 | Deploy: Os merges and runs `make ship TARGET=mss-prod CONFIRM=deploy`, purges Varnish; Lighthouse re-run | Os, then Claude checks | short |
