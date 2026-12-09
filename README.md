# Wholewren website

Static site for https://wholewren.com, served by GitHub Pages (deployed by `.github/workflows/pages.yml` on every push to `main`).

## Pages (200)
- Core: home, about, how it works, pricing, contact, FAQ, careers, site map, brand, 404
- Legal: privacy, terms, cookies, how we use AI, acceptable use, accessibility
- `services/` (16), `industries/` (24), `guides/` (40), `glossary/` (94), `careers/` (6)

## Editing
All HTML is generated. Edit the data or templates in `tools/`, then run:

    cd tools && python3 site.py ..

- `tools/data_services.py`, `data_more.py` (industries, careers), `data_guides.py`, `data_glossary.py`: content
- `tools/deep/*.json`: the longer write-ups for guides, glossary terms, industries and careers. A page uses its entry when one exists and falls back to the short version otherwise
- `tools/site.py`: page templates; `tools/pages_static.py`: about, pricing, contact, FAQ, legal, brand
- `tools/base.css`, `extra_css.txt`, `site.css`: combined into `assets/style.css`
- `assets/site.js`: hero illustration, cookie banner, contact form (opens email), copy button
- Logos: `assets/brand/logos/` (from the Wholewren brand identity); favicons and `site.webmanifest` at the root
- Brand colours: ink #191717, rust #A05635, ember #D9875F, bark #6B3520, clay #EBD9C8, cream #FAF5EC; fonts Poppins + Inter
