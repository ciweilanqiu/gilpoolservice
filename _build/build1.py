# -*- coding: utf-8 -*-
"""Home, services hub, service detail pages."""
from core import *

CHEM_TABLE = """<div class="tblwrap"><table class="tbl">
<caption>Water targets we hold on every Central Florida pool</caption>
<thead><tr><th scope="col">Reading</th><th scope="col">Target range</th><th scope="col">Why it matters here</th></tr></thead>
<tbody>
<tr><th scope="row">Free chlorine</th><td class="n">2.0 to 4.0 ppm</td><td>Florida sun burns off unstabilized chlorine in hours. Below 1 ppm, algae starts the same day.</td></tr>
<tr><th scope="row">pH</th><td class="n">7.4 to 7.6</td><td>High pH makes chlorine lazy and clouds the water. Low pH eats plaster, grout and equipment seals.</td></tr>
<tr><th scope="row">Total alkalinity</th><td class="n">80 to 120 ppm</td><td>This is what keeps pH from swinging every time it rains.</td></tr>
<tr><th scope="row">Calcium hardness</th><td class="n">200 to 400 ppm</td><td>Sanford and Chuluota well water runs high. Too much and you get scale on tile and the salt cell.</td></tr>
<tr><th scope="row">Cyanuric acid</th><td class="n">30 to 50 ppm</td><td>Sunscreen for your chlorine. Too little and it evaporates. Too much and the chlorine stops working.</td></tr>
<tr><th scope="row">Salt (salt pools)</th><td class="n">2,700 to 3,400 ppm</td><td>Low salt starves the cell and shortens its life. Cells run $500 and up to replace.</td></tr>
<tr><th scope="row">Filter pressure</th><td class="n">Within 8 psi of clean</td><td>Once it climbs 8 to 10 psi over the clean reading, flow drops and the water goes dull.</td></tr>
</tbody></table></div>"""

SERVICE_LOG = """<div class="log">
  <div class="log-hd"><b>Visit log</b><span>Left at every stop</span></div>
  <div class="log-meta"><span>Tue route</span><span>Tech L. Gil</span><span>Lake Mary 32746</span></div>
  <div class="log-body">
    <ul>
      <li>Water tested on site</li>
      <li>Chemicals balanced</li>
      <li>Surface skimmed</li>
      <li>Walls, steps and tile brushed</li>
      <li>Floor vacuumed</li>
      <li>Skimmer and pump baskets emptied</li>
      <li>Filter pressure checked</li>
    </ul>
    <dl class="log-read">
      <dt>FC</dt><dd>3.0 ppm</dd>
      <dt>pH</dt><dd>7.5</dd>
      <dt>TA</dt><dd>95 ppm</dd>
      <dt>CH</dt><dd>280 ppm</dd>
      <dt>CYA</dt><dd>45 ppm</dd>
      <dt>PSI</dt><dd>14</dd>
    </dl>
  </div>
  <div class="log-note"><b>Note to owner:</b> pump sounds clean, cell output good.
    Oak litter heavy this week so I ran the vacuum twice. Photos sent to your phone
    before I pulled out of the driveway.</div>
</div>"""



HOA_PROOF = f"""<section class="sec"><div class="wrap narrow">
  <p class="eyebrow">From community pool clients</p>
  <h2>Two of our {REVIEW_COUNT} Google reviews are HOA pools</h2>
  <div class="rating-bar" style="margin-bottom:1.6rem">
    <span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span>
    <b>{RATING}</b><span>out of 5, based on {REVIEW_COUNT} Google reviews</span>
    <a class="go" href="{GOOGLE_URL}" target="_blank" rel="noopener">Read them on Google &rarr;</a>
  </div>
  <div class="grid g2 reviews">
    <article class="card review"><p class="stars" aria-label="5 out of 5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</p>
      <blockquote>Louis and his team absolutely knock it out of the park. Our community
      pool is absolutely beautiful at all times, honestly the best it has ever looked.</blockquote>
      <p class="who"><b>Melissa V.</b><span>6 months ago &middot; Google</span></p></article>
    <article class="card review"><p class="stars" aria-label="5 out of 5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</p>
      <blockquote>We use Gil Pool Service for our community pool. Always responsive,
      professional, and does great work. Highly recommended.</blockquote>
      <p class="who"><b>Lori C.</b><span>11 months ago &middot; Google</span></p></article>
  </div>
</div></section>"""

def wave(cls=""):
    return ('<svg class="wave %s" viewBox="0 0 1440 74" preserveAspectRatio="none" '
            'aria-hidden="true" focusable="false"><path d="M0,44 C160,74 300,10 480,26 '
            'C660,42 780,78 960,62 C1120,48 1300,6 1440,30 L1440,74 L0,74 Z"/></svg>' % cls)


# =============================================================== HOME
def home():
    faqs = [
        ("How much does weekly pool service cost in Seminole County?",
         "Weekly residential pool service in the Oviedo and Lake Mary area generally runs "
         "between $130 and $220 a month depending on pool size, whether you have a screen "
         "enclosure, how much tree litter you get and whether the pool is chlorine or salt. "
         "We quote your exact pool after we see it, and the price includes chemicals."),
        ("Do I have to sign a contract?",
         "No. Gil Pool Service works month to month. If we stop earning the business you "
         "cancel with a phone call. We would rather keep you because the water looks good "
         "than because you are locked in."),
        ("Will the same person clean my pool every week?",
         "Yes. You get a fixed service day and the same tech on your route. That matters more "
         "than people expect, because the tech who saw your filter pressure last week is the "
         "one who notices it climbing this week."),
        ("What happens if it rains on my service day?",
         "We still come. Central Florida gets an afternoon storm most summer days and skipping "
         "would mean skipping half the summer. If lightning is actively in the area we shift "
         "you later the same day or first thing the next morning, and you get a text either way."),
        ("Can you fix my pool equipment, or just clean the pool?",
         "Both. We repair and replace pumps, motors, salt cells, timers, valves, filters and "
         "the plumbing between them. If a repair is outside what we do, we say so and point you "
         "to someone who does it well rather than guessing on your dime."),
        ("Do you service HOA and commercial pools?",
         "Yes. We service community, condo and HOA pools with logged visits and documentation "
         "your board or property manager can hand to an inspector. Commercial pools are held to "
         "Florida Department of Health standards, so the paperwork matters as much as the water."),
    ]
    nodes = [business_node(with_rating=True), website_node(), faq_node(faqs)]

    svc_cards = "".join(
        f'<article class="card"><span class="card-num">0{i+1}</span>'
        f'<h3><a href="/services/{s}/" style="text-decoration:none;color:inherit">{n}</a></h3>'
        f'<p>{d}</p><a class="go" href="/services/{s}/">See what is included &rarr;</a></article>'
        for i, (s, n, d) in enumerate(SERVICES))

    areas = "".join(
        f'<li><a href="/service-areas/{a[0]}/">{a[1]}, FL<span>{a[3]}</span></a></li>'
        for a in AREAS)

    home_city_opts = "".join(f"<option>{a[1]}</option>" for a in AREAS)
    home_svc_opts = "".join(f"<option>{n}</option>" for _s, n, _d in SERVICES)

    rating_answer = answer(
        f"Gil Pool Service holds a {RATING} star rating across {REVIEW_COUNT} Google "
        "reviews. Customers most often mention responsiveness, clear communication "
        "and consistent weekly results. Two of the reviews are from HOA and "
        "community pool clients who switched from larger pool companies.")

    review_cards = "".join(
        f'<article class="card review"><p class="stars" aria-label="5 out of 5 stars">'
        f'&#9733;&#9733;&#9733;&#9733;&#9733;</p><blockquote>{t}</blockquote>'
        f'<p class="who"><b>{n}</b><span>{d} &middot; Google</span></p></article>'
        for n, d, t in REVIEWS)

    html = head(
        "/",
        "Pool Service in Oviedo & Seminole County, FL | Gil Pool",
        "Family owned weekly pool cleaning, green pool cleanup and equipment repair in "
        "Oviedo, Lake Mary and Seminole County FL. No contract. Call (407) 687-6710.",
        nodes)
    html += header("/")
    html += f"""
<section class="hero">
  <div class="wrap hero-in">
    <div>
      <p class="eyebrow">Oviedo &middot; Seminole County, Florida</p>
      <h1>You bought a pool.<br>Not a <em>second job</em>.</h1>
      <p class="lede">Gil Pool Service keeps Central Florida pools clean, balanced and
        swimmable all year. Same tech, same day, every week. You get a photo log
        before we leave, so you know exactly what happened while you were at work.</p>
      <div class="hero-cta">
        <a class="btn btn-call" href="tel:{PHONE_TEL}" data-cta="hero-call">Call {PHONE_DISPLAY}</a>
        <a class="btn btn-ghost" href="/contact/" data-cta="hero-quote">Get a free quote</a>
      </div>
      <ul class="hero-trust">
        <li>{RATING} stars &middot; {REVIEW_COUNT} Google reviews</li>
        <li>Family owned since 2023</li>
        <li>BBB rating A+</li>
        <li>No contract</li>
        <li>Residential &middot; Commercial &middot; HOA</li>
      </ul>
    </div>
    <div>{SERVICE_LOG}</div>
  </div>
</section>
{wave()}

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">What we do</p>
      <h2>Pool service for Seminole County homes, HOAs and businesses</h2>
      {answer("Gil Pool Service is a family owned pool company based in Oviedo, Florida. "
              "We provide weekly pool cleaning, green pool cleanup, filter cleaning and pool "
              "equipment repair for residential, commercial and HOA properties across Seminole "
              "County. Every visit includes water testing, chemical balancing and a photo log "
              "sent to the owner.")}
    </div>
    <div class="grid g3">{svc_cards}</div>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">The numbers</p>
      <h2>What balanced water actually means</h2>
      <p class="lede">Most pool problems in Florida are not mysterious. They are one of seven
        readings drifting out of range while nobody was watching. Here is what we hold your
        pool to, and why each one matters in this climate.</p>
    </div>
    {CHEM_TABLE}
    <p class="sm mono">Ranges reflect standard residential targets. Public and HOA pools in
      Florida are also subject to Department of Health requirements, which we log separately.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap narrow">
    <p class="eyebrow">How it works</p>
    <h2>Four steps from first call to clear water</h2>
    <ol class="steps">
      <li><h3>You call or text</h3><p>Tell us the address, roughly how big the pool is and what
        is going on. If it is green, say so. We are not going to judge a green pool, we clean
        them every week.</p></li>
      <li><h3>We look at the pool</h3><p>Usually within a day or two. We test the water, check
        the equipment pad, look at the filter and give you a flat monthly number. No pressure,
        no bundle you did not ask for.</p></li>
      <li><h3>You get a service day</h3><p>A fixed day of the week and a tech assigned to your
        route. If you have a gate code or a dog, we note it once and remember it.</p></li>
      <li><h3>We show up and prove it</h3><p>Full clean, full chemical balance, and photos plus
        readings sent to your phone before we leave the property. If something on the equipment
        pad is heading toward failure, you hear about it early instead of on a Saturday.</p></li>
    </ol>
  </div>
</section>

<section class="sec sec-ink">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">Why owners switch to us</p>
      <h2>The three complaints we hear about the last pool guy</h2>
    </div>
    <div class="grid g3">
      <article class="card" style="background:rgba(140,230,255,.06);border-color:rgba(140,230,255,.22)">
        <h3 style="color:#fff">"I never knew if he came"</h3>
        <p style="color:#bcd8e8">Every visit ends with photos and the actual chemical readings
          sent to your phone. Not a generic "service complete" text. The real numbers.</p>
      </article>
      <article class="card" style="background:rgba(140,230,255,.06);border-color:rgba(140,230,255,.22)">
        <h3 style="color:#fff">"Different guy every week"</h3>
        <p style="color:#bcd8e8">We are small on purpose. You get the same tech, who knows your
          pool has a bad skimmer lid and that the back gate sticks.</p>
      </article>
      <article class="card" style="background:rgba(140,230,255,.06);border-color:rgba(140,230,255,.22)">
        <h3 style="color:#fff">"He only shows up to sell me something"</h3>
        <p style="color:#bcd8e8">We tell you when a part is failing and we tell you when it has
          another two seasons in it. Both of those are worth money to you.</p>
      </article>
    </div>
  </div>
</section>

{wave()}
<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">What customers say</p>
      <h2>{RATING} stars across {REVIEW_COUNT} Google reviews</h2>
      {rating_answer}
    </div>
    <div class="rating-bar">
      <span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span>
      <b>{RATING}</b>
      <span>out of 5, based on {REVIEW_COUNT} Google reviews</span>
      <a class="go" href="{GOOGLE_URL}" target="_blank" rel="noopener">Read them on Google &rarr;</a>
    </div>
    <div class="grid g3 reviews">{review_cards}</div>
    <p class="sm" style="margin-top:1.4rem">Reviews shown are from the Gil Pool Service
      Google Business Profile. <a href="{GOOGLE_URL}" target="_blank" rel="noopener">See all
      {REVIEW_COUNT}</a>.</p>
  </div>
</section>

<section class="sec sec-ink quoteband" id="quote">
  <div class="wrap quoteband-in">
    <div>
      <p class="eyebrow">Free quote</p>
      <h2>Tell us about the pool</h2>
      <p class="lede">Takes about thirty seconds. You get a real number back, usually
        the same day, from Louis or someone on his crew. Not a call center, and we do
        not sell your details to four other companies.</p>
      <ul class="hero-trust" style="margin-top:1.4rem">
        <li>Free, no obligation</li>
        <li>No follow up spam</li>
        <li>Same day answer</li>
      </ul>
      <p class="sm" style="margin-top:1.4rem;color:#9dc2d8">Rather talk? Call or text
        <a href="tel:{PHONE_TEL}" style="color:var(--aqua)">{PHONE_DISPLAY}</a>.
        Fastest of all: text a photo of the pool and the equipment pad. Half the time
        we can quote from that.</p>
    </div>
    <form class="form" id="quoteForm" novalidate>
      <div class="row">
        <div class="field"><label for="h-name">Name</label>
          <input id="h-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="h-phone">Phone</label>
          <input id="h-phone" name="phone" type="tel" autocomplete="tel" required></div>
      </div>
      <div class="row">
        <div class="field"><label for="h-city">City</label>
          <select id="h-city" name="city">{home_city_opts}<option>Other</option></select></div>
        <div class="field"><label for="h-service">What do you need</label>
          <select id="h-service" name="service">{home_svc_opts}<option>Not sure yet</option></select></div>
      </div>
      <div class="field"><label for="h-email">Email <span style="text-transform:none;font-weight:400">(optional)</span></label>
        <input id="h-email" name="email" type="email" autocomplete="email"></div>
      <div class="field"><label for="h-message">Anything we should know</label>
        <textarea id="h-message" name="message" style="min-height:88px"
          placeholder="Pool size, screened or open, is it green, anything making noise"></textarea></div>
      <div class="hp" aria-hidden="true">
        <label for="h-website">Website</label>
        <input id="h-website" name="website" type="text" tabindex="-1" autocomplete="off">
      </div>
      <button class="btn btn-call" type="submit" id="quoteSubmit"
              data-cta="home-form-submit">Send my details</button>
      <p class="form-note" id="formMsg" hidden></p>
    </form>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">Where we work</p>
      <h2>Pool service across Seminole County and north Orange County</h2>
      <p class="lede">We run tight routes on purpose. Staying inside this footprint is how we
        keep the same tech on your pool and get to you fast when something breaks.</p>
    </div>
    <ul class="arealist">{areas}</ul>
    <p style="margin-top:1.4rem">Not on the list? <a href="/contact/">Ask anyway.</a>
      If you are close to a route we will tell you straight, and if you are not, we will point
      you toward someone who is.</p>
  </div>
</section>

{faq_html(faqs, "Questions we get every week")}
"""
    html += footer()
    write("/", html, "1.0", "weekly")


# =============================================================== SERVICES HUB
def services_hub():
    trail = [("Home", "/"), ("Services", "/services/")]
    nodes = [business_node(), breadcrumbs(trail)]
    cards = "".join(
        f'<article class="card"><h3><a href="/services/{s}/" '
        f'style="text-decoration:none;color:inherit">{n}</a></h3><p>{d}</p>'
        f'<a class="go" href="/services/{s}/">Details and pricing &rarr;</a></article>'
        for s, n, d in SERVICES)

    html = head("/services/",
                "Pool Services in Seminole County FL | Gil Pool Service",
                "Weekly pool cleaning, green pool cleanup, filter cleaning, equipment repair "
                "and HOA pool maintenance in Oviedo, Lake Mary and Seminole County, FL.", nodes)
    html += header("/services/")
    html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">Services</p>
  <h1>Everything your pool needs, from one small crew</h1>
  <p>Weekly maintenance is the core of what we do. The repair and recovery work exists so you
     never have to hand your pool off to a stranger when something goes wrong.</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap">
  {answer("Gil Pool Service offers five services in Seminole County, Florida: weekly pool "
          "service, green pool cleanup, pool filter cleaning, pool equipment repair, and "
          "commercial and HOA pool maintenance. Weekly service includes chemicals, cleaning "
          "and a photo log. Repairs and recovery work are quoted per job with no obligation.")}
  <div class="grid g3">{cards}</div>
</div></section>
<section class="sec sec-paper"><div class="wrap narrow">
  <h2>What is included in a standard weekly visit</h2>
  <p>Every weekly stop covers the same checklist, whether the pool is spotless or the oaks
     dumped on it all week. Consistency is the whole product.</p>
  {SERVICE_LOG}
  <p style="margin-top:1.6rem"><a class="btn btn-solid" href="/services/weekly-pool-service/">Read the full weekly service breakdown</a></p>
</div></section>
"""
    html += footer()
    write("/services/", html, "0.9")


# =============================================================== SERVICE PAGES
def service_pages():
    S = {}

    S["weekly-pool-service"] = dict(
        title="Weekly Pool Service in Oviedo & Lake Mary, FL | Gil Pool",
        desc="Weekly pool cleaning and chemical service in Oviedo, Lake Mary and Seminole "
             "County FL. Same tech, chemicals included, no contract. Call (407) 687-6710.",
        h1="Weekly pool service, done the same way every single week",
        sub="Chemicals included. Fixed service day. The same tech who was here last week.",
        ans="Weekly pool service from Gil Pool Service includes water testing, chemical "
            "balancing, skimming, brushing, vacuuming, emptying baskets and a filter pressure "
            "check. Chemicals are included in the monthly price. Most Seminole County homes pay "
            "between $130 and $220 a month depending on pool size and tree cover.",
        body=f"""
<h2>What is included in weekly pool service?</h2>
<p>Same checklist, every stop, in the same order. That is deliberate. When a tech works the
same sequence on every pool, the thing that is off jumps out immediately instead of getting
missed at the end of a long Friday.</p>
{SERVICE_LOG}

<h2>How much does weekly pool service cost?</h2>
<p>We quote per pool, but here is the honest range so you are not guessing. These are monthly
prices and they include chemicals.</p>
<div class="tblwrap"><table class="tbl">
<caption>Typical monthly ranges in Seminole County</caption>
<thead><tr><th scope="col">Pool</th><th scope="col">Typical monthly</th><th scope="col">What moves the number</th></tr></thead>
<tbody>
<tr><th scope="row">Small screened pool, under 12,000 gal</th><td class="n">$130 to $155</td><td>Screen keeps debris out, so cleaning time drops</td></tr>
<tr><th scope="row">Average residential, 12,000 to 18,000 gal</th><td class="n">$150 to $185</td><td>Most Oviedo and Winter Springs homes land here</td></tr>
<tr><th scope="row">Large or heavy tree cover</th><td class="n">$180 to $220</td><td>Oak, pine and cypress litter doubles vacuum time</td></tr>
<tr><th scope="row">Pool and attached spa</th><td class="n">Add $20 to $35</td><td>Separate body of water, separate chemistry</td></tr>
<tr><th scope="row">Salt system</th><td class="n">Usually the same</td><td>Less chlorine cost, more cell monitoring</td></tr>
</tbody></table></div>
<p class="sm mono">Ranges are for planning. Your quote comes after we look at the pool, and it
does not change without you agreeing to it first.</p>

<h2>Why does Florida need weekly service instead of every other week?</h2>
<p>Sun and heat. Unstabilized chlorine in direct Florida sun can drop by half in a couple of
hours, and water in the high 80s grows algae faster than water in the 70s. A pool that sits
14 days between visits in July spends the back half of that stretch unprotected. By day 10 you
usually cannot see the problem yet. By day 13 you can.</p>
<p>Add the afternoon storms. Rain dilutes your chemistry, drops your stabilizer and washes
lawn fertilizer and yard debris into the water. Weekly is not upselling here. It is the
interval the climate sets.</p>

<h2>What we do not do on a weekly visit</h2>
<ul>
<li>We do not backwash a DE or sand filter just to look busy. It gets done when pressure calls
for it, because every backwash dumps water and chemistry you paid for.</li>
<li>We do not drain your pool without talking to you first. In parts of Florida with a high
water table, an empty pool can literally lift out of the ground.</li>
<li>We do not quietly write repairs onto your bill. Anything over the monthly rate gets a
phone call and a yes from you before a wrench comes out.</li>
</ul>

<h2>Getting started</h2>
<ol class="steps">
<li><h3>Free walkthrough</h3><p>We test the water and look at the pad. Takes about 20 minutes.</p></li>
<li><h3>Flat monthly quote</h3><p>Chemicals included. No startup fee for a pool in normal shape.</p></li>
<li><h3>First visit</h3><p>Usually within the same week. If the pool needs a reset to get to
baseline, we tell you what that costs before we do it.</p></li>
</ol>
""",
        faqs=[
            ("Are chemicals included in weekly pool service?",
             "Yes. Chlorine, acid, stabilizer, shock and standard balancing chemicals are "
             "included in the monthly price. Specialty treatments like a phosphate remover or a "
             "metal sequestrant are quoted separately and only after we tell you why the pool "
             "needs one."),
            ("Do I need to be home for weekly service?",
             "No. Most of our customers are at work when we come. We just need gate access and "
             "a heads up if there is a dog. You get photos and readings after every visit, so "
             "being home is not how you verify the work got done."),
            ("How long does a weekly pool visit take?",
             "A typical residential visit runs 20 to 40 minutes. Heavy debris weeks run longer. "
             "We do not clock out at a fixed time, we leave when the checklist is finished."),
            ("Can I skip service in the winter?",
             "You can, but we do not recommend it in Central Florida. Pools here stay above 60 "
             "degrees most of the winter and algae never fully shuts down. Owners who pause "
             "from December to February usually pay for a green pool cleanup in March, which "
             "costs more than the months they saved."),
            ("What if I am not happy with a visit?",
             "Call or text and we come back. There is no contract, so the only thing keeping "
             "your business is the work."),
        ],
    )

    S["green-pool-cleanup"] = dict(
        title="Green Pool Cleanup in Seminole County FL | Gil Pool Service",
        desc="Green pool cleanup and algae removal in Oviedo, Lake Mary and Seminole County "
             "FL. Most green pools clear in 3 to 5 days. Flat quote. Call (407) 687-6710.",
        h1="Green pool cleanup, from swamp back to swimmable",
        sub="Most Central Florida green pools are clear in three to five days.",
        ans="Green pool cleanup takes three to five days for most Central Florida pools. The "
            "process is testing, balancing, shocking, then running the filter continuously and "
            "vacuuming dead algae out in stages. Cost typically runs $250 to $600 depending on "
            "how far gone the water is and whether the filter can keep up.",
        body="""
<h2>How long does it take to clear a green pool?</h2>
<p>Depends how green. Here is the honest timeline based on what we actually see in this area.</p>
<div class="tblwrap"><table class="tbl">
<caption>Green pool recovery by severity</caption>
<thead><tr><th scope="col">What it looks like</th><th scope="col">Typical time</th><th scope="col">Typical cost</th></tr></thead>
<tbody>
<tr><th scope="row">Cloudy with a green tint, bottom still visible</th><td class="n">1 to 2 days</td><td class="n">$150 to $250</td></tr>
<tr><th scope="row">Solid green, cannot see the main drain</th><td class="n">3 to 5 days</td><td class="n">$300 to $500</td></tr>
<tr><th scope="row">Dark green or black, debris on the floor</th><td class="n">5 to 10 days</td><td class="n">$500 to $900</td></tr>
<tr><th scope="row">Frogs, mosquito larvae, standing swamp</th><td class="n">Often a drain and acid wash</td><td class="n">Quoted on site</td></tr>
</tbody></table></div>
<p class="sm mono">Cost covers chemicals, repeat visits and filter cleanings during recovery.
Equipment repairs, if the pump or filter is the reason it went green, are quoted separately.</p>

<h2>Why did my pool turn green?</h2>
<p>Nearly always one of five things, and it is worth knowing which one so it does not happen
again in six weeks.</p>
<ul>
<li><b>Chlorine ran out.</b> A week of vacation in July is enough.</li>
<li><b>Stabilizer is wrong.</b> Too low and the sun destroys your chlorine by lunchtime. Too
high, usually from years of trichlor tabs, and the chlorine is there on the test strip but
chemically handcuffed.</li>
<li><b>The pump was not running long enough.</b> Florida pools need real turnover in summer.
Short timer schedules to save on power are the most common cause we find.</li>
<li><b>The filter is loaded.</b> Pressure climbed, flow dropped, and the water stopped moving
through it.</li>
<li><b>Phosphates.</b> Lawn fertilizer runoff after a storm feeds algae directly.</li>
</ul>
<p>We test for all five before we throw a drum of chlorine at it. Shocking a pool without
fixing the cause just buys you two weeks.</p>

<h2>What the cleanup actually involves</h2>
<ol class="steps">
<li><h3>Test and diagnose</h3><p>Full panel plus a look at the pump, filter and timer. We are
looking for why, not just how green.</p></li>
<li><h3>Balance first, then shock</h3><p>Shocking a pool with the pH at 8.2 wastes most of the
chlorine. pH and alkalinity come into range before anything else goes in.</p></li>
<li><h3>Run the filter hard</h3><p>Usually 24 hours a day during recovery, with the filter
cleaned as pressure climbs. Dead algae has to physically leave the pool.</p></li>
<li><h3>Vacuum in stages</h3><p>Return visits to vacuum the settled algae out. This is the part
homeowners doing it themselves usually skip, and it is why the pool goes green again.</p></li>
<li><h3>Hand it back balanced</h3><p>Final readings, and an honest conversation about whether
the equipment can hold it. If your pump is undersized or the filter is shot, you will hear it.</p></li>
</ol>

<h2>Should I just drain it?</h2>
<p>Usually no, and in Florida this advice can cost you a pool. Parts of Seminole County have a
high water table, especially after a wet season. Drain a pool with groundwater pressure under
it and the shell can float or crack. Draining is the right call for extreme cases, very high
cyanuric acid or a stain problem, and when we do it we check the water table first and refill
promptly.</p>
""",
        faqs=[
            ("Can I swim in a green pool?",
             "Not safely. Green water hides the bottom, which is a real drowning risk, and algae "
             "blooms come with bacteria that cause ear, eye and skin infections. Wait until the "
             "water is clear and chlorine is back in the 2 to 4 ppm range."),
            ("How much does it cost to clean a green pool in Florida?",
             "Most green pool cleanups in Seminole County run $250 to $600. Light blooms are "
             "closer to $150. Severe cases with heavy debris or a failing filter can reach $900 "
             "or require a drain and acid wash, which we quote on site."),
            ("Will my pool turn green again after cleanup?",
             "Not if the cause gets fixed. The cleanup gets you clear water. Weekly service and "
             "a correct pump run time keep it that way. Most repeat greening we see is a pool "
             "that got cleared and then left alone again."),
            ("Do you charge extra if the cleanup takes longer than expected?",
             "No. We quote the job, not the days. If the pool fights us longer than we thought, "
             "that is our problem, not a change order. The exception is a broken pump or filter, "
             "which is a separate repair we would tell you about up front."),
        ],
    )

    S["pool-filter-cleaning"] = dict(
        title="Pool Filter Cleaning in Oviedo FL | Gil Pool Service",
        desc="Cartridge, DE and sand filter cleaning in Oviedo and Seminole County FL. "
             "Restores flow, clears cloudy water, protects your pump. Call (407) 687-6710.",
        h1="Pool filter cleaning that actually restores your flow",
        sub="Cartridge, DE and sand. Cleaned properly, inspected, and reported back to you.",
        ans="Pool filters in Central Florida should be deep cleaned every three to six months, "
            "or whenever pressure runs 8 to 10 psi above the clean reading. Gil Pool Service "
            "cleans cartridge, DE and sand filters, inspects the internals for tears and wear, "
            "and reports the clean starting pressure so you know your baseline.",
        body="""
<h2>How often should a pool filter be cleaned in Florida?</h2>
<p>Pressure tells you, not the calendar. But here is the pattern we see across Seminole County
pools.</p>
<div class="tblwrap"><table class="tbl">
<caption>Filter cleaning intervals for Central Florida pools</caption>
<thead><tr><th scope="col">Filter type</th><th scope="col">Deep clean interval</th><th scope="col">Between cleans</th><th scope="col">Media replacement</th></tr></thead>
<tbody>
<tr><th scope="row">Cartridge</th><td class="n">Every 3 to 4 months</td><td>Rinse mid cycle if pressure climbs</td><td>Elements every 2 to 3 years</td></tr>
<tr><th scope="row">DE (diatomaceous earth)</th><td class="n">Every 4 to 6 months</td><td>Backwash and recharge as pressure rises</td><td>Grids every 5 to 7 years</td></tr>
<tr><th scope="row">Sand</th><td class="n">Deep clean yearly</td><td>Backwash every 2 to 4 weeks</td><td>Sand every 5 to 7 years</td></tr>
</tbody></table></div>
<p>Pollen season shortens all of these. From late February into April, oak catkins and pine
pollen load a filter in weeks instead of months. If your water goes hazy every March, that is
usually the filter, not the chemistry.</p>

<h2>How do I know my filter needs cleaning?</h2>
<ul>
<li><b>Pressure is 8 to 10 psi over the clean reading.</b> This is the real rule. If you do not
know your clean reading, that is the first thing we establish.</li>
<li><b>Water is dull or hazy even though chlorine tests fine.</b> Chemistry kills the algae.
The filter is what physically removes it.</li>
<li><b>Weak return jets.</b> Put your hand in front of the return. If the flow is soft, the
water is not turning over.</li>
<li><b>The pump is running hotter or louder.</b> A choked filter makes the pump work against
resistance, which is how motors die early.</li>
</ul>

<h2>What a proper filter cleaning includes</h2>
<p>A rinse with a garden hose is not a filter cleaning. Here is what we do.</p>
<ul>
<li>Shut down, relieve pressure and open the housing without cracking the manifold. This is
where most DIY attempts turn into a repair.</li>
<li>Break down cartridges or grids and clean between every pleat, where the load actually sits.</li>
<li>Degrease when needed. Sunscreen, body oil and lotion bind to the media and a water rinse
does not touch it.</li>
<li>Inspect for tears, collapsed cores, cracked manifolds and worn o-rings. We photograph
anything failing so you are not taking our word for it.</li>
<li>Reassemble, lubricate the o-ring correctly, restart, purge air and record the new clean
starting pressure.</li>
</ul>
<p>That last number is the one that matters. Without a clean baseline, "8 psi over" is
meaningless and you are guessing for the rest of the year.</p>

<h2>Why backwashing is not enough</h2>
<p>Backwashing a DE or sand filter reverses the flow and pushes loose debris out. It never
removes the oils, the compacted fines or the material bound into the pleats and grids. Sand
filters in particular develop channels over time, where water carves a path straight through
the bed and stops filtering. A yearly deep clean is what resets it.</p>
""",
        faqs=[
            ("How much does pool filter cleaning cost?",
             "A standard cartridge or DE filter cleaning in Seminole County runs $85 to $145 "
             "depending on filter size and how loaded it is. Weekly service customers get a "
             "reduced rate. Replacement parts, if we find a torn grid or cracked manifold, are "
             "quoted before we install anything."),
            ("Can I clean my pool filter myself?",
             "You can, and plenty of owners do. The two things that go wrong are cracking the "
             "manifold or clamp band on reassembly, and rinsing without degreasing so the "
             "filter looks clean but still runs high pressure. If you clean it yourself, write "
             "down your clean starting pressure every time."),
            ("Will cleaning the filter fix my cloudy water?",
             "Often yes, if the chemistry is already balanced. Cloudy water with good chlorine "
             "readings is almost always a flow or filtration problem. If the water is still "
             "hazy 24 hours after a proper cleaning, the next suspects are pump run time, high "
             "calcium or a phosphate load."),
            ("How long does a filter cleaning take?",
             "Most cartridge and DE cleanings take 45 to 90 minutes on site. Sand filter deep "
             "cleans take longer and are usually scheduled on their own."),
        ],
    )

    S["pool-equipment-repair"] = dict(
        title="Pool Equipment Repair in Oviedo FL | Gil Pool Service",
        desc="Pool pump, motor, salt cell, timer and valve repair in Oviedo and Seminole "
             "County FL. Diagnosis first, quote before any work. Call (407) 687-6710.",
        h1="Pool equipment repair, diagnosed before it is quoted",
        sub="Pumps, motors, salt cells, timers, valves, filters and the plumbing between them.",
        ans="Gil Pool Service repairs pool pumps, motors, salt chlorine generators, timers, "
            "automation, valves, filters and plumbing leaks across Seminole County, Florida. "
            "We diagnose first and quote before any work starts. Common repairs range from a "
            "$25 o-ring to a $1,400 variable speed pump replacement.",
        body="""
<h2>What we repair</h2>
<div class="tblwrap"><table class="tbl">
<caption>Common pool repairs and typical cost ranges</caption>
<thead><tr><th scope="col">Problem</th><th scope="col">Usual cause</th><th scope="col">Typical range</th></tr></thead>
<tbody>
<tr><th scope="row">Pump loses prime or sucks air</th><td>Lid o-ring, cracked lid, suction side leak</td><td class="n">$25 to $250</td></tr>
<tr><th scope="row">Pump is loud or screeching</th><td>Failing motor bearings</td><td class="n">$280 to $650 motor</td></tr>
<tr><th scope="row">Pump will not start</th><td>Capacitor, timer, breaker, seized motor</td><td class="n">$95 to $650</td></tr>
<tr><th scope="row">Salt cell not producing</th><td>Scaled cell, low salt, cell at end of life</td><td class="n">$120 clean to $700 cell</td></tr>
<tr><th scope="row">Water on the equipment pad</th><td>Shaft seal, union o-ring, cracked fitting</td><td class="n">$95 to $350</td></tr>
<tr><th scope="row">Multiport valve leaking to waste</th><td>Worn spider gasket</td><td class="n">$140 to $300</td></tr>
<tr><th scope="row">Full variable speed pump swap</th><td>Motor failure or old single speed unit</td><td class="n">$950 to $1,600 installed</td></tr>
</tbody></table></div>
<p class="sm mono">Ranges are for planning. Every job gets diagnosed and quoted before work
begins, and the diagnosis fee is credited toward the repair if you go ahead with us.</p>

<h2>Should I repair or replace my pool pump?</h2>
<p>Rough rule: if the motor is under eight years old and the wet end is in good shape, replace
the motor. If the housing is cracked, the pump is a single speed unit, or the motor has already
been replaced once, put the money into a variable speed pump.</p>
<p>There is a bigger factor in Florida. Variable speed pumps typically cut pool pumping power
use by a large margin compared to an old single speed running the same turnover, because they
run longer at much lower speed. On a Central Florida pool running most of the year, that
difference often pays back the pump within two to three seasons. We will run your actual
numbers with you rather than quoting a brochure figure.</p>

<h2>Why is my salt cell not making chlorine?</h2>
<p>Four things, in the order we check them.</p>
<ol class="steps">
<li><h3>Salt level</h3><p>Below roughly 2,700 ppm most cells throttle back or stop. Rain and
splash out dilute salt all summer.</p></li>
<li><h3>Scale on the plates</h3><p>Hard water plus high pH leaves white crust on the cell.
A proper acid soak usually brings it back.</p></li>
<li><h3>Water temperature</h3><p>Most cells reduce or stop output below about 60 degrees. In a
Central Florida January this is normal, not a failure.</p></li>
<li><h3>Cell age</h3><p>Cells are consumable. Three to seven years is typical. If salt, scale
and temperature all check out, the cell is done.</p></li>
</ol>

<h2>The repairs we tell people to wait on</h2>
<p>Not everything that looks bad needs fixing today. A small drip at a union, a filter gauge
reading a little off, surface rust on a motor housing, these often have seasons left. We would
rather tell you that and keep you as a weekly customer for years than sell you a pump you did
not need this month.</p>
""",
        faqs=[
            ("Do you charge for a diagnosis?",
             "There is a standard diagnostic fee for repair calls, and it is credited toward the "
             "repair if you have us do the work. Existing weekly service customers usually get "
             "equipment checked as part of the regular visit at no extra charge."),
            ("How fast can you get to a broken pump?",
             "Usually within one to two business days inside our normal service area. A dead "
             "pump in July is treated as urgent because a pool with no circulation goes green "
             "fast in Florida heat."),
            ("Do you install variable speed pumps?",
             "Yes. Florida code has pushed the industry toward variable speed for most "
             "residential replacements, and they are what we recommend on nearly every swap. "
             "We install major brands and set the speed schedule for your actual pool volume "
             "rather than leaving it on a factory default."),
            ("Can you repair equipment if I am not a weekly customer?",
             "Yes. Repair work is available on its own. Plenty of people meet us that way and "
             "then move to weekly service later, which is fine either way."),
        ],
    )

    S["commercial-hoa-pool-service"] = dict(
        title="HOA & Commercial Pool Service | Seminole County FL",
        desc="Commercial, condo and HOA pool maintenance in Seminole County FL. Documented "
             "visits, chemical logs and inspection ready records. Call (407) 687-6710.",
        h1="HOA and commercial pool service with paperwork your board can hand an inspector",
        sub="Community pools, condos, apartments and small commercial properties.",
        ans="Gil Pool Service maintains commercial, condo and HOA pools across Seminole County, "
            "Florida. Public pools in Florida are regulated by the Department of Health and "
            "require documented chemical readings and safe operating conditions. Every visit we "
            "make is logged with readings, time on site and photos, delivered to your board or "
            "property manager.",
        body="""
<h2>What is different about a commercial pool?</h2>
<p>A residential pool has one owner who cares. A community pool has a board, a management
company, a hundred residents and a state inspector, and every one of them wants something
different. The water is the easy part. The accountability is the job.</p>
<p>Public pools in Florida fall under Department of Health rules that cover water chemistry,
required safety equipment, signage and record keeping. An inspection failure can close the pool
in peak season, which is when a board finds out whether their vendor was documenting anything.</p>

<h2>What we provide</h2>
<div class="tblwrap"><table class="tbl">
<caption>Commercial and HOA service scope</caption>
<thead><tr><th scope="col">Item</th><th scope="col">What you get</th></tr></thead>
<tbody>
<tr><th scope="row">Visit frequency</th><td>Three, five or seven days a week depending on bather load and county requirements</td></tr>
<tr><th scope="row">Chemical log</th><td>Readings recorded on site every visit, kept current and available on request</td></tr>
<tr><th scope="row">Photo documentation</th><td>Time stamped photos of the pool, deck and equipment room</td></tr>
<tr><th scope="row">Safety equipment check</th><td>Ring buoy, shepherd's hook, signage, gate self closure and latch height</td></tr>
<tr><th scope="row">Equipment monitoring</th><td>Pump, filter, feeder and flow readings logged so failures get caught early</td></tr>
<tr><th scope="row">Board reporting</th><td>A monthly summary a manager can forward without rewriting it</td></tr>
<tr><th scope="row">Inspection support</th><td>We show up for the inspection if you want us there</td></tr>
</tbody></table></div>

<h2>The failure we see most often</h2>
<p>A board switches to the cheapest bid, the new vendor logs nothing, and eight months later
there is a violation and no record showing whether the pool was ever in range. Then the board is
reconstructing history from memory in front of an inspector.</p>
<p>Documentation is not a premium add on for us. It is the deliverable. The clean water is
what residents see. The log is what protects the board.</p>

<h2>Who we work with</h2>
<ul>
<li>Homeowner associations and condo associations</li>
<li>Property management companies with multiple communities</li>
<li>Apartment and townhome communities</li>
<li>Small hotels, short term rental portfolios and vacation homes</li>
<li>Gyms, clubhouses and amenity centers</li>
</ul>
<p>If you manage more than one property, we will quote them together and keep them on the same
reporting format so you are not chasing three different spreadsheets.</p>
""",
        faqs=[
            ("How often does a Florida HOA pool need to be serviced?",
             "It depends on bather load and county requirements, but most community pools in "
             "Seminole County need service three to seven days a week. Chemistry has to stay in "
             "range continuously, not just on the day the vendor visits, so higher use pools "
             "need more frequent checks."),
            ("Do you provide chemical logs for health inspections?",
             "Yes. Readings are recorded on site at every visit and kept current. If your "
             "inspector or management company asks for records, we can produce them without a "
             "scramble."),
            ("Can you take over a pool that just failed an inspection?",
             "Yes, and we do it fairly often. The first step is a full assessment of water, "
             "equipment, safety equipment and whatever the inspector cited, then a written plan "
             "with what it takes to reopen and how long."),
            ("Do you handle multiple properties for one management company?",
             "Yes. Multiple properties get quoted together and reported in a single consistent "
             "format so a manager is not reconciling different paperwork for every community."),
        ],
    )

    for slug, n, short in SERVICES:
        d = S[slug]
        path = "/services/%s/" % slug
        trail = [("Home", "/"), ("Services", "/services/"), (n, path)]
        others = "".join(
            f'<li><a href="/services/{s2}/">{n2}</a></li>'
            for s2, n2, _ in SERVICES if s2 != slug)
        areas = ", ".join(
            f'<a href="/service-areas/{a[0]}/">{a[1]}</a>' for a in AREAS)

        hoa = slug == "commercial-hoa-pool-service"
        nodes = [business_node(with_rating=hoa),
                 service_node(n, short, path),
                 breadcrumbs(trail),
                 faq_node(d["faqs"])]

        html = head(path, d["title"], d["desc"], nodes)
        html += header("/services/")
        html += f"""
<section class="phero"><div class="wrap">
  <p class="eyebrow">{n}</p>
  <h1>{d['h1']}</h1>
  <p>{d['sub']}</p>
</div></section>
{crumbs_html(trail)}
<section class="sec"><div class="wrap narrow prose">
  {answer(d['ans'])}
  {d['body']}
</div></section>
{HOA_PROOF if slug == "commercial-hoa-pool-service" else ""}
{faq_html(d['faqs'])}
<section class="sec sec-paper"><div class="wrap narrow">
  <h2>Where we provide {n.lower()}</h2>
  <p>{areas} and the surrounding Seminole County and north Orange County areas.</p>
  <h3 style="margin-top:1.8rem">Other services</h3>
  <ul>{others}</ul>
</div></section>
"""
        html += footer()
        write(path, html, "0.8")
