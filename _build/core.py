# -*- coding: utf-8 -*-
"""Gil Pool Service - static site core: config, schema, shared chrome."""
import json, os

SITE = "https://gilpoolservice.com"
NAME = "Gil Pool Service"
LEGAL = "Gil Pool Service LLC"
OWNER = "Louis Erik Gil"
PHONE_DISPLAY = "(407) 687-6710"
PHONE_TEL = "+14076876710"
EMAIL = "gilpoolservice@gmail.com"
CITY = "Oviedo"
REGION = "FL"
ZIP = "32765"
LAT = 28.6700
LNG = -81.2081
FOUNDED = "2023-05-19"
LOGO = SITE + "/assets/img/gil-pool-service-logo.png"

# ---------------------------------------------------------------- reviews
# Pulled from the Google Business Profile. Update RATING/REVIEW_COUNT whenever
# they move. Never publish numbers that are not on the live Google profile.
GOOGLE_URL = "https://www.google.com/maps?cid=2521639208076497367"
GOOGLE_WRITE_URL = "https://www.google.com/maps?cid=2521639208076497367"
RATING = "5.0"
REVIEW_COUNT = "29"

REVIEWS = [
    ("Melissa V.", "6 months ago",
     "Louis and his team absolutely knock it out of the park. Our community pool "
     "is absolutely beautiful at all times, honestly the best it has ever looked. "
     "Keep it up!"),
    ("Rory P.", "a year ago",
     "Gil Pool Service are awesome. Do not go to the big companies. Gil Pool "
     "Service gives you great service and they communicate every step of the way. "
     "They are the best."),
    ("Jennifer T.", "a year ago",
     "We recently moved into a new home with a pool that we were unfamiliar with "
     "how to use. Louis has been so helpful in making sure the pool is running the "
     "way it needs to run, keeping it beautiful, and responding promptly to any "
     "questions I have."),
    ("Chris C.", "11 months ago",
     "We needed a change from our previous service and they have been incredible. "
     "Consultative, informative, transparent, and delivering great results within a "
     "short amount of time."),
    ("Jorge G.", "a year ago",
     "For years I have had various pool services and you are the most responsive "
     "company I have ever had. Highly recommend them for anyone looking for "
     "top notch pool service."),
    ("Stephanie L.", "a year ago",
     "Amazing service and pricing. My pool looks the best it has in 20 years."),
]
OG = SITE + "/assets/img/og-gil-pool-service.png"

# ---------------------------------------------------------------- service area
AREAS = [
    # slug, city, county, zips, lat, lng, blurb-anchor
    ("oviedo", "Oviedo", "Seminole County", "32765, 32766", 28.6700, -81.2081,
     "our home base"),
    ("winter-springs", "Winter Springs", "Seminole County", "32708", 28.6989, -81.3081,
     "ten minutes from the shop"),
    ("lake-mary", "Lake Mary", "Seminole County", "32746", 28.7589, -81.3178,
     "a core Tuesday and Thursday route"),
    ("longwood", "Longwood", "Seminole County", "32750, 32779", 28.7031, -81.3384,
     "screened cages and older plaster"),
    ("sanford", "Sanford", "Seminole County", "32771, 32773", 28.8003, -81.2731,
     "hard water country"),
    ("casselberry", "Casselberry", "Seminole County", "32707, 32730", 28.6778, -81.3278,
     "heavy oak canopy"),
    ("chuluota", "Chuluota", "Seminole County", "32766", 28.6408, -81.1206,
     "well water and big lots"),
    ("winter-park", "Winter Park", "Orange County", "32789, 32792", 28.6000, -81.3392,
     "historic homes, tight access"),
]
AREA_NAMES = [a[1] for a in AREAS]

SERVICES = [
    ("weekly-pool-service", "Weekly Pool Service",
     "Full weekly cleaning and chemical balancing on a fixed day, same tech every visit."),
    ("green-pool-cleanup", "Green Pool Cleanup",
     "Swamp to swimmable. Most Central Florida green pools clear in 3 to 5 days."),
    ("pool-filter-cleaning", "Pool Filter Cleaning",
     "Cartridge, DE and sand filter cleaning to restore flow and water clarity."),
    ("pool-equipment-repair", "Pool Equipment Repair",
     "Pumps, motors, salt cells, timers, valves and plumbing leaks diagnosed and repaired."),
    ("commercial-hoa-pool-service", "Commercial and HOA Pool Service",
     "Community, condo and HOA pools kept in Florida DOH compliance with logged visits."),
]
SERVICE_NAMES = {s[0]: s[1] for s in SERVICES}

NAV = [
    ("/services/", "Services"),
    ("/service-areas/", "Service Areas"),
    ("/about/", "About"),
    ("/faq/", "FAQ"),
    ("/blog/", "Blog"),
    ("/contact/", "Contact"),
]

PAGES = []  # (path, lastmod_priority) collected by write()


# ---------------------------------------------------------------- JSON-LD bits
def rating_node():
    """Only ever attached to pages that visibly display the reviews."""
    return {"@type": "AggregateRating", "ratingValue": RATING,
            "reviewCount": REVIEW_COUNT, "bestRating": "5", "worstRating": "1"}


def review_nodes():
    return [{"@type": "Review",
             "author": {"@type": "Person", "name": n},
             "reviewRating": {"@type": "Rating", "ratingValue": "5",
                              "bestRating": "5"},
             "reviewBody": t,
             "publisher": {"@type": "Organization", "name": "Google"}}
            for n, _d, t in REVIEWS]


def business_node(with_rating=False):
    node = _business_node()
    if with_rating:
        node["aggregateRating"] = rating_node()
        node["review"] = review_nodes()
    return node


def _business_node():
    return {
        "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
        "@id": SITE + "/#business",
        "name": NAME,
        "legalName": LEGAL,
        "alternateName": "Gil Pool Services",
        "url": SITE + "/",
        "logo": {"@type": "ImageObject", "@id": SITE + "/#logo", "url": LOGO,
                 "caption": "Gil Pool Service logo"},
        "image": LOGO,
        "telephone": PHONE_TEL,
        "email": EMAIL,
        "priceRange": "$$",
        "foundingDate": FOUNDED,
        "founder": {"@type": "Person", "name": OWNER},
        "slogan": "Clean. Clear. Reliable.",
        "description": ("Family owned pool cleaning and repair company serving Oviedo, "
                        "Winter Springs, Lake Mary and the rest of Seminole County, Florida. "
                        "Weekly residential service, green pool cleanup, filter cleaning, "
                        "equipment repair, and commercial and HOA pool maintenance."),
        # Service area business: city level address, no street address published.
        "address": {"@type": "PostalAddress", "addressLocality": CITY,
                    "addressRegion": REGION, "postalCode": ZIP, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
        "areaServed": [{"@type": "City", "name": a[1], "containedInPlace":
                        {"@type": "AdministrativeArea", "name": a[2]}} for a in AREAS],
        "serviceArea": {"@type": "GeoCircle",
                        "geoMidpoint": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
                        "geoRadius": "40000"},
        "knowsAbout": ["swimming pool maintenance", "pool water chemistry",
                       "green pool recovery", "saltwater pool systems",
                       "pool filter cleaning", "pool pump repair",
                       "Florida Department of Health pool compliance"],
        # TODO(owner): add real hours if these are wrong.
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
             "opens": "08:00", "closes": "17:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday"],
             "opens": "09:00", "closes": "13:00"},
        ],
        "paymentAccepted": "Cash, Check, Credit Card, ACH",
        "currenciesAccepted": "USD",
        "identifier": {"@type": "PropertyValue", "name": "BBB Business ID",
                       "value": "0733-235962886"},
        "hasOfferCatalog": {
            "@type": "OfferCatalog", "name": "Pool services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {
                    "@type": "Service", "name": n, "description": d,
                    "url": "%s/services/%s/" % (SITE, s)}}
                for s, n, d in SERVICES]},
        "sameAs": [
            "https://www.bbb.org/us/fl/oviedo/profile/pool-maintenance/gil-pool-service-llc-0733-235962886",
            GOOGLE_URL,
            # TODO(owner): add Facebook, Instagram and Nextdoor URLs
        ],
    }


def website_node():
    return {
        "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
        "name": NAME, "inLanguage": "en-US",
        "publisher": {"@id": SITE + "/#business"},
    }


def breadcrumbs(trail):
    """trail = [(name, path), ...] including Home."""
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n,
         "item": SITE + p} for i, (n, p) in enumerate(trail)]}


def faq_node(pairs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}


def service_node(name, desc, path, area_names=None, service_type=None):
    return {
        "@type": "Service", "@id": SITE + path + "#service", "name": name,
        "description": desc, "serviceType": service_type or name,
        "url": SITE + path,
        "provider": {"@id": SITE + "/#business"},
        "areaServed": [{"@type": "City", "name": n}
                       for n in (area_names or AREA_NAMES)],
        "audience": {"@type": "Audience", "audienceType":
                     "Residential pool owners, HOAs and property managers"},
    }


# ---------------------------------------------------------------- HTML helpers
def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def jsonld(nodes):
    graph = {"@context": "https://schema.org", "@graph": nodes}
    return ('<script type="application/ld+json">\n%s\n</script>'
            % json.dumps(graph, indent=2, ensure_ascii=False))


def head(path, title, desc, nodes, og_type="website", noindex=False):
    canon = SITE + path
    rel = "../" * (path.strip("/").count("/") + 1) if path != "/" else ""
    return f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{'<meta name="robots" content="noindex, follow">' if noindex else
 '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'}
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{OG}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG}">
<meta name="geo.region" content="US-FL">
<meta name="geo.placename" content="Oviedo, Florida">
<meta name="geo.position" content="{LAT};{LNG}">
<meta name="ICBM" content="{LAT}, {LNG}">
<meta name="theme-color" content="#04121f">
<link rel="icon" href="/assets/img/favicon.png" sizes="any">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Public+Sans:ital,wght@0,400;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/css/site.css">
{jsonld(nodes)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(active=""):
    links = "".join(
        '<li><a href="%s"%s>%s</a></li>' %
        (p, ' aria-current="page"' if p == active else "", n) for p, n in NAV)
    return f"""<header class="hdr">
  <div class="wrap hdr-in">
    <a class="brand" href="/">
      <img src="/assets/img/gil-pool-service-logo-128.png" width="56" height="56" fetchpriority="high"
           alt="Gil Pool Service logo: a Florida pool at sunset" loading="eager" decoding="async">
      <span class="brand-tx"><b>Gil Pool Service</b><i>Clean. Clear. Reliable.</i></span>
    </a>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="nav"
            aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Main">
      <ul>{links}</ul>
    </nav>
    <a class="btn btn-call hdr-call" href="tel:{PHONE_TEL}"
       data-cta="header-call">{PHONE_DISPLAY}</a>
  </div>
</header>
<main id="main">
"""


def footer():
    svc = "".join('<li><a href="/services/%s/">%s</a></li>' % (s, n)
                  for s, n, _ in SERVICES)
    ar = "".join('<li><a href="/service-areas/%s/">%s, FL</a></li>' % (a[0], a[1])
                 for a in AREAS)
    return f"""</main>
<section class="band">
  <div class="wrap band-in">
    <div>
      <h2>Want your Saturday back?</h2>
      <p>Tell us the pool, the address and what is bugging you. You get a real
         number back, usually the same day.</p>
    </div>
    <div class="band-cta">
      <a class="btn btn-call" href="tel:{PHONE_TEL}" data-cta="band-call">Call {PHONE_DISPLAY}</a>
      <a class="btn btn-ghost" href="/contact/">Request a quote</a>
    </div>
  </div>
</section>
<footer class="ftr">
  <div class="wrap ftr-in">
    <div class="ftr-col ftr-brand">
      <img src="/assets/img/gil-pool-service-logo-256.png" width="88" height="88"
           alt="Gil Pool Service" loading="lazy" decoding="async">
      <p><b>Gil Pool Service LLC</b><br>Family owned in Oviedo, Florida since 2023.
         Residential, commercial and HOA pools across Seminole County.</p>
      <p class="mono sm">BBB rating A+ &middot; Serving Seminole and north Orange County</p>
    </div>
    <div class="ftr-col">
      <h3>Services</h3><ul>{svc}</ul>
    </div>
    <div class="ftr-col">
      <h3>Service areas</h3><ul class="two">{ar}</ul>
    </div>
    <div class="ftr-col">
      <h3>Contact</h3>
      <ul>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Oviedo, FL {ZIP}</li>
        <li><a href="/contact/">Request a quote</a></li>
      </ul>
      <p class="mono sm">Mon to Fri 8:00 to 5:00<br>Sat 9:00 to 1:00</p>
    </div>
  </div>
  <div class="wrap ftr-legal">
    <p>&copy; <span id="yr">2026</span> Gil Pool Service LLC. All rights reserved.</p>
    <p><a href="/sitemap.xml">Sitemap</a> &middot; <a href="/privacy/">Privacy</a></p>
  </div>
</footer>
<div class="stickybar">
  <a href="tel:{PHONE_TEL}" data-cta="sticky-call">Call now</a>
  <a href="sms:{PHONE_TEL}" data-cta="sticky-text">Text us</a>
  <a href="/contact/" class="sb-quote" data-cta="sticky-quote">Get a quote</a>
</div>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
"""


def answer(text):
    """The 40 to 60 word extractable answer block AI engines lift."""
    return '<div class="answer"><p>%s</p></div>' % text


def crumbs_html(trail):
    parts = []
    for i, (n, p) in enumerate(trail):
        if i == len(trail) - 1:
            parts.append('<li><span aria-current="page">%s</span></li>' % n)
        else:
            parts.append('<li><a href="%s">%s</a></li>' % (p, n))
    return ('<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap">'
            '<ol>%s</ol></div></nav>' % "".join(parts))


def faq_html(pairs, heading="Common questions"):
    items = "".join(
        '<details class="faq"><summary><h3>%s</h3></summary><div><p>%s</p></div></details>'
        % (q, a) for q, a in pairs)
    return ('<section class="sec"><div class="wrap narrow">'
            '<h2>%s</h2>%s</div></section>' % (heading, items))


def write(path, html, priority="0.7", changefreq="monthly"):
    out = os.path.join("dist", path.strip("/"), "index.html") if path != "/" \
        else os.path.join("dist", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    PAGES.append((path, priority, changefreq))
