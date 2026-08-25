# Generator

Optional. The HTML in the parent folder is complete and hand editable.

    python3 run.py

Rebuilds every page, the sitemap, robots.txt, llms.txt, all schema and all logo
assets into ../  (it writes to a `dist/` folder next to these scripts).

- `core.py`    NAP, service list, service area list, schema builders, header/footer
- `build1.py`  home, services hub, five service pages
- `build2.py`  service areas, about, faq, contact, blog, legal, machine files
- `logo.py`    logo knockout, favicons, social card
- `src/`       the real CSS and JS source

To add a city: add one tuple to `AREAS` in core.py and one entry to `LOCAL` in
build2.py. To change the phone number: change it once in core.py.

Requires Python 3 and Pillow (`pip install pillow`).
