# Little Boundaries search plan

> Historical note from before the November 2026 launch, moved here from the app repository. The preview `noindex` stage and `scripts/prepare-seo.py` it mentions no longer exist; the live pages are indexable and edited directly.

Research checked November 3, 2026. This is a repository planning document, not public marketing copy. No ranking, traffic, keyword volume, indexing, or conversion result has been measured or promised. The initial audit was a local draft. Public GitHub Pages publication and Porkbun DNS changes were authorized on November 3, 2026; see the website README and publication record for deployment status. Search Console has not been configured.

## What is implemented

- Unique descriptive page titles, descriptions, canonical URLs on littleboundaries.app, Open Graph and basic social-card metadata, favicon, and accurate WebSite/WebPage/breadcrumb JSON-LD. Social metadata helps link presentation; it is not a ranking guarantee.
- Static readable HTML, crawlable internal links, one main heading per page, responsive layout, system fonts, no third-party assets or executable client JavaScript. No analytics added.
- Two substantive guides linked from the home page: parental control setup, and Ask to Buy versus device restrictions. The comparison table and test checklist help parents choose and verify the right tool rather than merely repeating a sales message.
- An About page with honest authorship, current release/testing limits, privacy explanation, and source-publication status.
- Every preview page has `noindex, follow`. Robots allows crawling so search engines can see the noindex directive. This is not access control. Do not publicly distribute secrets or private family data through a preview.
- `scripts/prepare-seo.py --production-output <new-absolute-directory>` prepares a separate indexable launch candidate and a sitemap of six canonical pages. The privacy policy now discloses the chosen GitHub Pages host and project contact route. The command never deploys or changes DNS. The ordinary command restores preview metadata without publishing.
- No fake reviews, ratings, tested-device claims, prices, app offers, or FAQ rich-result promises. Structured data describes visible pages, not an already released app. Google says FAQ rich results were retired in May 2026; visible FAQs remain useful to readers.

## Search intent to test

These are editorial hypotheses, not measured keyword research. A small web search sample surfaced Apple and other established sources for broad family-control questions; it is not a Google rank audit or a difficulty score. We should add value through our specific app workflow and validated experience, rather than expecting to outrank Apple’s own instructions.

| Parent question | Destination | Useful differentiator |
| --- | --- | --- |
| What is Little Boundaries? | Home and About | Clear Mac-only app identity, local privacy, actual supported workflow |
| How do I set up parental controls on my child’s iPhone or iPad? | iphone-ipad-parental-controls.htm | Which tool does what; sequence; checks a parent can perform |
| Does Ask to Buy block all downloads? | ask-to-buy-app-restrictions.htm | Exceptions; separate device rules; fewer unnecessary profile updates |
| Can I use device restrictions alongside Screen Time? | Parent guide and home | Distinguish accounts, Screen Time, supervision, and profiles |

After physical-device testing, the strongest next content is original evidence: real Mac screenshots, device/OS compatibility results, step-by-step supervision preparation, safe failure/recovery guidance, and tested profile-update examples. Publish a limitations/compatibility page from recorded results. Do not fabricate testing or publish a series of shallow near-duplicate age/keyword pages. Age presets need review before safety recommendations.

## Public-launch work, in order

1. Owner approves public publication and chooses hosting. Finalize privacy operator/contact, effective date, and provider logging. Complete signing, notarization, and device validation before an app download is offered; an informational website may launch separately with truthful development status.
2. Prepare the separate production candidate. The privacy page now covers GitHub Pages logging and all six public pages are indexable. Review the policy whenever practices change. Upload only that intended static directory, never repository tooling/private keys.
3. Connect littleboundaries.app through Porkbun to the selected host and verify HTTPS. Set permanent redirects from HTTP, www, and /index.html to the preferred HTTPS apex URLs. Keep paths consistent with the .htm canonicals. Implement a real 404 response for missing pages; do not redirect all errors to the home page. Host-specific redirect/cache rules must be implemented on the actual host, not assumed from these files.
4. On the actual public host, verify all canonical pages return 200, canonical tags match the final URLs, robots is reachable, intended pages have no noindex tag or X-Robots-Tag, and preview hosts retain noindex/access protection. Check the new sitemap and redirects. Do not carry preview noindex into the public release.
5. Add a Google Search Console Domain property for littleboundaries.app. Use the actual Google-provided DNS TXT record at Porkbun; do not invent a verification token or overwrite unrelated DNS records. Domain verification does not require an analytics script. Verify ownership, submit the sitemap, and use URL Inspection for important pages. No submission/indexing has happened yet.
6. Validate structured data using Google’s tools / Schema.org validator as applicable. Generic WebPage/WebSite metadata does not promise an eligible rich-result type. Do not add app price or ratings until truthful and appropriate.
7. Run PageSpeed Insights/Lighthouse on the public mobile and desktop URLs. Targets: LCP <=2.5s, INP <=200ms, CLS <=0.1 at the 75th percentile. Current lightweight files help, but local response timings are not field Core Web Vitals. Configure compression and appropriate caching with revalidation for HTML and versioned cache policies for assets. Verify accessibility, keyboard interaction, and small-screen layouts.
8. Publish the approved source and link it from the About page, along with actual release notes, supported OS versions, verification instructions, and a contact/support route when ready. Keep pages accurate after Apple updates.

## Ongoing growth and measurement

- Once the site is public, share genuinely useful guides with relevant parent and researcher communities where allowed. Seek editorial mentions based on value and transparency. No unsolicited outreach has been sent. Do not buy backlinks, exchange links at scale, publish fake testimonials, or create a fictitious local business listing.
- Search Console can measure queries, impressions, clicks, click-through rates, and average position without adding a site analytics script. Compare periods only after there is sufficient data; segment brand/non-brand queries and landing pages. Do not treat a single position observation as success.
- Start with a baseline after indexing, inspect technical errors promptly, and review relevant queries/content monthly. Changes can take weeks or months to show an effect; no deadline guarantees.
- If many impressions produce few clicks, review whether title/description match the page and intent. If useful guides have no impressions, check indexing and discoverability before producing more content. Use real parent feedback to improve the guide and app workflow.
- Keep guide review dates meaningful; change them only after review. Document actual compatibility updates. Broaden content only when it answers a distinct useful question.
- AI search uses the same foundations. Google says no special AI markup or llms.txt file is required for inclusion. These files aren’t a route to guaranteed placement. Check current Google guidance and Search Console options at launch.

## Primary sources

- [Google SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide): useful content, discoverability, titles, no top-ranking guarantee, and time to see changes.
- [Search Essentials](https://developers.google.com/search/docs/essentials): technical and content baseline.
- [People-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): original value, trust and authorship rather than scaled search-first pages.
- [Canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls): preferred URLs, redirects, consistent signals.
- [Sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap): discovery hint, not an indexing guarantee.
- [Noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing): allow crawling for noindex to be read.
- [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals): measurement and performance targets.
- [Search Console ownership verification](https://support.google.com/webmasters/answer/9008080): domain DNS verification.
- [Search Console reporting](https://developers.google.com/search/docs/monitor-debug/search-console-start): discovery and performance diagnostics.
- [Google documentation changes](https://developers.google.com/search/updates): FAQ rich results retired May 7, 2026; documentation removed June 2026.
- [AI features](https://developers.google.com/search/docs/appearance/ai-features): ordinary SEO foundations; no special files required.
- [Apple Family Sharing](https://support.apple.com/en-us/108380), [Child accounts](https://support.apple.com/en-us/102617), [Screen Time](https://support.apple.com/en-us/108806), [Ask to Buy](https://support.apple.com/en-us/105055): guide facts and version/age/region caveats.
