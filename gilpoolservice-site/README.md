# Gil Pool Service, gilpoolservice.com

Static rebuild of the site. No WordPress, no Elementor, no plugins, no database.
Every page is plain HTML that renders its business facts without JavaScript, which
is what both Google and the AI answer engines need in order to read and cite you.

24 pages. Total page weight on a first visit is roughly 130 KB plus fonts.

---

## 1. What is in here

```
/index.html                          Home
/services/                           Services hub
/services/weekly-pool-service/
/services/green-pool-cleanup/
/services/pool-filter-cleaning/
/services/pool-equipment-repair/
/services/commercial-hoa-pool-service/
/service-areas/                      Service area hub
/service-areas/oviedo/               (plus winter-springs, lake-mary, longwood,
                                      sanford, casselberry, chuluota, winter-park)
/about/
/faq/
/contact/
/blog/                               Blog index
/blog/ideal-pool-chemical-levels-florida/
/blog/how-long-run-pool-pump-florida/
/blog/florida-hurricane-pool-preparation/
/privacy/
/404.html
/assets/css/site.css
/assets/js/site.js
/assets/img/                         Logo variants, favicons, social share card
/robots.txt                          Explicitly allows every AI crawler
/sitemap.xml
/llms.txt                            Structured summary for AI agents
/_redirects                          301s from the old WordPress URLs
/CNAME                               For GitHub Pages custom domain
```

## 2. Deploying

**GitHub Pages.** Push the contents of this folder to the root of the repo, then
Settings, Pages, deploy from branch. The `CNAME` file is already set to
`gilpoolservice.com`. Point the domain's DNS at GitHub Pages and you are live.

One caveat: GitHub Pages cannot serve real 301 redirects, so `_redirects` is
ignored there. If you want the old WordPress URLs to redirect properly, deploy to
Cloudflare Pages or Netlify instead. Both are free, both read `_redirects`, both
connect straight to the same GitHub repo, and both are faster than Pages. That is
the recommendation.

**Any normal host.** Upload the whole folder to the web root. Nothing else needed.

## 3. Before you flip the DNS, fill these in

These are marked `TODO(owner)` in the source. None of them break the site, but
each one is either a fact I could not verify or a claim you should not publish
until it is true.

| Item | Where | Why it matters |
|---|---|---|
| Business hours | `core.py` schema + footer + contact page | I used Mon to Fri 8 to 5, Sat 9 to 1. Change if wrong. Hours appear in AI answers. |
| Social profile URLs | `sameAs` in the schema | Google Business Profile, Facebook, Instagram, Nextdoor. This is how search engines confirm you are one entity across the web. |
| Pricing ranges | Weekly service, green pool, repair, filter pages | I used realistic Central Florida market ranges. Adjust to your actual numbers. Publishing prices is a large part of why AI engines will cite you over competitors who hide them. |
| Insurance claim | About page | The page says liability insurance is carried and a COI is available. Confirm before publishing. |
| Licensing | Not claimed anywhere | I did not claim any state license or CPO certification, because I could not verify one. If you hold a CPO or a CPC license, add it. It is a strong trust signal for HOA and commercial work. |
| Neighborhood names | Each service area page | I listed well known neighborhoods per city. Cut any you do not actually serve. |
| Reviews | Not published | See section 5. Never publish an aggregate rating you cannot back with real reviews. Google penalizes it and it is the fastest way to lose a rich result. |

## 4. The thing that is actively hurting you right now

**Your name, address and phone are inconsistent across the web.**

- The old website says Lake Mary, Florida.
- Your BBB profile says Oviedo, FL 32765.
- The old site's `og:site_name` literally reads "Gol Pool Services", a typo that
  has been live since 2024.

Search engines and AI models resolve a business to an entity by matching these
signals. When they disagree, confidence drops and you get filtered out of local
results and out of AI recommendations. This rebuild standardizes everything on
**Gil Pool Service LLC, Oviedo, FL 32765, (407) 687-6710**. Now go make the BBB
listing, the Google Business Profile and every directory match that exactly,
down to the punctuation.

Also: the old site is publishing three blog posts of Latin placeholder text
("Veniam dignissimos culpa"). Those are indexed. They are a live signal to Google
that the site is abandoned. `_redirects` sends them to `/blog/`.

## 5. What actually gets you cited by AI search

The site handles the on-page half. The other half is off-site, and it is the half
that decides whether ChatGPT, Google AI Overviews, Perplexity and Gemini name you
when someone asks "who is a good pool service in Lake Mary."

**In order of impact:**

1. **Google Business Profile, fully completed.** Every service, every service
   area, hours, photos, and the Q and A section answered by you. This is the
   single largest input into local AI answers. Nothing on the website outranks it.

2. **Reviews, steadily.** Volume matters, but so does recency and so does the
   text. A review that says "they cleaned up our green pool in Lake Mary in four
   days" is worth ten that say "great service," because the specific one contains
   the words people actually search. Ask customers to mention the city and the
   job. Aim for two or three new ones a month forever, not thirty in one week.

3. **Consistent citations.** Yelp, Angi, Thumbtack, Nextdoor, Apple Business
   Connect, Bing Places, the Seminole County Chamber, HomeAdvisor. Same name, same
   phone, same city, every time.

4. **Get mentioned somewhere you do not control.** Local news, a chamber
   directory, a neighborhood Facebook group, a Reddit thread about Orlando pool
   companies. AI models weight third party mentions heavily because they are
   harder to fake than your own website.

5. **Keep the blog moving.** Three posts is a start, not a library. One genuinely
   useful post a month, written the same way as these (a direct answer in the
   first paragraph, then the detail, then a table if there are numbers) compounds
   fast. Topics that get asked constantly and that you can answer better than a
   national chain: salt cell replacement cost, pool resurfacing timelines, why
   pool water turns cloudy after rain, screen enclosure repair, heater sizing for
   Central Florida winters.

**How to check whether it is working.** Once a month, ask ChatGPT, Perplexity and
Google AI Mode the questions your customers ask: "best pool service in Lake Mary
FL", "how much is weekly pool service in Seminole County", "who cleans green pools
near Oviedo". Write down whether Gil Pool Service appears. That is the real
scoreboard, and it moves before your traffic does.

## 6. Wiring up the quote form

Right now the form opens the visitor's email app with everything prefilled. That
works and it costs nothing, but you will lose some submissions on mobile.

When you are ready, pick one and change roughly ten lines in
`/assets/js/site.js`:

- **Formspree** or **Web3Forms**: free tier, paste an endpoint, done in five
  minutes. Easiest option.
- **Netlify Forms**: free if you deploy on Netlify, add `netlify` to the form tag.
- **Zapier or Make webhook**: if you want the lead to land in a CRM or a
  spreadsheet automatically.

Every option is a drop-in replacement. Nothing else on the site changes.

## 7. Analytics

No tracking is installed. When you want it, add the Google Analytics 4 snippet to
`core.py`'s `head()` function and rebuild, or paste it into each page's `<head>`.
The site already fires a `cta_click` event with a label for every call button,
text link and form submit, so as soon as GA4 is present you will see exactly which
page and which button produced each lead. The labels are `hero-call`, `header-call`,
`band-call`, `sticky-call`, `sticky-text`, `sticky-quote`, `hero-quote` and
`form-submit`.

## 8. Rebuilding

The `_build/` folder has the generator that produced these pages. To change the
phone number, add a city, add a service or edit shared copy, edit the source and
run `python3 run.py`. Everything regenerates, including the sitemap, the schema
and `llms.txt`, so nothing drifts out of sync.

You do not need it. The HTML in this folder is complete and editable by hand. It
is here so that adding the ninth service area is a two line change instead of
eight copy and paste jobs.
