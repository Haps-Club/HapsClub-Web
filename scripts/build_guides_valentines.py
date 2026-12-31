#!/usr/bin/env python3
"""build_guides_valentines.py — Valentine's 2027 guide. Evergreen venue details checked 2026-11-23
(date-ideas guide); 2027 events read on official pages 2026-12-30."""
import datetime, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_guides import (head, ghero, facts, jump, intro, sec, place, placelist, oneline,
                          live_block, morelinks, breadcrumb, webpage, ld, w, FOOT)
import build_guides_best as _bgb

SITE = "https://haps.club"
SLUG = "valentines-day-los-angeles"
PUB = "2026-12-30"
CHECKED = "30 December 2026"

ROWS = [
 ("dated", "Requiem at Walt Disney Concert Hall", "February 11–14 · Salonen conducts Mozart and Ligeti · from $78 · check the time for your date.", "ticket",
  "https://www.laphil.com/events/requiem-esa-pekka-salonen-conducts-mozart-and-ligeti", [("Downtown", "cat")]),
 ("dated", "Griffith Star Party", "Saturday, February 13 · 2pm to 9:45pm · free telescopes and a long view of the city.", "park",
  "https://griffithobservatory.lacity.gov/event/public-star-party-february-2027/", [("Free", "free")]),
 ("out", "Catalina Jazz Club", "6725 Sunset Blvd · dinner and a jazz set at the same table · buy a ticket, then order dinner at your table.", "ticket",
  "https://www.catalinajazzclub.com", [("Dinner and a show", "cat")]),
 ("out", "Largo at the Coronet", "366 N La Cienega Blvd · comedy and music with no phones · most shows $40.", "ticket",
  "https://largo-la.com/ticket-info/", [("From $40", "cat")]),
 ("out", "Good Dirt, Del Rey", "A two-hour pottery wheel class for six people at most · $85 a person.", "museum",
  "https://www.gooddirtla.com/classes", [("Westside", "cat")]),
 ("out", "New Beverly Cinema", "Film prints only, usually as a double feature.", "ticket",
  "https://thenewbev.com/", [("Film", "cat")]),
 ("free", "The Hammer Museum", "Free, no reservation · open Sundays 11am to 6pm.", "museum",
  "https://hammer.ucla.edu/visit", [("Free", "free")]),
 ("free", "Getty Center, Brentwood", "Free with a timed reservation · parking is extra · the garden at sunset.", "museum",
  "https://www.getty.edu/visit/center/plan/hours.html", [("Free", "free")]),
 ("free", "Melrose Trading Post, Fairfax", "Every Sunday, so it falls on Valentine’s Day · 10am to 5pm at Fairfax High.", "walk",
  "https://melrosetradingpost.org", [("Sunday", "cat")]),
]

def build():
    url = f"{SITE}/guides/{SLUG}/"
    title = "Valentine’s Day in Los Angeles 2027: What to Book"
    desc = ("Valentine’s Day 2027 in Los Angeles falls on Super Bowl Sunday. Where to go instead, what to book early, "
            "and free plans for two.")
    today = datetime.date.today().isoformat()
    nodes = [webpage(title, url, desc, PUB, today), breadcrumb("Valentine’s Day", url),
             {"@type": "ItemList", "name": "Valentine’s Day in Los Angeles", "url": url, "numberOfItems": len(ROWS),
              "itemListElement": [{"@type": "ListItem", "position": i, "name": x[1], "url": x[4]} for i, x in enumerate(ROWS, 1)]}]
    rows = lambda g: [place(n, d, c, u, t) for (gg, n, d, c, u, t) in ROWS if gg == g]
    b = head(title, desc, url, ld(nodes))
    b += ghero("Los Angeles &middot; Sunday, February 14, 2027", "Valentine’s Day in LA, <em>on Super Bowl Sunday</em>",
               "Book early, stay away from Inglewood, and consider going out on Saturday.")
    b += facts([("Valentine’s Day", "Sun Feb 14"), ("Also that day", "Super Bowl LXI"),
                ("Free", "Star party, Feb 13"), ("Events checked", CHECKED)])
    b += jump([("Dated", "dated", "clock"), ("Book a night", "out", "ticket"), ("Free", "free", "walk"),
               ("This week", "this-week", "ticket")])
    b += intro(["This year Valentine’s Day shares its Sunday with the Super Bowl at SoFi Stadium in Inglewood, and Monday is Presidents’ Day. Expect full restaurants and heavy traffic around the stadium.",
                "The easy fix is to celebrate on Saturday the 13th. If you want Sunday, pick something away from the game and book it now."])
    b += sec("Dated", "On the calendar for that weekend.",
             ["Two things confirmed so far. More venues announce in January and we will add them as they do."], "dated")
    b += placelist(rows("dated"))
    b += sec("Book a night", "Good any week, better booked early.",
             ["These are not Valentine’s specials. Check each venue’s calendar for the 13th and 14th. For a shared table, see our <a href=\"/guides/supper-clubs-los-angeles/\">supper clubs guide</a>."], "out")
    b += placelist(rows("out"))
    b += sec("Free", "Plans that cost nothing.",
             ["The Venice canals at dusk and the lawn at Griffith Observatory also cost nothing and need no booking."], "free")
    b += placelist(rows("free"))
    b += oneline("If you only do one thing",
        "The star party at Griffith Observatory on Saturday the 13th, then dinner in Los Feliz.")
    b += live_block("tags:date", "", 4, "Out this week",
        "Refreshed every day from the same list that runs on the homepage.", "Out this week", cat="ticket")
    b += morelinks([("Date ideas →", "/guides/date-ideas-los-angeles/"),
                    ("Supper clubs →", "/guides/supper-clubs-los-angeles/"), ("All guides →", "/guides/")])
    b += FOOT
    w(f"guides/{SLUG}/index.html", b)

def register():
    _bgb.NEW_GUIDES = [(f"/guides/{SLUG}/", "ticket", "February 14, 2027 · checked on official sites",
        "Valentine’s Day in Los Angeles", "Super Bowl Sunday workarounds, the Disney Hall Requiem, a free star party and plans for two.",
        "weekly", "0.8")]
    _bgb.register()

if __name__ == "__main__":
    build(); register()
