# -*- coding: utf-8 -*-
"""Service areas, about, faq, contact, blog, legal, machine files."""
from core import *
from build1 import wave, CHEM_TABLE, SERVICE_LOG

LOCAL = {
 "oviedo": dict(
   hook="Oviedo is home. Our shop, our first customers and most of our routes start here.",
   detail="""<p>Oviedo pools have one dominant problem and it has leaves on it. The live oak
canopy through Alafaya Woods, Twin Rivers, Live Oak Reserve and the older streets off Broadway
drops catkins in late winter, acorns in fall and something in between the rest of the year.
Screen enclosures help, but the pollen still gets through the mesh and loads your filter.</p>
<p>The other Oviedo pattern is newer construction with salt systems. Great equipment, but a
salt cell that never gets checked scales up quietly and stops producing right when you need it
in June. We check cell output and salt level on every visit here.</p>""",
   hoods="Alafaya Woods, Live Oak Reserve, Twin Rivers, Kingsbridge, Remington Oaks, Riverside Landings and downtown Oviedo",
   quirk="Heavy oak litter and a lot of salt systems"),

 "winter-springs": dict(
   hook="Ten minutes from the shop, so Winter Springs gets some of our tightest scheduling.",
   detail="""<p>Tuscawilla is the story here. Mature oaks over screened cages built in the
eighties and nineties, which means two things: constant organic debris and screen enclosures
old enough that panels are failing. Once the screen goes, the debris load on the pool jumps
overnight and owners usually blame the pool guy before they notice the hole.</p>
<p>A lot of Winter Springs pools are also on original plaster or an old resurface. We watch
calcium hardness and pH closely on those, because water that runs even slightly aggressive
will pull calcium out of the finish and leave you with an etched, rough surface that costs
thousands to fix.</p>""",
   hoods="Tuscawilla, Highlands, Oak Forest, Winding Hollow, Parkstone and the Hayes Road corridor",
   quirk="Older screened cages and aging plaster"),

 "lake-mary": dict(
   hook="Lake Mary is a core route day for us, and one of the areas we get called into most.",
   detail="""<p>Lake Mary and Heathrow have a lot of newer, larger pools with real equipment:
variable speed pumps, salt systems, heaters, automation panels. That is good news and bad news.
The equipment is efficient and quiet, and it also has more things that can be set wrong. We see
plenty of pools running a variable speed pump at a speed too low to actually turn the water
over, because someone set it for the power bill and not for the pool volume.</p>
<p>The other Lake Mary pattern is relocation. A lot of these homes change hands, and a pool that
sat through a vacant listing period usually needs a reset before it goes onto a normal weekly
schedule. We will tell you honestly whether yours needs one.</p>""",
   hoods="Heathrow, Timacuan, Greenwood Lakes, Magnolia Plantation, Cardinal Oaks and the Markham Woods corridor",
   quirk="Newer equipment set up wrong and post sale resets"),

 "longwood": dict(
   hook="Big lots, big trees and some of the prettiest backyards in Seminole County.",
   detail="""<p>Wekiva and Sweetwater Oaks are beautiful and brutal on a pool. Dense tree cover
means constant organic load, which eats chlorine, feeds algae and drives phosphates up after
every storm. Pools here need real pump run time in summer, not the six hours someone set in
2011 to save on the power bill.</p>
<p>Longwood also has a fair number of pools on well water or with irrigation overspray hitting
the pool. Both push iron and hardness into the water, which shows up as staining on the plaster
or a brown ring at the waterline. That is a chemistry problem with a chemistry fix, not
something a brush is going to solve.</p>""",
   hoods="Sweetwater Oaks, Wekiva Cove, The Springs, Alaqua, Sabal Point and Longwood Club",
   quirk="Heavy tree cover, staining from iron and irrigation"),

 "sanford": dict(
   hook="Historic downtown pools and newer subdivisions, with water that is harder than most.",
   detail="""<p>Sanford is hard water country. Higher calcium in the fill water means scale on
tile, scale on the salt cell and a cloudy cast that no amount of chlorine fixes. If your tile
line has a white crust you can scratch with a fingernail, that is calcium and it is a Sanford
signature.</p>
<p>Downtown and the older streets around Loch Arbor have some genuinely old pools. Original
plaster, original plumbing, sometimes a filter older than the person who owns it. We are happy
to work on them, and we will be straight with you about what is worth repairing and what is
throwing money at a system near the end of its life.</p>""",
   hoods="Loch Arbor, Historic Downtown Sanford, Mayfair, Celery Estates, Riverside Oaks and Lake Forest",
   quirk="High calcium hardness and older equipment"),

 "casselberry": dict(
   hook="Lake neighborhoods and mature streets, ten minutes off our main north to south run.",
   detail="""<p>Casselberry pools sit under a heavy oak canopy in most of the older
neighborhoods, and a lot of them back up to one of the lakes. Lakefront lots get more organic
debris, more wind blown material and more phosphate load from surrounding yards. Phosphates do
not turn a pool green on their own, but they are fertilizer for algae the moment chlorine
slips.</p>
<p>We also see a lot of older single speed pumps still running here. If yours is loud enough
that you can hear it from inside the house, it is probably a bearing on the way out, and
that is worth catching before it seizes in August.</p>""",
   hoods="Deer Run, Sausalito, Lake Kathryn, Legacy Park, Howell Branch and Winter Park Estates",
   quirk="Lakefront debris, phosphates and aging single speed pumps"),

 "chuluota": dict(
   hook="Rural lots, well water and pools that see almost no neighbors.",
   detail="""<p>Chuluota is well water territory, and well water changes the whole conversation.
Iron in the fill water stains plaster brown or green. High hardness scales the tile and the salt
cell. Neither is a cleaning problem and neither gets solved by adding more chlorine, which is
usually what someone tried before they called us.</p>
<p>Big lots also mean big tree lines, more wind blown debris and more wildlife in the pool.
We are used to it. If you are out this way, tell us about your fill water source when you call
and we will test it, not just the pool.</p>""",
   hoods="Chuluota proper, Lake Mills, Curryville Road, Fort Christmas Road and the surrounding acreage",
   quirk="Well water, iron staining and high hardness"),

 "winter-park": dict(
   hook="Just over the county line, and a distinct set of pool problems.",
   detail="""<p>Winter Park has older, architecturally serious homes with pools to match:
custom shapes, original tile, decorative finishes, and side yard access that a full size truck
cannot always use. We work these pools carefully because the finishes are expensive and
aggressive chemistry or the wrong brush will do permanent damage.</p>
<p>The other Winter Park factor is the tree canopy, which is the whole point of living there
and the reason your skimmer basket is full every week. Pools here almost always need a longer
pump schedule and more attention to filter pressure than a wide open new construction pool
would.</p>""",
   hoods="Windsong, the Via neighborhoods, Winter Park Pines, Orwin Manor and Aloma",
   quirk="Historic finishes, tight access and dense canopy"),
}


def area_pages():
    # hub
    trail = [("Home", "/"), ("Service Areas", "/service-areas/")]
    cards = "".join(
        f'<article class="card"><h3><a href="/service-areas/{a[0]}/" '
        f'style="text-decoration:none;color:inherit">{a[1]}, FL</a></h3>'
        f'<p class="mono sm" style="color:#5b7386">{a[2]} &middot; {a[3]}</p>'
        f'<p>{LOCAL[a[0]]["quirk"]}.</p>'
        f'<a class="go" href="/service-areas/{a[0]}/">Pool service in {a[1]} &rarr;</a></article>'
        for a in AREAS)
    nodes = [business_node(), breadcrumbs(trail)]
    html = head("/service-areas/",
                "Pool Service Areas in Seminole County FL | Gil Pool Service",
                "Gil Pool Service provides pool cleaning and repair in Oviedo, Winter Springs, "
                "Lake Mary, Longwood, Sanford, Casselberry, Chuluota and Winter Park, Florida.",
                nodes)
    html += header("/service-areas/")
    html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">Service areas</p>
  <h1>Where Gil Pool Service runs routes</h1>
  <p>We stay inside Seminole County and the north edge of Orange County on purpose. Tight
     routes are how you get the same tech every week and a same day answer when a pump dies.</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap">
  {answer("Gil Pool Service covers Oviedo, Winter Springs, Lake Mary, Longwood, Sanford, "
          "Casselberry, Chuluota and Winter Park, Florida. That is most of Seminole County plus "
          "the north edge of Orange County. Weekly service, green pool cleanup, filter cleaning "
          "and equipment repair are available throughout the entire service area.")}
  <div class="grid g3">{cards}</div>
  <p style="margin-top:1.8rem">Close to the edge of the map? <a href="/contact/">Call and ask.</a>
     We would rather tell you honestly that you are outside our range than take the job and be
     late to you every week.</p>
</div></section>"""
    html += footer()
    write("/service-areas/", html, "0.9")

    # individual cities
    for slug, city, county, zips, lat, lng, _anchor in AREAS:
        L = LOCAL[slug]
        path = "/service-areas/%s/" % slug
        trail = [("Home", "/"), ("Service Areas", "/service-areas/"),
                 ("%s, FL" % city, path)]
        faqs = [
            (f"Do you offer weekly pool service in {city}, FL?",
             f"Yes. {city} is inside our regular weekly route area. You get a fixed service day, "
             f"the same tech each week, chemicals included in the monthly price and a photo log "
             f"with your actual chemical readings sent after every visit."),
            (f"How much does pool service cost in {city}?",
             f"Weekly pool service in {city} typically runs $130 to $220 a month depending on "
             f"pool size, tree cover and whether you have a screen enclosure. Chemicals are "
             f"included. We give you a firm number after we look at the pool."),
            (f"How fast can you get to a broken pump in {city}?",
             f"Usually one to two business days. {city} is inside our core service area, and a "
             f"dead pump in a Florida summer is treated as urgent because a pool with no "
             f"circulation can go green in under a week."),
            (f"What is the most common pool problem in {city}?",
             f"{L['quirk']}. That is what we watch for first on {city} pools, because catching "
             f"it early is the difference between an adjustment and a repair."),
        ]
        nodes = [business_node(),
                 service_node("Pool cleaning and repair in %s, FL" % city,
                              "Weekly pool service, green pool cleanup, filter cleaning and "
                              "equipment repair in %s, %s, Florida." % (city, county),
                              path, area_names=[city], service_type="Pool cleaning service"),
                 breadcrumbs(trail), faq_node(faqs)]
        svc = "".join(f'<li><a href="/services/{s}/">{n}</a> in {city}</li>'
                      for s, n, _ in SERVICES)
        near = "".join(f'<li><a href="/service-areas/{a[0]}/">{a[1]}, FL</a></li>'
                       for a in AREAS if a[0] != slug)

        html = head(path,
                    f"Pool Service in {city}, FL | Gil Pool Service",
                    f"Weekly pool cleaning, green pool cleanup and equipment repair in {city}, FL "
                    f"({zips}). Same tech every week, no contract. Call (407) 687-6710.",
                    nodes)
        html += header("/service-areas/")
        html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">{city} &middot; {county} &middot; {zips}</p>
  <h1>Pool service in {city}, Florida</h1>
  <p>{L['hook']}</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap narrow prose">
  {answer(f"Gil Pool Service provides weekly pool cleaning, green pool cleanup, filter cleaning "
          f"and equipment repair in {city}, Florida and the surrounding {county} area. Weekly "
          f"service includes chemicals, a full cleaning checklist and a photo log with your "
          f"chemical readings. Typical cost is $130 to $220 a month. Call (407) 687-6710.")}
  <h2>What {city} pools deal with</h2>
  {L['detail']}
  <h2>Neighborhoods we serve in {city}</h2>
  <p>{L['hoods']}, plus the surrounding {zips} area. If you are nearby and not listed, call and
     we will tell you straight whether you are on a route.</p>
  <h2>Services available in {city}</h2>
  <ul>{svc}</ul>
  <h2>What a {city} weekly visit looks like</h2>
</div></section>
<section class="sec sec-paper"><div class="wrap narrow">
  {SERVICE_LOG}
  <h2 style="margin-top:2.4rem">Water targets we hold on every {city} pool</h2>
  {CHEM_TABLE}
</div></section>
{faq_html(faqs, f"Pool service questions from {city} owners")}
<section class="sec"><div class="wrap narrow">
  <h2>Nearby areas we also serve</h2>
  <ul class="arealist" style="margin-top:1rem">{near}</ul>
</div></section>
"""
        html += footer()
        write(path, html, "0.8")


def about():
    path = "/about/"
    trail = [("Home", "/"), ("About", path)]
    faqs = [
        ("Who owns Gil Pool Service?",
         "Gil Pool Service LLC was founded in May 2023 by Louis Erik Gil and is based in Oviedo, "
         "Florida. It is a family owned business, not a franchise and not a national chain."),
        ("Are you insured?",
         "Yes. Gil Pool Service carries liability insurance and can provide a certificate of "
         "insurance to homeowners, HOA boards or property managers on request."),
        ("How big is the company?",
         "Small on purpose. Staying small is what lets us keep the same tech on the same route "
         "every week, which is the single thing customers tell us the last company got wrong."),
    ]
    nodes = [business_node(), breadcrumbs(trail), faq_node(faqs),
             {"@type": "AboutPage", "@id": SITE + path + "#page",
              "url": SITE + path, "name": "About Gil Pool Service",
              "about": {"@id": SITE + "/#business"}}]
    html = head(path, "About Gil Pool Service | Family Owned in Oviedo, FL",
                "Gil Pool Service LLC is a family owned pool company founded in 2023 in Oviedo, "
                "FL. Weekly service, repairs and HOA maintenance across Seminole County.",
                nodes, og_type="profile")
    html += header(path)
    html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">About</p>
  <h1>A family business that got tired of the corporate version</h1>
  <p>Gil Pool Service started in 2023 with one truck, a handful of pools in Oviedo and a
     simple idea: show up, do the whole job, and prove it.</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap narrow prose">
  {answer("Gil Pool Service LLC is a family owned pool cleaning and repair company founded in "
          "May 2023 by Louis Erik Gil and based in Oviedo, Florida. The company serves "
          "residential, commercial and HOA pools across Seminole County with weekly "
          "maintenance, green pool recovery, filter cleaning and equipment repair.")}
  <h2>Why we started</h2>
  <p>We came out of the corporate world and did not miss it. What we did notice, as pool owners
     and as neighbors, is that almost everybody had the same complaint about pool service. Not
     that it was expensive. That they had no idea whether anyone had actually been there.</p>
  <p>So the business got built around that. Fixed service day. Same tech. Full checklist every
     visit, not the parts that are quick. Photos and real chemical readings sent to your phone
     before we leave the property. And no contract, because if the water stops looking right you
     should be able to leave without a lawyer.</p>

  <h2>How we run</h2>
  <ul>
    <li><b>Tight routes.</b> We stay inside Seminole County and the north edge of Orange County.
        That is not modesty, it is math. Wide routes mean rushed stops.</li>
    <li><b>Small on purpose.</b> Growth that costs us the same tech per pool is growth we do not
        want.</li>
    <li><b>We say when nothing is wrong.</b> A pump with rust on the housing and three good
        seasons left gets left alone. Telling you that is worth more than a sale.</li>
    <li><b>Everything gets written down.</b> Readings, pressures, notes. When something drifts
        over six weeks, the log is what catches it.</li>
  </ul>

  <h2>The details</h2>
  <div class="tblwrap"><table class="tbl">
  <caption>Gil Pool Service LLC</caption>
  <tbody>
  <tr><th scope="row">Legal name</th><td>Gil Pool Service LLC</td></tr>
  <tr><th scope="row">Owner</th><td>Louis Erik Gil</td></tr>
  <tr><th scope="row">Founded</th><td>May 2023</td></tr>
  <tr><th scope="row">Based in</th><td>Oviedo, Florida 32765</td></tr>
  <tr><th scope="row">Service area</th><td>Seminole County and north Orange County</td></tr>
  <tr><th scope="row">Serves</th><td>Residential, commercial and HOA pools</td></tr>
  <tr><th scope="row">BBB rating</th><td>A+</td></tr>
  <tr><th scope="row">Phone</th><td>{PHONE_DISPLAY}</td></tr>
  </tbody></table></div>
  <p class="sm mono">Certificate of insurance available on request.</p>
</div></section>
{faq_html(faqs)}
"""
    html += footer()
    write(path, html, "0.7")


def faq_page():
    path = "/faq/"
    trail = [("Home", "/"), ("FAQ", path)]
    faqs = [
        ("How much does pool service cost in Seminole County, Florida?",
         "Weekly residential pool service typically runs $130 to $220 a month with chemicals "
         "included. Pool size, tree cover, whether you have a screen enclosure and whether there "
         "is an attached spa are what move the number. Green pool cleanups run $250 to $600 and "
         "are quoted separately."),
        ("How often should a pool be cleaned in Florida?",
         "Weekly, year round. Florida sun destroys unstabilized chlorine within hours and warm "
         "water grows algae fast. A pool left 14 days between visits in summer spends the second "
         "week effectively unprotected."),
        ("What are the correct chemical levels for a Florida pool?",
         "Free chlorine 2 to 4 ppm, pH 7.4 to 7.6, total alkalinity 80 to 120 ppm, calcium "
         "hardness 200 to 400 ppm and cyanuric acid 30 to 50 ppm. Salt pools should hold 2,700 "
         "to 3,400 ppm of salt."),
        ("Do you require a contract?",
         "No. Gil Pool Service is month to month. Cancel with a phone call."),
        ("Are chemicals included in the monthly price?",
         "Yes. Standard chlorine, acid, shock, stabilizer and balancing chemicals are included. "
         "Specialty treatments are quoted separately and explained before we use them."),
        ("Will the same technician service my pool each week?",
         "Yes. You get a fixed day and a fixed tech. That continuity is how small problems get "
         "caught before they become repairs."),
        ("Do you service pools in the winter?",
         "Yes, and we recommend it. Central Florida pools stay warm enough that algae never "
         "fully stops. Pausing service from December through February usually costs more in a "
         "spring cleanup than it saved."),
        ("How long should I run my pool pump in Florida?",
         "Enough to turn the water over at least once a day. On most residential pools that is "
         "roughly 8 to 12 hours in summer and 6 to 8 in winter for a single speed pump, or "
         "longer at low speed on a variable speed pump. Exact run time depends on pool volume "
         "and pump flow rate."),
        ("Can I swim right after service?",
         "Usually within about 20 to 30 minutes, once chemicals have circulated. If we shock the "
         "pool or add a specialty treatment we will tell you exactly how long to wait."),
        ("Do you work on saltwater pools?",
         "Yes. Salt pools are extremely common in Central Florida. We monitor salt level, check "
         "cell output and clean scaled cells, and we replace cells when they reach end of life."),
        ("What if my pool is green right now?",
         "Call us. Most Central Florida green pools clear in three to five days. We quote the "
         "job, not the number of days, so it does not cost more if the pool fights us."),
        ("Do you serve HOA and commercial pools?",
         "Yes. Commercial, condo and HOA pools get documented visits with chemical readings, "
         "photos and reporting your board or property manager can hand to an inspector."),
        ("What areas do you cover?",
         "Oviedo, Winter Springs, Lake Mary, Longwood, Sanford, Casselberry, Chuluota and Winter "
         "Park, Florida, plus the surrounding Seminole County and north Orange County area."),
        ("How do I get a quote?",
         "Call or text (407) 687-6710, or use the quote form. We look at the pool, test the "
         "water, check the equipment and give you a flat monthly number, usually the same day."),
    ]
    nodes = [business_node(), breadcrumbs(trail), faq_node(faqs)]
    html = head(path,
                "Pool Service FAQ | Costs & Chemicals | Gil Pool Service",
                "Answers on pool service in Seminole County FL: cost, chemical levels, pump run "
                "times, contracts, green pools, salt systems and HOA service.", nodes)
    html += header(path)
    html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">FAQ</p>
  <h1>Straight answers about pool service in Central Florida</h1>
  <p>Prices, chemistry, scheduling and the questions people are slightly embarrassed to ask.
     Do not be. Everybody's pool has gone green at least once.</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap narrow">
  {answer("Weekly pool service in Seminole County, Florida typically costs $130 to $220 a month "
          "with chemicals included. Pools here need weekly service year round because Florida "
          "sun burns off chlorine within hours. Target chemistry is free chlorine 2 to 4 ppm, "
          "pH 7.4 to 7.6 and total alkalinity 80 to 120 ppm.")}
  {"".join('<details class="faq"><summary><h3>%s</h3></summary><div><p>%s</p></div></details>'
           % (q, a) for q, a in faqs)}
</div></section>
<section class="sec sec-paper"><div class="wrap narrow">
  <h2>Full chemistry reference</h2>
  {CHEM_TABLE}
</div></section>
"""
    html += footer()
    write(path, html, "0.8")


def contact():
    path = "/contact/"
    trail = [("Home", "/"), ("Contact", path)]
    nodes = [business_node(), breadcrumbs(trail),
             {"@type": "ContactPage", "@id": SITE + path + "#page",
              "url": SITE + path, "name": "Contact Gil Pool Service",
              "about": {"@id": SITE + "/#business"}}]
    city_opts = "".join('<option>%s</option>' % a[1] for a in AREAS)
    svc_opts = "".join('<option>%s</option>' % n for _, n, _ in SERVICES)
    html = head(path, "Contact Gil Pool Service | Oviedo FL | (407) 687-6710",
                "Get a free pool service quote in Oviedo, Lake Mary, Winter Springs and across "
                "Seminole County FL. Call or text (407) 687-6710 or send us the details of your "
                "pool.", nodes)
    html += header(path)
    html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">Contact</p>
  <h1>Tell us about the pool</h1>
  <p>Call, text, or send the details below. You get a real number back, usually the same day,
     and nobody is going to chase you with follow up calls.</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap">
  <div class="grid g2" style="gap:2.4rem;align-items:start">
    <div>
      {answer("Call or text Gil Pool Service at (407) 687-6710, or email "
              "gilpoolservice@gmail.com. We serve Oviedo, Winter Springs, Lake Mary, Longwood, "
              "Sanford, Casselberry, Chuluota and Winter Park, Florida. Quotes are free, "
              "estimates are usually same day, and there is no contract to sign.")}
      <div class="tblwrap"><table class="tbl">
      <caption>How to reach us</caption>
      <tbody>
      <tr><th scope="row">Phone or text</th><td><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></td></tr>
      <tr><th scope="row">Email</th><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
      <tr><th scope="row">Based in</th><td>Oviedo, Florida 32765</td></tr>
      <tr><th scope="row">Hours</th><td>Monday to Friday 8:00 to 5:00<br>Saturday 9:00 to 1:00</td></tr>
      <tr><th scope="row">Emergency repairs</th><td>Call. A dead pump in July does not wait for Monday.</td></tr>
      </tbody></table></div>
      <p class="sm">Fastest way to get a number: text a photo of the pool and the equipment pad
         to {PHONE_DISPLAY}. Half the time we can quote from that.</p>
    </div>
    <div>
      <form class="form" id="quoteForm" novalidate>
        <h2 style="margin-bottom:.2rem">Request a quote</h2>
        <p class="form-note">Free, no obligation, no follow up spam.</p>
        <div class="row">
          <div class="field"><label for="f-name">Name</label>
            <input id="f-name" name="name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="f-phone">Phone</label>
            <input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
        </div>
        <div class="field"><label for="f-email">Email</label>
          <input id="f-email" name="email" type="email" autocomplete="email"></div>
        <div class="row">
          <div class="field"><label for="f-address">Service address</label>
            <input id="f-address" name="address" type="text" autocomplete="street-address"></div>
          <div class="field"><label for="f-city">City</label>
            <select id="f-city" name="city">{city_opts}<option>Other</option></select></div>
        </div>
        <div class="row">
          <div class="field"><label for="f-service">What do you need</label>
            <select id="f-service" name="service">{svc_opts}<option>Not sure yet</option></select></div>
          <div class="field"><label for="f-pooltype">Pool type</label>
            <select id="f-pooltype" name="pooltype">
              <option>Chlorine</option><option>Saltwater</option>
              <option>Pool and spa</option><option>Not sure</option></select></div>
        </div>
        <div class="field"><label for="f-message">Tell us what is going on</label>
          <textarea id="f-message" name="message"
            placeholder="Roughly how big is the pool? Screened or open? Is it green right now? Anything making noise?"></textarea></div>
        <!-- Honeypot. Hidden from people, irresistible to bots. Do not remove. -->
        <div class="hp" aria-hidden="true">
          <label for="f-website">Website</label>
          <input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off">
        </div>
        <button class="btn btn-call" type="submit" id="quoteSubmit"
                data-cta="form-submit">Send my details</button>
        <p class="form-note" id="formMsg" hidden></p>
        <p class="form-note">Prefer to talk? Call or text
          <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
      </form>
    </div>
  </div>
</div></section>
<section class="sec sec-paper"><div class="wrap">
  <h2>Service area</h2>
  <p>Seminole County and the north edge of Orange County, Florida.</p>
  <ul class="arealist" style="margin-top:1.2rem">
  {"".join(f'<li><a href="/service-areas/{a[0]}/">{a[1]}, FL<span>{a[3]}</span></a></li>' for a in AREAS)}
  </ul>
</div></section>
"""
    html += footer()
    write(path, html, "0.9")


# =============================================================== BLOG
POSTS = [
 dict(slug="ideal-pool-chemical-levels-florida",
      title="Ideal Pool Chemical Levels for Florida Pools (2026)",
      desc="The correct chlorine, pH, alkalinity, calcium hardness, cyanuric acid and salt "
           "levels for Central Florida pools, and what happens when each one drifts.",
      h1="Ideal pool chemical levels for Florida pools",
      date="2026-04-14", read="7",
      ans="Florida pools should hold free chlorine at 2 to 4 ppm, pH at 7.4 to 7.6, total "
          "alkalinity at 80 to 120 ppm, calcium hardness at 200 to 400 ppm and cyanuric acid at "
          "30 to 50 ppm. Salt pools also need 2,700 to 3,400 ppm of salt. Test at least weekly.",
      body=f"""
<p>Most pool advice online is written for the whole country, which makes it half wrong here.
Florida has intense UV nine months a year, water temperatures in the high 80s all summer,
afternoon storms that dilute everything, and fill water that varies a lot between city supply
and a well. Those four things change what "balanced" means.</p>
{CHEM_TABLE}

<h2>Free chlorine: 2 to 4 ppm</h2>
<p>This is your sanitizer. Below 1 ppm you are not protected, and in an 88 degree pool that is a
same day problem. The mistake Florida owners make is testing chlorine and stopping there.
Chlorine reading fine while the pool is still going green almost always means the cyanuric acid
is wrong.</p>

<h2>pH: 7.4 to 7.6</h2>
<p>pH controls how effective your chlorine actually is. At 8.0, a large share of your chlorine
is sitting there chemically useless. High pH also clouds the water and drives scale. Low pH,
under about 7.2, eats plaster, grout, metal fittings and pump seals. Salt pools drift high on
pH constantly, which is why acid is the chemical we carry the most of.</p>

<h2>Total alkalinity: 80 to 120 ppm</h2>
<p>Alkalinity is the shock absorber for pH. When it is low, pH swings wildly every time it rains
or you add anything. When it is high, pH creeps up and refuses to come down. If you are
constantly fighting pH, fix alkalinity first and the pH problem usually solves itself.</p>

<h2>Calcium hardness: 200 to 400 ppm</h2>
<p>Water is going to get its calcium from somewhere. If it is not in the water, it comes out of
your plaster, and you end up with an etched, rough finish. Too high, which is common on well
water around Sanford and Chuluota, and you get scale on tile, in the heater and on the salt
cell.</p>

<h2>Cyanuric acid: 30 to 50 ppm</h2>
<p>This is the single most misunderstood number in Florida pool care. CYA is sunscreen for
chlorine. Without it, direct summer sun can destroy a large fraction of your free chlorine in a
few hours. With too much of it, usually from years of trichlor tabs which add CYA every time
they dissolve, your chlorine is present on the test but chemically locked up.</p>
<p>Once CYA is above roughly 80 to 100 ppm, the only real fix is partial drain and refill.
There is no chemical that reliably removes it. That is why we watch it all season instead of
discovering it in July.</p>

<h2>Salt: 2,700 to 3,400 ppm</h2>
<p>Salt pools are everywhere in Central Florida. Below about 2,700 ppm most cells throttle down
or stop producing, and running a cell in low salt shortens its life. Rain, splash out and
backwashing all dilute salt through the summer, so it needs checking, not assuming.</p>

<h2>How often should you test?</h2>
<ul>
<li><b>Weekly at minimum</b> for chlorine and pH.</li>
<li><b>Monthly</b> for alkalinity and calcium hardness.</li>
<li><b>Every few months</b> for cyanuric acid, and any time chlorine seems ineffective.</li>
<li><b>After every heavy storm</b> and after any pool party with a lot of swimmers.</li>
</ul>
<p>Test strips are fine for a quick check. For anything you are going to make a decision on,
use a drop based kit or have it tested properly. Strips that have been sitting in a hot garage
since last summer are not telling you the truth.</p>

<h2>The short version</h2>
<p>Chlorine kills things. pH decides whether the chlorine works. Alkalinity keeps pH still.
Calcium protects your finish. CYA protects your chlorine from the sun. Salt feeds the cell. Get
those six right and Florida pool care stops being mysterious.</p>
<p>If you would rather not think about any of it,
<a href="/services/weekly-pool-service/">weekly service</a> covers all six every week and sends
you the readings.</p>
"""),

 dict(slug="how-long-run-pool-pump-florida",
      title="How Long Should You Run a Pool Pump in Florida?",
      desc="Pool pump run times for Florida: how many hours a day in summer and winter, single "
           "speed versus variable speed, and what happens when you cut run time to save money.",
      h1="How long should you run a pool pump in Florida?",
      date="2026-05-22", read="6",
      ans="Most Florida pools need 8 to 12 hours of pump run time a day in summer and 6 to 8 in "
          "winter with a single speed pump, or longer at low speed with a variable speed pump. "
          "The real target is turning over the full pool volume at least once every 24 hours.",
      body="""
<h2>The rule is turnover, not hours</h2>
<p>Hours are a shortcut. What actually matters is whether your pump moves the entire volume of
the pool through the filter at least once a day. A 15,000 gallon pool with a pump moving 50
gallons per minute needs about five hours to turn over once. That same pool with a clogged
filter and a pump moving 25 gallons per minute needs ten.</p>
<p>That is why the honest answer to "how many hours" is always a range. Your filter condition
changes it week to week.</p>

<div class="tblwrap"><table class="tbl">
<caption>Practical Florida pump run times</caption>
<thead><tr><th scope="col">Season</th><th scope="col">Single speed</th><th scope="col">Variable speed</th><th scope="col">Why</th></tr></thead>
<tbody>
<tr><th scope="row">Summer, June to September</th><td class="n">10 to 12 hrs</td><td class="n">14 to 24 hrs low speed</td><td>Warm water, heavy algae pressure, daily storms</td></tr>
<tr><th scope="row">Spring and fall</th><td class="n">8 to 10 hrs</td><td class="n">12 to 16 hrs low speed</td><td>Pollen in spring, leaf drop in fall</td></tr>
<tr><th scope="row">Winter, December to February</th><td class="n">6 to 8 hrs</td><td class="n">8 to 12 hrs low speed</td><td>Cooler water slows algae, but it does not stop</td></tr>
</tbody></table></div>

<h2>Why variable speed pumps run longer, not shorter</h2>
<p>This surprises people. A variable speed pump saves money by running slowly for a long time
rather than fast for a short time. Power draw does not scale linearly with speed, so halving
the speed cuts energy use dramatically while only reducing flow proportionally. Running 16 hours
at low speed can cost meaningfully less than 8 hours at full speed and gives you better
filtration and better chemical distribution.</p>
<p>The mistake we find on Lake Mary and Heathrow pools constantly is a variable speed pump set
to a speed so low it never actually completes a turnover. It is quiet, the bill is small, and
the pool is slowly losing the fight.</p>

<h2>Should you run the pump at night or during the day?</h2>
<p>Day, mostly. Two reasons. Chlorine is under the most attack from UV during daylight, so
circulation and any feeder or salt cell output are most useful then. And algae photosynthesizes
in daylight, so that is when you want water moving. If you are on a time of use electric rate,
split it: a block in the morning and a block in the late afternoon.</p>

<h2>What happens if you cut run time to save money</h2>
<ul>
<li>Chemicals stop distributing evenly, so you get pockets of untreated water in corners, steps
and behind the ladder.</li>
<li>A salt cell only produces chlorine when the pump runs. Cutting run time cuts your chlorine
production by exactly the same proportion.</li>
<li>Debris settles instead of reaching the skimmer, so it decomposes in the pool and consumes
more chlorine.</li>
<li>You save maybe fifteen dollars a month and pay for a $300 green pool cleanup in August.</li>
</ul>

<h2>Quick check on your own pool</h2>
<ol class="steps">
<li><h3>Find your pool volume</h3><p>Length times width times average depth times 7.5 for a
rectangular pool. Close is good enough.</p></li>
<li><h3>Find your pump flow rate</h3><p>On the pump plate or the manual. If you have no idea,
a typical residential pump moves 40 to 70 gallons per minute at full speed.</p></li>
<li><h3>Divide</h3><p>Volume divided by (flow times 60) gives you hours for one turnover. Run at
least that. In summer, run more.</p></li>
</ol>
<p>If your filter pressure is running high, none of this math holds, because your real flow rate
is lower than the label says. That is worth a
<a href="/services/pool-filter-cleaning/">filter cleaning</a> before you touch the timer.</p>
"""),

 dict(slug="florida-hurricane-pool-preparation",
      title="Pool Care Before and After a Florida Hurricane",
      desc="What to do with your pool before a hurricane and how to recover it afterward. "
           "Why you should not drain it, how to protect equipment and how to clear the water.",
      h1="Pool care before and after a Florida hurricane",
      date="2026-06-03", read="6",
      ans="Do not drain your pool before a hurricane. A partially drained pool can float out of "
          "the ground in saturated soil. Instead, lower the water a foot at most, shock the "
          "pool, shut off power at the breaker, and move loose furniture into the water or "
          "inside the house.",
      body="""
<p>Hurricane season runs June 1 through November 30, and every year we get the same question in
the 48 hours before a storm. Here is the short version, then the reasoning.</p>

<h2>Before the storm</h2>
<ol class="steps">
<li><h3>Do not drain the pool</h3><p>This is the single most damaging piece of bad advice that
circulates every season. Ground saturated by a foot of rain exerts enormous upward pressure. An
empty or low pool has nothing holding it down and the shell can lift, crack or pop out of the
ground entirely. The water in your pool is what keeps your pool in the ground.</p></li>
<li><h3>Lower the water a foot at most</h3><p>If heavy rain is forecast and your pool is already
at the top of the tile, drop it about 12 inches so it does not overflow onto the deck and into
the equipment pad. That is all.</p></li>
<li><h3>Shock the pool and balance it</h3><p>Storm water brings organic debris, runoff and
contamination. Going into the storm with high chlorine buys you a few days of protection while
the power is out.</p></li>
<li><h3>Kill power at the breaker</h3><p>Turn off the pump, heater and any automation at the
breaker, not just at the timer. Power surges when the grid comes back are what kill pool
equipment, more often than the wind does.</p></li>
<li><h3>Put the furniture in the pool</h3><p>Counterintuitive and correct. Patio chairs and small
tables in the deep end are safer than the same chairs going through your screen enclosure or a
window. Do not put anything in that will stain or rust badly. Cushions and umbrellas go inside
the house.</p></li>
<li><h3>Leave the screen enclosure alone</h3><p>Do not remove panels. Screen cages are engineered
to let wind pass through. Modifying them changes how they load.</p></li>
<li><h3>Take photos</h3><p>Photograph the pool, deck, cage and equipment pad before the storm.
If you end up filing an insurance claim, before pictures are worth a lot.</p></li>
</ol>

<h2>After the storm</h2>
<ol class="steps">
<li><h3>Check for downed lines and standing water at the pad</h3><p>If there is water around the
equipment or any doubt about the electrical, do not touch the breaker. Call an electrician or
call us.</p></li>
<li><h3>Get the big debris out by hand</h3><p>Branches, roof shingles, fence pieces. Do not run
these through your skimmer or pump. Use a leaf rake, not the vacuum.</p></li>
<li><h3>Restore water level to mid skimmer</h3><p>If the pool overflowed, lower it. If it dropped,
fill it. The pump cannot prime with the water below the skimmer mouth.</p></li>
<li><h3>Restart the pump and run it hard</h3><p>Continuously for the first 24 to 48 hours.
Circulation is what saves the water.</p></li>
<li><h3>Test and shock</h3><p>Expect chlorine at zero and pH out of range. Balance first, then
shock, then keep the filter running and clean it as pressure climbs.</p></li>
<li><h3>Expect a filter cleaning</h3><p>Post storm debris loads a filter fast. If pressure jumps
8 to 10 psi in the first two days, that is normal and it needs cleaning before the water will
clear.</p></li>
</ol>

<h2>How long until it looks normal again?</h2>
<p>A pool that came through with power back on within a day or two usually clears in 2 to 4
days. A pool that sat without circulation for a week is a
<a href="/services/green-pool-cleanup/">green pool cleanup</a>, which runs 3 to 5 days once we
start. Either way, the pool is recoverable. Almost all of them are.</p>

<h2>If you would rather hand it off</h2>
<p>We do storm prep and post storm recovery across Seminole County. In the week after a major
storm we prioritize existing weekly customers first, which is worth knowing when you are
deciding whether to have a pool company on retainer in June.</p>
"""),
]


def blog():
    # index
    path = "/blog/"
    trail = [("Home", "/"), ("Blog", path)]
    nodes = [business_node(), breadcrumbs(trail),
             {"@type": "Blog", "@id": SITE + path + "#blog", "url": SITE + path,
              "name": "Gil Pool Service Blog",
              "publisher": {"@id": SITE + "/#business"},
              "blogPost": [{"@type": "BlogPosting",
                            "headline": p["title"],
                            "url": "%s/blog/%s/" % (SITE, p["slug"]),
                            "datePublished": p["date"]} for p in POSTS]}]
    cards = "".join(
        f'<article class="card"><span class="card-num">{p["date"]} &middot; {p["read"]} min read</span>'
        f'<h3><a href="/blog/{p["slug"]}/" style="text-decoration:none;color:inherit">{p["h1"]}</a></h3>'
        f'<p>{p["desc"]}</p><a class="go" href="/blog/{p["slug"]}/">Read it &rarr;</a></article>'
        for p in POSTS)
    html = head(path, "Pool Care Guides for Central Florida | Gil Pool Service Blog",
                "Practical pool care guides written for Central Florida conditions: chemical "
                "levels, pump run times, hurricane preparation and green pool recovery.", nodes)
    html += header(path)
    html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">Guides</p>
  <h1>Pool care written for this climate, not a national average</h1>
  <p>Everything here comes off pools we actually service in Seminole County. No filler, no
     affiliate links, no articles about winterizing a pool in Minnesota.</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap">
  <div class="grid g3">{cards}</div>
</div></section>"""
    html += footer()
    write(path, html, "0.7", "weekly")

    # posts
    for p in POSTS:
        ppath = "/blog/%s/" % p["slug"]
        trail = [("Home", "/"), ("Blog", "/blog/"), (p["h1"], ppath)]
        nodes = [business_node(), breadcrumbs(trail),
                 {"@type": "BlogPosting", "@id": SITE + ppath + "#post",
                  "headline": p["title"], "description": p["desc"],
                  "url": SITE + ppath,
                  "mainEntityOfPage": {"@type": "WebPage", "@id": SITE + ppath},
                  "datePublished": p["date"], "dateModified": p["date"],
                  "inLanguage": "en-US",
                  "author": {"@type": "Organization", "name": NAME, "url": SITE + "/"},
                  "publisher": {"@id": SITE + "/#business"},
                  "image": OG,
                  "about": {"@id": SITE + "/#business"},
                  "spatialCoverage": {"@type": "Place", "name": "Seminole County, Florida"}}]
        others = "".join(f'<li><a href="/blog/{o["slug"]}/">{o["h1"]}</a></li>'
                         for o in POSTS if o["slug"] != p["slug"])
        html = head(ppath, p["title"], p["desc"], nodes,
                    og_type="article")
        html += header("/blog/")
        html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">Guide &middot; {p['read']} min read</p>
  <h1>{p['h1']}</h1>
  <p>{p['desc']}</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap narrow prose">
  {answer(p['ans'])}
  {p['body']}
  <hr style="border:0;border-top:1px solid var(--line);margin:2.6rem 0">
  <p class="mono sm">Written by the Gil Pool Service crew in Oviedo, Florida.
     Published {p['date']}.</p>
  <h2>More guides</h2>
  <ul>{others}</ul>
</div></section>
<section class="sec sec-paper"><div class="wrap narrow">
  <h2>Would rather not do any of this yourself?</h2>
  <p>That is most of our customers. Weekly service covers all of it, chemicals included, with
     the readings sent to your phone. <a href="/contact/">Get a quote</a> or call
     <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
</div></section>"""
        html += footer()
        write(ppath, html, "0.6")


def thank_you():
    path = "/thank-you/"
    nodes = [business_node()]
    html = head(path, "Thanks, we got it | Gil Pool Service",
                "Your quote request is in. Gil Pool Service will get back to you, "
                "usually the same business day. Call (407) 687-6710 if you need us "
                "sooner.", nodes, noindex=True)
    html += header("")
    html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">Request received</p>
  <h1>Got it. We will be in touch.</h1>
  <p>Your request went straight to us, not to a call center and not to a lead
     broker that sells it to four other companies. You will hear from a real person,
     usually the same business day.</p>
</div></section>
<section class="sec"><div class="wrap narrow prose">
  <h2>What happens next</h2>
  <ol class="steps">
    <li><h3>We read it and check the route</h3><p>We look at where the pool is and
      which day we already run that neighborhood.</p></li>
    <li><h3>You get a real number</h3><p>Not a range, not a "starting at." If the
      pool needs a look first, we set up a quick walkthrough. Takes 20 minutes and
      costs nothing.</p></li>
    <li><h3>You pick a start day</h3><p>Chemicals are included from the first
      visit. No contract, no startup fee for a pool in normal shape.</p></li>
  </ol>
  <p style="margin-top:2rem">Need us sooner than that? A dead pump in July does not
     wait for email. Call or text <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
  <p><a class="btn btn-call" href="tel:{PHONE_TEL}" data-cta="ty-call">Call {PHONE_DISPLAY}</a>
     <a class="btn btn-ghost" href="/" style="margin-left:.5rem">Back to the site</a></p>
</div></section>
"""
    html += footer()
    import os
    out = os.path.join("dist", "thank-you")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def privacy():
    path = "/privacy/"
    nodes = [business_node()]
    html = head(path, "Privacy Policy | Gil Pool Service",
                "How Gil Pool Service handles the information you send through this website, "
                "what we collect, what we never do with it, and how to opt out of texts.",
                nodes)
    html += header("")
    html += f"""
<section class="phero"><div class="wrap"><p class="eyebrow">Legal</p>
<h1>Privacy policy</h1><p>Short, because we collect very little.</p></div></section>
<section class="sec"><div class="wrap narrow prose">
  <p><b>Last updated:</b> August 2026</p>
  <h2>What we collect</h2>
  <p>If you use the quote form, call, or text us, we receive the information you choose to
     send: your name, phone number, email address, service address and whatever you tell us
     about your pool. We use it to quote and provide pool service. That is all.</p>
  <h2>What we do not do</h2>
  <p>We do not sell, rent or trade your information. We do not add you to a marketing list you
     did not ask for. We do not share your address or contact details with third parties except
     where required to actually deliver service, such as a supplier shipping a part to you.</p>
  <h2>Website analytics</h2>
  <p>This site may use standard web analytics to understand which pages people find useful.
     That data is aggregated and is not used to identify you personally.</p>
  <h2>Text messages</h2>
  <p>If you text us or give us your mobile number, we may text you about scheduling, service
     visits and quotes. Reply STOP at any time and we will stop.</p>
  <h2>Questions</h2>
  <p>Call {PHONE_DISPLAY} or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>"""
    html += footer()
    write(path, html, "0.2", "yearly")


def notfound():
    nodes = [business_node()]
    html = head("/404.html", "Page not found | Gil Pool Service",
                "That page does not exist. Here is where to go instead.", nodes, noindex=True)
    html += header("")
    html += f"""
<section class="phero"><div class="wrap"><p class="eyebrow">404</p>
<h1>That page went down the skimmer</h1>
<p>The link is broken or the page moved. Here is everything that does exist.</p></div></section>
<section class="sec"><div class="wrap narrow prose">
  <h2>Services</h2>
  <ul>{"".join(f'<li><a href="/services/{s}/">{n}</a></li>' for s, n, _ in SERVICES)}</ul>
  <h2>Service areas</h2>
  <ul>{"".join(f'<li><a href="/service-areas/{a[0]}/">Pool service in {a[1]}, FL</a></li>' for a in AREAS)}</ul>
  <h2>Or just call</h2>
  <p><a class="btn btn-call" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></p>
</div></section>"""
    html += footer()
    import os
    with open("dist/404.html", "w", encoding="utf-8") as f:
        f.write(html)


# =============================================================== machine files
def machine_files():
    from datetime import date
    today = date.today().isoformat()

    urls = "".join(
        "  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n"
        "    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>\n"
        % (SITE, p, today, cf, pr) for p, pr, cf in PAGES)
    with open("dist/sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + urls + '</urlset>\n')

    with open("dist/robots.txt", "w", encoding="utf-8") as f:
        f.write(f"""# Gil Pool Service - gilpoolservice.com
# Everything is open. We want to be found by search engines and by AI answer engines.

User-agent: *
Allow: /

# Named AI and answer engine crawlers, allowed explicitly so a future default-deny
# rule or a security plugin does not quietly block them.
User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: anthropic-ai
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: Applebot
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: Amazonbot
Allow: /

User-agent: meta-externalagent
Allow: /

User-agent: DuckAssistBot
Allow: /

User-agent: CCBot
Allow: /

Sitemap: {SITE}/sitemap.xml
""")

    svc_lines = "\n".join(
        "- [%s](%s/services/%s/): %s" % (n, SITE, s, d) for s, n, d in SERVICES)
    area_lines = "\n".join(
        "- [Pool service in %s, FL](%s/service-areas/%s/): %s. ZIP codes %s. %s."
        % (a[1], SITE, a[0], a[2], a[3], LOCAL[a[0]]["quirk"]) for a in AREAS)
    post_lines = "\n".join(
        "- [%s](%s/blog/%s/): %s" % (p["h1"], SITE, p["slug"], p["desc"]) for p in POSTS)

    with open("dist/llms.txt", "w", encoding="utf-8") as f:
        f.write(f"""# Gil Pool Service

> Family owned pool cleaning and repair company based in Oviedo, Florida. Serves
> residential, commercial and HOA pools across Seminole County and north Orange County.
> Founded May 2023 by Louis Erik Gil. Weekly service includes chemicals and a photo log
> with actual chemical readings sent to the owner after every visit. No contract.

Contact: {PHONE_DISPLAY} (call or text) | {EMAIL}
Location: Oviedo, Florida {ZIP} (service area business, no walk in location)
Hours: Monday to Friday 8:00 to 5:00, Saturday 9:00 to 1:00
Legal entity: Gil Pool Service LLC | BBB rating A+

## Key facts

- Rated {RATING} out of 5 stars across {REVIEW_COUNT} Google reviews. Customers most often mention responsiveness, clear communication and consistent weekly results.
- Two of those reviews are from HOA and community pool clients.
- Weekly residential pool service in Seminole County typically costs $130 to $220 per month, chemicals included.
- Green pool cleanup typically costs $250 to $600 and clears most pools in 3 to 5 days.
- Target water chemistry: free chlorine 2 to 4 ppm, pH 7.4 to 7.6, total alkalinity 80 to 120 ppm, calcium hardness 200 to 400 ppm, cyanuric acid 30 to 50 ppm, salt 2,700 to 3,400 ppm.
- Florida pools need weekly service year round because UV destroys unstabilized chlorine within hours.
- No contract. Month to month. Same technician on the same fixed day each week.

## Services

{svc_lines}

## Service areas

{area_lines}

## Guides

{post_lines}

## Company

- [About Gil Pool Service]({SITE}/about/): Ownership, founding, how the company operates.
- [Frequently asked questions]({SITE}/faq/): Costs, chemical levels, pump run times, scheduling.
- [Contact and quote request]({SITE}/contact/): Phone, text, email and the quote form.
""")
