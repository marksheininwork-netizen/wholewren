# Wholewren website

Static site for https://wholewren.com, served by GitHub Pages (deployed by `.github/workflows/pages.yml` on every push to `main`).

## Pages (200)
- Core: home, about, how it works, pricing, contact, FAQ, careers, site map, brand, 404
- Legal: privacy, terms, cookies, how we use AI, acceptable use, accessibility
- `services/` (28), `industries/` (24), `guides/` (40), `glossary/` (94), `careers/` (6)

## Editing
All HTML is generated. Edit the data or templates in `tools/`, then run:

    cd tools && python3 site.py ..

- `tools/data_services.py`, `tools/growth_services.py`, `data_more.py` (industries, careers), `data_guides.py`, `data_glossary.py`: content
- `tools/site.py`: page templates; `tools/pages_static.py`: about, pricing, contact, FAQ, legal, brand
- `tools/base.css`, `extra_css.txt`, `site.css`, `growth.css`, and `brand_css.txt`: combined into `assets/style.css` while preserving the production brand layer
- `assets/site.js`: navigation, cookie controls, quote preview, form validation and submission feedback, copy button
- Logos: `assets/brand/logos/` (from the Wholewren brand identity); favicons and `site.webmanifest` at the root
- Brand colours: ink #191717, rust #A05635, ember #D9875F, bark #6B3520, clay #EBD9C8, cream #FAF5EC; fonts Poppins + Inter


## Advanced AI solutions

The eight premium AI packages are maintained in `tools/advanced_ai_services.json`, with committed service pages, pricing, quote planner, navigation and sitemap links. Public prices are proposal anchors and negotiable through a written scope. The existing managed receptionist price is unchanged. Deployment publishes the committed HTML; do not run a full-site rebuild over the production tree without reviewing differences, since some live pages contain manually refined content.

## Forms, reviews and publishing

Public forms use the free FormSubmit endpoint and deliver submissions to `marksheininwork@gmail.com`. FormSubmit may require the mailbox owner to approve the first request before delivery begins. Forms include native required/email/length validation, a honeypot and FormSubmit CAPTCHA. Test messages should be labeled `TEST`.

The journal is generated from `tools/blog_posts.json`. Each post has a unique slug, title, excerpt, category, read time, publication date, HTML body and `draft` or `published` status. Only published entries appear in the journal. A GitHub commit to `main` triggers the GitHub Pages deployment.

Review and testimonial submissions are sent for manual review; nothing is automatically shown publicly. Newsletter subscriptions and unsubscribe requests are inbox workflows and must be processed manually. This GitHub Pages site has no secure admin backend or database. HubSpot sync and a private dashboard require a server-side integration with protected credentials; no HubSpot token or admin password belongs in public files.

For a full static rebuild, run `cd tools && python3 site.py ..`. This uses `tools/supplemental.py` and `tools/blog_posts.json` to include these pages and journal content.

## Website chatbot

The shared `assets/site.js` loads `assets/chat.js`, styled by `assets/chat.css`, on public pages (excluding `/admin.html`). It uses the official `@n8n/chat` widget and the n8n workflow "Wholewren Website Chatbot". Connect an AI model credential, test the chatbot and publish the n8n workflow before merging. Messages are sent to that n8n instance; the chatbot does not forward messages to the Wholewren team.
