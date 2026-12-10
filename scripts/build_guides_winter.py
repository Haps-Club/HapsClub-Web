#!/usr/bin/env python3
"""
build_guides_winter.py — winter guides added 2026-12-10.

    python3 scripts/build_guides_winter.py   # writes the pages and registers them
    python3 scripts/sweep.py                 # live event blocks, FAQ, feeds, checks

  /guides/whale-watching-los-angeles/            gray whale season: boats, shore spots, festival
  /guides/rainy-day-things-to-do-los-angeles/    indoor plans for a wet LA day

Every price, time and date below was read on the operator's or venue's own page on the CHECKED
date, at the URL next to it. Blank prices mean the venue does not publish one. Re-check monthly
in season and bump CHECKED_*. Separate file on purpose (see build_guides_best.py).
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_guides import (head, ghero, facts, jump, intro, sec, place, placelist, oneline, table,
                          live_block, morelinks, breadcrumb, webpage, ld, w, FOOT)
import build_guides_best as _bgb

SITE = "https://haps.club"
PUB = "2026-12-10"
CHECKED_WHALES = "10 December 2026"
CHECKED_RAINY = "10 December 2026"
TODAY = datetime.date.today().isoformat()


def a(href, text):
    return f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'


# ============================== WHALE WATCHING ==============================
# (group, name, detail, cat, url, tags)
WHALES = [
 ("boat", "Harbor Breeze, Long Beach",
  "Rainbow Harbor, 100 Aquarium Way, Dock 2 · 2.5 hours · daily morning and afternoon sailings · "
  "adults $45 weekdays, $50 weekends · December weekend 9am sailings $35 for the first 30 booked · "
  "sightings not guaranteed, sales final.",
  "beach", "https://2seewhales.com/tours/long-beach-whale-watching-and-dolphin/", [("From $35", "cat")]),
 ("boat", "Harbor Breeze, San Pedro",
  "Sails from San Pedro · 2 to 2.5 hours · weekends 12:30pm and 3pm · from $45 · "
  "check the boarding dock on your ticket, the operator lists two San Pedro addresses.",
  "beach", "https://2seewhales.com/tours/los-angeles-whale-watching/", [("Weekends", "cat")]),
 ("boat", "Redondo Beach Whale Watch",
  "King Harbor, 140 International Boardwalk · 2.5 hours on the El Rey · 10am and 1pm, Thursday to Sunday "
  "on the December schedule · $46.58 online, $10.35 more at the counter.",
  "beach", "https://www.redondobeachwhalewatch.com/", [("South Bay", "cat")]),
 ("boat", "Marina del Rey Sportfishing",
  "Dock 52, 13759 Fiji Way · a whale and nature cruise in Santa Monica Bay · $50 adult · "
  "times and trip length are on its booking calendar.",
  "beach", "https://mdrsf.com/nature-cruise/", [("Westside", "cat")]),
 ("drive", "Davey's Locker, Newport Beach",
  "About an hour south · 2 to 2.5 hours · November to February at 9am, noon and 2:30pm daily · "
  "adults $41 weekdays, $45 weekends.",
  "beach", "https://daveyslocker.com/whale-watching/", [("Cheapest", "cat")]),
 ("drive", "Dana Wharf, Dana Point",
  "2 hours · from $55.12 · if the captain calls it a no-show, you get a Whale Check for a free trip "
  "that never expires.",
  "beach", "https://danawharf.com/whale-watching/", [("Rain check", "cat")]),
 ("drive", "Capt. Dave's, Dana Point",
  "24440 Dana Point Harbor Drive · smaller boats, 2.5 hours (or 2 on the Zodiac) · from $86.92 · "
  "if no whales show, another trip within the year at no charge.",
  "beach", "https://dolphinsafari.com", [("Small boat", "cat")]),
 ("shore", "Point Vicente Interpretive Center, Rancho Palos Verdes",
  "Clifftop patio and small museum · daily 10am–5pm · free · volunteers from the ACS-LA Gray Whale "
  "Census count from the patio every day from December 1 to late May.",
  "walk", "https://www.rpvca.gov/1204/Visit-PVIC", [("Free", "free")]),
 ("shore", "Point Dume, Malibu",
  "The headland above Westward Beach · sunrise to sunset · free two-hour parking at the top is limited, "
  "and the lower lot has had no road access since August 28.",
  "walk", "https://www.parks.ca.gov/?page_id=623", [("Free", "free")]),
]


def build_whales():
    slug = "whale-watching-los-angeles"
    url = f"{SITE}/guides/{slug}/"
    title = "Whale Watching in Los Angeles: Boats, Prices, Free Spots"
    desc = ("Gray whale season in Los Angeles, December to April: boats from Long Beach, San Pedro, "
            "Redondo and Marina del Rey, prices checked, and two free spots on shore.")
    fest = {"@type": "Event", "name": "Festival of Whales", "url": "https://festivalofwhales.com",
            "startDate": "2027-03-05", "endDate": "2027-03-07",
            "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
            "eventStatus": "https://schema.org/EventScheduled",
            "location": {"@type": "Place", "name": "Dana Point Harbor",
                         "address": {"@type": "PostalAddress", "addressLocality": "Dana Point",
                                     "addressRegion": "CA", "addressCountry": "US"}}}
    nodes = [webpage(title, url, desc, PUB, TODAY), breadcrumb("Whale watching", url),
             {"@type": "ItemList", "name": "Whale watching from Los Angeles", "url": url,
              "numberOfItems": len(WHALES), "itemListOrder": "https://schema.org/ItemListUnordered",
              "itemListElement": [{"@type": "ListItem", "position": i, "name": x[1], "url": x[4]}
                                  for i, x in enumerate(WHALES, 1)]}, fest]
    rows = lambda g: [place(n, d, c, u, t) for (gg, n, d, c, u, t) in WHALES if gg == g]
    b = head(title, desc, url, ld(nodes))
    b += ghero("Los Angeles &middot; December to April", "Whale watching in LA, <em>by boat or from a cliff</em>",
               "Four boats that leave from LA County, three worth the drive south, and two places to watch for free.")
    b += facts([("Season", "December to April"), ("From LA, cheapest", "$35, Long Beach"),
                ("Free", "Point Vicente"), ("Checked", CHECKED_WHALES)])
    b += jump([("Boats from LA", "boats", "beach"), ("Worth the drive", "drive", "map"),
               ("From shore", "shore", "walk"), ("At a glance", "glance", "clock"),
               ("This week", "this-week", "ticket")])
    b += intro(["Every winter the gray whales swim south past Los Angeles to the lagoons in Baja, and in March and April they come back north with their calves. The boats run from December, and the operators and the parks give the season as December through April, with Palos Verdes counting into May.",
                "Every price and time here was read on the operator's own page. None of the LA boats promise a whale. The two in Dana Point do, which is part of why people drive."])
    b += sec("Boats from LA", "Four that leave from LA County.",
             ["<b>Harbor Breeze</b> out of Long Beach is the easy pick: sailings every day, and the first thirty seats on December weekend mornings go for $35. <b>Redondo Beach Whale Watch</b> runs a smaller schedule, Thursday to Sunday this month, and it costs less if you book online.",
              "From the Westside, <b>Marina del Rey Sportfishing</b> runs a nature cruise into Santa Monica Bay, so you skip the freeway. It is colder on the water than on shore, so bring a layer."],
             "boats")
    b += placelist(rows("boat"))
    b += sec("Worth the drive", "Newport and Dana Point, about an hour south.",
             ["In Dana Point, <b>Dana Wharf</b> and <b>Capt. Dave's</b> both give you another trip if no whales show. <b>Davey's Locker</b> in Newport is the cheapest boat on this page and sails three times a day all winter.",
              "The <b>Festival of Whales</b> takes over Dana Point Harbor on March 5–7, 2027. The schedule and tickets are not posted yet. " + a("https://festivalofwhales.com", "Festival site") + "."],
             "drive")
    b += placelist(rows("drive"))
    b += sec("From shore", "Free, and no boat.",
             ["<b>Point Vicente</b> in Rancho Palos Verdes is the best place in the county to watch from land. Volunteers count whales from the patio every day of the season, so ask them what they have seen that morning. Go on a clear, calm day and bring binoculars.",
              "<b>Point Dume</b> in Malibu is the Westside option: a short walk up the headland and a long view of the bay. Parking at the top is free for two hours and there is not much of it."],
             "shore")
    b += placelist(rows("shore"))
    b += sec("At a glance", "Price and when, side by side.", [], "glance")
    b += table(["Where", "From", "When"], [
        ["Harbor Breeze, Long Beach", "$35–$50", "Daily"],
        ["Harbor Breeze, San Pedro", "$45", "Weekends"],
        ["Redondo Beach Whale Watch", "$46.58 online", "Thu–Sun, 10am and 1pm"],
        ["Marina del Rey Sportfishing", "$50", "See calendar"],
        ["Davey's Locker, Newport", "$41–$45", "Daily, 9am, noon, 2:30pm"],
        ["Dana Wharf, Dana Point", "$55.12", "See calendar"],
        ["Point Vicente, Point Dume", "Free", "Daylight"]])
    b += oneline("If you only do one thing",
        "A weekday morning boat out of Long Beach, then lunch in Belmont Shore. If you would rather not get on a boat, Point Vicente on a clear afternoon, then the sunset from the same cliff.")
    b += sec("What we could not verify", "Left off on purpose.",
             ["A few Redondo and San Pedro operators no longer list public whale trips, or their sites have gone, so they are not here. Point Vicente's Whale of a Day has no 2027 date yet. Marina del Rey Sportfishing does not publish its trip length.",
              "If you go out and see something, <a href=\"/about#tip\">tell us</a>."])
    b += live_block("tags:outdoors", "", 4, "Out this week",
        "Refreshed every day from the same list that runs on the homepage.", "Out this week", cat="park")
    b += morelinks([("Hikes, open and closed →", "/guides/fall-hikes-los-angeles/"),
                    ("Date ideas →", "/guides/date-ideas-los-angeles/"),
                    ("Rainy day plans →", "/guides/rainy-day-things-to-do-los-angeles/"),
                    ("All guides →", "/guides/")])
    b += FOOT
    w(f"guides/{slug}/index.html", b)


# ============================== RAINY DAY ==============================
RAINY = [
 ("museum", "LACMA, Miracle Mile",
  "Mon, Tue, Thu 11am–6pm, Fri to 8pm, Sat–Sun 10am–7pm, closed Wednesday · $25 LA County residents, $30 otherwise · "
  "free to everyone on the second Tuesday, and to county residents on weekdays after 3pm.",
  "museum", "https://www.lacma.org/tickets", [("Free after 3pm", "free")]),
 ("museum", "The Broad, Downtown",
  "Free · book a timed ticket ahead, walk-ups accepted · Tue, Wed, Fri 11am–5pm, Thu to 8pm, Sat–Sun 10am–6pm · "
  "the Infinity Mirror Room needs its own reservation.",
  "museum", "https://www.thebroad.org/visit", [("Free", "free")]),
 ("museum", "Getty Center, Brentwood",
  "Free with a timed reservation, parking extra · Tue–Fri and Sun 10am–6:30pm, Saturday to 9pm · "
  "the Mexican photography show closes January 3.",
  "museum", "https://www.getty.edu/visit/center/", [("Free", "free")]),
 ("museum", "Hammer Museum, Westwood",
  "Free, no reservation · Tue–Sun 11am–6pm · garage $9 flat on weekends and weekday evenings after 5pm.",
  "museum", "https://hammer.ucla.edu/visit", [("Free", "free")]),
 ("film", "Academy Museum, Miracle Mile",
  "Wed–Mon 10am–6pm · $25, $18 after 4:30pm · screenings in its own theaters need no museum ticket, "
  "$10, or $5 before 4pm.",
  "ticket", "https://www.academymuseum.org/en/visit", [("$5 matinees", "cat")]),
 ("film", "New Beverly Cinema, Beverly Grove",
  "7165 Beverly Blvd · film prints only, mostly nightly double features · phones off: one warning, then you leave.",
  "ticket", "https://thenewbev.com/about/", [("Double features", "cat")]),
 ("film", "American Cinematheque",
  "The Egyptian in Hollywood, the Aero in Santa Monica and the Los Feliz 3 · repertory programs every night · "
  "online booking fee $1.75–$2.50.",
  "ticket", "https://www.americancinematheque.com/about/theatres/", [("Three theaters", "cat")]),
 ("film", "Vidiots, Eagle Rock",
  "4884 Eagle Rock Blvd · a nonprofit cinema with a video store of about 60,000 titles · "
  "some shows sell tickets only at the box office, 45 minutes before.",
  "ticket", "https://vidiotsfoundation.org", [("Eastside", "cat")]),
 ("books", "The Last Bookstore, Downtown",
  "5th and Spring, a block from Pershing Square station · daily 11am–8pm · new and used, and you can lose an afternoon upstairs.",
  "shop", "https://www.lastbookstorela.com/contact", [("Free to browse", "free")]),
 ("food", "Grand Central Market, Downtown",
  "317 S Broadway, garage at 308 S Hill St · daily 8am–9pm, vendor hours vary · covered, so the rain stays outside.",
  "food", "https://www.grandcentralmarket.com", [("Covered", "cat")]),
 ("food", "Steep LA, Chinatown",
  "970 N Broadway · Chinese and Taiwanese teas, served properly, and a small shop of local makers · closed Mondays; "
  "check its site for the day's hours.",
  "coffee", "https://www.steepla.com", [("Tea", "cat")]),
 ("food", "Hipcooks West LA",
  "Hands-on cooking classes for any level, from knife skills to Thai and Spanish menus · every class ends at one "
  "table eating what you made · fine to come alone.",
  "food", "https://www.hipcooks.com/WestLA/classes", [("Go solo", "cat")]),
 ("play", "Highland Park Bowl",
  "5621 N Figueroa St · bowling lanes and a bar · Mon–Thu 5pm–midnight, Fri 5pm–2am, Sat noon–2am, "
  "Sun noon–midnight · 21 and over after 8pm.",
  "drink", "https://www.highlandparkbowl.com", [("Group night", "cat")]),
 ("play", "Sender One LAX, Westchester",
  "11220 Hindry Ave · climbing gym with intro classes every day, rentals included · weekdays 6am–11pm, weekends 8am–8pm.",
  "park", "https://www.senderoneclimbing.com/lax/", [("Try a class", "cat")]),
 ("unwind", "Wi Spa, Koreatown",
  "2700 Wilshire Blvd · open 24 hours · hot and cold baths, salt and clay saunas and a rooftop terrace · "
  "massages and scrubs extra.",
  "clock", "https://wispausa.com", [("Open all night", "cat")]),
]


def build_rainy():
    slug = "rainy-day-things-to-do-los-angeles"
    url = f"{SITE}/guides/{slug}/"
    title = "Rainy Day Things to Do in Los Angeles, Indoors and Worth It"
    desc = ("What to do in Los Angeles when it rains: free museums, repertory cinemas, a covered market, "
            "bowling, climbing, a cooking class and a 24-hour Korean spa, checked.")
    nodes = [webpage(title, url, desc, PUB, TODAY), breadcrumb("Rainy day", url),
             {"@type": "ItemList", "name": "Rainy day things to do in Los Angeles", "url": url,
              "numberOfItems": len(RAINY), "itemListOrder": "https://schema.org/ItemListUnordered",
              "itemListElement": [{"@type": "ListItem", "position": i, "name": x[1], "url": x[4]}
                                  for i, x in enumerate(RAINY, 1)]}]
    rows = lambda gs: [place(n, d, c, u, t) for (gg, n, d, c, u, t) in RAINY if gg in gs]
    b = head(title, desc, url, ld(nodes))
    b += ghero("Los Angeles &middot; when it rains", "Rainy day things to do in LA, <em>indoors and worth it</em>",
               "Fifteen places for a wet day, most of them better in the rain than out of it.")
    b += facts([("Free", "The Broad, Getty, Hammer"), ("Best film", "New Beverly"),
                ("Open all night", "Wi Spa"), ("Checked", CHECKED_RAINY)])
    b += jump([("Museums", "museums", "museum"), ("Films", "films", "ticket"),
               ("Books, food, tea", "food", "food"), ("Do something", "do", "park"),
               ("This week", "this-week", "ticket")])
    b += intro(["It does not rain much here, so when it does the city goes a little quiet, the freeways get worse and most people stay in. That makes a rainy day the best time to go to the places that are crowded the rest of the year.",
                "Hours, prices and free days were read on each venue's own site. Where a place does not publish a price, we have not guessed one."])
    b += sec("Museums", "Three of the four are free.",
             ["<b>The Broad</b>, the <b>Getty</b> and the <b>Hammer</b> charge nothing to get in. The Getty is the one to save for a storm: the clouds come in low over the hills and the galleries stay calm. It is open until 9 on Saturdays.",
              "<b>LACMA</b> is free for everyone on the second Tuesday of the month and for county residents on weekday afternoons after three. It is closed on Wednesdays, which catches people out."],
             "museums")
    b += placelist(rows({"museum"}))
    b += sec("Films", "A double feature is the right answer to rain.",
             ["The <b>New Beverly</b> shows film prints only, two to a night, and the crowd is there to watch. The <b>Academy Museum</b> runs $5 screenings before four, which may be the best deal in the city. The <b>American Cinematheque</b> has three theaters across town, so one is near you, and <b>Vidiots</b> in Eagle Rock is a cinema with a video store attached."],
             "films")
    b += placelist(rows({"film"}))
    b += sec("Books, food, tea", "Somewhere to sit for a while.",
             ["Spend an hour upstairs at <b>The Last Bookstore</b>, eat at <b>Grand Central Market</b> a few blocks away, then take the train home. In Chinatown, <b>Steep</b> pours tea properly and nobody hurries you. A <b>Hipcooks</b> class is three hours at one table with people you have not met, which is a good way to spend a wet evening."],
             "food")
    b += placelist(rows({"books", "food"}))
    b += sec("Do something", "For when sitting still is the problem.",
             ["<b>Highland Park Bowl</b> is a bowling alley with a bar, and it works for six people as well as two. <b>Sender One</b> near LAX runs intro climbing classes every day with shoes included. <b>Wi Spa</b> in Koreatown is open around the clock: hot pools, saunas, a nap, and the rain on the roof terrace."],
             "do")
    b += placelist(rows({"play", "unwind"}))
    b += oneline("If you only do one thing",
        "A $5 afternoon screening at the Academy Museum, the galleries until six, then dinner on Fairfax. You barely go outside.")
    b += live_block("tags:culture", "", 4, "Indoors this week",
        "Refreshed every day from the same list that runs on the homepage.", "On this week", cat="museum")
    b += morelinks([("Best museums, by mood →", "/guides/best-museums-los-angeles/"),
                    ("Free museum days →", "/guides/free-museum-days-los-angeles/"),
                    ("Date ideas →", "/guides/date-ideas-los-angeles/"),
                    ("All guides →", "/guides/")])
    b += FOOT
    w(f"guides/{slug}/index.html", b)


NEW_GUIDES = [
 ("/guides/whale-watching-los-angeles/", "beach", "December to April · checked on each operator's site", "Whale Watching in Los Angeles",
  "Gray whale season: boats from Long Beach, San Pedro, Redondo and Marina del Rey, the two Dana Point boats that promise a whale, and two free cliffs.",
  "monthly", "0.8"),
 ("/guides/rainy-day-things-to-do-los-angeles/", "museum", "Citywide · indoors", "Rainy Day Things to Do in Los Angeles",
  "Free museums, film prints and $5 matinees, a covered market, a tea room, bowling, climbing and a 24-hour spa.",
  "monthly", "0.7"),
]


def register():
    _bgb.NEW_GUIDES = NEW_GUIDES
    _bgb.register()


def crosslink():
    adds = {"guides/date-ideas-los-angeles/index.html": [("Rainy day plans →", "/guides/rainy-day-things-to-do-los-angeles/"),
                                                        ("Whale watching →", "/guides/whale-watching-los-angeles/")],
            "guides/best-museums-los-angeles/index.html": [("Rainy day plans →", "/guides/rainy-day-things-to-do-los-angeles/")],
            "guides/fall-hikes-los-angeles/index.html": [("Whale watching →", "/guides/whale-watching-los-angeles/")],
            "guides/free-things-to-do-in-la-this-weekend/index.html": [("Rainy day plans →", "/guides/rainy-day-things-to-do-los-angeles/")]}
    for path, links in adds.items():
        if not os.path.exists(os.path.join(_bgb.ROOT, path)):
            continue
        s = _bgb._read(path)
        add = "".join(f'  <a href="{h}">{t}</a>\n' for t, h in links if f'href="{h}"' not in s)
        if add:
            import re
            s = re.sub(r'(<div class="morelinks">\n(?:  <a [^\n]*\n)+)', lambda m: m.group(1) + add, s, count=1)
            _bgb._write(path, s)


if __name__ == "__main__":
    build_whales()
    build_rainy()
    register()
    crosslink()
    print("built whale-watching and rainy-day guides; registered in index, sitemap, llms.txt")
