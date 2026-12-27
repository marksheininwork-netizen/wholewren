# Wholewren Website Performance Workflow

Budget: $0. Use only authorized edits on customer websites. Never guarantee a score, invent a finding, or send an unverified claim.

## Seven steps (run in one day or over a week)
1. Baseline: read Google's [Learn Performance](https://web.dev/learn/performance/). Run mobile PageSpeed Insights/Lighthouse for the exact public URL; log timestamp, version, device, throttling, report URL, score, LCP, FCP, CLS and TBT. Record field INP only when available. Good field thresholds at p75: LCP <=2.5s, INP <=200ms, CLS <=0.1. TBT is not INP.
2. Image delivery: inspect all images. Resize to intended display size and density, convert photos to WebP/AVIF with free Squoosh, verify visual quality. Preserve SVG vector logos. Set width/height and responsive srcset/sizes. Lazy-load below-fold media; never lazy-load LCP image.
3. Critical path: identify blocking resources. Preserve essential CSS; defer genuinely non-critical JS and CSS. Use font-display: swap or suitable system fallback. Test font loading and layout shifts; retain no-JS fallbacks. Use async fonts only when CSP permits and verified visually.
4. LCP: identify actual element and delay breakdown. If an image, ensure early discovery, correct priority and no unnecessary preload; if text, focus on CSS/fonts. Do not preload an absent hero image.
5. Cache/CDN: verify hosting, existing cache headers, cache hit status and repeat visit. Use long TTL only on versioned static assets; never cache personal or dynamic responses indiscriminately. Compare with WebPageTest if accessible without charge. Do not alter DNS, security, or paid settings to chase score.
6. Deploy/retest: review source diff, preserve existing functionality, stage and test when risky. Verify deployment, rerun same exact URL with matching settings three times where practical, compare medians. Capture screenshots and report links. Target 90+ mobile while avoiding regressions. Roll back harmful changes. Report lab and field separately.
7. Package: summarize before/after values with evidence and qualifications. For prospects, verify business fit, public business contact, consent/opt-outs and prior outreach. Only inspect public pages; do not edit without permission. Use a tailored line: "Google's mobile audit measured [score]/100 with [specific issue]; I can prepare a focused optimization plan and retest against a 90+ target." Never claim future results as proven.

## Wholewren example: December 27, 2026
- Baseline: [Lighthouse report](https://pagespeed.web.dev/analysis/https-wholewren-com/grmgla4simh3nl7oslwmdg?form_factor=mobile), 100/100, LCP/FCP 1.5s, CLS 0.004, TBT 0ms. H1 is LCP; Google Fonts blocking, 720ms estimated render-blocking savings.
- Changes: [commit b614500](https://github.com/marksheininwork-netizen/wholewren/commit/b614500f28db548005461720974e5274289edf8e). Preloaded font stylesheet asynchronously, no-JS fallback, lazy footer logo. GitHub Pages deployment succeeded; live markup confirmed.
- Retest: [Lighthouse report](https://pagespeed.web.dev/analysis/https-wholewren-com/u1y1xumwhdv1hdcw5e106x?form_factor=mobile), 100/100, LCP/FCP 0.9s, CLS 0.003, TBT 0ms; estimated render-blocking savings 130ms. Lighthouse 13.9.0, emulated Moto G Power, slow 4G, both single-load lab runs; no field data. 40% lower observed LCP in one retest, not a guaranteed or independently repeated result.
- Cache audit: 10-minute TTL on assets, 21 KiB estimated savings; Cloudflare zone not visible to connector. No cache or DNS changes made. WebPageTest free submission redirected to page-not-found; no WebPageTest measurement.
- Images: homepage contains dimensioned SVG wordmarks, not raster hero photographs. No needless conversion. No guarantee of sitewide scores.
