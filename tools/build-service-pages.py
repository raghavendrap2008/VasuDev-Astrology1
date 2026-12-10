import json, re, sys, html
from urllib.parse import quote
root = sys.argv[1]
src = open(f'{root}/index.html').read()
import re as _re
def between(start, end, from_=0):
    i = src.index(start, from_); j = src.index(end, i) + len(end); return src[i:j]
styles = _re.findall(r'<style>.*?</style>', src, _re.S)
style = '\n'.join(styles)
head_top = src[:src.index('<head>') + len('<head>')]
fonts_css = '\n'.join(l for l in src.split('\n') if l.startswith(('<link rel="preconnect"', '<link href="https://fonts', '<link rel="stylesheet"')))
early = '\n'.join(l for l in src.split('\n') if l.startswith("<script>document.documentElement.classList.add('m"))
header = between('<header class="nav', '</header>')
footer = between('<footer class="footer', '</footer>')
floats = between('<div class="float-contact"', '</div>') + '\n' + between('<nav class="actionbar"', '</nav>')
scripts = '\n'.join(l for l in src.split('\n') if l.startswith('<script type="module" src="assets/') and 'hero3d' not in l) + '\n' + between('<script type="module">\n  // pop-in', '</script>')
assert len(styles) == 2 and 'pop-in' in scripts
for a, b in [('href="#services"', 'href="/#services"'), ('href="#readings"', 'href="/#readings"'), ('href="#questions"', 'href="/#questions"'),
             ('href="#book"', 'href="/#book"'), ('class="nav__logo" href="#top"', 'class="nav__logo" href="/"')]:
    header = header.replace(a, b); footer = footer.replace(a, b)
header = header.replace('class="skip-link" href="/#top"', 'class="skip-link" href="#top"')
WA = 'https://wa.me/19293227124?text='
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
sys.path.insert(0, f'{root}/tools')
from services_content import S as PAGES

def page(p):
    e = html.escape
    msg = f'Namaste Vasudev ji, I need help with: {p["service"].lower()}.'
    wa = WA + quote(msg)
    related = [q for q in PAGES if q is not p and q['group'] == p['group']][:4] + [q for q in PAGES if q['group'] != p['group']][:2]
    rel = '\n'.join(f'          <li><a class="rel" href="/{q["slug"]}.html"><span>{e(q["service"])}</span>{ARROW}</a></li>' for q in related)
    ld = [{"@context":"https://schema.org","@type":"Service","name":p['service'],"serviceType":p['service'],"description":p['desc'],
           "url":f"https://psychicvasu.com/{p['slug']}.html","areaServed":"Worldwide",
           "provider":{"@type":"ProfessionalService","name":"Vasudev, Psychic and Vedic Astrologer","url":"https://psychicvasu.com/","telephone":"+1-929-322-7124",
                       "address":{"@type":"PostalAddress","streetAddress":"Queens","addressLocality":"Queens","addressRegion":"NY","postalCode":"","addressCountry":"US"}}},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q+'?',"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Vasudev","item":"https://psychicvasu.com/"},
            {"@type":"ListItem","position":2,"name":p['service'],"item":f"https://psychicvasu.com/{p['slug']}.html"}]}]
    about = '\n'.join(f'        <p>{e(x)}</p>' for x in p['about'])
    signs = '\n'.join(f'          <li>{e(x)}</li>' for x in p['signs'])
    helps = '\n'.join(f'          <li class="sp-card"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in p['helps'])
    steps = '\n'.join(f'          <li><span class="sp-step">{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(p['steps']))
    faq = '\n'.join(f'          <details class="sp-faq"><summary>{e(a)}?</summary><p>{e(b)}</p></details>' for a, b in p['faq'])
    foot = footer.replace('<h2 id="close-h">Book a reading with Vasudev</h2>', f'<h2 id="close-h">Talk to Vasudev about {e(p["service"].lower())}</h2>')
    foot = foot.replace('https://wa.me/19293227124?text=Namaste%20Vasudev%20ji%2C%20I%20would%20like%20to%20book%20a%20reading.', e(wa), 1)
    return f"""{head_top}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:image" content="https://psychicvasu.com/assets/img/{p['art']}">
<meta property="og:url" content="https://psychicvasu.com/{p['slug']}.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://psychicvasu.com/{p['slug']}.html">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0a0908">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
{fonts_css}
{early}
{style}
<style>
  main > section {{ height: auto !important; min-height: 0 !important; }}
  .sp-hero {{ padding-top: calc(var(--padt, 96px) + 64px); }}
  .sp-hero .wrap {{ display: grid; grid-template-columns: 1.15fr .85fr; gap: 56px; align-items: center; }}
  .sp-hero h1 {{ font-size: clamp(38px, 5vw, 68px); line-height: 1.05; margin: 18px 0 20px; background: linear-gradient(180deg, #fff3cf 10%, #f2b632 95%); -webkit-background-clip: text; background-clip: text; color: transparent; }}
  .sp-hero .hero__lead {{ font-size: 18px; line-height: 1.65; color: var(--p-ink); max-width: 56ch; }}
  .sp-hero .btn-row {{ margin-top: 28px; display: flex; flex-wrap: wrap; gap: 14px; }}
  .sp-crumb {{ font-size: 13px; color: var(--p-muted); margin-bottom: 14px; }}
  .sp-crumb a {{ color: #f2b632; }}
  .sp-art {{ margin: 0; aspect-ratio: 4 / 5; border-radius: 22px; overflow: hidden; border: 1px solid rgb(217 164 65 / .45); box-shadow: 0 24px 60px rgb(0 0 0 / .55), 0 0 50px rgb(217 164 65 / .12); }}
  .sp-art img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .sp-about {{ max-width: 820px; }}
  .sp-about-row {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 400px); gap: 56px; align-items: start; }}
  .sp-about-art {{ aspect-ratio: 3 / 4; }}
  @media (max-width: 1023px) {{ .sp-about-row {{ grid-template-columns: 1fr; gap: 28px; }} .sp-about-art {{ max-width: 460px; width: 100%; margin-inline: auto; }} }}
  .sp-about p {{ font-size: 17px; line-height: 1.8; color: var(--p-ink); margin: 0 0 18px; }}
  .sp-signs {{ list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }}
  .sp-signs li {{ position: relative; padding: 18px 18px 18px 48px; border-radius: 14px; border: 1px solid rgb(217 164 65 / .22); background: rgb(30 26 18 / .55); font-size: 15.5px; line-height: 1.5; }}
  .sp-signs li::before {{ content: "✦"; position: absolute; left: 18px; top: 17px; color: #f2b632; }}
  .sp-cards {{ list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }}
  .sp-card {{ padding: 24px 22px; border-radius: 18px; border: 1px solid rgb(217 164 65 / .22); border-top: 2px solid #f2b632; background: linear-gradient(180deg, rgb(44 38 26 / .55), rgb(18 16 12 / .7)); }}
  .sp-card h3, .sp-steps h3 {{ margin: 0 0 8px; font: 700 18px/1.3 var(--font-display); color: #f5efe0; }}
  .sp-card p, .sp-steps p {{ margin: 0; font-size: 15px; line-height: 1.6; color: var(--p-muted); }}
  .sp-steps {{ list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }}
  .sp-steps li {{ padding: 26px 22px; border-radius: 18px; border: 1px solid rgb(217 164 65 / .22); background: rgb(30 26 18 / .55); }}
  .sp-step {{ width: 44px; height: 44px; display: grid; place-items: center; border-radius: 50%; margin-bottom: 14px; background: radial-gradient(circle at 35% 30%, #ffe08a, #f0a516 70%); color: #1a1205; font: 700 17px/1 var(--font-text); box-shadow: 0 0 20px rgb(242 170 30 / .4); }}
  .sp-faqs {{ max-width: 860px; display: grid; gap: 12px; }}
  .sp-faq {{ border-radius: 14px; border: 1px solid rgb(217 164 65 / .25); background: rgb(30 26 18 / .55); padding: 0 22px; }}
  .sp-faq summary {{ cursor: pointer; list-style: none; padding: 20px 28px 20px 0; position: relative; font: 600 17px/1.4 var(--font-text); color: #f0c46a; }}
  .sp-faq summary::-webkit-details-marker {{ display: none; }}
  .sp-faq summary::after {{ content: "+"; position: absolute; right: 0; top: 16px; font-size: 24px; color: #f2b632; }}
  .sp-faq[open] summary::after {{ content: "−"; }}
  .sp-faq p {{ margin: 0 0 20px; font-size: 15.5px; line-height: 1.7; color: var(--p-ink); }}
  .sp-rel {{ list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }}
  .rel {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 18px 20px; border-radius: 14px; border: 1px solid rgb(217 164 65 / .25); color: #f5efe0; text-decoration: none; font: 600 16px/1.3 var(--font-display); transition: border-color .2s, transform .2s; }}
  .rel:hover {{ border-color: #f2b632; transform: translateY(-2px); }}
  .rel .m-arrow {{ color: #f2b632; }}
  .sp-cta {{ margin-top: 32px; }}
  @media (max-width: 1023px) {{
    .sp-hero .wrap {{ grid-template-columns: 1fr; gap: 32px; }}
    .sp-signs, .sp-cards, .sp-rel {{ grid-template-columns: repeat(2, 1fr); }}
    .sp-steps {{ grid-template-columns: repeat(2, 1fr); }}
  }}
  @media (max-width: 639px) {{
    .sp-hero {{ padding-top: 96px; }}
    .sp-hero .btn-row .btn {{ width: 100%; }}
    .sp-signs, .sp-cards, .sp-rel, .sp-steps {{ grid-template-columns: 1fr; gap: 10px; }}
    .sp-about p {{ font-size: 16px; }}
  }}
</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
{header}

<main id="top">
  <section class="section sp-hero" data-enter aria-labelledby="hero-h">
    <div class="wrap">
      <div>
        <p class="sp-crumb"><a href="/">Home</a> / <a href="/#services">Services</a> / {e(p['service'])}</p>
        <p class="eyebrow">Psychic and Vedic astrology with Vasudev</p>
        <h1 id="hero-h">{e(p['h1'])}</h1>
        <p class="hero__lead">{e(p['lead'])}</p>
        <div class="btn-row">
          <a class="btn btn--primary" href="{e(wa)}">Book on WhatsApp{ARROW}</a>
          <a class="btn btn--secondary" href="tel:+19293227124">Call +1 929-322-7124</a>
        </div>
      </div>
      <figure class="sp-art"{' style="aspect-ratio: 3 / 2"' if p.get('art_wide') else ''}><img src="assets/img/{p['art']}" alt="{e(p['art_alt'])}" fetchpriority="high"></figure>
    </div>
  </section>

  <section class="section" id="about" aria-labelledby="about-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">About this service</p><h2 id="about-h">How Vasudev approaches {e(p['service'].lower())}</h2></div>
      <div class="sp-about-row">
        <div class="sp-about">
{about}
        </div>
        <figure class="sp-art sp-about-art"><img src="assets/img/good-luck-candle.jpg" alt="A lit candle on a moon-phase cloth beside crystals, with good luck, growth and success written on a leaf" loading="lazy"></figure>
      </div>
    </div>
  </section>

  <section class="section" id="signs" aria-labelledby="signs-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Is this for you</p><h2 id="signs-h">Signs you may need this reading</h2></div>
      <ul class="sp-signs">
{signs}
      </ul>
    </div>
  </section>

  <section class="section" id="helps" aria-labelledby="helps-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">What you get</p><h2 id="helps-h">How Vasudev helps</h2></div>
      <ul class="sp-cards">
{helps}
      </ul>
      <div class="btn-row sp-cta"><a class="btn btn--primary" href="{e(wa)}">Ask Vasudev on WhatsApp{ARROW}</a></div>
    </div>
  </section>

  <section class="section" id="process" aria-labelledby="process-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">The process</p><h2 id="process-h">How it works</h2></div>
      <ol class="sp-steps">
{steps}
      </ol>
    </div>
  </section>

  <section class="section" id="faq" aria-labelledby="faq-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Before you book</p><h2 id="faq-h">Questions about {e(p['service'].lower())}</h2></div>
      <div class="sp-faqs">
{faq}
      </div>
    </div>
  </section>

  <section class="section" id="more" aria-labelledby="more-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">More help</p><h2 id="more-h">Other services from Vasudev</h2></div>
      <ul class="sp-rel">
{rel}
      </ul>
    </div>
  </section>
</main>

{foot}

{floats}

{scripts}
</body>
</html>
"""
assert len(PAGES) == 16 and len({p['slug'] for p in PAGES}) == 16
for p in PAGES:
    open(f'{root}/{p["slug"]}.html', 'w').write(page(p))
    print('wrote', p['slug'])
