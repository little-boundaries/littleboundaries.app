#!/usr/bin/env python3
"""Offline sanity check for the static site. Standard library only.

Verifies that every local href/src resolves to a tracked file, that the
sitemap matches the indexable pages, and that no executable script or
third-party asset has crept in. Run from anywhere: python3 scripts/check-site.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ORIGIN = "https://littleboundaries.app/"
pages = sorted(list(ROOT.glob("*.htm")) + list(ROOT.glob("*.html")))
errors = []

for page in pages:
    html = page.read_text(encoding="utf-8")
    for attr, url in re.findall(r'\b(href|src)="([^"]*)"', html):
        if url.startswith(("#", "mailto:", "data:")):
            continue
        if url.startswith(ORIGIN):
            url = "/" + url[len(ORIGIN):]
        elif re.match(r"[a-z]+:", url):
            if attr == "src":
                errors.append(f"{page.name}: third-party asset {url}")
            continue
        path = url.split("#")[0].split("?")[0]
        target = ROOT / (path.lstrip("/") or "index.html")
        if not target.is_file():
            errors.append(f"{page.name}: broken local link {url}")
    for tag in re.findall(r"<script\b[^>]*>", html, flags=re.I):
        if "application/ld+json" not in tag:
            errors.append(f"{page.name}: executable script tag {tag}")
    for m in re.findall(r'<link\b[^>]*rel="stylesheet"[^>]*href="([a-z]+:[^"]*)"', html):
        errors.append(f"{page.name}: third-party stylesheet {m}")

sitemap = set(re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text()))
expected = {ORIGIN if p.name == "index.html" else ORIGIN + p.name
            for p in pages if p.name != "404.html"}
for url in sorted(expected - sitemap):
    errors.append(f"sitemap.xml: missing {url}")
for url in sorted(sitemap - expected):
    errors.append(f"sitemap.xml: lists nonexistent page {url}")

for e in errors:
    print("FAIL", e)
print(f"{len(pages)} pages checked, {len(errors)} problem(s)")
sys.exit(1 if errors else 0)
