# Wholewren templates

Eight original website templates, each a self-contained subsection of Wholewren.com.
Plain static HTML, CSS and JS. No build step, no dependencies.

URL pattern: `/projects/<template-name>/<page>/`

| Template | Kind | Pages |
|---|---|---|
| `pourover` | Coffee roaster. Scroll to pour a cup. | home, beans, brew, visit |
| `framewell` | Home builder. A house builds itself as you scroll. | home, process, homes, contact |
| `vantry-row` | Real-estate developer. Dark, mono, pinned manifesto. | home, projects, about, contact |
| `driftfile` | SaaS file browser with typed-search demo. | home, features, pricing, download |
| `after-hours` | Community studio. Cream and serif, night-mode toggle. | home, studio, ventures, journal |
| `northfold` | Brand, digital and motion studio. Filterable work. | home, work, studio, contact, work/<8 case studies> |
| `signalfolio` | Dark designer portfolio, cursor-following previews. | home, work, about, contact, work/<4 case studies> |
| `tidylist` | Productivity app with a working task demo. | home, features, use-cases, pricing |

`/projects/` is a hub page linking to all of them.

## Using it

1. This folder is already installed at `/projects/`.
2. Links and assets are all relative, so it works at any base path (GitHub Pages included).
3. Root `index.html` just redirects to `projects/`. Delete it if the site has its own home page.
4. `.nojekyll` stops GitHub Pages from processing the files.

Each template folder is self-contained (`assets/style.css`, `assets/app.js`, one `index.html` per page). To split one into its own template repo, copy that folder and the shared `projects/assets/` folder if you want the back-link.

## Editing

- Copy lives in each page's `index.html`. Colours and fonts are CSS variables at the top of `assets/style.css`.
- To add a page: copy a folder such as `projects/pourover/visit/`, edit it, and add a nav link in each page's header.
- Scroll animations (pourover, framewell, vantry-row): a tall `.build`/`.story` section holds a sticky `.pin`. `app.js` computes scroll progress 0 to 1 and drives SVG elements through `data-a`/`data-b` ranges (draw, fade, rise, drop, grow).
- Fonts load from Google Fonts, with system fallbacks if offline.
- The "All templates" pill comes from `projects/assets/wr.js`. Remove the one `<script>` tag per page to drop it.
- Forms are placeholders (`action="#"`). Wire them to your own backend.
- All copy, names and artwork are placeholders.

## Names and legal

All business names, client names, people, addresses and copy are invented placeholders. There are no ©, ® or ™ marks and no real contact details (emails use example.com). A trademark search has not been run: before using a template for a real business, replace the name with your own and clear it yourself.
