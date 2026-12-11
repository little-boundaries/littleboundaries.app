# Little Boundaries website

Static marketing and parent-guide site for https://littleboundaries.app, served by GitHub Pages from the root of `main`. This repository is the website only. The Mac app (a parent-focused wrapper around Apple Configurator's `cfgutil`) lives in a separate private repository; do not look for app source here.

Related repositories: `little-boundaries/releases` (Sparkle appcast and notarized ZIPs, currently an empty signed feed) and `little-boundaries/homebrew-tap` (cask template, no cask yet).

## Hard rules

- **Merging to `main` publishes to production.** Work on a branch and open a pull request; never push to `main` directly.
- No build step, no package manager, no executable JavaScript, no analytics, no forms, no third-party fonts or assets. The only `<script>` allowed is `application/ld+json` metadata. privacy.htm promises all of this, so a change that breaks it also makes the privacy policy false.
- Brand assets (`logo*.svg`, `brand-mark*.svg`, favicons, icons, `fonts/`) are owner-approved C4 "Bold Pickets" artwork. Use them as supplied; do not redraw, recolor or re-proportion. See BRAND.md.
- Claims about signing and notarization must stay factual. Never say Apple approved, certified, reviewed or malware-checked the app. See PUBLISHING-NOTES.md (Apple Developer Program License Agreement section 5.3).
- Keep the Apple independence and trademark notices in every footer.
- No secrets, signing keys, supervision identities, profiles or family data in this repository. Issues are public.
- `appcast.xml` in the releases repository is Sparkle-signed. Never hand-edit it; it must be regenerated with `generate_appcast` or `sign_update` on a Mac that holds the key.

## Layout

- `index.html` is the homepage. Guides and policy pages are `*.htm` at the root, linked with relative URLs. `404.html` is intentionally noindex.
- CSS loads in this order: `brand.css` (fonts, identity tokens), `styles.css` (everything else, minified, later rules override earlier ones), then `app-safety.css` on the pages that use it.
- Stylesheets and icons carry a cache-busting query (`?v=c4-1`, `?v=1`). Bump it in every page when the file changes, because browsers and the GitHub Pages CDN cache the old copy.
- HTML is stored minified with long lines. Match the existing style and make targeted edits instead of reformatting whole files, so diffs stay reviewable.
- `scripts/create-checklist.py` regenerates `family-setup-checklist.pdf`. It needs `reportlab` and `pypdf`, which are not installed by default; install them in a virtual environment, never as a site dependency.
- `notes/` holds the DNS and publication record and the pre-launch search plan. Background only.
- `scripts/render-social-preview.swift` regenerates the social image. It needs macOS (AppKit) and the Fraunces TTF files, which are not in this repository.

## Changing content

1. Edit the page. Reuse the tokens in `brand.css` (`--brand-pine`, `--brand-terracotta`, `--font-display`, and the paper, ink and sage tokens) instead of new hex values.
2. When you add or remove a page, update `sitemap.xml`, the header and footer navigation on every page, and the page count in README.md.
3. When the app's behavior changes what data it touches, update `privacy.htm` in the same pull request.
4. Guides cite Apple and third-party support pages. Check the current source before changing a summary, and change a visible review date only after actually re-reading the source.
5. Run the check below, then preview.

## Commands

```sh
python3 scripts/check-site.py        # local links, sitemap, no scripts or third-party assets
python3 -m http.server 8000          # preview at http://localhost:8000
```

There are no tests beyond `check-site.py`. For layout changes, look at the page at 375, 768 and 1280 pixels wide; the breakpoints are 700 and 1000.

## Commits and pull requests

Sentence-case, imperative, one line that says what the visitor or reader gets (for example "Disclose optional family identity iCloud Keychain sync"). One topic per commit.
