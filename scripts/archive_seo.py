#!/usr/bin/env python3
"""
archive_seo.py — search-friendly titles, fuller descriptions and a "Related guides" line on every
archived issue. Idempotent; the sweep runs it, so new issues pick it up the day they're archived.

  <title>Wine, Boats and a Big Table — Haps Club</title>
  -> <title>Wine, Boats and a Big Table: LA Events, Week of Dec 8, 2026</title>

Related guides are matched by keywords in the issue text (GUIDES below); only guides that exist
are linked, at most 3, with meet-people and date-ideas as the fallback.
"""
import datetime
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCH = os.path.join(ROOT, "archive")
MARK = "LA Events, Week of"

# (slug, link text, keywords that make it relevant[, months the guide is in season])
GUIDES = [
    ("christmas-lights-los-angeles", "Christmas lights in LA", ["christmas lights", "boat parade", "zoo lights", "enchanted", "candy cane"], (11, 12)),
    ("holiday-things-to-do-los-angeles", "Holiday things to do", ["holiday", "christmas", "nutcracker", "ice rink", "hanukkah"], (11, 12)),
    ("new-years-eve-los-angeles", "New Year’s Eve in LA", ["new year"], (12,)),
    ("live-jazz-los-angeles", "Live jazz, club by club", ["jazz", "sam first", "catalina", "world stage"]),
    ("supper-clubs-los-angeles", "Supper clubs and chef’s tables", ["supper club", "dinner at", "long table", "family-style", "big table"]),
    ("halloween-events-los-angeles", "Halloween in LA", ["halloween", "costume", "haunt", "pumpkin"], (9, 10)),
    ("best-museums-los-angeles", "Best museums, by mood", ["museum", "lacma", "the broad", "getty", "hammer", "moca"]),
    ("free-things-to-do-in-la-this-weekend", "Free things to do this weekend", ["free"]),
    ("whale-watching-los-angeles", "Whale watching from LA", ["whale"], (12, 1, 2, 3, 4)),
    ("lunar-new-year-los-angeles", "Lunar New Year in LA", ["lunar new year", "golden dragon"], (1, 2)),
    ("date-ideas-los-angeles", "Date ideas in LA", ["date night", "date"]),
    ("meet-people-los-angeles", "How to meet people in LA", ["new people", "meet", "on your own", "mingle"]),
]
FALLBACK = ["meet-people-los-angeles", "date-ideas-los-angeles"]


def week_of(folder):
    d = datetime.date.fromisoformat(folder[:10])
    return d.strftime("%b ") + str(d.day) + d.strftime(", %Y")


def related(text, month):
    t = text.lower()
    picks = [g for g in GUIDES if any(k in t for k in g[2]) and (len(g) < 4 or month in g[3])]
    picks += [g for s in FALLBACK for g in GUIDES if g[0] == s]
    out, seen = [], set()
    for g in picks:
        if g[0] not in seen and os.path.exists(os.path.join(ROOT, "guides", g[0], "index.html")):
            out.append(g)
            seen.add(g[0])
    return out[:3]


def fix(path, folder):
    src = open(path, encoding="utf-8").read()
    s = src
    wk = week_of(folder)
    m, new = re.search(r"<title>(.*?)</title>", s, re.S), None
    if m and MARK not in m.group(1):
        name = re.sub(r"\s*[—|-]\s*Haps Club\s*$", "", m.group(1).strip())
        new = f"{name}: {MARK} {wk}"
        if len(html.unescape(new)) > 65:                     # long subject: keep it, shorter suffix
            new = f"{name}, LA {wk}" if len(html.unescape(name)) + len(wk) + 5 <= 65 else f"{name} — Haps Club"
        if new == m.group(1).strip():
            new = None
    if m and MARK not in m.group(1) and new:
        s = s.replace(m.group(0), f"<title>{new}</title>", 1)
        for prop in ('property="og:title"', 'name="twitter:title"'):
            s = re.sub(rf'(<meta {prop} content=")[^"]*(")', lambda x: x.group(1) + new + x.group(2), s, count=1)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    if d and len(html.unescape(d.group(1))) < 110 and "Things to do in Los Angeles" not in d.group(1):
        old = d.group(1)
        new = (old.rstrip() + (" " if old.rstrip().endswith((".", "?")) else ". ") +
               f"Things to do in Los Angeles, week of {wk}.").strip()
        if len(html.unescape(new)) > 160:
            new = old
        for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            s = s.replace(f'<meta {attr} content="{old}"', f'<meta {attr} content="{new}"', 1)
    if 'data-rel="guides"' not in s and "</main>" in s:
        body = re.sub(r"<[^>]+>", " ", s[s.find("<main"):s.find("</main>")])
        links = " &middot; ".join(f'<a href="/guides/{slug}/">{txt}</a>' for slug, txt, *_ in related(html.unescape(body), int(folder[5:7])))
        if links:
            s = s.replace("</main>", f'  <p class="morelinks" data-rel="guides">Related guides: {links}</p>\n</main>', 1)
    if s != src:
        open(path, "w", encoding="utf-8").write(s)
        return True
    return False


def main():
    n = 0
    for f in sorted(os.listdir(ARCH)):
        p = os.path.join(ARCH, f, "index.html")
        if re.match(r"\d{4}-\d{2}-\d{2}-", f) and os.path.exists(p):
            n += fix(p, f)
    print(f"archive seo: {n} issue page(s) updated")


if __name__ == "__main__":
    main()
