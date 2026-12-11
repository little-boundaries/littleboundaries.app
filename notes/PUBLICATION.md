# Website publication

> Record of the original publication and DNS setup, moved here from the app repository.

Published with owner authorization on November 3, 2026.

- Website: https://littleboundaries.app/
- Public website repository: https://github.com/little-boundaries/littleboundaries.app
- Published commit: a2563df4251eee50829c54374cad4f8da083591a
- GitHub Pages source: main branch, repository root, legacy static build; .nojekyll; CNAME littleboundaries.app.
- DNS authority stays Porkbun. Apex A records: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153. www CNAME: little-boundaries.github.io. Removed wildcard parking by changing its record to the explicit www record. Nameservers preserved.
- GitHub Pages domain ownership verified for the little-boundaries organization. Keep its _github-pages-challenge-little-boundaries TXT record in DNS.
- Certificate approved for apex and www; HTTPS enforcement enabled.
- Verified ten public HTTPS resources match source byte-for-byte: home, privacy, About, both guides, Apple sources, stylesheet, favicon, robots.txt, sitemap.xml. All six ordinary pages are indexable. The 404 page is noindex and a nonexistent URL returns HTTP 404.
- Verified HTTP apex and both www schemes redirect to https://littleboundaries.app/. TLS verification remained enabled; all four IPv4 Pages endpoints passed separately. Confirmed root loads securely on the Pro and visually in Safari.
- Hosting privacy disclosure now describes GitHub Pages IP logging and links to GitHub privacy guidance. Project issues provide a public contact route with explicit instructions not to post sensitive information.
- Website source checkout on codey-box: sibling outputs/littleboundaries.app. On the Pro: Downloads/little-boundaries/site-published-2026-11-03/littleboundaries.app, including Git checkout.
- The Mac app remains in development with no download exposed. Its separate little-boundaries/little-boundaries repository remains private. No catalog signing key, supervision identity, app binary, or family data was published.
- Search Console verification and sitemap submission have not been performed. No ranking/indexing claim is made.

For future website edits, update the separate public website repository and push main; GitHub Pages rebuilds automatically. Keep the private preview source aligned if generating new production files. The Pages-specific CNAME/.nojekyll/404.html files are maintained in the public website repository. Do not replace public indexable files with preview noindex output.
