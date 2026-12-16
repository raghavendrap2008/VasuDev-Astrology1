# City pages ("Psychic in <city>"). Honest wording: Master Sai works from Brooklyn, NY; clients elsewhere
# are served by phone and WhatsApp video. Never claim an office in a city.
# Each entry: slug, city, short (menu label), region, group, near (can visit Brooklyn in person),
# areas (well-known neighbourhoods or towns), time (how timing works for that place).

GROUPS = ['USA states', 'New York City area', 'Major US cities', 'Canada & UK']

L = [
  dict(slug='psychic-in-queens', city='Queens', region='New York', group=GROUPS[1], near=True,
       areas='Jamaica, Flushing, Astoria, Jackson Heights and Ozone Park',
       time='Queens is a short trip from Brooklyn, so you can choose an in-person visit or a call.'),
  dict(slug='psychic-in-brooklyn', city='Brooklyn', region='New York', group=GROUPS[1], near=True,
       areas='Flatbush, Bay Ridge, Bensonhurst, Canarsie and Williamsburg',
       time='Brooklyn is home base, so in-person sessions are the easiest to arrange.'),
  dict(slug='psychic-in-manhattan', city='Manhattan', region='New York', group=GROUPS[1], near=True,
       areas='Harlem, Midtown, Washington Heights, the Upper West Side and the Lower East Side',
       time='Busy Manhattan schedules often suit a WhatsApp video call at lunch or after work.'),
  dict(slug='psychic-in-the-bronx', city='The Bronx', short='The Bronx', region='New York', group=GROUPS[1], near=True,
       areas='Fordham, Parkchester, Riverdale, Soundview and Pelham Bay',
       time='You can visit Brooklyn for an in-person session or speak from home by phone.'),
  dict(slug='psychic-in-staten-island', city='Staten Island', region='New York', group=GROUPS[1], near=True,
       areas='St. George, New Dorp, Great Kills and Tottenville',
       time='Many Staten Island clients prefer a phone or video session to save the trip.'),
  dict(slug='psychic-in-long-island', city='Long Island', region='New York', group=GROUPS[1], near=True,
       areas='Hicksville, Hempstead, Valley Stream, Levittown and Huntington',
       time='Long Island is close to Brooklyn, so an in-person visit is easy to plan.'),
  dict(slug='psychic-in-new-jersey', city='New Jersey', region='New Jersey', group=GROUPS[1], near=True,
       areas='Jersey City, Newark, Edison, Iselin and Paterson',
       time='New Jersey clients can come to Brooklyn by appointment or talk on WhatsApp video.'),
  dict(slug='psychic-in-los-angeles', city='Los Angeles', region='California', group=GROUPS[2], near=False,
       areas='Hollywood, Pasadena, Glendale, Long Beach and the San Fernando Valley',
       time='Los Angeles is three hours behind New York, so tell Master Sai your local time when you book.'),
  dict(slug='psychic-in-chicago', city='Chicago', region='Illinois', group=GROUPS[2], near=False,
       areas='the Loop, Devon Avenue, Evanston, Schaumburg and Naperville',
       time='Chicago is one hour behind New York, which makes evening calls easy to arrange.'),
  dict(slug='psychic-in-houston', city='Houston', region='Texas', group=GROUPS[2], near=False,
       areas='Sugar Land, Katy, Pearland, The Woodlands and the Galleria area',
       time='Houston is one hour behind New York; sessions are booked in your local time.'),
  dict(slug='psychic-in-dallas', city='Dallas', region='Texas', group=GROUPS[2], near=False,
       areas='Irving, Plano, Frisco, Garland and Fort Worth',
       time='Dallas is one hour behind New York; just mention your time zone when you message.'),
  dict(slug='psychic-in-atlanta', city='Atlanta', region='Georgia', group=GROUPS[2], near=False,
       areas='Decatur, Marietta, Alpharetta, Duluth and Sandy Springs',
       time='Atlanta shares New York time, so booking a call is simple.'),
  dict(slug='psychic-in-miami', city='Miami', region='Florida', group=GROUPS[2], near=False,
       areas='Miami Beach, Hialeah, Kendall, Hollywood and Fort Lauderdale',
       time='Miami shares New York time, so you can book a same-day call when a slot is free.'),
  dict(slug='psychic-in-philadelphia', city='Philadelphia', region='Pennsylvania', group=GROUPS[2], near=False,
       areas='Center City, Northeast Philadelphia, Upper Darby, King of Prussia and Cherry Hill',
       time='Philadelphia shares New York time and is close enough to visit Brooklyn if you prefer to meet.'),
  dict(slug='psychic-in-toronto', city='Toronto', region='Ontario, Canada', group=GROUPS[3], near=False,
       areas='Brampton, Mississauga, Scarborough, Markham and Etobicoke',
       time='Toronto shares New York time, and a WhatsApp video call costs you nothing extra.'),
  dict(slug='psychic-in-london', city='London', region='United Kingdom', group=GROUPS[3], near=False,
       areas='Southall, Wembley, Ilford, Harrow and Croydon',
       time='London is usually five hours ahead of New York, so many UK clients book an evening call.'),
]
# ---------- all 50 states (New Jersey uses its page above) ----------
_ZONE = {
  'E': 'shares New York time, so booking a call is simple.',
  'C': 'is one hour behind New York; just mention your local time when you book.',
  'M': 'is two hours behind New York; sessions are booked in your local time.',
  'AZ': 'is two or three hours behind New York depending on the season, since Arizona does not change its clocks; tell Master Sai your local time when you book.',
  'P': 'is three hours behind New York, so tell Master Sai your local time when you book.',
  'AK': 'is four hours behind New York, so many clients there book a morning or midday call.',
  'HI': 'is five or six hours behind New York depending on the season, so many clients there book a morning call.',
}
_STATES = [  # name, well-known cities, time zone, mostly-one-zone, near Brooklyn
  ('Alabama', 'Birmingham, Huntsville, Montgomery, Mobile and Tuscaloosa', 'C', 0, 0),
  ('Alaska', 'Anchorage, Fairbanks, Juneau and Wasilla', 'AK', 1, 0),
  ('Arizona', 'Phoenix, Tucson, Mesa, Chandler and Scottsdale', 'AZ', 0, 0),
  ('Arkansas', 'Little Rock, Fayetteville, Fort Smith, Springdale and Jonesboro', 'C', 0, 0),
  ('California', 'Los Angeles, San Diego, San Jose, San Francisco and Sacramento', 'P', 0, 0),
  ('Colorado', 'Denver, Colorado Springs, Aurora, Fort Collins and Boulder', 'M', 0, 0),
  ('Connecticut', 'Bridgeport, Stamford, New Haven, Hartford and Waterbury', 'E', 0, 1),
  ('Delaware', 'Wilmington, Dover, Newark and Middletown', 'E', 0, 0),
  ('Florida', 'Miami, Orlando, Tampa, Jacksonville and Fort Lauderdale', 'E', 1, 0),
  ('Georgia', 'Atlanta, Savannah, Augusta, Columbus and Macon', 'E', 0, 0),
  ('Hawaii', 'Honolulu, Hilo, Kailua and Pearl City', 'HI', 0, 0),
  ('Idaho', 'Boise, Meridian, Nampa, Idaho Falls and Pocatello', 'M', 1, 0),
  ('Illinois', 'Chicago, Aurora, Naperville, Joliet and Springfield', 'C', 0, 0),
  ('Indiana', 'Indianapolis, Fort Wayne, Evansville, South Bend and Carmel', 'E', 1, 0),
  ('Iowa', 'Des Moines, Cedar Rapids, Davenport, Sioux City and Iowa City', 'C', 0, 0),
  ('Kansas', 'Wichita, Overland Park, Kansas City, Olathe and Topeka', 'C', 1, 0),
  ('Kentucky', 'Louisville, Lexington, Bowling Green, Owensboro and Covington', 'E', 1, 0),
  ('Louisiana', 'New Orleans, Baton Rouge, Shreveport, Lafayette and Lake Charles', 'C', 0, 0),
  ('Maine', 'Portland, Lewiston, Bangor, South Portland and Augusta', 'E', 0, 0),
  ('Maryland', 'Baltimore, Columbia, Germantown, Silver Spring and Frederick', 'E', 0, 0),
  ('Massachusetts', 'Boston, Worcester, Springfield, Cambridge and Lowell', 'E', 0, 0),
  ('Michigan', 'Detroit, Grand Rapids, Ann Arbor, Lansing and Dearborn', 'E', 1, 0),
  ('Minnesota', 'Minneapolis, Saint Paul, Rochester, Bloomington and Duluth', 'C', 0, 0),
  ('Mississippi', 'Jackson, Gulfport, Southaven, Hattiesburg and Biloxi', 'C', 0, 0),
  ('Missouri', 'Kansas City, St. Louis, Springfield, Columbia and Independence', 'C', 0, 0),
  ('Montana', 'Billings, Missoula, Great Falls, Bozeman and Helena', 'M', 0, 0),
  ('Nebraska', 'Omaha, Lincoln, Bellevue, Grand Island and Kearney', 'C', 1, 0),
  ('Nevada', 'Las Vegas, Henderson, Reno, North Las Vegas and Sparks', 'P', 0, 0),
  ('New Hampshire', 'Manchester, Nashua, Concord, Dover and Rochester', 'E', 0, 0),
  ('New Mexico', 'Albuquerque, Las Cruces, Rio Rancho, Santa Fe and Roswell', 'M', 0, 0),
  ('New York', 'Buffalo, Rochester, Syracuse, Albany and Yonkers', 'E', 0, 1),
  ('North Carolina', 'Charlotte, Raleigh, Greensboro, Durham and Cary', 'E', 0, 0),
  ('North Dakota', 'Fargo, Bismarck, Grand Forks, Minot and West Fargo', 'C', 1, 0),
  ('Ohio', 'Columbus, Cleveland, Cincinnati, Toledo and Akron', 'E', 0, 0),
  ('Oklahoma', 'Oklahoma City, Tulsa, Norman, Broken Arrow and Edmond', 'C', 0, 0),
  ('Oregon', 'Portland, Salem, Eugene, Gresham and Hillsboro', 'P', 1, 0),
  ('Pennsylvania', 'Philadelphia, Pittsburgh, Allentown, Erie and Reading', 'E', 0, 0),
  ('Rhode Island', 'Providence, Warwick, Cranston, Pawtucket and Newport', 'E', 0, 0),
  ('South Carolina', 'Charleston, Columbia, Greenville, Myrtle Beach and Rock Hill', 'E', 0, 0),
  ('South Dakota', 'Sioux Falls, Rapid City, Aberdeen, Brookings and Watertown', 'C', 1, 0),
  ('Tennessee', 'Nashville, Memphis, Knoxville, Chattanooga and Clarksville', 'C', 1, 0),
  ('Texas', 'Houston, Dallas, San Antonio, Austin and Fort Worth', 'C', 1, 0),
  ('Utah', 'Salt Lake City, West Valley City, Provo, St. George and Ogden', 'M', 0, 0),
  ('Vermont', 'Burlington, South Burlington, Rutland, Barre and Montpelier', 'E', 0, 0),
  ('Virginia', 'Virginia Beach, Richmond, Arlington, Norfolk and Chesapeake', 'E', 0, 0),
  ('Washington State', 'Seattle, Spokane, Tacoma, Bellevue and Vancouver', 'P', 0, 0),
  ('West Virginia', 'Charleston, Huntington, Morgantown, Parkersburg and Wheeling', 'E', 0, 0),
  ('Wisconsin', 'Milwaukee, Madison, Green Bay, Kenosha and Racine', 'C', 0, 0),
  ('Wyoming', 'Cheyenne, Casper, Laramie, Gillette and Rock Springs', 'M', 0, 0),
]
for _n, _a, _z, _most, _near in _STATES:
    _slug = 'psychic-in-' + _n.lower().replace(' ', '-').replace('-state', '-state')
    if _n == 'New York': _slug = 'psychic-in-new-york-state'
    L.append(dict(slug=_slug, city=_n, short=_n.replace(' State', ''), region=_n, group=GROUPS[0], near=bool(_near),
                  areas=_a, time='All of New York State runs on New York time, so booking a call is simple.' if _n == 'New York' else ('Most of ' if _most else '') + _n + ' ' + _ZONE[_z]))
# the states list in the menu, A to Z, with New Jersey pointing at its existing page
STATE_MENU = sorted([(x['short'], x['slug']) for x in L if x['group'] == GROUPS[0]] + [('New Jersey', 'psychic-in-new-jersey')])
assert len(STATE_MENU) == 50

for x in L:
    x.setdefault('short', x['city'])


def content(x, i):
    """The (h1, lead, keyword line, heading A, [A1, A2], heading B, [B1, B2]) tuple a service page uses."""
    c = x['city']
    how = (f'Meet him in person in Brooklyn by appointment, or talk by phone or WhatsApp video from anywhere in {c}.'
           if x['near'] else
           f'Sessions are by phone and WhatsApp video, so you can talk to him from home anywhere in {c}.')
    h1 = f'Psychic reader and spiritual healer in {c}'
    lead = (f'Psychic Master Sai helps people in {c} with love, marriage, black magic, evil eye, bad luck and career problems. '
            f'{how}')
    kw = f'Psychic in {c} · Black magic removal in {c} · Love problem solution in {c} · Spiritual healer {c}'
    intros = [
        f'If you live in {c} and something in your life feels stuck, Master Sai can help you understand why. '
        f'He has guided clients from {x["areas"]} through broken relationships, family trouble, money worries '
        f'and the heavy feeling that negative energy is working against them.',
        f'People across {c}, from {x["areas"]}, reach out to Master Sai when ordinary advice has not helped. '
        f'Some come with a relationship that is falling apart; others feel blocked by bad luck, an evil eye '
        f'or something they cannot explain.',
        f'From {x["areas"]}, clients in {c} turn to Master Sai for honest, private guidance. Whether the problem '
        f'is love, marriage, work or a feeling that someone has wished you harm, he listens first and then '
        f'tells you clearly what he sees.',
    ]
    A = [intros[i % 3],
         f'He has more than 30 years of experience as a psychic reader and spiritual healer. Every reading is '
         f'personal: he looks at your situation, explains the root cause and suggests remedies and healing you '
         f'can follow at your own pace.']
    B = [f'{how} {x["time"]}',
         'Everything you share stays private. Message on WhatsApp or call +1 347-472-7853, tell Master Sai a little '
         'about what is troubling you, and he will suggest the right reading or healing for you.']
    hA = [f'Trusted psychic guidance for {c}', f'Help for people in {c} who feel stuck', f'A psychic {c} can talk to'][i % 3]
    hB = f'How sessions work in {c}'
    return (h1, lead, kw, hA, A, hB, B)
