# White House Dental Studio: work spec and review of the Dentopia audit

*Internal working doc. 18 Dec 2026. Source: `~/workspace/resources/White House Dental Studio - Audit Proposal.pdf` (Dentopia Marketing, 22 pages, site reviewed 4 Dec 2026). Live site spot-checked 18 Dec 2026 with throttled requests; raw captures were in the session scratchpad and are not kept.*

**Status (18 Dec 2026):** client reply drafted at `white-house-response-proposal.md` (Website £937.50 plus Care £175/mo, founding at 50% of target). Copy and figures reviews passed twice, no must-fixes. Not sent.
**Next:** deploy the 50% site pricing, then Os exports the proposal to PDF from the MD viewer and sends it.
**Open:** payment schedule (deferred by Os); what happens to Care's no-VAT price if MSS registers for VAT.

---

## 1. Verdict

The audit's diagnosis is accurate and fair. Every technical finding I re-checked is real. Where it goes wrong:

1. **It misses the biggest risk on the site: regulatory wording.** "Cosmetic Dental Specialist", "Denture Specialist" and "Botox®" in page titles, plus no GDC numbers or complaints information. These need fixing before any SEO or ads work, and Dentopia's rebuild would copy them across unless someone flags them.
2. **The order of work is wrong.** Tracking comes at step 6, so nothing done in steps 1 to 5 can be measured. Get a baseline first.
3. **Its own findings argue for fixing the current site, but both price options sell a rebuild.** The audit says "most are quick fixes for the right developer", then makes a new website the only route. A two-day fix gets most of the gain. A rebuild is a separate decision.
4. **The scores are a sales device, not data.** "Opportunity 82", and targets of 85 to 90 "within 12 months", rest on nothing measurable. Ignore them.
5. **Some local SEO advice is overstated.** A Winslow page already exists, and a page for Aylesbury (about 9 miles, straight line away) risks being treated as a doorway page.

My recommendation to the practice: fix in place now (Phases 0 to 2 below, roughly 4 to 6 days of work), measure for 8 to 12 weeks, then decide on a rebuild with real numbers.

---

## 2. Audit findings: checked against the live site

| # | Audit finding | Checked 18 Dec | Agree? | My priority |
|---|---|---|---|---|
| 1 | Trashed pages live and in the sitemap | **Confirmed.** `/service__trashed/orthodontics/` and `/wolverton/` return 200 with no noindex | Yes. Real, but a small ranking effect on a 29-URL site. Mostly a trust and tidiness issue | High (5-minute fix) |
| 2 | Sitemap lists redirects and http:// | **Confirmed.** robots.txt and every sitemap `<loc>` use http://. `/winslow/`, `/great-horwood/`, `/aylesbury/` redirect (301) to `http://…/invisalign-milton-keynes-special-offers/`, which then redirects again to https: a redirect chain the audit didn't mention | Yes | High |
| 3 | Duplicate "mbl" homepage indexable | **Confirmed.** Returns 200 with no noindex | Yes | High |
| 4 | Blog shows raw shortcode | **Confirmed.** `[dsm_blog_carousel …]` prints as text. That is a Supreme Modules for Divi module; the plugin's module is probably off, or the page was moved between builders | Yes. Hide it today, fix it properly later | High |
| 5 | Pages target Milton Keynes, not Winslow | **Partly.** Mostly true, but `/dentists-in-winslow-milton-keynes/` (about 4.5k words, H1 "Dentists in Winslow…") and `/dental-implants-winslow-buckingham/` already exist. The real problem is **overlap**: the homepage, the Winslow page and `/dentists-milton-keynes-bucks/` all compete for the same "dentist" searches | Agree on the direction, disagree on the detail. Consolidate before creating new pages | High |
| 6 | Keyword-stuffed GBP name | Not re-checked (needs GBP access) | Yes, because of the suspension risk. **But warn the client:** the name is one of the strongest local ranking signals, so Milton Keynes Invisalign visibility will probably drop after the rename. It is still the right call | High |
| 7 | No Dentist / LocalBusiness schema | **Confirmed.** Only Yoast's WebPage, WebSite and BreadcrumbList | Yes, but schema is a weak ranking factor. It's an hour's hygiene, not a high-priority item | Medium |
| 8 | One booking button, no mobile CTA | Not measured, but consistent with the homepage HTML. Booking runs on HSOne (`booking.uk.hsone.app`) | Yes. **This is the biggest conversion lever on the site** | High |
| 9 | Viewport blocks zoom | **Confirmed.** `maximum-scale=1.0, user-scalable=0` | Yes. Accessibility failure, one-line fix | High (trivial) |
| 10 | Tracking loaded six times | **Confirmed:** G-4FX1F369BN ×2, GT-MKRTR5X ×2, UA-157948935-4 ×2 in the HTML (G-GN3KM68XTW probably loads through the GT container) | Yes, and it should be done **first**, not sixth | High |
| 11 | Two caching plugins | **Confirmed.** SiteGround Optimizer and W3 Total Cache both active | Yes | Medium |
| 12 | Headings, titles, meta | Spot-checked the homepage: one H1, "…in Buckinghamshire" | Yes | Medium |
| 13 | Thank-you page indexable | **Confirmed** in the sitemap | Yes | Medium |
| 14 | Small inconsistencies (hours, review count, `#` menu link) | Not re-checked | Yes. One QA pass | Medium |
| 15 | No team page | **Confirmed**, and it's worse than the audit says (see 3.1) | Yes, but it's a compliance gap, not an "opportunity" | High |
| 16 | Dated design | Subjective; I agree it looks dated | Partly. A design refresh is worth doing, but booking and trust signals do more than a new palette | Later decision |
| 17 | Security headers, PHP version exposed | **Confirmed:** `X-Powered-By: PHP/8.3.38`, no CSP | Yes | Low |
| 18 | Homepage weight (5.5s, 166 images) | Not re-measured. "Finish loading" isn't a Core Web Vital; use CrUX field data from Search Console | Partly | Medium |

---

## 3. What the audit missed

### 3.1 Regulatory wording (highest priority on the site)

None of this is legal advice. Each point needs checking against the current GDC and ASA/CAP guidance, and ideally signing off by the principal dentist or their indemnity provider.

- **"Specialist" wording.** The homepage says *"Cosmetic Dental Specialist"* and *"General Dentistry & Cosmetic Specialists"*. Cosmetic dentistry is not a GDC specialty, and only dentists on a GDC specialist list may call themselves specialists. `/denture-specialist-milton-keynes/` says *"Dr Catherine is our denture specialist"*: that's only acceptable if she is on the prosthodontics specialist list. Check the GDC register; if she isn't, reword to something like "experienced in dentures" and change the URL with a 301.
- **Prescription-only medicine advertising.** The facial aesthetics page title is *"…| Botox® Consultation"*, and the meta description mentions anti-wrinkle injections. Botulinum toxin is prescription-only, and the ASA has repeatedly ruled against naming it in titles and promotions aimed at the public. This also matters for any ads work: Google and Meta will reject it.
- **GDC website information.** I found no GDC registration numbers, qualifications, complaints procedure or GDC contact details on the homepage or the contact page. GDC advertising guidance expects all of these on a practice website. The team page fixes this, and it ships in Phase 1, not as an "opportunity".
- **Promotions and prize draw T&Cs** are in the sitemap. Check they're current and CAP-compliant, or retire them.

### 3.2 Stale content presented as a strength
The audit lists the "Invisalign vs Smile Direct comparison" as useful supporting content. SmileDirectClub shut down in December 2023 (Fortune, 11 Dec 2023: https://fortune.com/2023/12/11/bankrupt-smiledirectclub-shutting-down/; DentistryIQ: https://dentistryiq.com/dentistry/article/14302590/smiledirectclub-shuts-down; checked 18 Dec 2026), so the page now dates the site. Rewrite it as "Invisalign vs online aligners" or retire it with a 301.

### 3.3 Booking goes to another domain
Online booking hands off to `booking.uk.hsone.app`. Unless cross-domain tracking or an HSOne conversion callback is set up, GA4 can't see a completed booking, only a click on the button. The audit's "track booking clicks" target is the floor, not the goal. Check what HSOne supports.

### 3.4 There is no performance data
The audit is a public crawl only: no Search Console, no Analytics, no booking volumes, no ranking data. So it can't say which of its fixes would matter most. Get access and a baseline before promising outcomes.

### 3.5 Overlapping pages
The homepage, `/dentists-in-winslow-milton-keynes/` and `/dentists-milton-keynes-bucks/` (about 6k words) compete for the same searches, and the long Milton Keynes pages read as SEO filler. One page per search intent, merged with 301s, will do more than adding new location pages.

---

## 4. Where I disagree

| Audit says | My view |
|---|---|
| Build location pages for Winslow, Buckingham and Aylesbury | **Winslow:** the practice is on the High Street, so the homepage should rank for Winslow. Merge the existing Winslow page into it. **Buckingham:** yes, one good page (6 miles away, and a real patient catchment). **Aylesbury:** no, unless the practice gets real patients from there. It's about 9 miles, straight line away, with plenty of local practices, and a thin page there is a doorway page. **Villages:** one "Areas we serve" section, not a page per village |
| Tracking at step 6 | Step 1. Without a baseline, nobody can show the work did anything |
| Schema is high priority | Medium. Worth doing, but small |
| New website in both options | Fix in place first. Rebuild only if, after 8 to 12 weeks, conversion is still poor or the client wants a brand refresh anyway |
| Opportunity score 82, branding 52 → 85 | Made-up precision. Don't repeat it to the client |
| "Grow reviews" as the last step | A review-request routine costs nothing and should start in week 1. The gap to Lion House (414 reviews) takes a year of compounding |

---

## 5. Work spec

Effort figures are my estimates for one competent WordPress/Divi developer, not quotes.

### Phase 0: Access and baseline (half a day)
- Get admin access: WordPress, hosting (SiteGround, judging by the plugin), Google Search Console, GA4, GBP, the GTM container if there is one, and the HSOne booking admin.
- Take a full backup (files and database) before touching anything.
- Record a baseline in a dated sheet: GSC clicks and impressions by query for 3 and 12 months; the top 20 queries; GBP calls, direction requests and website clicks; HSOne online bookings per month; CrUX mobile LCP, INP and CLS.
- Check the GDC register for every clinician: names, numbers, specialist-list status.
- **Done when:** access is confirmed, a backup exists, and the baseline sheet is filled in.

### Phase 1: Compliance and quick fixes on the current site (1.5 to 2 days)
**Compliance (do this first)**
- Remove the "specialist" wording wherever it isn't backed by the specialist list; rename the denture URL (with a 301) if needed.
- Remove "Botox®" and naming of the medicine from titles, meta and body copy; reframe as "facial aesthetics consultation".
- Team page: photo, role, qualifications, country of qualification and GDC number for each clinician, linked from each treatment page.
- Footer on every page: GDC details, complaints procedure link, and a last-updated date.
- Review or retire the promotions and prize-draw T&Cs.

**Indexing**
- Permanently delete both `service__trashed` pages and 301 them to the closest live page.
- 301 the "mbl" duplicate to the homepage.
- Noindex the thank-you page and take it out of the sitemap.
- Force https in the WordPress site URL so Yoast outputs https in the sitemap and robots.txt; point the redirects straight at https URLs (no chains).
- Resubmit the sitemap in GSC and run URL inspection on the main pages.

**Conversion**
- Book Online button in the header on every page.
- Fixed mobile bar with Call and Book.
- A booking call to action at the end of every treatment page.
- Remove `maximum-scale` and `user-scalable=0`; fix the 400px overflow on mobile.

**Tracking**
- One GA4 property through one Google tag (or GTM). Remove the UA tag and the duplicate tags.
- Conversions: booking click, phone tap, form submit, and an HSOne completed-booking event if HSOne supports it.
- Link GA4 to GSC.

**Housekeeping**
- Hide `/blog/` from the menu and set it to noindex until Phase 3; or repair the module if it's just a deactivated plugin.
- Keep one caching plugin (SiteGround Optimizer, since it's the host's own) and remove W3TC.
- One QA pass: hours, review widget, the `#` Treatments link, the implants image link, the stray "}", the veneers meta, the duplicate review block.
- Hide the PHP version; add `rel="noopener"` to links that open in a new tab.

**Done when:** a crawl shows only 200 status, https and indexable URLs in the sitemap; the compliance items are signed off by the principal; the conversions fire in GA4 DebugView; and the mobile homepage doesn't scroll sideways at 375px.

### Phase 2: Local SEO and content structure (2 to 3 days, plus client input)
- **GBP:** rename to the real trading name only (warn the client about the likely short-term drop for Milton Keynes searches); check the primary and secondary categories, services list, hours (matching the site exactly), photos and Q&A; start weekly GBP posts.
- **Consolidate pages** to one page per search intent. Homepage = Winslow dentist. Merge `/dentists-in-winslow-milton-keynes/` and `/dentists-milton-keynes-bucks/` into it or retarget them, with 301s.
- **Treatment pages:** lead with Winslow and Buckingham. Keep one strong Milton Keynes Invisalign page built around Platinum Elite.
- **Buckingham page:** substantive, with real information (travel time, parking, patients from Buckingham, relevant reviews).
- **"Areas we serve"** block for the villages.
- **Dentist schema** site-wide (data matching GBP exactly), plus Service schema on treatment pages.
- **Titles:** shorten the suffix to the practice name; one H1 per page; unique meta descriptions.
- **Rewrite or retire** the Smile Direct comparison page.
- **Review-request routine:** an SMS or email link after appointments, set up through HSOne or the practice's patient management system, with front-desk prompts.
- **Done when:** every sitemap URL has one clear target search, a schema validator passes, and the GBP is renamed and its data matches the site.

### Phase 3: Measure, then decide (8 to 12 weeks after Phase 2)
- Compare against the Phase 0 baseline: GSC impressions and clicks for Winslow and Buckingham searches, GBP actions, booking conversions.
- Decision gate: **rebuild or keep improving.** A rebuild is justified if mobile conversion is still weak, Divi limits get in the way, or the client wants a brand refresh. If they go ahead, the rebuild brief carries over everything from Phases 1 and 2 (compliance copy, URL map, 301s, schema, tracking) so nothing goes backwards.
- Content: one patient-question article a month, only once there is capacity to keep it up (cost, "are implants worth it", Invisalign timelines). Each one links to its treatment page and the fees page.

### Phase 4: Ongoing (optional)
- Monthly: GSC and GA4 report, GBP posts, a review count check, plugin and security updates.
- Ads only after Phase 1 compliance is done and conversion tracking is proven. Invisalign and implants are the obvious campaigns; the facial aesthetics wording must comply before any ad goes live.

---

## 6. Dentopia's offer (if the practice asks)

| | One-off | Monthly | First year ex VAT | First year inc VAT |
|---|---|---|---|---|
| Option 1, full growth | £1,500 | £1,700 | £21,900 | £26,280 |
| Option 2, website only | £1,500 | £495 | £7,440 | £8,928 |

Both have a 12-month minimum. Option 1 excludes ad spend.

Questions the practice should ask before signing:
- Who owns the new site, its domain, hosting and content if they leave after 12 months? Is there an exit or export clause?
- Is hosting included in the £495, or extra?
- What does the £1,700 buy each month: how many posts, ad campaigns and hours, and which KPIs are reported?
- Will the rebuild keep the current URLs or 301 every one of them? (Without that, the rebuild loses what the site already ranks for.)
- Who checks the copy against GDC and ASA rules? Their audit didn't catch the existing problems.
- £1,500 for a fully written site of about 30 pages is cheap, which suggests a template build. Ask to see two recent dental builds and their PageSpeed field data.

---

## 7. Open questions for Osman
1. Role settled 18 Dec 2026: MSS sends a competing proposal. Client copy: `white-house-response-proposal.md`.
2. If we quote: price Phases 0 to 2 as a fixed fee and Phase 4 as a separate retainer?
3. Who at the practice can sign off the compliance wording (the principal dentist)?
