# Wholewren website performance playbook

## Service promise
Diagnose and optimize authorized websites using evidence, not a guaranteed score. A 90+ mobile Lighthouse score is an aspiration based on the site, hosting, third-party integrations and constraints. No commitments or changes to a client site before scope and authorization.

## Verified baseline — December 27, 2026
Google PageSpeed Insights, mobile emulated Moto G Power / slow 4G, Lighthouse 13.9.0. Single first-load lab sessions.

| Page | Score | LCP | CLS | TBT |
|---|---:|---:|---:|---:|
| [Homepage baseline](https://pagespeed.web.dev/analysis/https-wholewren-com/8fuc2bj7j1jvlpev4rl57i?form_factor=mobile) | 100 | 1.5 s | 0 | 0 ms |
| [Homepage repeat](https://pagespeed.web.dev/analysis/https-wholewren-com/2czpr9ic4hhi46p8biweni?form_factor=mobile) | 100 | 0.9 s | 0 | 0 ms |
| [Website services](https://pagespeed.web.dev/analysis/https-wholewren-com-services-websites-html/xyt6dsuxqcxhd4qv9ijx7u?form_factor=mobile) | 100 | 1.5 s | 0.002 | 0 ms |
| [Portfolio](https://pagespeed.web.dev/analysis/https-wholewren-com-portfolio-html/aejokwwy4rlxzfkw2f2nco?form_factor=mobile) | 100 | 1.5 s | 0 | 0 ms |

All four runs also scored 100 for accessibility, SEO and best practices. No real-user CrUX data available. The report screenshot includes the first-visit terms dialog; Lighthouse is not proof of post-consent interaction or full accessibility compliance. The repeat test is not an optimization effect: no production design changes were made.

## Findings and decisions
- Homepage LCP is the text heading (not a hero image). Do not preload a nonexistent hero image.
- The home and sampled service/portfolio markup use a small vector wordmark twice, with explicit dimensions. Re-encoding an SVG as WebP or lazy-loading the above-fold mark would be counterproductive. On other pages, inspect actual raster images and compress only where warranted.
- Google Fonts already requests Poppins/Inter with display=swap and preconnections. The font stylesheet and shared CSS were flagged as potential render-blocking resources (home baseline estimated 560 ms; repeat estimated 140 ms). Retain branding and critical CSS today. Test self-hosted licensed fonts or system-fallback metrics on a preview before changes.
- Site JavaScript is placed at the end of body and lab TBT was 0 ms. Keep critical login, terms and forms functional.
- Shared CSS, JS and SVG had 10-minute cache TTL; estimated savings 21 KiB on repeat visits. Use revisioned asset URLs before increasing cache duration; avoid caching mutable HTML, sensitive or personalized responses. Verify the actual hosting implementation before changing headers.
- WebPageTest was not run because a security verification screen prevented access. PSI is the verified benchmark instead; do not label it as a WebPageTest result.

## Seven-step delivery checklist
1. Scope authorized pages and interactions. Baseline three cold mobile runs and representative desktop run. Record URL, timestamp, version, device, throttling, LCP element, raw reports and screenshots. Capture field data separately if available. LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1 at the 75th percentile are good field thresholds. TBT is only a lab indicator, not INP.
2. Images: inventory format, displayed dimensions, responsive sources, transfer bytes. Use https://squoosh.app/ to resize/compress appropriate raster images; WebP/AVIF with fallback as needed. Keep SVG/transparent assets when appropriate. Supply dimensions; lazy-load below the fold, but not the LCP image. QA visual quality and alt text.
3. Fonts and blocking: use font-display: swap or an approved system font; keep required license notices. Prioritize the critical font/stylesheet; defer noncritical JS and split genuinely unused CSS only after functional testing.
4. LCP: inspect the actual element and its request discovery, TTFB and render delay. Use fetchpriority=high or preload only for a confirmed early hero resource that needs it. Avoid double downloads.
5. Caching and CDN: test cold and warm cache, content encoding, redirects and headers. Cache immutable hashed assets; short/revalidate for HTML. Protect sensitive responses. Use same location/device conditions; try WebPageTest if accessible.
6. Retest with same configuration and at least three cold runs, using medians. Compare FCP, LCP, CLS, TBT, transfer size and scores; check responsive visuals, accessibility, consent, navigation, forms and bookings. Keep rollback possible. Do not ship regressions or claim unverified speed gains.
7. Package a concise before/after report with exact URLs, dates and raw results. Send only truthful verified audit facts; include a written quote after authorization, and do not promise an unconditional 90+.

## Automated regression check
[GitHub Actions workflow](https://github.com/marksheininwork-netizen/wholewren/actions/workflows/website-performance.yml). Run manually after deployment or when investigating a regression. It audits three approved public Wholewren pages three times each, saves HTML/JSON and available final screenshots, computes medians, and fails below 90. Standard public-repository runner only; do not use private/prospect or authenticated URLs in public artifacts. Retention: seven days; archive relevant evidence privately.

## Outreach one-liner
Use actual score only: "I ran a mobile Google Lighthouse test on your homepage: it scored [verified score]/100, and [specific verified issue] may be slowing it down. I can share a short improvement plan and measured before/after results; we’ll agree on a realistic target first."

Wholewren can accurately cite its *own* verified 100/100 mobile lab result as a portfolio reference, not a proof of improvement for another site.

## Resources
- https://web.dev/learn/performance/
- https://web.dev/articles/vitals
- https://pagespeed.web.dev/
- https://github.com/GoogleChrome/lighthouse
- https://squoosh.app/
- https://www.webpagetest.org/
