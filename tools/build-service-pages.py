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
floats = between('<div class="float-contact"', '</div>')
scripts = '\n'.join(l for l in src.split('\n') if l.startswith('<script type="module" src="assets/') and 'hero3d' not in l) + '\n' + between('<script type="module">\n  // pop-in', '</script>')
assert len(styles) == 2 and 'pop-in' in scripts
header = re.sub(r'href="#', 'href="/#', header).replace('logo" href="/#top"', 'logo" href="/"'); footer = re.sub(r'href="#', 'href="/#', footer).replace('logo logo--footer" href="/#top"', 'logo logo--footer" href="/"')
header = header.replace('class="skip-link" href="/#top"', 'class="skip-link" href="#top"')
WA = 'https://wa.me/13474727853?text='
CSP = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\' \'unsafe-inline\'; style-src \'self\' \'unsafe-inline\' https://fonts.googleapis.com; font-src \'self\' https://fonts.gstatic.com; img-src \'self\' data:; connect-src \'self\' https://formsubmit.co; form-action \'self\' https://wa.me https://formsubmit.co; frame-src \'none\'; object-src \'none\'; base-uri \'self\'">\n<meta name="referrer" content="strict-origin-when-cross-origin">'
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
sys.path.insert(0, f'{root}/tools')
from services_content import S as PAGES
from vk_content import V
from faq_content import FAQ, GUIDE_FOR, ARTICLES
def fit(t, n=160):
    # Google shows about 160 characters; cut at a sentence, else at a word
    if len(t) <= n: return t
    cut = t[:n]; k = max(cut.rfind('. '), cut.rfind('? '))
    return cut[:k + 1] if k > 80 else cut[:cut.rfind(' ')].rstrip(',;:') + '…'
assert set(V) == {q['slug'] for q in PAGES}, set(V) ^ {q['slug'] for q in PAGES}

def page(p, v=None):
    v = v or V[p['slug']]
    p = {'title': f'{v[0]} in USA | Psychic Master Sai, Brooklyn NY', 'desc': v[1] + ' Call or WhatsApp +1 347-472-7853.', **p, 'h1': v[0], 'lead': v[1]}
    p['desc'] = fit(p['desc'])
    e = html.escape
    msg = p.get('msg') or f'Hello Master Sai, I need help with: {p["service"].lower()}.'
    wa = WA + quote(msg)
    related = p.get('related') or [q for q in PAGES if q['slug'] != p['slug'] and q['group'] == p['group']][:4] + [q for q in PAGES if q['group'] != p['group']][:2]
    rel = '\n'.join(f'          <li><a class="rel" href="/{q["slug"]}.html"><span>{e(q["service"])}</span>{ARROW}</a></li>' for q in related)
    faq = FAQ.get(p['slug'], []); guide = GUIDE_FOR.get(p['slug'])
    ld = [{"@context":"https://schema.org","@type":"Article","headline":p['h1'],"description":p['desc'],"url":f"https://psychicmastersai.com/{p['slug']}.html",
           "author":{"@type":"Person","name":"Master Sai"},"publisher":{"@type":"Organization","name":"Psychic Master Sai","logo":{"@type":"ImageObject","url":"https://psychicmastersai.com/favicon-192.png"}}}
          if p.get('article') else {"@context":"https://schema.org","@type":"Service","name":p['service'],"serviceType":p['service'],"description":p['desc'],
           "url":f"https://psychicmastersai.com/{p['slug']}.html","areaServed":p.get('area', "Worldwide"),
           "provider":{"@type":"ProfessionalService","name":"Psychic Master Sai","url":"https://psychicmastersai.com/","telephone":"+1-347-472-7853",
                       "address":{"@type":"PostalAddress","addressLocality":"Brooklyn","addressRegion":"NY","addressCountry":"US"}}},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Psychic Master Sai","item":"https://psychicmastersai.com/"},
            {"@type":"ListItem","position":2,"name":p['service'],"item":f"https://psychicmastersai.com/{p['slug']}.html"}]}]
    if faq: ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in faq]})
    faq_html = '' if not faq else f"""
  <section class="section" id="faq" aria-labelledby="faq-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Questions</p><h2 id="faq-h">Questions people ask about {e(p['service'].lower())}</h2></div>
      <div class="sp-faqs">
""" + '\n'.join(f'        <details class="sp-faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq) + (f"""
        <p class="sp-guide">Read more: <a href="/{guide['slug']}.html">{e(guide['h1'])}</a></p>""" if guide else '') + """
      </div>
    </div>
  </section>
"""
    parts = p.get('parts') or [(v[3], v[4]), (v[5], v[6])]
    body = '\n'.join((f'      <h2 id="about-h">{e(h)}</h2>' if i == 0 else f'      <h2 class="sp-vk__h2">{e(h)}</h2>') + '\n      <div class="sp-about">\n' + '\n'.join(f'        <p>{e(x)}</p>' for x in ps) + '\n      </div>' for i, (h, ps) in enumerate(parts))
    foot = footer.replace('<h2 id="close-h">Book a reading with Master Sai</h2>', f'<h2 id="close-h">{e(p.get("close") or "Talk to Master Sai about " + p["service"].lower())}</h2>')
    foot = foot.replace('https://wa.me/13474727853?text=Hello%20Master%20Sai%2C%20I%20would%20like%20to%20book%20a%20reading.', e(wa), 1)
    art = '' if not p.get('art') else f"""      <figure class="sp-art"{' style="aspect-ratio: 3 / 2"' if p.get('art_wide') else ' style="aspect-ratio: 1 / 1"' if p.get('art_square') else ''}><img src="assets/img/{p['art']}" alt="{e(p['art_alt'])}" fetchpriority="high"{f' style="object-position: {p["art_pos"]}"' if p.get('art_pos') else ''}></figure>"""
    return f"""{head_top}
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<meta property="og:type" content="{'article' if p.get('article') else 'website'}">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:image" content="https://psychicmastersai.com/{'assets/img/' + p['art'] if p.get('art') else 'share.jpg'}">
<meta property="og:url" content="https://psychicmastersai.com/{p['slug']}.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://psychicmastersai.com/{p['slug']}.html">{chr(10) + '<meta name="robots" content="noindex, follow">' if p.get('noindex') else ''}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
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
  .sp-hero--text .wrap {{ grid-template-columns: minmax(0, 860px); }}
  .sp-hero--text {{ padding-bottom: 8px; }} .sp-hero--text + .sp-vk {{ padding-top: 32px; }}
  .sp-hero h1 {{ font-size: clamp(38px, 5vw, 68px); line-height: 1.05; margin: 18px 0 20px; background: linear-gradient(180deg, #fff3cf 10%, #f2b632 95%); -webkit-background-clip: text; background-clip: text; color: transparent; }}
  .sp-hero .hero__lead {{ font-size: 18px; line-height: 1.65; color: var(--p-ink); max-width: 56ch; }}
  .sp-hero .btn-row {{ margin-top: 28px; display: flex; flex-wrap: wrap; gap: 14px; }}
  .sp-crumb {{ font-size: 13px; color: var(--p-muted); margin-bottom: 14px; }}
  .sp-crumb a {{ color: #f2b632; }}
  .sp-art {{ margin: 0 auto; width: min(100%, 560px); aspect-ratio: 4 / 5; border-radius: 22px; overflow: hidden; border: 1px solid rgb(217 164 65 / .45); box-shadow: 0 24px 60px rgb(0 0 0 / .55), 0 0 50px rgb(217 164 65 / .12); }}
  .sp-art img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .sp-about {{ max-width: 820px; }}
  .sp-about p {{ font-size: 17px; line-height: 1.8; color: var(--p-ink); margin: 0 0 18px; }}
  .sp-kw {{ font: 600 15px/1.6 var(--font-text); color: #f2b632; letter-spacing: .02em; max-width: 900px; margin: 0 0 22px; padding: 14px 18px; border-left: 3px solid #f2b632; background: rgb(217 164 65 / .07); border-radius: 0 10px 10px 0; }}
  .sp-vk h2 {{ max-width: 900px; margin-bottom: 20px; }}
  .sp-vk__h2 {{ margin-top: 40px; }}
  .sp-note {{ margin: 22px 0 0; font-size: 13px; color: var(--p-muted, #a89e88); }}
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
  .sp-guide {{ margin: 8px 0 0; font-size: 16px; }} .sp-guide a {{ color: #f2c45a; }}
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
  <section class="section sp-hero{'' if art else ' sp-hero--text'}" data-enter aria-labelledby="hero-h">
    <div class="wrap">
      <div>
        <p class="sp-crumb"><a href="/">Home</a> / {p.get('crumb', '<a href="/#about">Services</a>')} / {e(p['service'])}</p>
        <p class="eyebrow">{e(p.get('eyebrow', 'Brooklyn, New York, USA'))}</p>
        <h1 id="hero-h">{e(p['h1'])}</h1>
        <p class="hero__lead">{e(p['lead'])}</p>
        <div class="btn-row">
          <a class="btn btn--primary" href="{e(wa)}">Book on WhatsApp{ARROW}</a>
          <a class="btn btn--secondary" href="tel:+13474727853">Call +1 347-472-7853</a>
        </div>
      </div>
{art}
    </div>
  </section>

  <section class="section sp-vk" id="about" aria-labelledby="about-h">
    <div class="wrap">
      {'<p class="sp-kw">' + e(v[2]) + '</p>' if v[2] else ''}
{body}
      <div class="btn-row sp-cta"><a class="btn btn--primary" href="{e(wa)}">Talk to Master Sai on WhatsApp{ARROW}</a><a class="btn btn--secondary" href="tel:+13474727853">Call +1 347-472-7853</a></div>
      <p class="sp-note">Services are for spiritual guidance and personal insight. Results vary and no outcome is guaranteed.</p>
    </div>
  </section>

{faq_html}
  <section class="section" id="more" aria-labelledby="more-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">More help</p><h2 id="more-h">{e(p.get('more_h', 'Other services from Master Sai'))}</h2></div>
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
assert len({p["slug"] for p in PAGES}) == len(PAGES)
for p in PAGES:
    open(f'{root}/{p["slug"]}.html', 'w').write(page(p))
    print('wrote', p['slug'])

# ---------- city pages (tools/locations_content.py) ----------
from locations_content import L as LOCS, content as loc_content
BY = {q['slug']: q for q in PAGES}
POP = ['black-magic-removal', 'love-problem-solution', 'get-your-ex-love-back', 'evil-eye-removal', 'bad-luck-removal', 'psychic-reading', 'husband-wife-problems', 'spiritual-healing']
for i, x in enumerate(LOCS):
    rel = [BY[POP[(i + k) % len(POP)]] for k in range(6)]
    lp = dict(slug=x['slug'], service=f'Psychic in {x["city"]}', group='loc', related=rel,
              title=f'Psychic in {x["city"]}' + ('' if x['region'] == x['city'] else f', {x["region"]}') + ' | Psychic Master Sai',
              msg=f'Hello Master Sai, I am in {x["city"]} and would like a reading.',
              close=f'Book a reading from {x["city"]}', more_h=f'Popular services in {x["city"]}',
              eyebrow=f'Serving {x["city"]}' + ('' if x['region'] == x['city'] else f', {x["region"]}'),
              noindex=x['group'] != 'New York City area' and x['slug'] != 'psychic-in-new-jersey',
              crumb='Locations', area={"@type": "State" if x['group'] == 'USA states' or x['slug'] == 'psychic-in-new-jersey' else "Place" if x['slug'] == 'psychic-in-long-island' else "City", "name": x['city'] if x['region'] == x['city'] else f'{x["city"]}, {x["region"]}'})
    open(f'{root}/{x["slug"]}.html', 'w').write(page(lp, loc_content(x, i)))
    print('wrote', x['slug'])

# ---------- guidance articles (tools/faq_content.py) ----------
GUIDES = [dict(slug=a['slug'], service=a['h1']) for a in ARTICLES]
for a in ARTICLES:
    ap = dict(slug=a['slug'], service=a['h1'], group='guide', article=True, title=a['title'], desc=a['desc'], msg=a['msg'], parts=a['parts'],
              eyebrow='Guidance', crumb='<a href="/guidance.html">Guidance</a>', close='Talk to Master Sai today', more_h='Related help',
              related=[BY[a['service']]] + [g for g in GUIDES if g['slug'] != a['slug']])
    open(f'{root}/{a["slug"]}.html', 'w').write(page(ap, (a['h1'], a['lead'], '')))
    print('wrote', a['slug'])
gp = dict(slug='guidance', service='Guidance', group='guide', title='Guidance for Love, Evil Eye and Black Magic Worries | Psychic Master Sai',
          desc='Honest, simple guides from Psychic Master Sai: signs of evil eye, a partner who feels distant, black magic worries and how a WhatsApp reading works.',
          msg='Hello Master Sai, I read your guidance and would like to talk.', eyebrow='Guidance', crumb='Guidance', close='Talk to Master Sai today',
          more_h='Read a guide', related=GUIDES,
          parts=[('Help for the questions that keep you up at night', ['When you are worried about love, family or bad luck, it helps to understand what is happening before you act. These short guides answer the questions people ask Master Sai most often, in plain words.', 'If you would rather talk to someone, message Master Sai on WhatsApp at any time.'])])
open(f'{root}/guidance.html', 'w').write(page(gp, ('Guidance for hard times', 'Simple, honest answers to the worries people bring to Master Sai most often.', '')))
print('wrote guidance')

# ---------- prayers page (tools/prayers_content.py): Kali Mata first, then Hanuman ----------
from prayers_content import P as PRAYERS
def prayers_page():
    e = html.escape
    title = 'Spiritual Prayers for Protection | Kali Mata and Hanuman Prayers | Psychic Master Sai'
    desc = 'Kali Mata, Hanuman, Shiva, Rama and chakra healing prayers performed by Psychic Master Sai for protection from black magic, evil spirits and evil eye, and for peace, love and healing.'
    hdr = header.replace('href="/prayers.html">Prayers</a>', 'href="/prayers.html" aria-current="page">Prayers</a>')
    blocks = []
    for i, q in enumerate(PRAYERS):
        wa = WA + quote(f'Hello Master Sai, I would like to ask about the {q["name"]}.')
        best = ''.join(f'<li>{e(b)}</li>' for b in q['best'])
        paras = ''.join(f'<p>{e(t)}</p>' for t in q['text'])
        blocks.append(f"""  <section class="section pr-block{' pr-block--flip' if i % 2 else ''}" id="{q['id']}" aria-labelledby="{q['id']}-h">
    <div class="wrap pr-grid">
      <figure class="pr-art{' pr-art--wide' if q.get('wide') else ''}"><img src="assets/img/{q['art']}" alt="{e(q['name'])} artwork" style="object-position: {q['pos']}"{' fetchpriority="high"' if i == 0 else ' loading="lazy"'}></figure>
      <div class="pr-copy">
        <p class="pr-tag"><span>{i + 1:02d}</span>{e(q['tag'])}</p>
        <h2 id="{q['id']}-h">{e(q['name'])}</h2>
        {paras}
        <p class="pr-best__h">Pray for help with</p>
        <ul class="pr-best">{best}</ul>
        <div class="btn-row"><a class="btn btn--primary" href="{e(wa)}">Ask about this prayer{ARROW}</a><a class="btn btn--secondary" href="tel:+13474727853">Call +1 347-472-7853</a></div>
      </div>
    </div>
  </section>""")
    toc = ''.join(f'<a href="#{q["id"]}">{e(q["name"])}</a>' for q in PRAYERS)
    blocks = '\n'.join(blocks)
    return f"""{head_top}
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{fit(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://psychicmastersai.com/assets/img/pray-kali.jpg">
<meta property="og:url" content="https://psychicmastersai.com/prayers.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://psychicmastersai.com/prayers.html">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0a0908">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
{fonts_css}
{early}
{style}
<style>
  main > section {{ height: auto !important; min-height: 0 !important; }}
  .pr-hero {{ padding-top: calc(var(--padt, 96px) + 64px); padding-bottom: 16px; }}
  .pr-hero h1 {{ font-size: clamp(38px, 5vw, 64px); line-height: 1.05; margin: 18px 0 18px; max-width: 18ch; background: linear-gradient(180deg, #fff3cf 10%, #f2b632 95%); -webkit-background-clip: text; background-clip: text; color: transparent; }}
  .pr-hero .hero__lead {{ font-size: 18px; line-height: 1.65; color: var(--p-ink); max-width: 62ch; }}
  .sp-crumb {{ font-size: 13px; color: var(--p-muted); margin-bottom: 14px; }} .sp-crumb a {{ color: #f2b632; }}
  .pr-toc {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 26px; }}
  .pr-toc a {{ display: inline-flex; align-items: center; min-height: 44px; padding: 0 18px; border-radius: 999px; border: 1px solid rgb(217 164 65 / .4); color: #f2c45a; font-size: 15px; text-decoration: none; transition: background var(--dur) var(--ease), border-color var(--dur) var(--ease); }}
  .pr-toc a:hover {{ background: rgb(217 164 65 / .12); border-color: #f2b632; }}
  .pr-grid {{ display: grid !important; grid-template-columns: minmax(0, .85fr) minmax(0, 1.15fr); gap: 64px; align-items: center; }}
  .pr-block--flip .pr-art {{ order: 2; }}
  .pr-block--flip .pr-grid {{ grid-template-columns: minmax(0, 1.15fr) minmax(0, .85fr); }}
  .pr-art {{ margin: 0; aspect-ratio: 4 / 5; border-radius: 22px; overflow: hidden; border: 1px solid rgb(217 164 65 / .45); box-shadow: 0 24px 60px rgb(0 0 0 / .55), 0 0 50px rgb(217 164 65 / .12); }}
  .pr-art--wide {{ aspect-ratio: 3 / 2; }}
  .pr-art img {{ width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .6s var(--ease); }}
  .pr-art:hover img {{ transform: scale(1.03); }}
  .pr-tag {{ display: flex; align-items: center; gap: 12px; margin: 0 0 12px; font: 600 13px/1 var(--font-text); letter-spacing: .16em; text-transform: uppercase; color: #f2b632; }}
  .pr-tag span {{ display: grid; place-items: center; width: 40px; height: 40px; border-radius: 50%; border: 1px solid rgb(217 164 65 / .6); font-size: 13px; letter-spacing: 0; }}
  .pr-copy h2 {{ margin: 0 0 18px; }}
  .pr-copy > p:not(.pr-tag):not(.pr-best__h) {{ font-size: 17px; line-height: 1.75; color: var(--p-ink); margin: 0 0 16px; max-width: 62ch; }}
  .pr-best__h {{ margin: 22px 0 10px; font: 600 14px/1 var(--font-text); letter-spacing: .12em; text-transform: uppercase; color: #f0c46a; }}
  .pr-best {{ list-style: none; margin: 0 0 26px; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 8px 20px; }}
  .pr-best li {{ position: relative; padding-left: 24px; font-size: 15.5px; line-height: 1.5; color: var(--p-ink); }}
  .pr-best li::before {{ content: "✦"; position: absolute; left: 0; color: #f2b632; }}
  .pr-copy .btn-row {{ display: flex; flex-wrap: wrap; gap: 14px; align-items: center; }}
  .pr-note {{ font-size: 13px; color: var(--p-muted, #a89e88); max-width: 80ch; }}
  @media (max-width: 1023px) {{ .pr-grid, .pr-block--flip .pr-grid {{ grid-template-columns: minmax(0, 1fr); gap: 28px; }} .pr-block--flip .pr-art {{ order: 0; }} .pr-art {{ max-width: 520px; width: 100%; }} }}
  @media (max-width: 639px) {{ .pr-hero {{ padding-top: 96px; }} .pr-best {{ grid-template-columns: 1fr; }} .pr-copy .btn-row .btn {{ width: 100%; }} .pr-copy > p:not(.pr-tag):not(.pr-best__h) {{ font-size: 16px; }} }}
</style>
</head>
<body>
{hdr}

<main id="top">
  <section class="section pr-hero" data-enter aria-labelledby="hero-h">
    <div class="wrap">
      <p class="sp-crumb"><a href="/">Home</a> / Prayers</p>
      <p class="eyebrow">Protection and peace</p>
      <h1 id="hero-h">Spiritual prayers by Psychic Master Sai</h1>
      <p class="hero__lead">Prayer is at the heart of Master Sai's work. He performs these prayers on your behalf, with your name and details, and shows you simple prayers to continue at home. The Kali Mata and Hanuman prayers are the ones clients ask for most, for protection from black magic, evil spirits and the evil eye.</p>
      <nav class="pr-toc" aria-label="Prayers on this page">{toc}</nav>
    </div>
  </section>
{blocks}
  <section class="section" aria-label="Note">
    <div class="wrap"><p class="pr-note">Prayers are offered for spiritual support and personal peace. Results vary and no outcome is guaranteed. Prayers do not replace medical, legal or financial advice. See also <a href="/puja-prayers.html">spiritual prayers and rituals</a>.</p></div>
  </section>
</main>

{footer.replace('<h2 id="close-h">Book a reading with Master Sai</h2>', '<h2 id="close-h">Ask Master Sai to pray for you</h2>')}

{floats}

{scripts}
</body>
</html>
"""
open(f'{root}/prayers.html', 'w').write(prayers_page())
print('wrote prayers')

# ---------- reviews page: real reviews only (tools/reviews_content.py) and a form that emails Master Sai ----------
from reviews_content import REVIEWS
def reviews_page():
    e = html.escape
    title = 'Client Reviews | Psychic Master Sai, Brooklyn New York'
    desc = 'Read reviews from clients of Psychic Master Sai and share your own experience of a reading or spiritual healing.'
    star = lambda n: '<span class="rv-stars" aria-label="%d out of 5 stars">%s</span>' % (n, '★' * n + '<span class="rv-off">' + '★' * (5 - n) + '</span>')
    if REVIEWS:
        cards = '\n'.join(f'''        <li class="rv-card">{star(r['stars'])}<blockquote>{e(r['text'])}</blockquote>
          <p class="rv-who"><b>{e(r['name'])}</b>{', ' + e(r['place']) if r.get('place') else ''}<span>{e(r.get('service', ''))}{' · ' + e(r['date']) if r.get('date') else ''}</span></p></li>''' for r in REVIEWS)
        listing = f'      <ul class="rv-list">\n{cards}\n      </ul>'
    else:
        listing = '''      <div class="rv-empty">
        <p class="rv-empty__mark" aria-hidden="true">★★★★★</p>
        <p>Client reviews will be shown here soon. Every review on this page comes from a real client and is published only with their permission.</p>
        <a class="btn btn--primary" href="#write">Be the first to write a review</a>
      </div>'''
    svc_menu = src[src.index('<div class="svc-menu">'):src.index('<div class="svc-menu svc-menu--loc">')]
    groups = re.findall(r'<div class="svc-col"><p class="svc-col__h">(.*?)</p>(.*?)</div>', svc_menu)
    opts = ''.join(f'<optgroup label="{h}">' + ''.join(f'<option>{n}</option>' for n in re.findall(r'>([^<]+)</a>', links)) + '</optgroup>' for h, links in groups)
    stars_in = ''.join(f'<input type="radio" id="r-{n}" name="rating" value="{n} out of 5" required aria-describedby="r-err"><label for="r-{n}" title="{n} out of 5"><span class="sr-only">{n} out of 5 stars</span>★</label>' for n in range(5, 0, -1))
    wa = WA + quote('Hello Master Sai, here is my review of my reading: ')
    hdr = header.replace('href="/reviews.html">Reviews</a>', 'href="/reviews.html" aria-current="page">Reviews</a>')
    return f"""{head_top}
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://psychicmastersai.com/share.jpg">
<meta property="og:url" content="https://psychicmastersai.com/reviews.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://psychicmastersai.com/reviews.html">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0a0908">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
{fonts_css}
{early}
{style}
<style>
  main > section {{ height: auto !important; min-height: 0 !important; }}
  .rv-hero {{ padding-top: calc(var(--padt, 96px) + 64px); padding-bottom: 24px; }}
  .rv-hero h1 {{ font-size: clamp(38px, 5vw, 64px); line-height: 1.05; margin: 18px 0 18px; background: linear-gradient(180deg, #fff3cf 10%, #f2b632 95%); -webkit-background-clip: text; background-clip: text; color: transparent; }}
  .rv-hero .hero__lead {{ font-size: 18px; line-height: 1.65; color: var(--p-ink); max-width: 60ch; }}
  .sp-crumb {{ font-size: 13px; color: var(--p-muted); margin-bottom: 14px; }} .sp-crumb a {{ color: #f2b632; }}
  .rv-empty {{ display: grid; justify-items: center; gap: 16px; text-align: center; max-width: 640px; margin: 0 auto; padding: 44px 28px; border: 1px solid rgb(217 164 65 / .35); border-radius: 20px; background: rgb(217 164 65 / .05); }}
  .rv-empty p {{ font-size: 17px; line-height: 1.7; color: var(--p-ink); margin: 0; }}
  .rv-empty .rv-empty__mark {{ font-size: 28px; letter-spacing: .2em; color: #f2b632; }}
  .rv-list {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; list-style: none; padding: 0; margin: 0; }}
  .rv-card {{ display: grid; gap: 14px; align-content: start; padding: 26px; border: 1px solid rgb(217 164 65 / .3); border-radius: 18px; background: #12100c; }}
  .rv-stars {{ color: #f2b632; font-size: 20px; letter-spacing: .12em; }} .rv-off {{ color: rgb(217 164 65 / .25); }}
  .rv-card blockquote {{ margin: 0; font-size: 16px; line-height: 1.7; color: var(--p-ink); }}
  .rv-who {{ margin: 0; display: grid; gap: 2px; font-size: 15px; color: var(--p-ink); }} .rv-who span {{ font-size: 13px; color: var(--p-muted); }}
  .wrap.rv-write {{ display: grid !important; grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); gap: 56px; align-items: start; }}
  .rv-form {{ display: grid !important; grid-template-columns: 1fr !important; gap: 18px; }}
  .rv-form > * {{ grid-column: 1 / -1 !important; }}
  fieldset.rv-field {{ border: 0; padding: 0; margin: 0; min-width: 0; }}
  .rv-write .side p {{ font-size: 17px; line-height: 1.7; color: var(--p-ink); margin: 0 0 14px; }}
  .rv-other {{ display: flex; flex-wrap: wrap; gap: 12px; margin-top: 22px; }}
  .rv-rate {{ display: flex; flex-direction: row-reverse; justify-content: flex-end; gap: 4px; border: 0; padding: 0; margin: 0; }}
  .rv-rate input {{ position: absolute; opacity: 0; width: 1px; height: 1px; }}
  .rv-rate label {{ font-size: 40px; line-height: 1; padding: 2px 4px; color: rgb(217 164 65 / .3); cursor: pointer; transition: color var(--dur) var(--ease), transform var(--dur) var(--ease); }}
  .rv-rate label:hover, .rv-rate label:hover ~ label, .rv-rate input:checked ~ label {{ color: #f2b632; }}
  .rv-rate label:hover {{ transform: scale(1.1); }}
  .rv-rate input:focus-visible + label {{ outline: 2px solid #f2b632; outline-offset: 2px; border-radius: 6px; }}
  .rv-legend {{ font-size: 15px; font-weight: 500; margin-bottom: 6px; }}
  .rv-consent {{ display: flex; gap: 10px; align-items: flex-start; font-size: 14px; line-height: 1.5; color: var(--p-ink); }}
  .rv-consent input {{ width: 20px; height: 20px; margin-top: 2px; flex: none; accent-color: #f2b632; }}
  .rv-hp {{ position: absolute; left: -9999px; }}
  .sr-only {{ position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }}
  @media (max-width: 1023px) {{ .rv-list {{ grid-template-columns: repeat(2, 1fr); }} .wrap.rv-write {{ grid-template-columns: minmax(0, 1fr) !important; gap: 32px; }} }}
  @media (max-width: 639px) {{ .rv-hero {{ padding-top: 96px; }} .rv-list {{ grid-template-columns: 1fr; }} .rv-other .btn, .rv-form .btn--primary {{ width: 100%; }} }}
</style>
</head>
<body>
{hdr}

<main id="top">
  <section class="section rv-hero" data-enter aria-labelledby="hero-h">
    <div class="wrap">
      <p class="sp-crumb"><a href="/">Home</a> / Client reviews</p>
      <p class="eyebrow">Brooklyn, New York, USA</p>
      <h1 id="hero-h">Client reviews</h1>
      <p class="hero__lead">Read what clients say about their readings and spiritual healing with Psychic Master Sai, and share your own experience. Your feedback helps others find the guidance they need.</p>
    </div>
  </section>

  <section class="section" id="reviews" aria-label="Reviews from clients">
    <div class="wrap">
{listing}
    </div>
  </section>

  <section class="section" id="write" aria-labelledby="write-h">
    <div class="wrap rv-write">
      <div class="side">
        <div class="section-head"><p class="eyebrow">Share your experience</p><h2 id="write-h">Write a review</h2></div>
        <p>Had a reading, healing or consultation with Master Sai? Tell other people how it went. It takes about two minutes.</p>
        <p>Your review goes straight to Master Sai. Only your first name, your city and your words may be shown, never your email or phone number.</p>
        <p class="t-small muted">Prefer another way? Send your review by email or WhatsApp instead.</p>
        <div class="rv-other">
          <a class="btn btn--secondary" href="#write" data-mail data-subject="My review for Psychic Master Sai">Email your review</a>
          <a class="btn btn--wa-solid" href="{e(wa)}">Send on WhatsApp</a>
        </div>
      </div>
      <form class="form rv-form" id="review-form" action="#" method="post" data-mailto-form
            data-endpoint=""
            data-sent="Thank you! Your review has been sent to Master Sai."
            data-failed="Your review could not be sent. Please try again, or use email or WhatsApp."
            data-fix="Please fill in the highlighted fields." novalidate>
        <input type="hidden" name="_subject" value="New review from psychicmastersai.com">
        <input type="hidden" name="_template" value="table">
        <input type="text" name="_honey" class="rv-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <fieldset class="field rv-field"><legend class="rv-legend">Your rating</legend>
          <div class="rv-rate">{stars_in}</div>
          <p class="field__error" id="r-err" hidden>Choose from 1 to 5 stars.</p></fieldset>
        <div class="field"><label for="rv-name">First name</label>
          <input id="rv-name" name="name" type="text" autocomplete="given-name" required aria-describedby="rv-name-err">
          <p class="field__error" id="rv-name-err" hidden>Write your first name.</p></div>
        <div class="field"><label for="rv-place">City and country (optional)</label>
          <input id="rv-place" name="city" type="text" autocomplete="address-level2" placeholder="e.g. Toronto, Canada"></div>
        <div class="field"><label for="rv-service">Service you had</label>
          <select id="rv-service" name="service"><option value="">Choose a service</option>{opts}</select></div>
        <div class="field"><label for="rv-text">Your review</label>
          <textarea id="rv-text" name="review" rows="5" minlength="20" required aria-describedby="rv-text-err"></textarea>
          <p class="field__error" id="rv-text-err" hidden>Write a few sentences about your experience (at least 20 letters).</p></div>
        <div class="field"><label for="rv-email">Email (optional, never shown)</label>
          <input id="rv-email" name="email" type="email" autocomplete="email" aria-describedby="rv-email-err">
          <p class="field__error" id="rv-email-err" hidden>Write a full email address, or leave it empty.</p></div>
        <div class="field"><label class="rv-consent"><input id="rv-ok" name="consent" type="checkbox" value="Yes, may be published" required aria-describedby="rv-ok-err">I agree that my first name, city and review may be shown on this website.</label>
          <p class="field__error" id="rv-ok-err" hidden>Tick the box so Master Sai may show your review.</p></div>
        <div class="btn-row"><button class="btn btn--primary" type="submit">Send my review</button></div>
        <p class="form__status" role="status" data-form-status></p>
      </form>
    </div>
  </section>
</main>

{footer}

{floats}

{scripts}
</body>
</html>
"""
open(f'{root}/reviews.html', 'w').write(reviews_page())
print('wrote reviews')

# ---------- 404 page (GitHub Pages serves it for any missing address; <base> keeps its links working) ----------
def not_found():
    return f"""{head_top}
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<base href="/">
<title>Page not found | Psychic Master Sai</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0a0908">
{fonts_css}
{early}
{style}
<style>
  main > section {{ height: auto !important; min-height: 0 !important; }}
  .nf {{ padding-top: calc(var(--padt, 96px) + 80px); padding-bottom: 80px; text-align: center; }}
  .nf .wrap {{ display: grid !important; justify-items: center; gap: 18px; }}
  .nf h1 {{ font-size: clamp(36px, 5vw, 60px); margin: 0; background: linear-gradient(180deg, #fff3cf 10%, #f2b632 95%); -webkit-background-clip: text; background-clip: text; color: transparent; }}
  .nf p {{ font-size: 18px; color: var(--p-ink); max-width: 46ch; margin: 0; }}
  .nf .btn-row {{ justify-content: center; }}
</style>
</head>
<body>
{header}
<main id="top">
  <section class="section nf" aria-labelledby="hero-h">
    <div class="wrap">
      <p class="eyebrow">Page not found</p>
      <h1 id="hero-h">This page could not be found</h1>
      <p>The page may have moved. Choose a service from the menu, or go back to the home page.</p>
      <div class="btn-row"><a class="btn btn--primary" href="/">Go to the home page</a><a class="btn btn--wa-solid" href="{WA}{quote('Hello Master Sai, I would like to book a reading.')}">Chat on WhatsApp</a></div>
    </div>
  </section>
</main>
{footer}
{floats}
{scripts}
</body>
</html>
"""
open(f'{root}/404.html', 'w').write(not_found())
print('wrote 404')

# ---------- sitemap: every page except noindex ones ----------
import glob, datetime
today = datetime.date.today().isoformat()
urls = ['https://psychicmastersai.com/'] + [f'https://psychicmastersai.com/{f.rsplit("/", 1)[-1]}' for f in sorted(glob.glob(f'{root}/*.html'))
        if not f.endswith(('/index.html', '/404.html')) and 'name="robots" content="noindex' not in open(f).read()]
open(f'{root}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
print('sitemap', len(urls))
