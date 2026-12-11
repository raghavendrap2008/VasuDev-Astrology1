# City pages ("Psychic in <city>"). Honest wording: Vasudev works from Queens, NY; clients elsewhere
# are served by phone and WhatsApp video. Never claim an office in a city.
# Each entry: slug, city, short (menu label), region, group, near (can visit Queens in person),
# areas (well-known neighbourhoods or towns), time (how timing works for that place).

GROUPS = ['New York City area', 'Across the USA', 'Canada & UK']

L = [
  dict(slug='psychic-in-queens', city='Queens', region='New York', group=GROUPS[0], near=True,
       areas='Jamaica, Flushing, Astoria, Jackson Heights and Ozone Park',
       time='Queens is home base, so in-person sessions are the easiest to arrange.'),
  dict(slug='psychic-in-brooklyn', city='Brooklyn', region='New York', group=GROUPS[0], near=True,
       areas='Flatbush, Bay Ridge, Bensonhurst, Canarsie and Williamsburg',
       time='Brooklyn is a short trip from Queens, so you can choose an in-person visit or a call.'),
  dict(slug='psychic-in-manhattan', city='Manhattan', region='New York', group=GROUPS[0], near=True,
       areas='Harlem, Midtown, Washington Heights, the Upper West Side and the Lower East Side',
       time='Busy Manhattan schedules often suit a WhatsApp video call at lunch or after work.'),
  dict(slug='psychic-in-the-bronx', city='The Bronx', short='The Bronx', region='New York', group=GROUPS[0], near=True,
       areas='Fordham, Parkchester, Riverdale, Soundview and Pelham Bay',
       time='You can visit Queens for an in-person session or speak from home by phone.'),
  dict(slug='psychic-in-staten-island', city='Staten Island', region='New York', group=GROUPS[0], near=True,
       areas='St. George, New Dorp, Great Kills and Tottenville',
       time='Many Staten Island clients prefer a phone or video session to save the trip.'),
  dict(slug='psychic-in-long-island', city='Long Island', region='New York', group=GROUPS[0], near=True,
       areas='Hicksville, Hempstead, Valley Stream, Levittown and Huntington',
       time='Long Island is close to Queens, so an in-person visit is easy to plan.'),
  dict(slug='psychic-in-new-jersey', city='New Jersey', region='New Jersey', group=GROUPS[0], near=True,
       areas='Jersey City, Newark, Edison, Iselin and Paterson',
       time='New Jersey clients can come to Queens by appointment or talk on WhatsApp video.'),
  dict(slug='psychic-in-los-angeles', city='Los Angeles', region='California', group=GROUPS[1], near=False,
       areas='Hollywood, Pasadena, Glendale, Long Beach and the San Fernando Valley',
       time='Los Angeles is three hours behind New York, so tell Vasudev your local time when you book.'),
  dict(slug='psychic-in-chicago', city='Chicago', region='Illinois', group=GROUPS[1], near=False,
       areas='the Loop, Devon Avenue, Evanston, Schaumburg and Naperville',
       time='Chicago is one hour behind New York, which makes evening calls easy to arrange.'),
  dict(slug='psychic-in-houston', city='Houston', region='Texas', group=GROUPS[1], near=False,
       areas='Sugar Land, Katy, Pearland, The Woodlands and the Galleria area',
       time='Houston is one hour behind New York; sessions are booked in your local time.'),
  dict(slug='psychic-in-dallas', city='Dallas', region='Texas', group=GROUPS[1], near=False,
       areas='Irving, Plano, Frisco, Garland and Fort Worth',
       time='Dallas is one hour behind New York; just mention your time zone when you message.'),
  dict(slug='psychic-in-atlanta', city='Atlanta', region='Georgia', group=GROUPS[1], near=False,
       areas='Decatur, Marietta, Alpharetta, Duluth and Sandy Springs',
       time='Atlanta shares New York time, so booking a call is simple.'),
  dict(slug='psychic-in-miami', city='Miami', region='Florida', group=GROUPS[1], near=False,
       areas='Miami Beach, Hialeah, Kendall, Hollywood and Fort Lauderdale',
       time='Miami shares New York time, so you can book a same-day call when a slot is free.'),
  dict(slug='psychic-in-philadelphia', city='Philadelphia', region='Pennsylvania', group=GROUPS[1], near=False,
       areas='Center City, Northeast Philadelphia, Upper Darby, King of Prussia and Cherry Hill',
       time='Philadelphia shares New York time and is close enough to visit Queens if you prefer to meet.'),
  dict(slug='psychic-in-toronto', city='Toronto', region='Ontario, Canada', group=GROUPS[2], near=False,
       areas='Brampton, Mississauga, Scarborough, Markham and Etobicoke',
       time='Toronto shares New York time, and a WhatsApp video call costs you nothing extra.'),
  dict(slug='psychic-in-london', city='London', region='United Kingdom', group=GROUPS[2], near=False,
       areas='Southall, Wembley, Ilford, Harrow and Croydon',
       time='London is usually five hours ahead of New York, so many UK clients book an evening call.'),
]
for x in L:
    x.setdefault('short', x['city'])


def content(x, i):
    """The (h1, lead, keyword line, heading A, [A1, A2], heading B, [B1, B2]) tuple a service page uses."""
    c = x['city']
    how = (f'Meet him in person in Queens by appointment, or talk by phone or WhatsApp video from anywhere in {c}.'
           if x['near'] else
           f'Sessions are by phone and WhatsApp video, so you can talk to him from home anywhere in {c}.')
    h1 = f'Psychic reader and spiritual healer in {c}'
    lead = (f'Psychic Vasudev helps people in {c} with love, marriage, black magic, evil eye, bad luck and career problems. '
            f'{how}')
    kw = f'Psychic in {c} · Black magic removal in {c} · Love problem solution in {c} · Spiritual healer {c}'
    intros = [
        f'If you live in {c} and something in your life feels stuck, Vasudev can help you understand why. '
        f'He has guided clients from {x["areas"]} through broken relationships, family trouble, money worries '
        f'and the heavy feeling that negative energy is working against them.',
        f'People across {c}, from {x["areas"]}, reach out to Vasudev when ordinary advice has not helped. '
        f'Some come with a relationship that is falling apart; others feel blocked by bad luck, an evil eye '
        f'or something they cannot explain.',
        f'From {x["areas"]}, clients in {c} turn to Vasudev for honest, private guidance. Whether the problem '
        f'is love, marriage, work or a feeling that someone has wished you harm, he listens first and then '
        f'tells you clearly what he sees.',
    ]
    A = [intros[i % 3],
         f'He has more than 30 years of experience as a psychic reader and spiritual healer. Every reading is '
         f'personal: he looks at your situation, explains the root cause and suggests remedies and healing you '
         f'can follow at your own pace.']
    B = [f'{how} {x["time"]}',
         'Everything you share stays private. Message on WhatsApp or call +1 929-322-7124, tell Vasudev a little '
         'about what is troubling you, and he will suggest the right reading or healing for you.']
    hA = [f'Trusted psychic guidance for {c}', f'Help for people in {c} who feel stuck', f'A psychic {c} can talk to'][i % 3]
    hB = f'How sessions work in {c}'
    return (h1, lead, kw, hA, A, hB, B)
