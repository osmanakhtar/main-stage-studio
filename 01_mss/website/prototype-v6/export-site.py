#!/usr/bin/env python3
"""Build plan step 12: the v6 prototype into the production Astro site (13 Oct 2026).

    python3 build-site.py && python3 export-site.py

Each built page goes into 01_mss/website/site/public/<route>/index.html, so Astro ships it byte for
byte: the prototype Os approved on Stage is the page that goes live, with three changes only:
  - Stage's tagging attributes (data-stage-*) are stripped
  - links become clean routes (review.html -> /review/, work-clinic.html -> /work/clinic-booking/)
  - assets/x -> /assets/v6/x, only the files the pages use; favicons go to the site root
The v5 pages these replace are removed from src/pages. Kept: /work/sable/site (Sable's own site),
/work/booking-engine/prototype/ (public/, the working demo the case studies link to) and the
redirects in astro.config.mjs. Deploy: make ship TARGET=mss-prod CONFIRM=deploy.

Production-only additions (site review, 18 Dec 2026, 01_mss/website/mss-site-review-2026-12.md), so the
Stage prototype stays free of analytics and production URLs:
  - canonical, Open Graph and Twitter tags, a share card per page (make-og.py), JSON-LD
  - Google Fonts swapped for the self-hosted woff2 in fonts/ (served at /assets/fonts/), Archivo preloaded
  - home: the hero posters preloaded; lineup thumbnails get a 640w srcset
  - Plausible: the snippet in plausible-snippet.html (pasted from the Plausible dashboard) plus the site's
    own events (Start click, Enquiry). No snippet file, no analytics: the events then do nothing.
  - robots.txt and sitemap.xml
  - assets from the previous export are kept for one more deploy, so a page Varnish still holds keeps its films
"""
import html as H, importlib.util, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.join(os.path.dirname(HERE), 'site')
PUB = os.path.join(SITE_DIR, 'public')
A_OUT = os.path.join(PUB, 'assets', 'v6')

# prototype file -> production route. The old /work/ URLs are kept for the demo case studies.
ROUTES = {
    'index': '/', 'review': '/review/', 'identity': '/identity/', 'website': '/website/', 'campaign': '/campaign/',
    'content': '/content/', 'platform': '/platform/', 'care': '/care/', 'pricing': '/pricing/',
    'how-it-works': '/how-it-works/', 'work': '/work/', 'about': '/about/', 'start': '/start/',
    'work-puremed': '/work/puremed/', 'work-ayesha': '/work/ayesha/', 'work-sable': '/work/sable/',
    'work-conveyancing': '/work/conveyancing-onboarding/', 'work-accountancy': '/work/accountancy-intake/',
    'work-clinic': '/work/clinic-booking/',
    'privacy': '/privacy/', 'terms': '/terms/',
}
SITE = 'https://mainstagestudio.co.uk'
PRODUCT_PAGES = ['review', 'identity', 'website', 'campaign', 'content', 'platform', 'care']
FONT_DIR = os.path.join(HERE, 'fonts')
F_OUT = os.path.join(PUB, 'assets', 'fonts')
OG_OUT = os.path.join(PUB, 'assets', 'og')
SNIPPET = os.path.join(HERE, 'plausible-snippet.html')
sys.dont_write_bytecode = True  # no __pycache__ beside the pages
_spec = importlib.util.spec_from_file_location('make_og', os.path.join(HERE, 'make-og.py'))
make_og = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(make_og)
# v5 pages replaced by the routes above (src/pages); work/sable/site.astro stays
RETIRED = ['index.astro', 'work/puremed.astro', 'work/conveyancing-onboarding/index.astro',
           'work/accountancy-intake/index.astro', 'work/clinic-booking/index.astro', 'work/sable/index.astro']
FAVICONS = ['favicon.svg', 'favicon.ico', 'favicon-32x32.png', 'favicon-16x16.png', 'apple-touch-icon.png']


def link(m):
    attr, page, rest = m.group(1), m.group(2), m.group(3) or ''
    return f'{attr}="{ROUTES[page]}{rest}"'


def convert(html):
    html = re.sub(r'\s+data-stage-(?:id|img|section)="[^"]*"', '', html)
    html = re.sub(r'(href)="([a-z0-9-]+)\.html([?#][^"]*)?"', link, html)
    for f in FAVICONS:
        html = html.replace(f'"assets/{f}"', f'"/{f}"')
    used = set(re.findall(r'"assets/([^"/]+)"', html))
    html = re.sub(r'"assets/([^"/]+)"', r'"/assets/v6/\1"', html)
    return html, used


GOOGLE_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
                '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
                '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..900&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">')
SELF_FONTS = ('<link rel="preload" href="/assets/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
              f'<style>{open(os.path.join(FONT_DIR, "fonts.css"), encoding="utf-8").read().strip()}</style>')
# The site's own Plausible events. 'Start click': any link to /start/, with the product it was for and the page
# it was on. 'Start form submitted': the Start form passed its checks and opened the visitor's email app (we can't
# see whether they then pressed Send). Each is a custom-event goal of the same name in the Plausible dashboard.
EVENTS = """<script>(function(){
function t(n,p){if(typeof window.plausible==='function')window.plausible(n,{props:p})}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="/start/"]');if(!a)return;
var m=a.getAttribute('href').match(/[?&]p=([a-z-]+)/);t('Start click',{product:m?m[1]:'none',from:location.pathname})});
var f=document.querySelector('form.form');if(f)f.addEventListener('submit',function(){if(!f.checkValidity())return;
var n=[].map.call(f.querySelectorAll('input[name=need]:checked'),function(x){return x.value}).join(',')||'not-sure-yet';
t('Start form submitted',{needs:n})})})();</script>"""
STUDIO = {'@type': 'ProfessionalService', '@id': f'{SITE}/#studio', 'name': 'Main Stage Studio', 'url': f'{SITE}/',
          'logo': f'{SITE}/apple-touch-icon.png', 'email': 'hello@mainstagestudio.co.uk', 'slogan': 'Run the show.',
          'founder': {'@type': 'Person', '@id': f'{SITE}/about/#os', 'name': 'Os Akhtar'}, 'areaServed': {'@type': 'Country', 'name': 'United Kingdom'}}


def text(frag):
    return H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', frag))).strip()


def production(page, route, html):
    """Everything that belongs to the live site only. Returns the new html and the share card's file name."""
    title = text(re.search(r'<title>(.*?)</title>', html, re.S).group(1))
    desc = H.unescape(re.search(r'<meta name="description" content="([^"]*)"', html).group(1))
    h1 = text(re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S).group(1))
    url = SITE + route
    og = make_og.card(page.replace('index', 'home'), h1, desc)
    a = lambda v: H.escape(v, quote=True)
    graph = [STUDIO]
    if page == 'index':
        graph.append({'@type': 'WebSite', '@id': f'{SITE}/#site', 'url': f'{SITE}/', 'name': 'Main Stage Studio', 'publisher': {'@id': f'{SITE}/#studio'}})
    if page == 'about':
        graph.append({'@type': 'Person', '@id': f'{SITE}/about/#os', 'name': 'Os Akhtar', 'jobTitle': 'Founder', 'url': url,
                      'image': f'{SITE}/assets/v6/os-akhtar-mono-4x5-oct26c.webp', 'worksFor': {'@id': f'{SITE}/#studio'}})
    if page in PRODUCT_PAGES:
        graph.append({'@type': 'Service', 'name': h1.rstrip('.'), 'description': desc, 'url': url,
                      'provider': {'@id': f'{SITE}/#studio'}, 'areaServed': {'@type': 'Country', 'name': 'United Kingdom'}})
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    meta = (f'\n<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Main Stage Studio">\n'
            f'<meta property="og:locale" content="en_GB">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:title" content="{a(title)}">\n<meta property="og:description" content="{a(desc)}">\n'
            f'<meta property="og:image" content="{SITE}/assets/og/{og}">\n<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{a(h1)} Main Stage Studio.">\n'
            f'<meta name="twitter:card" content="summary_large_image">')
    html = re.sub(r'(<meta name="description" content="[^"]*">)', lambda m: m.group(1) + meta, html, count=1)
    if GOOGLE_FONTS not in html:
        raise SystemExit(f'{page}: Google Fonts block not found; update GOOGLE_FONTS to match build-site.py')
    pre = ''
    if page == 'index':
        wide = re.search(r'/assets/v6/hero-cue-v2-[0-9a-f]{6}\.webp', html).group(0)
        tall = re.search(r'/assets/v6/hero-cue-v2-4x5-[0-9a-f]{6}\.webp', html).group(0)
        pre = (f'<link rel="preload" as="image" href="{wide}" media="(min-width:700px)" fetchpriority="high">\n'
               f'<link rel="preload" as="image" href="{tall}" media="(max-width:699px)" fetchpriority="high">\n')
    html = html.replace(GOOGLE_FONTS, pre + SELF_FONTS)
    tail = f'<script type="application/ld+json">{ld}</script>\n'
    if os.path.exists(SNIPPET):  # the snippet in the head, the events at the end of the body (they need the form)
        tail += open(SNIPPET, encoding='utf-8').read().strip() + '\n'
        html = html.replace('</body>', EVENTS + '\n</body>', 1)
    html = html.replace('</head>', tail + '</head>', 1)
    return html, og


def thumbs(html):
    """Lineup thumbnails show at about 350px on phones (hidden from 900px): give them an 800w version."""
    small = set()
    def sub(m):
        name = m.group(1)
        small.add(name)
        return (f'<div class="spot-thumb" aria-hidden="true"><img src="/assets/v6/{name}.webp" '
                f'srcset="/assets/v6/{name}-800.webp 800w, /assets/v6/{name}.webp 1600w" sizes="(min-width:900px) 1px, 92vw"')
    html = re.sub(r'<div class="spot-thumb" aria-hidden="true"><img src="/assets/v6/([^"/]+)\.webp"', sub, html)
    return html, small


def previous_assets():
    """Assets the currently exported pages use: kept for one more deploy (Varnish may still serve those pages)."""
    keep = set()
    for route in ROUTES.values():
        f = os.path.join(PUB, route.strip('/'), 'index.html')
        if os.path.exists(f):
            keep |= set(re.findall(r'/assets/v6/([^"/ ,]+)', open(f, encoding='utf-8').read()))
    return keep


os.makedirs(A_OUT, exist_ok=True)
os.makedirs(F_OUT, exist_ok=True)
os.makedirs(OG_OUT, exist_ok=True)
prev = previous_assets()
used_all, small_all, cards, urls = set(), set(), set(), []
for page, route in ROUTES.items():
    html, used = convert(open(os.path.join(HERE, page + '.html'), encoding='utf-8').read())
    if 'href="#"' in html or '.html"' in re.sub(r'https?://[^"]+', '', html):
        raise SystemExit(f'{page}: a dead or unconverted link is left in the page')
    html, og = production(page, route, html)
    html, small = thumbs(html)
    used_all |= used
    small_all |= small
    cards.add(og)
    urls.append(SITE + route)
    out = os.path.join(PUB, route.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)

from PIL import Image
for f in sorted(used_all):
    shutil.copy(os.path.join(HERE, 'assets', f), os.path.join(A_OUT, f))
for name in sorted(small_all):
    dst = os.path.join(A_OUT, f'{name}-800.webp')
    if not os.path.exists(dst):
        im = Image.open(os.path.join(HERE, 'assets', f'{name}.webp'))
        im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS).save(dst, 'WEBP', quality=80, method=6)
    used_all.add(f'{name}-800.webp')
for f in os.listdir(A_OUT):  # drop files neither this export nor the last one uses
    if f not in used_all and f not in prev:
        os.remove(os.path.join(A_OUT, f))
for f in os.listdir(FONT_DIR):
    if f.endswith('.woff2'):
        shutil.copy(os.path.join(FONT_DIR, f), os.path.join(F_OUT, f))
for f in cards:
    shutil.copy(os.path.join(make_og.OUT, f), os.path.join(OG_OUT, f))
for f in os.listdir(OG_OUT):
    if f not in cards:
        os.remove(os.path.join(OG_OUT, f))
open(os.path.join(PUB, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
open(os.path.join(PUB, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
for f in FAVICONS:
    shutil.copy(os.path.join(HERE, 'assets', f), os.path.join(PUB, f))
for f in RETIRED:
    p = os.path.join(SITE_DIR, 'src', 'pages', f)
    if os.path.exists(p):
        os.remove(p)
print(f'exported {len(ROUTES)} pages, {len(used_all)} assets to {os.path.relpath(PUB, HERE)}')
