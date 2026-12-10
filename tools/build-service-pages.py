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
PAGES = [
 dict(slug='kundli-matching', service='Kundli matching', img='chart.jpg', alt='Brass oil lamps burning at an evening puja', pos='60% 50%',
  title='Kundli Matching for Marriage | Vedic Astrologer Vasudev',
  desc='Kundli matching by Vedic astrologer Vasudev: Ashtakoota gun milan out of 36, Manglik check, Nadi and Bhakoot dosha and both seventh houses. Online worldwide or in New York.',
  h1='Kundli matching for marriage',
  lead='Vasudev compares both birth charts by the Ashtakoota system, then reads the seventh houses, Manglik status and dashas, for couples and families in any country.',
  covers_h='What the match covers', covers_p='The 36-point score is the start. The full charts decide the advice.',
  covers=[('Gun milan out of 36','The eight kootas, from Varna and Tara to Gana, Bhakoot and Nadi, scored for both of you.'),
          ('Manglik check','Mangal dosha in both charts, and whether it is cancelled by the other chart.'),
          ('Nadi and Bhakoot dosha','What each one means for health, children and money, and when the classical rules cancel it.'),
          ('Both seventh houses','The house of marriage, its lord, Venus and Jupiter: the nature of the bond beyond the score.'),
          ('Dasha timing','The planetary periods both of you are entering, and when they support the wedding.'),
          ('Remedies if needed','A mantra, a puja or a fast, only where the charts call for one.')],
  side_img='remedies.jpg', side_alt='A rudraksha mala of 108 beads for mantra japa',
  steps=[('Send both birth details','Names, dates, exact times and towns of birth for the bride and groom.'),
         ('Both charts are cast','Vasudev draws up both kundlis and the navamsa, and scores the kootas.'),
         ('Your consultation','On WhatsApp video, by phone, or in person in New York, with the family if you wish.')],
  faq=[('Is 18 points enough','By tradition, 18 of 36 is the minimum, but a strong seventh house can matter more than a few points, so both charts are read in full.'),
       ('Matching without a birth time','The score comes from the Moon nakshatra, which a date usually fixes, but the Manglik check needs the ascendant, so the time matters.'),
       ('Matching for a love marriage','The match shows where the two charts support each other and where a remedy helps, so many couples ask for it before the wedding.')]),
 dict(slug='marriage-timing', service='Marriage timing', img='ch-aarti.jpg', alt='A priest raising the lamp at the evening Ganga aarti on Assi Ghat, Varanasi', pos='78% 50%',
  title='Marriage Timing by Birth Chart | Vedic Astrologer Vasudev',
  desc='When will I get married? Vedic astrologer Vasudev reads your seventh house, dashas and Jupiter and Saturn transits for marriage timing, delays and wedding dates. Online worldwide.',
  h1='Marriage timing by your birth chart',
  lead='Vasudev reads your seventh house, running dasha and the transits of Jupiter and Saturn, to show when marriage is likely and what is causing a delay.',
  covers_h='What the reading covers', covers_p='Timing comes from your own chart, never from a general prediction.',
  covers=[('The seventh house','The house of marriage, its lord and the planets in it, read in the birth chart and the navamsa.'),
          ('Venus and Jupiter','The two planets of partnership: their strength shows the kind of marriage and its season.'),
          ('Dasha and antardasha','The planetary periods that bring marriage, with the months when they are strongest.'),
          ('Jupiter and Saturn transits','When both pass over your seventh house or its lord, the classical sign of a wedding year.'),
          ('Causes of delay','Saturn, Rahu, Mangal dosha or a weak seventh lord, and what each one asks of you.'),
          ('Wedding muhurat','Once the year is clear, auspicious dates for the engagement and the wedding.')],
  side_img='trad-3.jpg', side_alt='A clay diya burning in the dark',
  steps=[('Send your birth details','Your date, exact time and town of birth, by WhatsApp or the form.'),
         ('The periods are worked out','Vasudev studies your dashas and the transits for the next few years.'),
         ('Your consultation','The likely years, any cause of delay and simple remedies, on video, phone or in person.')],
  faq=[('Why marriage is delayed','Most delays come from Saturn, Rahu or Mars aspecting the seventh house, or from a dasha that does not touch marriage yet.'),
       ('Remedies for a delay','Mantras, fasts on the day of the planet concerned and charity come first; a gemstone only if your chart supports it.'),
       ('After the timing is known','Vasudev can match your kundli with a proposal and pick a muhurat for the engagement and the wedding.')]),
 dict(slug='vastu', service='Vastu for home and office', img='trad-3.jpg', alt='A clay diya burning in the dark', pos='50% 50%',
  title='Vastu Consultation for Home and Office | Vasudev, Online Worldwide',
  desc='Vastu Shastra consultation by Vasudev for your home, apartment or office: entrance, kitchen, bedroom and puja room directions, with corrections that need no demolition. Online worldwide.',
  h1='Vastu for your home and office',
  lead='Send your floor plan with north marked, and Vasudev reviews each room by Vastu Shastra, with changes you can make without breaking a single wall.',
  covers_h='What the consultation covers', covers_p='Each direction has its own deity and element, and each room has its best place.',
  covers=[('The main entrance','The door that brings energy into the house, and the best facing for your family.'),
          ('Kitchen in the southeast','The corner of Agni, the fire element, and what to do when the stove sits elsewhere.'),
          ('Bedroom in the southwest','The direction of stability for the head of the house, and where the bed should face.'),
          ('Puja room in the northeast','Ishanya, the most sacred corner, kept light, open and clean.'),
          ('Office and desk','The seat, the desk and the cash box, facing north or east for work and money.'),
          ('Corrections without demolition','Placement, colours, mirrors and small changes that suit rented homes too.')],
  side_img='chart.jpg', side_alt='Brass oil lamps burning at an evening puja',
  steps=[('Send the floor plan','A plan or a hand sketch with north marked, and a few photographs of each room.'),
         ('Vasudev studies each direction','Every room is checked against its zone, with your birth chart if you share it.'),
         ('Your consultation','On a WhatsApp video call or in person, with a written list of the changes.')],
  faq=[('Vastu for a rented apartment','Most corrections are about placement and colour, so they work without changes to the building.'),
       ('A Vastu review from abroad','A floor plan with north marked and a video call are enough for a full review in any country.'),
       ('Before buying a house','Send the plan before you sign, and Vasudev checks the entrance, the slope and the main rooms first.')]),
]
def page(p):
    msg = f'Namaste Vasudev ji, I would like to book: {p["service"]}.'
    wa = WA + quote(msg)
    others = ''.join(f'<li><a href="/{q["slug"]}.html">{q["service"]}</a></li>' for q in PAGES if q is not p)
    ld = [{"@context":"https://schema.org","@type":"Service","name":p['service'],"serviceType":p['service'],"description":p['desc'],
           "url":f"https://psychicvasu.com/{p['slug']}.html","areaServed":"Worldwide",
           "provider":{"@type":"ProfessionalService","name":"Vasudev, Vedic Astrologer","url":"https://psychicvasu.com/","telephone":"+1-929-322-7124",
                       "address":{"@type":"PostalAddress","streetAddress":"Queens","addressLocality":"Queens","addressRegion":"NY","postalCode":"","addressCountry":"US"}}},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Vasudev","item":"https://psychicvasu.com/"},
            {"@type":"ListItem","position":2,"name":p['service'],"item":f"https://psychicvasu.com/{p['slug']}.html"}]}]
    e = html.escape
    rows = '\n'.join(f'          <li><span class="rows__name">{e(a)}</span><p>{e(b)}</p></li>' for a, b in p['covers'])
    half = len(p['covers']) // 2
    rows_a = '\n'.join(rows.split('\n')[:half]); rows_b = '\n'.join(rows.split('\n')[half:])
    steps = '\n'.join(f'          <li><span class="rows__name">{e(a)}</span><p>{e(b)}</p></li>' for a, b in p['steps'])
    faq = '\n'.join(f'          <div class="faq__item"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in p['faq'])
    foot = footer.replace('<h2 id="close-h">Book a reading with Vasudev</h2>', f'<h2 id="close-h">Book {e(p["service"].lower() if p["slug"]!="vastu" else "a Vastu consultation")} with Vasudev</h2>') \
                 .replace('<a class="btn btn--primary btn--xl btn--wide" href="/#book">Book a reading', f'<a class="btn btn--primary btn--xl btn--wide" href="{e(wa)}">Book on WhatsApp') \
                 
    return f'''{head_top}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:image" content="https://psychicvasu.com/share.jpg">
<meta property="og:url" content="https://psychicvasu.com/{p['slug']}.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://psychicvasu.com/{p['slug']}.html">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#140d08">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
{fonts_css}
{early}
{style}
<style>@media (min-width:1024px){{.hero--photo::before{{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;background:linear-gradient(90deg,rgb(14 9 6 / .85) 0%,rgb(14 9 6 / .55) 40%,transparent 68%)}}.hero--photo .wrap{{position:relative;z-index:2}}}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
{header}

<main id="top">
  <section class="hero hero--photo" data-enter data-calm="left" data-box="none" data-tone="dark" aria-labelledby="hero-h">
    <img class="hero__bg" src="assets/img/{p['img']}" alt="{e(p['alt'])}" style="--ly-pos: {p['pos']}; --ly-pos-phone: {p['pos']}" fetchpriority="high">
    <div class="wrap"><div class="hero-text">
      <div class="hero__text">
        <p class="eyebrow">Vedic astrology with Vasudev</p>
        <h1 id="hero-h">{e(p['h1'])}</h1>
        <p class="hero__lead">{e(p['lead'])}</p>
        <div class="btn-row">
          <a class="btn btn--primary" href="{e(wa)}">Book on WhatsApp{ARROW}</a>
          <a class="btn btn--secondary" href="/#services">See all 16 services</a>
        </div>
      </div>
    </div></div>
  </section>

  <section class="section" id="covers" aria-labelledby="covers-h">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">The reading</p>
        <h2 id="covers-h">{e(p['covers_h'])}</h2>
        <p>{e(p['covers_p'])}</p>
      </div>
      <div class="grid grid--top">
        <ul class="rows services card span-4">
{rows_a}
        </ul>
        <ul class="rows services card span-4">
{rows_b}
        </ul>
        <div class="span-4 svc-side">
          <div class="split-photo"><img src="assets/img/{p['side_img']}" alt="{e(p['side_alt'])}" loading="lazy"></div>
          <a class="btn btn--primary svc-cta" href="{e(wa)}">Book on WhatsApp{ARROW}</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="process" aria-labelledby="process-h">
    <div class="wrap grid grid--top">
      <div class="span-6">
        <div class="section-head">
          <p class="eyebrow">The process</p>
          <h2 id="process-h">How it works</h2>
        </div>
        <ol class="rows steps">
{steps}
        </ol>
      </div>
      <div class="span-5 start-8">
        <div class="section-head"><p class="eyebrow">Before you book</p>
        <h2 id="faq-h">Common questions</h2></div>
        <div class="faq card">
{faq}
        </div>
      </div>
    </div>
  </section>
</main>

{foot}

{floats}

{scripts}
</body>
</html>
'''
for p in PAGES:
    open(f'{root}/{p["slug"]}.html', 'w').write(page(p))
    print('wrote', p['slug'])
