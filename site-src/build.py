#!/usr/bin/env python3
"""Builds the AA Noor Enterprises static site.

Usage:  python3 build.py [output_dir]
Default output: ../website  (relative to this file)

Edit the CONFIG block below, then run again. No packages needed.
"""
import json, math, os, shutil, sys, html
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', 'website')

# ---------------- CONFIG ----------------
SITE_URL = 'https://www.example.com'      # set to the real domain, no trailing slash, then rebuild
BIZ = 'AA Noor Enterprises LLC'
SHORT = 'AA Noor'
PHONE = '(571) 466-8622'
TEL = '+15714668622'
HOURS = 'Mon to Sat, 9:30 AM to 5 PM'
BASE = ('Fairfax Station', 38.7696, -77.3393)
RATING, REVIEWS, FIVE_STAR = '4.5', 81, 70
GOOGLE_URL = ('https://www.google.com/maps/place/AA+NOOR+ENTERPRISES+LLC/@38.7696235,-77.3392775,10z/'
              'data=!3m1!4b1!4m6!3m5!1s0x89b656e11f7c1aff:0xc6d2563fccb86890!8m2!3d38.7696235!4d-77.3392775!16s%2Fg%2F11b7lsjwqd')
# Brands: confirm with the owner before going live. Set to [] to hide the section.
BRANDS = ['Whirlpool', 'GE', 'LG', 'Samsung', 'Frigidaire', 'Maytag', 'KitchenAid', 'Bosch', 'Kenmore', 'Electrolux']
# ----------------------------------------

ICONS = json.load(open(os.path.join(HERE, 'icons.json')))
esc = html.escape

def ic(n, cls='i'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'

SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true">' +
          ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + '</svg>')

# ---------------- SERVICES ----------------
SERVICES = [
 dict(slug='refrigerator-repair', name='Refrigerator repair', short='Refrigerators', icon='refrigerator',
      blurb='Not cooling, leaking, frosting up or running nonstop. French door, side-by-side, top and bottom freezer.',
      intro='A warm refrigerator puts a whole week of groceries at risk. We diagnose cooling, defrost, water and electrical faults on the common styles of home refrigerators and freezers, and carry out the repair at your home.',
      problems=['Fridge or freezer not cooling', 'Water leaking onto the floor', 'Frost or ice building up inside', 'Running constantly or clicking on and off',
                'Loud buzzing, rattling or fan noise', 'Water dispenser not working', 'Door not sealing', 'Display or control board errors'],
      faq=[('Why is my freezer cold but the fridge is warm?', 'This is often a defrost problem or a fan that has stopped moving cold air from the freezer into the fridge. A frozen-over evaporator coil is a common cause, and it needs a proper diagnosis rather than repeated manual defrosting.'),
           ('Is it worth repairing an older refrigerator?', 'Many faults, such as fans, thermostats, defrost parts, and door seals, are affordable to fix. We give you the diagnosis and the cost so you can decide before any repair starts.')]),
 dict(slug='ice-maker-repair', name='Ice maker repair and replacement', short='Ice makers', icon='snowflake',
      blurb='No ice, small cubes, leaking or jammed ice makers. Repair or a full replacement.',
      intro='Ice makers fail in a handful of predictable ways: no water reaching them, a frozen fill line, a jammed ejector or a worn-out module. Ice maker replacements come up again and again in our Google reviews.',
      problems=['No ice at all', 'Small, hollow or misshapen cubes', 'Ice maker leaking', 'Ice clumping or jammed in the bin', 'Water line frozen', 'Dispenser chute not releasing ice'],
      faq=[('Should I repair or replace my ice maker?', 'If the module itself has failed, replacing it is usually the faster and more reliable fix. If the problem is the water valve or a frozen line, a repair is enough. We check which before recommending anything.')]),
 dict(slug='washer-repair', name='Washer repair', short='Washers', icon='washing-machine',
      blurb="Won't drain, won't spin, leaks, shakes or stops mid-cycle. Front loaders and top loaders.",
      intro='A washer that stops mid-cycle full of water is a problem you want solved fast. We repair front-load and top-load washers, including drain pumps, lid and door locks, belts, bearings, water valves and control faults.',
      problems=["Won't drain or leaves water in the drum", "Won't spin or agitate", 'Leaking from the door or underneath', 'Shaking, walking or banging during spin',
                'Door or lid locked and won\u2019t open', 'Error codes on the display', 'Not filling with water', 'Bad smell or mold in a front loader'],
      faq=[('My washer is full of water and won\u2019t drain. What should I do?', 'Turn the washer off and unplug it. Check the drain hose for a kink and, on many front loaders, the small filter behind the lower front panel. If it still won\u2019t drain, the pump or a control part may have failed and we can repair it.'),
           ('Why does my washer shake so much?', 'Unbalanced loads are the most common reason. If it happens with normal loads, worn shock absorbers, suspension springs or drum bearings are likely.')]),
 dict(slug='dryer-repair', name='Dryer repair', short='Dryers', icon='wind',
      blurb='No heat, long dry times, squeaking or a drum that won\u2019t turn. Gas and electric dryers.',
      intro='When a dryer takes two cycles to dry a load, the whole week of laundry backs up. We fix gas and electric dryers, including heating elements, igniters, thermal fuses, belts, rollers and motors.',
      problems=['Running but not heating', 'Clothes take too long to dry', 'Squeaking, thumping or grinding', 'Drum won\u2019t turn', 'Dryer won\u2019t start', 'Shuts off too early', 'Burning smell'],
      faq=[('Why does my dryer run but not heat?', 'On electric dryers this is often a heating element or thermal fuse. On gas dryers it can be the igniter or gas valve coils. A clogged vent can also blow the thermal fuse, so the vent should be checked at the same time.'),
           ('Is a burning smell from my dryer dangerous?', 'Stop using the dryer and unplug it. Lint build-up in the vent or around the heater is a fire risk. Have it inspected before using it again.')]),
 dict(slug='oven-range-repair', name='Oven and gas range repair', short='Ovens and ranges', icon='flame',
      blurb='Burners that won\u2019t light, ovens that won\u2019t heat or hold temperature. Gas range specialists.',
      intro='Gas range repairs are one of the jobs customers mention most in our reviews, often after another company could not solve them. We repair gas and electric ovens, ranges and wall ovens: igniters, burners, bake and broil elements, sensors, thermostats and controls.',
      problems=['Burner clicks but won\u2019t light', 'Oven won\u2019t heat or heats slowly', 'Oven temperature is off', 'Weak or uneven burner flame', 'Self-clean problems or door locked', 'Control panel or clock not working'],
      faq=[('I smell gas near my range. Can you help?', 'If you smell gas, leave the home right away and call your gas utility or 911 from outside. Once the gas company says it is safe, we can repair the range.'),
           ('Why does my oven take so long to preheat?', 'A weak igniter is the most common cause on gas ovens. On electric ovens it is usually a failing bake element or temperature sensor.')]),
 dict(slug='stove-cooktop-repair', name='Electric stove and cooktop repair', short='Electric stoves', icon='zap',
      blurb='Dead elements, faulty controls and cooktop problems on electric and glass-top stoves.',
      intro='Electric stoves fail in clear ways: a burner that won\u2019t heat, one that stays on high, or controls that stop responding. We repair coil and smooth-top electric ranges and cooktops.',
      problems=['A burner won\u2019t heat', 'A burner stays on high', 'Glass-top element not glowing', 'Knob or touch controls not responding', 'Indicator light stays on', 'Sparking at a coil burner'],
      faq=[('Only one burner on my electric stove works. Is that a big repair?', 'Usually not. The element, its socket or its switch is the likely culprit, and these parts are typically straightforward to replace.')]),
 dict(slug='dishwasher-repair', name='Dishwasher repair', short='Dishwashers', icon='droplets',
      blurb='Poor cleaning, standing water, leaks, no drain and error codes.',
      intro='Dishwasher faults usually come down to water: not getting in, not getting out, or getting out where it should not. We repair pumps, valves, float switches, door latches, heaters and controls.',
      problems=['Water left in the bottom', 'Dishes not getting clean', 'Leaking onto the floor', 'Not drying', 'Won\u2019t start or blinking lights', 'Unusual noise during wash'],
      faq=[('Why is there water in the bottom of my dishwasher?', 'Check the filter and the drain hose first. If both are clear, the drain pump or check valve may have failed.')]),
 dict(slug='microwave-repair', name='Microwave repair', short='Microwaves', icon='microwave',
      blurb='Built-in and over-the-range microwaves that stop heating or won\u2019t start.',
      intro='Over-the-range and built-in microwaves are installed into your kitchen, so repairing them is often better than replacing them. We fix heating, turntable, door switch, fan and light problems.',
      problems=['Runs but doesn\u2019t heat', 'Won\u2019t turn on', 'Turntable not turning', 'Sparking inside', 'Vent fan or light not working', 'Door switch problems'],
      faq=[('Can I fix a microwave myself?', 'Microwaves store high voltage even when unplugged, so internal repairs should be left to a technician.')]),
 dict(slug='appliance-installation', name='Appliance installation', short='Installation', icon='wrench',
      blurb='New appliance arriving? We connect it and make sure it runs properly before we leave.',
      intro='A new appliance only works as well as its installation. We install and connect household appliances and test them before we leave.',
      problems=['Washer and dryer hookup', 'Range and oven installation', 'Refrigerator water line connection', 'Dishwasher installation', 'Over-the-range microwave mounting', 'Haul-away questions'],
      faq=[('Do you install appliances I bought elsewhere?', 'Call us with the model and we will confirm what is involved.')]),
]

# ---------------- TROUBLESHOOTER ----------------
TS = [
 dict(name='Refrigerator', icon='refrigerator', sym=[
   dict(q='Not cooling', c=['Dirty condenser coils', 'Evaporator fan stopped', 'Defrost system failure', 'Start relay or compressor fault'], t='Make sure the vents inside aren\u2019t blocked by food and that the temperature dial wasn\u2019t bumped.'),
   dict(q='Leaking water', c=['Clogged defrost drain', 'Loose or cracked water line', 'Faulty water inlet valve', 'Overflowing drain pan'], t='Check that the fridge is level and the water filter is seated correctly.'),
   dict(q='No ice', c=['Frozen fill tube', 'Failed water inlet valve', 'Ice maker module failure', 'Freezer too warm'], t='Make sure the ice maker arm or switch is on and the freezer is at 0\u00b0F.'),
   dict(q='Loud noise', c=['Condenser or evaporator fan', 'Ice build-up hitting the fan', 'Compressor wear'], t='Note where the sound comes from (top inside, bottom back) to help the diagnosis.')]),
 dict(name='Washer', icon='washing-machine', sym=[
   dict(q="Won't drain", c=['Clogged drain pump or filter', 'Kinked drain hose', 'Failed drain pump motor', 'Lid switch or door lock fault'], t='Unplug the washer and check the hose for kinks, and the coin trap filter on front loaders.'),
   dict(q="Won't spin", c=['Worn drive belt', 'Lid switch or door lock', 'Motor coupler', 'Unbalanced load sensor'], t='Try redistributing the load and running a drain and spin cycle.'),
   dict(q='Leaking', c=['Door boot seal tear', 'Loose hose connection', 'Pump seal leak', 'Too much detergent'], t='Check the inlet hoses at the back for drips and use HE detergent in HE machines.'),
   dict(q='Shaking a lot', c=['Worn shock absorbers', 'Suspension springs', 'Drum bearings', 'Machine not level'], t='Check that all four feet touch the floor and the load is balanced.')]),
 dict(name='Dryer', icon='wind', sym=[
   dict(q='No heat', c=['Blown thermal fuse', 'Heating element (electric)', 'Igniter or gas valve coils (gas)', 'Cycling thermostat'], t='Check both breakers for electric dryers, and the gas valve behind gas dryers.'),
   dict(q='Takes too long', c=['Clogged vent duct', 'Lint filter blocked', 'Weak heating element', 'Moisture sensor dirty'], t='Clean the lint screen and check the outside vent flap opens when the dryer runs.'),
   dict(q='Squeaking or thumping', c=['Worn drum rollers', 'Idler pulley', 'Drum glides or felt seal'], t='Note whether the noise happens with an empty drum too.'),
   dict(q="Won't start", c=['Door switch', 'Thermal fuse', 'Start switch', 'Broken belt switch'], t='Confirm the breaker hasn\u2019t tripped and the door closes firmly.')]),
 dict(name='Oven or range', icon='flame', sym=[
   dict(q="Burner won't light", c=['Wet or dirty igniter', 'Misaligned burner cap', 'Spark module fault', 'Clogged burner ports'], t='If you smell gas, leave and call your gas company from outside. Otherwise make sure burner caps sit flat.'),
   dict(q="Oven won't heat", c=['Weak oven igniter', 'Bake element burned out', 'Temperature sensor', 'Control board'], t='Check that the oven isn\u2019t set to a delay or Sabbath mode.'),
   dict(q='Wrong temperature', c=['Temperature sensor', 'Igniter weakness', 'Calibration offset'], t='Use an oven thermometer to see how far off it is before booking.'),
   dict(q='Controls not working', c=['Control lockout on', 'Touch panel failure', 'Power supply or board fault'], t='Hold the lock button for 3 seconds in case the control lock is on.')]),
 dict(name='Dishwasher', icon='droplets', sym=[
   dict(q='Water in the bottom', c=['Clogged filter', 'Drain pump failure', 'Blocked air gap or hose', 'Check valve stuck'], t='Clean the filter under the bottom rack.'),
   dict(q='Dishes not clean', c=['Clogged spray arms', 'Circulation pump weak', 'Water not hot enough', 'Inlet valve restricted'], t='Run the kitchen tap until it is hot before starting a cycle.'),
   dict(q='Leaking', c=['Door gasket', 'Loose hose clamp', 'Pump seal', 'Wrong detergent sudsing'], t='Use dishwasher detergent only, never dish soap.')]),
 dict(name='Microwave', icon='microwave', sym=[
   dict(q="Doesn't heat", c=['Magnetron', 'High-voltage diode or capacitor', 'Door switch'], t='Do not open the cabinet: microwaves store high voltage.'),
   dict(q="Won't turn on", c=['Internal fuse', 'Door switches', 'Control board'], t='Check the outlet with another device first.')]),
]

# ---------------- CITIES ----------------
FCO, PWC, LCO = 'Fairfax County', 'Prince William County', 'Loudoun County'
CITIES = [
 ('Fairfax', FCO, 38.8462, -77.3064, ['22030', '22031', '22032', '22033']),
 ('Fairfax Station', FCO, 38.8007, -77.3253, ['22039']),
 ('Burke', FCO, 38.7934, -77.2717, ['22015']),
 ('Springfield', FCO, 38.7893, -77.1872, ['22150', '22151', '22152', '22153']),
 ('Clifton', FCO, 38.7804, -77.3864, ['20124']),
 ('Centreville', FCO, 38.8404, -77.4289, ['20120', '20121']),
 ('Chantilly', FCO, 38.8943, -77.4311, ['20151', '20152']),
 ('Lorton', FCO, 38.7043, -77.2278, ['22079']),
 ('Annandale', FCO, 38.8304, -77.1964, ['22003']),
 ('Vienna', FCO, 38.9012, -77.2653, ['22180', '22181', '22182']),
 ('Oakton', FCO, 38.8809, -77.3008, ['22124']),
 ('McLean', FCO, 38.9339, -77.1773, ['22101', '22102']),
 ('Falls Church', FCO, 38.8823, -77.1711, ['22041', '22042', '22043', '22044', '22046']),
 ('Reston', FCO, 38.9586, -77.3570, ['20190', '20191', '20194']),
 ('Herndon', FCO, 38.9696, -77.3861, ['20170', '20171']),
 ('Great Falls', FCO, 39.0023, -77.2886, ['22066']),
 ('Alexandria', 'City of Alexandria and Fairfax County', 38.8048, -77.0469, ['22301', '22302', '22304', '22305', '22306', '22307', '22308', '22309', '22310', '22311', '22312', '22314', '22315']),
 ('Arlington', 'Arlington County', 38.8816, -77.0910, ['22201', '22202', '22203', '22204', '22205', '22206', '22207', '22209', '22213']),
 ('Manassas', PWC, 38.7509, -77.4753, ['20109', '20110', '20111', '20112']),
 ('Gainesville', PWC, 38.7957, -77.6139, ['20155']),
 ('Haymarket', PWC, 38.8121, -77.6364, ['20169']),
 ('Bristow', PWC, 38.7226, -77.5367, ['20136']),
 ('Woodbridge', PWC, 38.6582, -77.2497, ['22191', '22192']),
 ('Lake Ridge', PWC, 38.6879, -77.2978, ['22192']),
 ('Dale City', PWC, 38.6371, -77.3111, ['22193']),
 ('Dumfries', PWC, 38.5676, -77.3280, ['22026']),
 ('Leesburg', LCO, 39.1157, -77.5636, ['20175', '20176']),
 ('Ashburn', LCO, 39.0438, -77.4874, ['20147', '20148']),
 ('Sterling', LCO, 39.0062, -77.4286, ['20164', '20165', '20166']),
 ('South Riding', LCO, 38.9209, -77.5039, ['20152']),
 ('Stafford', 'Stafford County', 38.4221, -77.4083, ['22554', '22556']),
]
def slugify(s): return s.lower().replace(' ', '-')
def miles(a, b, c, d):
    r = 3958.8; p1, p2 = math.radians(a), math.radians(c); dl = math.radians(d - b); dp = p2 - p1
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))
CITY = []
for name, county, lat, lon, zips in CITIES:
    CITY.append(dict(name=name, county=county, lat=lat, lon=lon, zips=zips, slug=slugify(name),
                     dist=round(miles(BASE[1], BASE[2], lat, lon))))
for c in CITY:
    c['near'] = [o for o in sorted(CITY, key=lambda o: miles(c['lat'], c['lon'], o['lat'], o['lon'])) if o is not c][:5]

COUNTY_GROUPS = [
 ('Fairfax County', [c for c in CITY if c['county'] == FCO]),
 ('Alexandria and Arlington', [c for c in CITY if c['name'] in ('Alexandria', 'Arlington')]),
 ('Prince William County', [c for c in CITY if c['county'] == PWC]),
 ('Loudoun County', [c for c in CITY if c['county'] == LCO]),
 ('Stafford County', [c for c in CITY if c['name'] == 'Stafford']),
]

REVIEW_THEMES = [
 ('Fixed when others couldn\u2019t', 'Several customers say we solved problems, like gas range repairs and ice maker replacements, after other companies had already tried.'),
 ('A knowledgeable technician', 'Reviewers often describe the technician as professional, personable and good at explaining what went wrong.'),
 ('Same-day fixes', 'People mention washers and other appliances repaired on the same visit, with the work area left clean.'),
 ('Honest and transparent', 'Customers talk about clear, honest pricing and repairs that saved them from buying a new appliance.'),
 ('Easy to schedule', 'Reviewers mention quick scheduling and a courtesy call before the technician arrives.'),
 ('Home warranty jobs', 'Many reviews come from homeowners whose repair was arranged through their home warranty.'),
]

HOME_FAQ = [
 ('What areas do you serve?', f'We serve Northern Virginia, including Fairfax, Prince William, Loudoun and Stafford counties, plus Alexandria and Arlington. Enter your ZIP code above or call {PHONE} to check.'),
 ('Do I need an appointment?', 'Yes. Every visit is booked ahead so the technician arrives prepared for your appliance. Call us or send an estimate request to get on the schedule.'),
 ('What are your hours?', f'We are open {HOURS}.'),
 ('Can I get an estimate online?', 'Yes. Send the estimate form with your appliance, brand and the problem, and we will get back to you with next steps.'),
 ('Which appliances do you repair?', 'Refrigerators and ice makers, washers, dryers, gas and electric ovens and ranges, electric stoves and cooktops, dishwashers and microwaves. We also install appliances.'),
 ('Is it worth repairing my appliance or should I replace it?', 'It depends on the age of the appliance and the cost of the part. We explain what is wrong and what the repair involves so you can make that call before any work starts.'),
]

# ---------------- PAGE PARTS ----------------
def rel(depth): return '../' * depth

def head(title, desc, path, depth, schema):
    url = SITE_URL + '/' + path
    s = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in schema)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="claude:search" content="A local appliance repair company website for Northern Virginia with a photo banner slider, service and city pages, an appliance troubleshooter, ZIP checker, reviews and an estimate request form. Bright cobalt blue and yellow, like a modern home-services business site.">
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/images/og.jpg">
<meta name="theme-color" content="#081a52">
<link rel="icon" href="{rel(depth)}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel(depth)}css/style.css">
<script>document.documentElement.classList.add("js")</script>
{s}
</head>
<body>
{SPRITE}'''

LOGO_SVG = '<svg width="42" height="42" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="15" fill="#1546c9"/><circle cx="32" cy="32" r="10" fill="#ffd23f"/><g stroke="#ffd23f" stroke-width="4" stroke-linecap="round"><path d="M32 9v7M32 48v7M9 32h7M48 32h7M16 16l5 5M43 43l5 5M48 16l-5 5M21 43l-5 5"/></g></svg>'

def header(depth, active=''):
    r = rel(depth)
    links = [('index.html', 'Home', 'home'), ('services.html', 'Services', 'services'), ('service-areas.html', 'Service areas', 'areas'),
             ('index.html#reviews', 'Reviews', 'reviews'), ('contact.html', 'Contact', 'contact')]
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="{r}{h}"{cur if k == active else ""}>{t}</a>' for h, t, k in links)
    return f'''<div class="topbar"><div class="wrap"><span>{ic('clock')}{HOURS}</span><span class="hide-s">{ic('map-pin')}Serving all of Northern Virginia</span><span>{ic('star')}{RATING} stars from {REVIEWS} Google reviews</span></div></div>
<header class="site"><div class="wrap nav">
<a class="logo" href="{r}index.html">{LOGO_SVG}<span>AA Noor<small>Appliance repair</small></span></a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false">{ic('menu')}</button>
<nav class="menu" aria-label="Main">{nav}<a class="btn sun" href="tel:{TEL}">{ic('phone')}{PHONE}</a></nav>
</div></header>
<main>'''

def footer(depth):
    r = rel(depth)
    svc = ''.join(f'<li><a href="{r}services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    top = ['Fairfax', 'Alexandria', 'Arlington', 'Springfield', 'Burke', 'Centreville', 'Manassas', 'Woodbridge', 'Reston', 'Ashburn']
    cit = ''.join(f'<li><a href="{r}areas/{slugify(n)}.html">Appliance repair in {n}</a></li>' for n in top)
    return f'''</main>
<footer class="site"><div class="wrap">
<div class="fgrid">
<div><a class="logo" href="{r}index.html">{LOGO_SVG}<span>AA Noor<small>Appliance repair</small></span></a>
<p style="margin-top:18px;max-width:34ch">{BIZ} repairs and installs home appliances across Northern Virginia, by appointment.</p>
<p style="margin-top:16px"><a href="tel:{TEL}"><b style="color:#fff">{PHONE}</b></a><br>{HOURS}</p></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Popular areas</h4><ul>{cit}<li><a href="{r}service-areas.html"><b>All service areas</b></a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="{r}contact.html">Request an estimate</a></li><li><a href="{r}index.html#reviews">Reviews</a></li><li><a href="{r}index.html#faq">FAQ</a></li><li><a href="{GOOGLE_URL}" target="_blank" rel="noopener">Find us on Google</a></li></ul></div>
</div>
<div class="fbottom"><span>&copy; <span data-year>{date.today().year}</span> {BIZ}. All rights reserved.</span><span>Appliance repair in Northern Virginia</span></div>
</div></footer>
<a class="fcall" href="tel:{TEL}" aria-label="Call {PHONE}">{ic('phone')}<span>Call {PHONE}</span></a>
'''

def scripts(depth, extra=''):
    return f'{extra}<script src="{rel(depth)}js/main.js" defer></script>\n</body>\n</html>\n'

def form_block(depth, title='Request an estimate', lead=None):
    lead = lead or 'Tell us about your appliance and we\u2019ll get back to you with an estimate and a time for the visit. For anything urgent, calling is fastest.'
    apps = [('Refrigerator', 'refrigerator'), ('Ice maker', 'snowflake'), ('Washer', 'washing-machine'), ('Dryer', 'wind'), ('Oven or range', 'flame'),
            ('Electric stove', 'zap'), ('Dishwasher', 'droplets'), ('Microwave', 'microwave'), ('Installation', 'wrench')]
    radios = ''.join(f'<input type="radio" name="appliance" id="ap-{slugify(a)}" value="{a}"><label for="ap-{slugify(a)}">{ic(i)}{a}</label>' for a, i in apps)
    return f'''<section class="band dark" id="estimate"><div class="wrap formwrap">
<div class="rv"><span class="kicker">{ic('calendar-check')}Book a visit</span><h2>{title}</h2><p class="lead">{lead}</p>
<div class="info">
<div><span class="ic">{ic('phone')}</span><div><span>Call</span><a href="tel:{TEL}">{PHONE}</a></div></div>
<div><span class="ic">{ic('clock')}</span><div><span>Hours</span><b>{HOURS}</b></div></div>
<div><span class="ic">{ic('map-pin')}</span><div><span>Service area</span><b>All of Northern Virginia</b></div></div>
</div></div>
<form class="est rv" id="form" novalidate>
<label>Your name<input id="f-name" name="name" autocomplete="name" required></label>
<label>Phone<input id="f-phone" name="phone" type="tel" autocomplete="tel" required></label>
<label class="full">Email<input id="f-email" name="email" type="email" autocomplete="email"></label>
<div class="full"><span style="font-weight:600;font-size:14px;display:block;margin-bottom:8px">Appliance</span><div class="appl">{radios}</div></div>
<label>Brand<input id="f-brand" name="brand" placeholder="e.g. Whirlpool, LG, Samsung"></label>
<label>ZIP code<input id="f-zip" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="10"></label>
<label class="full">What&rsquo;s happening?<textarea id="f-msg" name="message" placeholder="Not cooling, leaking, error code, noise..."></textarea></label>
<label class="hp" aria-hidden="true">Leave empty<input type="checkbox" name="botcheck" tabindex="-1"></label>
<button class="btn solid full" type="submit">{ic('mail')}Send my request</button>
<p class="fmsg full" role="status">We reply by phone or email during business hours.</p>
</form></div></section>'''

def cta_band(depth):
    return f'''<section class="band" style="padding-top:0"><div class="wrap"><div class="ctaband rv">
<div><h2>Appliance acting up?</h2><p>Call now to book a visit, or send the details for an estimate.</p></div>
<div class="cta" style="margin:0"><a class="btn sun" href="tel:{TEL}">{ic('phone')}Call {PHONE}</a><a class="btn ghost" href="#estimate">Get an estimate</a></div>
</div></div></section>'''

def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details class="rv"><summary>{esc(q)}{ic("chevron-down")}</summary><p>{esc(a)}</p></details>' for q, a in items) + '</div>'

def faq_schema(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}

def crumbs_schema(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': k + 1, 'name': n, 'item': SITE_URL + '/' + p} for k, (n, p) in enumerate(items)]}

BUSINESS = {
 '@context': 'https://schema.org', '@type': ['LocalBusiness', 'HomeAndConstructionBusiness'], '@id': SITE_URL + '/#business',
 'name': BIZ, 'url': SITE_URL + '/', 'telephone': '+1-571-466-8622', 'image': SITE_URL + '/images/og.jpg', 'priceRange': '$$',
 'description': 'Appliance repair and installation across Northern Virginia: refrigerators, ice makers, washers, dryers, ovens, gas ranges, electric stoves, dishwashers and microwaves.',
 'address': {'@type': 'PostalAddress', 'addressLocality': 'Fairfax Station', 'addressRegion': 'VA', 'addressCountry': 'US'},
 'geo': {'@type': 'GeoCoordinates', 'latitude': BASE[1], 'longitude': BASE[2]},
 'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], 'opens': '09:30', 'closes': '17:00'}],
 'areaServed': [{'@type': 'City', 'name': c['name'] + ', VA'} for c in CITY],
 'sameAs': [GOOGLE_URL],
 'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Appliance services', 'itemListElement': [
     {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['name']}} for s in SERVICES]},
}

def service_cards(depth, cls='rv'):
    r = rel(depth)
    return '<div class="grid">' + ''.join(
        f'<a class="card {cls}" href="{r}services/{s["slug"]}.html"><span class="ic">{ic(s["icon"])}</span><h3>{s["name"]}</h3><p>{s["blurb"]}</p><span class="more">Learn more{ic("arrow-right")}</span></a>'
        for s in SERVICES) + '</div>'

def county_blocks(depth):
    r = rel(depth)
    return '<div class="counties">' + ''.join(
        f'<div class="county rv"><h3>{ic("map-pin")}{g}</h3><ul>' + ''.join(f'<li><a href="{r}areas/{c["slug"]}.html">{c["name"]}</a></li>' for c in cs) + '</ul></div>'
        for g, cs in COUNTY_GROUPS) + '</div>'

def zip_map(depth):
    r = rel(depth); m = {}
    for c in CITY:
        for z in c['zips']:
            m.setdefault(z, [c['name'], f'{r}areas/{c["slug"]}.html'])
    return f'<script>window.AANOOR_ZIPS={json.dumps(m)};</script>'

def zip_checker():
    return f'''<form id="zipcheck" class="zipbox" novalidate><label class="hp" for="zipin">ZIP code</label><input id="zipin" inputmode="numeric" maxlength="5" placeholder="Enter your ZIP code" aria-label="ZIP code"><button class="btn solid" type="submit">{ic('search')}Check</button></form><div class="zipres" role="status"></div>'''

# ---------------- PAGES ----------------
SLIDES = [
 dict(img='slide-1.jpg', g='linear-gradient(120deg,#0d2a7d,#1546c9)', icon='house', orbs=['refrigerator', 'washing-machine', 'flame'],
      pill=True, h='Appliance repair across Northern Virginia', p=f'Refrigerators, washers, dryers, ovens and gas ranges repaired at your home by a technician customers call knowledgeable and honest.', tag='h1'),
 dict(img='slide-2.jpg', g='linear-gradient(120deg,#0b3a8f,#1d6fe0)', icon='refrigerator', orbs=['snowflake', 'thermometer', 'droplets'],
      h='Refrigerator and ice maker repair', p='Not cooling, leaking or no ice? We find the cause and fix it, including full ice maker replacements.', link='services/refrigerator-repair.html'),
 dict(img='slide-3.jpg', g='linear-gradient(120deg,#13207a,#3a3fd6)', icon='washing-machine', orbs=['wind', 'droplets', 'timer'],
      h='Washer and dryer repair', p='Won\u2019t drain, won\u2019t spin, no heat or taking forever to dry. Front loaders, top loaders, gas and electric dryers.', link='services/washer-repair.html'),
 dict(img='slide-4.jpg', g='linear-gradient(120deg,#1b1f5e,#8a3b12)', icon='flame', orbs=['zap', 'cooking-pot', 'shield-check'],
      h='Gas range and oven repair', p='Burners that click but won\u2019t light, ovens that won\u2019t heat. The jobs other companies couldn\u2019t fix are ones we\u2019re known for.', link='services/oven-range-repair.html'),
]

def home():
    sl = ''
    for k, s in enumerate(SLIDES):
        tag = s.get('tag', 'h2')
        pill = f'<div class="pill"><span class="stars">{ic("star")*5}</span>{RATING} on Google from {REVIEWS} reviews</div>' if s.get('pill') else '<div class="pill">' + ic('map-pin') + 'Serving all of Northern Virginia</div>'
        more = f'<a class="btn ghost" href="{s["link"]}">See details{ic("arrow-right")}</a>' if s.get('link') else '<a class="btn ghost" href="#estimate">Get an estimate</a>'
        orbs = ''.join(f'<span class="orb o{i+1}">{ic(o)}</span>' for i, o in enumerate(s['orbs']))
        sl += f'''<div class="slide" role="group" aria-roledescription="slide" aria-label="{k+1} of {len(SLIDES)}">
<div class="bg" style="--g:{s['g']}"><img data-photo src="images/slides/{s['img']}" alt="" {'fetchpriority="high"' if k == 0 else 'loading="lazy"'}></div>
<div class="art">{ic(s['icon'])}{orbs}</div>
<div class="wrap" style="width:100%"><div class="copy">{pill}<{tag}>{s['h']}</{tag}><p class="lead">{s['p']}</p>
<div class="cta"><a class="btn sun" href="tel:{TEL}">{ic('phone')}Call {PHONE}</a>{more}</div></div></div></div>'''
    dots = ''.join(f'<button type="button" aria-label="Show slide {k+1}"><span></span></button>' for k in range(len(SLIDES)))
    total = REVIEWS
    dist = [(5, FIVE_STAR), (4, 1), (3, 0), (2, 1), (1, 9)]
    bars = ''.join(f'<div><b>{s}</b><span><i style="--w:{n/total*100:.1f}%"></i></span><small>{n}</small></div>' for s, n in dist)
    quotes = ''.join(f'<article class="quote">{ic("quote")}<h3>{t}</h3><p>{d}</p></article>' for t, d in REVIEW_THEMES)
    brands = (f'''<section class="band" style="padding-top:0"><div class="wrap" style="text-align:center"><span class="kicker">{ic('badge-check')}Brands</span><h2>We work on the brands in your home</h2>
<div class="brands rv">{''.join(f'<span>{b}</span>' for b in BRANDS)}</div><p class="note">Don&rsquo;t see yours? Call and ask.</p></div></section>''' if BRANDS else '')
    ts_data = f'<script>window.AANOOR_TS={json.dumps(TS)};</script>'
    body = head(f'Appliance Repair in Northern Virginia | {SHORT} Enterprises', f'{BIZ}: refrigerator, ice maker, washer, dryer, oven, gas range and dishwasher repair across Northern Virginia. {RATING} stars on Google. Call {PHONE}.',
                '', 0, [BUSINESS, faq_schema(HOME_FAQ)]) + header(0, 'home') + f'''
<section class="hero" aria-roledescription="carousel" aria-label="Highlights" tabindex="-1">
<div class="slides">{sl}</div>
<div class="ctrl"><div class="dots">{dots}</div><div class="arrows"><button class="prev" type="button" aria-label="Previous slide">{ic('chevron-left')}</button><button class="next" type="button" aria-label="Next slide">{ic('chevron-right')}</button></div></div>
</section>
<div class="trust"><div class="box">
<div class="stat"><span class="ic">{ic('star')}</span><div><b data-count="{RATING}">{RATING}</b><small>Google rating</small></div></div>
<div class="stat"><span class="ic">{ic('message-circle')}</span><div><b data-count="{REVIEWS}">{REVIEWS}</b><small>Customer reviews</small></div></div>
<div class="stat"><span class="ic">{ic('map-pin')}</span><div><b data-count="{len(CITY)}" data-suffix="+">{len(CITY)}+</b><small>Cities served</small></div></div>
<div class="stat"><span class="ic">{ic('calendar-check')}</span><div><b data-count="6">6</b><small>Days a week</small></div></div>
</div></div>

<section class="band" id="services"><div class="wrap">
<div class="head"><div><span class="kicker">{ic('wrench')}Our services</span><h2>Repairs for every major home appliance</h2><p class="lead">From a fridge that won&rsquo;t cool to a dryer that won&rsquo;t heat, we diagnose the problem at your home and explain the fix before any work starts.</p></div>
<a class="btn line" href="services.html">All services{ic('arrow-right')}</a></div>
{service_cards(0)}
</div></section>

<section class="band zone" id="troubleshooter" data-form="contact.html#form"><div class="wrap ts">
<div class="rv"><span class="kicker">{ic('sparkles')}Quick troubleshooter</span><h2>What&rsquo;s wrong with your appliance?</h2>
<p class="lead">Pick your appliance and the symptom to see the most common causes, a safe check you can do yourself, and book the repair in one tap.</p>
<div class="ticks"><div class="tick"><span class="ic">{ic('timer')}</span><div><h3>Takes 10 seconds</h3><p>No sign-up, no email needed.</p></div></div>
<div class="tick"><span class="ic">{ic('shield-check')}</span><div><h3>Safety first</h3><p>We only suggest checks that are safe for homeowners.</p></div></div></div></div>
<div class="panel rv"><h3>1. Choose your appliance</h3><div class="chips ap"></div>
<div class="step sym" hidden><div class="lab">2. What&rsquo;s it doing?</div><div class="chips symchips"></div></div>
<div class="out" aria-live="polite"></div></div>
</div></section>

<section class="band"><div class="wrap split">
<div class="photo rv"><img data-photo src="images/technician.jpg" alt="AA Noor technician repairing an appliance" loading="lazy">{ic('wrench')}
<div class="badge"><span class="stars">{ic('star')*5}</span><div><b>{RATING}/5</b><br><small>{FIVE_STAR} of {REVIEWS} reviews are five stars</small></div></div></div>
<div class="rv"><span class="kicker">{ic('badge-check')}Why homeowners choose us</span><h2>The appliance repair company neighbors recommend</h2>
<p class="lead">We&rsquo;re a local Northern Virginia business, and our reviews say the same things again and again.</p>
<div class="ticks">
<div class="tick"><span class="ic">{ic('wrench')}</span><div><h3>We fix the hard ones</h3><p>Customers come to us after other companies couldn&rsquo;t solve a gas range or ice maker problem.</p></div></div>
<div class="tick"><span class="ic">{ic('message-circle')}</span><div><h3>Clear explanations</h3><p>You hear what&rsquo;s wrong and what the fix involves before work begins.</p></div></div>
<div class="tick"><span class="ic">{ic('hand-coins')}</span><div><h3>Honest pricing</h3><p>Repair when it makes sense, so you don&rsquo;t replace an appliance you don&rsquo;t need to.</p></div></div>
<div class="tick"><span class="ic">{ic('sparkles')}</span><div><h3>Clean, careful work</h3><p>We treat your home with care and leave the area tidy.</p></div></div>
</div></div></div></section>

<section class="band dark" id="how"><div class="wrap">
<div class="head"><div><span class="kicker">{ic('calendar-check')}How it works</span><h2>Three steps to a working appliance</h2></div></div>
<ol class="flow">
<li class="rv"><span class="ic">{ic('phone')}</span><h3>Call or request online</h3><p>Tell us the appliance, brand and what it&rsquo;s doing. The troubleshooter above can fill it in for you.</p></li>
<li class="rv"><span class="ic">{ic('calendar-check')}</span><h3>Pick your appointment</h3><p>Choose a time Monday through Saturday. We call ahead before the technician arrives.</p></li>
<li class="rv"><span class="ic">{ic('circle-check')}</span><h3>Diagnosis and repair</h3><p>The technician finds the cause, explains the fix and gets your appliance running again.</p></li>
</ol></div></section>

<section class="band" id="reviews"><div class="wrap rev">
<div class="score rv"><div class="big" data-count="{RATING}">{RATING}</div><div class="stars">{ic('star')*5}</div><p>Average from {REVIEWS} Google reviews</p>
<div class="bars">{bars}</div>
<a class="btn sun" href="{GOOGLE_URL}" target="_blank" rel="noopener">Read our Google reviews{ic('arrow-right')}</a></div>
<div class="carousel rv"><span class="kicker">{ic('quote')}What customers say</span><h2>What our customers mention most</h2>
<p class="lead" style="margin-bottom:24px">Themes from our Google reviews, summed up in our own words.</p>
<div class="track">{quotes}</div>
<div class="cbtns"><button class="cprev" type="button" aria-label="Previous">{ic('chevron-left')}</button><button class="cnext" type="button" aria-label="Next">{ic('chevron-right')}</button></div>
<p class="note">Based on public Google reviews as of December 2026.</p></div>
</div></section>

<section class="band zone" id="area"><div class="wrap">
<div class="split" style="align-items:start"><div class="rv"><span class="kicker">{ic('map-pin')}Service area</span><h2>Appliance repair across all of Northern Virginia</h2>
<p class="lead">Based near Fairfax Station, we visit homes from Leesburg and Ashburn down to Woodbridge and Stafford. Check your ZIP code to see if you&rsquo;re covered.</p>
{zip_checker()}</div>
<div class="rv" style="display:grid;gap:14px">
<div class="county"><h3>{ic('clock')}Hours</h3><p style="color:var(--soft)">{HOURS}, by appointment.</p></div>
<div class="county"><h3>{ic('phone')}Not sure if we reach you?</h3><p style="color:var(--soft)">Call <a href="tel:{TEL}"><b>{PHONE}</b></a> and we&rsquo;ll let you know right away.</p></div></div></div>
{county_blocks(0)}
</div></section>

{brands}

<section class="band" id="faq" style="padding-top:{'0' if BRANDS else ''}"><div class="wrap">
<div class="head"><div><span class="kicker">{ic('message-circle')}FAQ</span><h2>Questions we hear a lot</h2></div></div>
{faq_html(HOME_FAQ)}</div></section>

{cta_band(0)}
{form_block(0)}
''' + footer(0) + scripts(0, ts_data + zip_map(0))
    return body

def services_index():
    sch = [BUSINESS, crumbs_schema([('Home', ''), ('Services', 'services.html')])]
    return head(f'Appliance Repair Services | {SHORT} Enterprises, Northern Virginia', f'Every appliance repair service {BIZ} offers in Northern Virginia: refrigerators, ice makers, washers, dryers, ovens, ranges, stoves, dishwashers, microwaves and installation.',
                'services.html', 0, sch) + header(0, 'services') + f'''
<section class="band phero"><div class="wrap"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Services</span></nav>
<h1>Appliance repair services</h1><p class="lead">Repairs and installation for the appliances you rely on every day, anywhere in Northern Virginia.</p>
<div class="cta"><a class="btn sun" href="tel:{TEL}">{ic('phone')}Call {PHONE}</a><a class="btn ghost" href="#estimate">Get an estimate</a></div></div>
<div class="bigic">{ic('wrench')}</div></div></section>
<section class="band"><div class="wrap">{service_cards(0)}</div></section>
{cta_band(0)}{form_block(0)}''' + footer(0) + scripts(0)

def service_page(s):
    d = 1
    others = [o for o in SERVICES if o is not s][:4]
    prob = ''.join(f'<li>{ic("circle-check")}<span>{p}</span></li>' for p in s['problems'])
    faq = s['faq'] + [('What areas do you cover for ' + s['short'].lower() + '?', f'We cover Northern Virginia, including Fairfax, Prince William, Loudoun and Stafford counties, Alexandria and Arlington.'),
                      ('How do I book?', f'Call {PHONE} ({HOURS}) or send the estimate form below. Visits are by appointment.')]
    tags = ''.join(f'<a href="../areas/{c["slug"]}.html">{c["name"]}</a>' for c in CITY)
    sch = [{'@context': 'https://schema.org', '@type': 'Service', 'name': s['name'], 'serviceType': s['name'], 'description': s['intro'],
            'provider': {'@id': SITE_URL + '/#business', '@type': 'LocalBusiness', 'name': BIZ, 'telephone': '+1-571-466-8622'},
            'areaServed': [{'@type': 'City', 'name': c['name'] + ', VA'} for c in CITY]},
           crumbs_schema([('Home', ''), ('Services', 'services.html'), (s['name'], f'services/{s["slug"]}.html')]), faq_schema(faq)]
    oth = ''.join(f'<a href="{o["slug"]}.html">{o["name"]}</a>' for o in others)
    return head(f'{s["name"]} in Northern Virginia | {SHORT} Enterprises', f'{s["name"]} across Fairfax, Prince William, Loudoun and Stafford counties. {s["blurb"]} Call {PHONE}.',
                f'services/{s["slug"]}.html', d, sch) + header(d, 'services') + f'''
<section class="band phero"><div class="wrap"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a> / <a href="../services.html">Services</a> / <span>{s['name']}</span></nav>
<h1>{s['name']} in Northern Virginia</h1><p class="lead">{s['blurb']}</p>
<div class="cta"><a class="btn sun" href="tel:{TEL}">{ic('phone')}Call {PHONE}</a><a class="btn ghost" href="#estimate">Get an estimate</a></div></div>
<div class="bigic">{ic(s['icon'])}</div></div></section>
<section class="band"><div class="wrap two">
<div class="prose rv"><h2>Expert {s['short'].lower()} service at your home</h2><p>{s['intro']}</p>
<h2 style="margin-top:36px">Problems we fix</h2><ul class="list2">{prob}</ul>
<h2 style="margin-top:36px">Why choose {SHORT}</h2>
<p>Our Google rating is {RATING} stars from {REVIEWS} reviews, and {FIVE_STAR} of those are five stars. Customers often tell us we fixed a problem other companies couldn&rsquo;t, explained everything clearly and left the work area clean.</p>
<h2 style="margin-top:36px">Areas we cover</h2><p>We provide {s['name'].lower()} throughout Northern Virginia.</p><div class="tags">{tags}</div></div>
<aside class="side rv"><h3>Need {s['short'].lower()} fixed?</h3><p style="color:var(--soft)">Book a visit {HOURS.lower().replace('mon', 'Monday').replace('sat', 'Saturday')}.</p>
<a class="btn sun" href="tel:{TEL}">{ic('phone')}{PHONE}</a><a class="btn solid" href="#estimate">{ic('mail')}Request an estimate</a>
<div style="display:flex;gap:10px;align-items:center;margin-top:6px"><span class="stars">{ic('star')*5}</span><small>{RATING} from {REVIEWS} reviews</small></div>
<h3 style="margin-top:10px">Other services</h3><div class="tags" style="margin:0">{oth}</div></aside>
</div></section>
<section class="band zone"><div class="wrap"><div class="head"><div><span class="kicker">{ic('message-circle')}FAQ</span><h2>{s['short']}: common questions</h2></div></div>{faq_html(faq)}</div></section>
{form_block(d)}''' + footer(d) + scripts(d)

INTROS = [
 '{n} homeowners call us for refrigerators that stop cooling, washers that won\u2019t drain and ovens that won\u2019t heat. We come to your home in {n}, find the cause and fix it.',
 'Looking for appliance repair in {n}, VA? {biz} serves {n} and the rest of {county}, repairing the appliances that keep your household running.',
 'When an appliance breaks in {n}, you want someone local who shows up prepared. We repair refrigerators, washers, dryers, ranges and more across {n}.',
 'From laundry rooms to kitchens, we keep {n} homes running. {biz} provides appliance repair and installation throughout {n} and nearby communities.',
]

def city_page(c, k):
    d = 1
    n = c['name']
    intro = INTROS[k % len(INTROS)].format(n=n, county=c['county'], biz=BIZ)
    near = ''.join(f'<a href="{o["slug"]}.html">{o["name"]}</a>' for o in c['near'])
    nearw = ', '.join(o['name'] for o in c['near'][:3])
    zips = ''.join(f'<span>{z}</span>' for z in c['zips'])
    svc = ''.join(f'<a class="card rv" href="../services/{s["slug"]}.html"><span class="ic">{ic(s["icon"])}</span><h3>{s["name"]} in {n}</h3><p>{s["blurb"]}</p><span class="more">Learn more{ic("arrow-right")}</span></a>' for s in SERVICES)
    dist = 'right here' if c['dist'] <= 2 else f'about {c["dist"]} miles from our base near Fairfax Station'
    faq = [(f'Do you offer appliance repair in {n}, VA?', f'Yes. {n} is part of our regular service area in {c["county"]}. We cover ZIP codes {", ".join(c["zips"])}.'),
           (f'How do I book an appliance repair in {n}?', f'Call {PHONE} ({HOURS}) or send the estimate form on this page. Visits are by appointment.'),
           (f'Which appliances do you repair in {n}?', 'Refrigerators and ice makers, washers, dryers, gas and electric ovens and ranges, electric stoves, dishwashers and microwaves. We also install appliances.')]
    sch = [{'@context': 'https://schema.org', '@type': 'Service', 'name': f'Appliance repair in {n}, VA', 'serviceType': 'Appliance repair',
            'provider': {'@id': SITE_URL + '/#business', '@type': 'LocalBusiness', 'name': BIZ, 'telephone': '+1-571-466-8622'},
            'areaServed': {'@type': 'City', 'name': n + ', VA', 'containedInPlace': {'@type': 'AdministrativeArea', 'name': c['county'] + ', Virginia'}}},
           crumbs_schema([('Home', ''), ('Service areas', 'service-areas.html'), (n, f'areas/{c["slug"]}.html')]), faq_schema(faq)]
    return head(f'Appliance Repair in {n}, VA | {SHORT} Enterprises', f'Appliance repair in {n}, VA: refrigerators, washers, dryers, ovens, gas ranges and dishwashers. Serving ZIP {c["zips"][0]} and nearby. {RATING} stars on Google. Call {PHONE}.',
                f'areas/{c["slug"]}.html', d, sch) + header(d, 'areas') + f'''
<section class="band phero"><div class="wrap"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a> / <a href="../service-areas.html">Service areas</a> / <span>{n}</span></nav>
<h1>Appliance repair in {n}, VA</h1><p class="lead">{intro}</p>
<div class="cta"><a class="btn sun" href="tel:{TEL}">{ic('phone')}Call {PHONE}</a><a class="btn ghost" href="#estimate">Get an estimate</a></div></div>
<div class="bigic">{ic('map-pin')}</div></div></section>
<section class="band"><div class="wrap two">
<div class="prose rv"><h2>Your local appliance repair team in {n}</h2>
<p>{n} is {dist}, in {c['county']}. We schedule visits {HOURS.replace('Mon to Sat', 'Monday through Saturday')}, so you get a set appointment rather than an all-day wait.</p>
<p>Our technician repairs the appliances {n} homes rely on most: refrigerators and ice makers, front- and top-load washers, gas and electric dryers, gas ranges and ovens, electric stoves, dishwashers and built-in microwaves. Customers across Northern Virginia rate us {RATING} stars on Google from {REVIEWS} reviews.</p>
<h2 style="margin-top:34px">ZIP codes we serve in {n}</h2><div class="tags">{zips}</div>
<h2 style="margin-top:34px">Nearby areas</h2><p>We also serve {nearw} and other communities near {n}.</p><div class="tags">{near}</div></div>
<aside class="side rv"><h3>Book in {n}</h3><p style="color:var(--soft)">{HOURS}, by appointment.</p>
<a class="btn sun" href="tel:{TEL}">{ic('phone')}{PHONE}</a><a class="btn solid" href="#estimate">{ic('mail')}Request an estimate</a>
<div style="display:flex;gap:10px;align-items:center;margin-top:6px"><span class="stars">{ic('star')*5}</span><small>{RATING} from {REVIEWS} reviews</small></div></aside>
</div></section>
<section class="band zone"><div class="wrap"><div class="head"><div><span class="kicker">{ic('wrench')}Services in {n}</span><h2>Appliance services in {n}</h2></div></div><div class="grid">{svc}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><div><span class="kicker">{ic('message-circle')}FAQ</span><h2>Appliance repair in {n}: FAQ</h2></div></div>{faq_html(faq)}</div></section>
{form_block(d, f'Request an estimate in {n}')}''' + footer(d) + scripts(d)

def areas_index():
    sch = [BUSINESS, crumbs_schema([('Home', ''), ('Service areas', 'service-areas.html')])]
    return head(f'Service Areas | Appliance Repair in Northern Virginia | {SHORT}', f'{BIZ} provides appliance repair in {len(CITY)}+ Northern Virginia cities, including Fairfax, Alexandria, Arlington, Springfield, Manassas, Woodbridge, Reston, Ashburn and Leesburg.',
                'service-areas.html', 0, sch) + header(0, 'areas') + f'''
<section class="band phero"><div class="wrap"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Service areas</span></nav>
<h1>Appliance repair service areas</h1><p class="lead">We cover {len(CITY)}+ cities and communities across Fairfax, Prince William, Loudoun and Stafford counties, plus Alexandria and Arlington.</p>
{zip_checker()}</div><div class="bigic">{ic('map-pin')}</div></div></section>
<section class="band"><div class="wrap">{county_blocks(0)}</div></section>
{cta_band(0)}{form_block(0)}''' + footer(0) + scripts(0, zip_map(0))

def contact():
    sch = [BUSINESS, crumbs_schema([('Home', ''), ('Contact', 'contact.html')])]
    return head(f'Contact and Estimates | {SHORT} Enterprises Appliance Repair', f'Request an appliance repair estimate from {BIZ}, or call {PHONE}. {HOURS}. Serving Northern Virginia.',
                'contact.html', 0, sch) + header(0, 'contact') + f'''
<section class="band phero"><div class="wrap"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Contact</span></nav>
<h1>Contact us</h1><p class="lead">Call {PHONE} during business hours, or send an estimate request any time and we&rsquo;ll get back to you.</p></div>
<div class="bigic">{ic('phone')}</div></div></section>
{form_block(0, 'Request an estimate')}''' + footer(0) + scripts(0)

def not_found():
    return head(f'Page not found | {SHORT} Enterprises', 'This page could not be found.', '404.html', 0, []) + header(0) + f'''
<section class="band phero"><div class="wrap"><div><h1>Page not found</h1><p class="lead">That page doesn&rsquo;t exist. Try our services, or call us at {PHONE}.</p>
<div class="cta"><a class="btn sun" href="index.html">Go to home</a><a class="btn ghost" href="services.html">See services</a></div></div></div></section>''' + footer(0) + scripts(0)

# ---------------- WRITE ----------------
def write(path, s):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(s)

def main():
    os.makedirs(OUT, exist_ok=True)
    pages = {'index.html': home(), 'services.html': services_index(), 'service-areas.html': areas_index(), 'contact.html': contact(), '404.html': not_found()}
    for s in SERVICES: pages[f'services/{s["slug"]}.html'] = service_page(s)
    for k, c in enumerate(CITY): pages[f'areas/{c["slug"]}.html'] = city_page(c, k)
    for p, s in pages.items(): write(p, s)
    write('css/style.css', open(os.path.join(HERE, 'assets/style.css')).read())
    write('js/main.js', open(os.path.join(HERE, 'assets/main.js')).read())
    write('favicon.svg', LOGO_SVG.replace('width="42" height="42" ', 'xmlns="http://www.w3.org/2000/svg" '))
    today = date.today().isoformat()
    urls = ''.join(f'<url><loc>{SITE_URL}/{"" if p == "index.html" else p}</loc><lastmod>{today}</lastmod></url>' for p in pages if p != '404.html')
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')
    write('.htaccess', 'ErrorDocument 404 /404.html\n<IfModule mod_expires.c>\nExpiresActive On\nExpiresByType text/css "access plus 30 days"\nExpiresByType application/javascript "access plus 30 days"\nExpiresByType image/jpeg "access plus 90 days"\nExpiresByType image/webp "access plus 90 days"\n</IfModule>\n')
    os.makedirs(os.path.join(OUT, 'images/slides'), exist_ok=True)
    write('images/README.txt', 'Drop photos here (JPG, about 1920x1080 for slides, under 300 KB each):\n'
          '  images/slides/slide-1.jpg  Home / technician at work\n  images/slides/slide-2.jpg  Refrigerator or ice maker\n'
          '  images/slides/slide-3.jpg  Washer and dryer\n  images/slides/slide-4.jpg  Gas range or oven\n'
          '  images/technician.jpg      Portrait (4:5) of the technician or van\n  images/og.jpg              1200x630 image for link previews\n'
          'Any slot without a photo falls back to the blue icon design automatically.\n')
    print(f'Built {len(pages)} pages into {OUT}')

if __name__ == '__main__':
    main()
