# Wholewren website

Static site served by GitHub Pages from the `main` branch root.

- Pages: `index.html`, `about.html`, `services.html`, `contact.html`, `faq.html`, `privacy.html`, `terms.html`, `404.html`
- `brand.html`: colours, type and interim logo files (not in search)
- `p/page-001.html` to `p/page-200.html`: filler-text pages (lorem ipsum), listed at `p/` and linked as "Pages" in the menu
- Styles: `assets/style.css`; script: `assets/site.js`
- Logo files in `assets/logo/` (interim wordmark until final logos arrive)
- Text marked "Placeholder" is waiting on real copy.

## Regenerating pages
Pages are generated: `cd tools && python3 gen.py ..` rebuilds every HTML file. Edit `tools/gen.py` / `tools/extra.py` for shared changes, or edit a page directly for a one-off.
