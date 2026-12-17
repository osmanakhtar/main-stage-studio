---
status: live (page filled in 17 Dec 2026)
owner: osman
updated: 2026-12-17
next: Os adds a location and year founded, then section 5 from step 2
---

# MSS LinkedIn company page: setup and visibility

The company page was claimed and left empty. This doc is everything needed to make it complete and get it seen. It is asset P3 of `mss-v6-launch-asset-plan.md`. Posting rules stay as decided on 18 Aug 2026: Os's personal profile leads, the company page mirrors it (`mss-social-content-plan.md`, SOP-MSS-003).

## Done 17 Dec 2026

Filled in through Claude in Chrome: logo, cover, tagline, overview, website, industry (Design Services), eight specialties, custom button (Visit website, https://mainstagestudio.co.uk/start/, slash added 17 Dec 2026 so it skips the site's http slash redirect). Left as Os set them at claim: company size 2-10, company type Self Employed. Still empty: location, year founded, phone. Admin: https://www.linkedin.com/company/116063128/admin/ (public URL linkedin.com/company/mainstagestudio).

## 1. Images

| Slot | File | Notes |
|---|---|---|
| Logo | `marketing/assets/linkedin/mss-linkedin-logo-1024.png` | The Spike in Tungsten on Stage Black. Same file as `brand/account-logos/mss-avatar-tungsten-on-black.png`. |
| Cover | `marketing/assets/linkedin/mss-linkedin-cover-3384x573.png` | 1128×191 at 3x. v2 (17 Dec 2026): "Run the show." only, inside the safe zone. Rebuild: edit `company-cover.html`, then `node render.js`, which also writes `crop-preview.png` (simulated crops); check it before uploading. |

**Cover safe zone (measured 17 Dec 2026).** LinkedIn crops the cover differently per view: the public desktop page shows all of it with the logo over x 38–258 from y 67 down; the admin sidebar shows only x 217–910 with the logo over x 271–482; the edit preview shows only y 43–148; a 3:1 mobile crop would show x 277–850. Anything outside **x 500–840, y 50–140** (on the 1128×191 canvas) gets cut or covered somewhere. v1 put text and a corner mark outside it and was replaced.

## 2. Page details

| Field | Value |
|---|---|
| Name | Main Stage Studio |
| Tagline | Brand, website, content and the systems behind them. Built by one studio. Handed over with the controls. |
| Website | https://mainstagestudio.co.uk |
| Industry | Design Services |
| Company size | **Os to choose.** Pick the band that is true today. The page's own count comes from people who list MSS on their profiles, so it will show 1 either way until others do. |
| Company type | Self-owned (or Privately held, if MSS is a limited company) |
| Founded | **Os to fill** |
| Location | **Os to fill** (city only is enough; no street address needed) |
| Custom button | Visit website, pointing at https://mainstagestudio.co.uk/start/ |
| Specialties | Brand identity, Website design, Websites you edit yourself, Guides, quizzes and follow-up emails, Social media content, Customer records and consent, Booking and onboarding for regulated firms, Owner-led businesses |

## 3. Overview (About)

Paste as is. Under LinkedIn's 2,000 limit (about 1,300 characters). The figures (twenty years, three continents, millions) are all on the live site; run `make figures` on this doc before it is called final.

> Most small businesses rent their own front door. The designer you have to email to change a word. Four logins to send one newsletter. The agency that launched it and kept the keys.
>
> Main Stage Studio builds the brand, website, content and systems a business runs on, then hands over the controls. Everything the studio builds, you can change, approve and take with you.
>
> Review is the way in. Six products after it, prices on the page:
> Review: one week on what's working, what isn't and what to build next.
> Identity: who you are, said once and properly.
> Website: a fast site you change yourself.
> Campaign: a guide or quiz people sign up for, and emails that follow up for you.
> Content: your social channels, kept moving every week.
> Platform: the system your business actually runs on.
> Care: keeping it all running.
>
> Nothing goes live until you give the cue. Every job runs through the same checks and sign-off, so the standard holds as the studio grows.
>
> Founded by Os Akhtar after twenty years building systems that weren't allowed to fail: TV channel launches across three continents, then banking and lending onboarding that millions of customers go through.
>
> If what you're building matters to you, it matters here.
>
> See the work and the prices: mainstagestudio.co.uk

## 4. Why the page is not "visible" yet

A company page is found three ways: through the people linked to it, through its posts reaching followers' feeds, and through search. An empty page with no linked people and no posts gets none of the three. So the order matters: complete the page, link Os to it, put three posts on it, and only then invite people, because an invite to an empty page wastes the invite.

## 5. Visibility plan, in order

| # | Step | Who | Done when |
|---|---|---|---|
| 1 | Upload logo and cover, paste section 2 and 3 | Os (or Claude in Chrome, with Os signed in) | Page shows 100% complete |
| 2 | On Os's personal profile, add "Founder, Main Stage Studio" as the current position, selecting the page from the dropdown so the logo links | Os | The Spike shows on Os's profile and Os appears under the page's People |
| 3 | Update Os's personal headline to name MSS (draft it with the copywriting skill) | Os, Claude drafts | |
| 4 | Seed three posts on the page before inviting anyone: the hero film "Source to stage" (Cue 01), the seven products (Cue 03, PDF carousel), and the PureMed proof | Claude builds, Os approves and posts | Page has 3 posts |
| 5 | Repost each page post from Os's personal profile with a line of his own on the same day | Os | |
| 6 | Invite connections to follow: former colleagues, the people in Os's network who run small businesses, Nafisa and Ayesha. LinkedIn gives page admins a monthly allowance of invites, and credits come back when people accept, so invite people likely to accept, not everyone | Os | |
| 7 | Add the LinkedIn page link to the site footer and the email signature (`brand/email-signature/`) | Claude, Os approves the deploy | |
| 8 | Settle into the rhythm: 2 page posts a week, mirrored from the personal profile, through the content engine | SOP-MSS-003 | First month reviewed |

Steps 4 and 8 depend on the open calls in section 7 of `mss-v6-launch-asset-plan.md` (concept B, the Cue Sheet, is the recommendation).
