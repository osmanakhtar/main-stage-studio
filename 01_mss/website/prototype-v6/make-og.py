#!/usr/bin/env python3
"""Share cards (Open Graph, 1200x630) for every production page (site review 1.3, 18 Dec 2026).

Called by export-site.py; not run on its own. Each card is the page's own H1 and meta description
set in the v6 look (Stage Black, House Lights type, the Spike in Tungsten), rendered by headless
Chrome with the self-hosted fonts, saved as JPEG under og/ beside this script.

The file name carries a hash of what is on the card, so a changed headline is a new URL and
LinkedIn, which caches cards by URL, shows the new one. Cards that already exist are not re-rendered.
"""
import hashlib, html, os, subprocess, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'og')
FONTS = os.path.join(HERE, 'fonts')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
TEMPLATE_V = 'v1'  # bump to re-render every card after changing the template below


def card_html(head, sub):
    f = lambda n: 'file://' + os.path.join(FONTS, n)
    size = 132 if len(head) <= 16 else 104 if len(head) <= 30 else 80
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Archivo';font-weight:300 900;font-stretch:62% 125%;src:url({f('archivo-latin.woff2')}) format('woff2')}}
@font-face{{font-family:'Geist Mono';font-weight:400 500;src:url({f('geist-mono-latin.woff2')}) format('woff2')}}
*{{margin:0;box-sizing:border-box}}
html,body{{width:1200px;height:630px;background:#12110F;overflow:hidden}}
body{{position:relative;padding:64px 72px;color:#F3F1EC;font-family:'Archivo',sans-serif}}
.top{{display:flex;align-items:center;gap:18px;font-family:'Geist Mono',monospace;font-size:20px;letter-spacing:.14em;color:#F3F1EC}}
.top small{{color:#8C8981}}
.top svg{{width:44px;height:44px;color:#FFB21A}}
h1{{position:absolute;left:72px;right:72px;bottom:150px;font-variation-settings:"wdth" 125;font-weight:900;font-size:{size}px;line-height:.9;letter-spacing:-.03em}}
p{{position:absolute;left:72px;right:260px;bottom:64px;font-size:26px;line-height:1.3;color:#8C8981;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.url{{position:absolute;right:72px;top:72px;font-family:'Geist Mono',monospace;font-size:18px;letter-spacing:.08em;color:#8C8981}}
</style></head><body>
<div class="top"><svg viewBox="0 0 40 40" fill="none"><path d="M5 17V5H17" stroke="currentColor" stroke-width="5" stroke-linecap="square"/><path d="M35 23V35H23" stroke="currentColor" stroke-width="5" stroke-linecap="square"/></svg><span>MAIN STAGE <small>STUDIO</small></span></div>
<div class="url">mainstagestudio.co.uk</div>
<h1>{html.escape(head)}</h1><p>{html.escape(sub)}</p>
</body></html>"""


def card(slug, head, sub):
    """Return the card's file name in og/, rendering it if it doesn't exist yet."""
    os.makedirs(OUT, exist_ok=True)
    h = hashlib.sha1(f'{TEMPLATE_V}|{head}|{sub}'.encode()).hexdigest()[:6]
    name = f'og-{slug}-{h}.jpg'
    path = os.path.join(OUT, name)
    if os.path.exists(path):
        return name
    with tempfile.TemporaryDirectory() as tmp:
        src, png = os.path.join(tmp, 'card.html'), os.path.join(tmp, 'card.png')
        open(src, 'w', encoding='utf-8').write(card_html(head, sub))
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        '--allow-file-access-from-files', '--virtual-time-budget=3000',
                        '--window-size=1200,630', f'--screenshot={png}', 'file://' + src],
                       check=True, capture_output=True, timeout=60)
        Image.open(png).convert('RGB').resize((1200, 630)).save(path, 'JPEG', quality=86, optimize=True, progressive=True)
    for f in os.listdir(OUT):  # keep only the current card for this slug
        if f.startswith(f'og-{slug}-') and f != name:
            os.remove(os.path.join(OUT, f))
    return name
