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
            "bowling, climbing, a cooking class and a 24-hour spa.")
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


# ============================== JANUARY ==============================
CHECKED_JANUARY = "21 December 2026"
# (group, name, detail, cat, url, tags, schema (start, end, place, locality, free) or None)
JANUARY = [
 ("start", "Rose Parade, Pasadena",
  "Fri Jan 1 · 8–10am down Colorado Blvd from Orange Grove · curbside spots open from noon on Dec 31 · "
  "grandstand seats sold separately · FloatFest, the floats up close, Jan 1–3 with its own ticket.",
  "walk", "https://tournamentofroses.com/rose-parade/", [("Free at the curb", "free")],
  ("2027-01-01T08:00", "2027-01-01T10:00", "Colorado Boulevard", "Pasadena", True)),
 ("start", "Christmas Carol Goes Wrong, Ahmanson Theatre",
  "Downtown · through Jan 10 · the company behind The Play That Goes Wrong does Dickens, badly, on purpose · "
  "2 hours 20 minutes · from $37.95 all-in.",
  "ticket", "https://www.centertheatregroup.org/shows-tickets/ahmanson/2026-27/christmas-carol-goes-wrong/", [("Last chance", "cat")],
  ("2026-12-12", "2027-01-10", "Ahmanson Theatre", "Los Angeles", False)),
 ("art", "LA Art Show, Convention Center",
  "Jan 6–10 · opening night Wed 6–10pm, then Thu–Sun noon–7pm · galleries and museums from around the world, "
  "painting to performance · tickets on the show's site.",
  "art", "https://www.laconventioncenter.com/events/detail/la-art-show-2027", [("Opening night Jan 6", "cat")],
  ("2027-01-06", "2027-01-10", "Los Angeles Convention Center", "Los Angeles", False)),
 ("art", "“This Land Is …” at The Huntington",
  "San Marino · closes Mon Jan 11 · early printings of the Declaration of Independence next to Woody Guthrie's guitar, "
  "with maps and art about land and belonging · Huntington admission.",
  "museum", "https://www.huntington.org/exhibitions/this-land-is", [("Closes Jan 11", "cat")], None),
 ("art", "The Brockman Gallery at LACMA",
  "Closes Sun Jan 24 · the Leimert Park gallery that gave David Hammons, Suzanne Jackson and Carrie Mae Weems "
  "early shows · more than 60 works · LACMA admission.",
  "museum", "https://www.lacma.org/art/exhibition/brockman-gallery-los-angeles-1967-1990", [("Closes Jan 24", "cat")], None),
 ("art", "Japanese American National Museum reopens",
  "Little Tokyo · from Sat Jan 23 · the renovated Pavilion opens with a new core exhibition and Pictures of Belonging · "
  "Tue–Sun 11am–5pm · $20.",
  "museum", "https://www.janm.org/visit/renovation-information", [("Reopens Jan 23", "cat")],
  ("2027-01-23", "2027-01-23", "Japanese American National Museum", "Los Angeles", False)),
 ("art", "Joseph Wright of Derby at the Getty",
  "Through Mar 14 · candlelit paintings of science and industry · free with a timed reservation · open to 9pm Saturdays · "
  "the Getty Center closes for renovation on March 15, until spring 2028.",
  "museum", "https://www.getty.edu/exhibitions/wright-of-derby", [("Free", "free")], None),
 ("art", "Huguette Caland at the Hammer",
  "Westwood · through Feb 28 · a retrospective of the Lebanese-born painter · free · Tue–Sun 11am–6pm.",
  "museum", "https://hammer.ucla.edu/exhibitions/on-view", [("Free", "free")], None),
 ("art", "Space Shuttle Endeavour, California Science Center",
  "Exposition Park · daily 10am–5pm · the shuttle now stands upright in its new gallery · free, with a timed "
  "reservation ($4 booking fee).",
  "museum", "https://californiasciencecenter.org/visit/get-reservations-tickets", [("Free", "free")], None),
 ("music", "Mitsuko Uchida and Esa-Pekka Salonen, Disney Hall",
  "Jan 21–24 · Ravel's Piano Concerto in G, the Symphonie fantastique and a new Salonen piece · "
  "Thu 8pm, Fri 11am, Sat 8pm, Sun 2pm · from $84 · free talk at 7pm Thursday.",
  "music", "https://www.laphil.com/events/instances/j88819eh/2027-01-21/mitsuko-uchida-and-esa-pekka-salonen", [("From $84", "cat")],
  ("2027-01-21", "2027-01-24", "Walt Disney Concert Hall", "Los Angeles", False)),
 ("music", "KODO, Disney Hall",
  "Wed Jan 27, 8pm · the Japanese taiko ensemble, one night only · from $67.",
  "music", "https://www.laphil.com/events/instances/0ytbbwge/2027-01-27/kodo-2", [("One night", "cat")],
  ("2027-01-27T20:00", "2027-01-27T22:00", "Walt Disney Concert Hall", "Los Angeles", False)),
 ("music", "Liberation, Geffen Playhouse",
  "Westwood · Jan 27–Feb 28 · Bess Wohl's play about a 1970 consciousness-raising group, directed by Whitney White as on Broadway.",
  "ticket", "https://www.geffenplayhouse.org/shows/liberation/", [("Opens Jan 27", "cat")],
  ("2027-01-27", "2027-02-28", "Geffen Playhouse", "Los Angeles", False)),
 ("out", "MLK Day Volunteer Festival, the Coliseum",
  "Mon Jan 18, noon–4pm · L.A. Works fills the Coliseum with service projects · free, registration required.",
  "park", "https://www.laworks.com/mlk", [("Free", "free")],
  ("2027-01-18T12:00", "2027-01-18T16:00", "Los Angeles Memorial Coliseum", "Los Angeles", True)),
 ("out", "dineLA Restaurant Week",
  "Fri Jan 15 to Fri Jan 29 · restaurants across Los Angeles County post their own set menus · lunch and dinner price "
  "tiers run from $15 to $65 and above · browse and book on the Discover Los Angeles page.",
  "food", "https://www.discoverlosangeles.com/dinela", [("Jan 15–29", "cat")],
  ("2027-01-15", "2027-01-29", "Restaurants across Los Angeles County", "Los Angeles", False)),
 ("out", "Silver Lake Track Club, Tuesdays at 7pm",
  "From the Red Lion Tavern · three easy miles round the reservoir, then the patio · free, no sign-up.",
  "walk", "https://www.silverlaketrackclub.com/run-schedule", [("Free", "free")], None),
 ("out", "Gray whales from Point Vicente",
  "Rancho Palos Verdes · daily 10am–5pm · the migration passes all month and census volunteers count from the patio.",
  "beach", "https://www.rpvca.gov/1204/Visit-PVIC", [("Free", "free")], None),
 ("out", "Hollywood Farmers' Market",
  "Sundays 8am–1pm at Ivar and Selma · more than 150 farmers and food stands, rain or shine.",
  "food", "https://foodaccessla.org/hollywood", [("Sundays", "cat")], None),
]


def event_node(name, url, start, end, place_name, locality, free=False):
    n = {"@type": "Event", "name": name, "url": url, "startDate": start, "endDate": end,
         "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
         "eventStatus": "https://schema.org/EventScheduled",
         "location": {"@type": "Place", "name": place_name,
                      "address": {"@type": "PostalAddress", "addressLocality": locality,
                                  "addressRegion": "CA", "addressCountry": "US"}}}
    if free:
        n["isAccessibleForFree"] = True
    return n


def build_january():
    slug = "things-to-do-los-angeles-january"
    url = f"{SITE}/guides/{slug}/"
    title = "Things to Do in Los Angeles in January 2027"
    desc = ("Things to do in Los Angeles in January 2027: the Rose Parade, LA Art Show, last weeks of big shows, "
            "Uchida at Disney Hall, the JANM reopening and free runs to start the year.")
    events = [event_node(n, u, *sc) for (g, n, d, c, u, t, sc) in JANUARY if sc]
    nodes = [webpage(title, url, desc, PUB, TODAY), breadcrumb("January in LA", url),
             {"@type": "ItemList", "name": "Things to do in Los Angeles in January 2027", "url": url,
              "numberOfItems": len(JANUARY), "itemListOrder": "https://schema.org/ItemListUnordered",
              "itemListElement": [{"@type": "ListItem", "position": i, "name": x[1], "url": x[4]}
                                  for i, x in enumerate(JANUARY, 1)]}] + events
    rows = lambda g: [place(n, d, c, u, t) for (gg, n, d, c, u, t, sc) in JANUARY if gg == g]
    b = head(title, desc, url, ld(nodes))
    b += ghero("Los Angeles &middot; January 2027", "Things to do in LA in January, <em>after the holidays</em>",
               "Seventeen worth leaving the house for, from the Rose Parade to a Tuesday night run.")
    b += facts([("Big week", "LA Art Show, Jan 6–10"), ("Closing soon", "Huntington, LACMA"),
                ("Free", "Getty, Hammer, Endeavour"), ("Checked", CHECKED_JANUARY)])
    b += jump([("The first week", "first", "clock"), ("Art", "art", "museum"),
               ("Music and stage", "stage", "music"), ("Out and about", "out", "walk"),
               ("This week", "this-week", "ticket")])
    b += intro(["January in Los Angeles gets written off as the quiet month, and it is, which is the point. The holiday crowds go home, the museums empty out, and the weather is often the best of the year between storms.",
                "Every date, time and price was read on the organiser's or venue's own page. Where a venue does not publish a price, we link to it instead of guessing."])
    b += sec("The first week", "New Year's Day, and the last of December's shows.",
             ["The <b>Rose Parade</b> is free if you are willing to claim a curb the afternoon before. The <b>Ahmanson</b>'s Christmas Carol Goes Wrong runs until January 10, and it is funnier after Christmas than before. For New Year's Eve itself, see the <a href=\"/guides/new-years-eve-los-angeles/\">New Year's Eve guide</a>."],
             "first")
    b += placelist(rows("start"))
    b += sec("Art", "One big fair, two closings, one reopening.",
             ["The <b>LA Art Show</b> fills the Convention Center for five days from January 6, and Wednesday's opening night is the one to go to. Two shows close this month and deserve the trip: the Huntington's <b>“This Land Is …”</b> on the 11th and LACMA's <b>Brockman Gallery</b> on the 24th.",
              "The <b>Japanese American National Museum</b> reopens in Little Tokyo on January 23 after its renovation. And the <b>Getty Center</b> closes for renovation on March 15 until spring 2028, so the Joseph Wright of Derby show is the last reason to go up the hill for a while. Go on a Saturday, when it is open until nine."],
             "art")
    b += placelist(rows("art"))
    b += sec("Music and stage", "Three nights worth booking now.",
             ["<b>Mitsuko Uchida</b> playing Ravel with Esa-Pekka Salonen conducting is the concert of the month. <b>KODO</b> is one Wednesday night of taiko at Disney Hall, and the Geffen opens <b>Liberation</b> the same week."],
             "stage")
    b += placelist(rows("music"))
    b += sec("Out and about", "Free, and good for a new year.",
             ["The <b>MLK Day Volunteer Festival</b> at the Coliseum is four hours of service projects with thousands of other people. <b>dineLA Restaurant Week</b> runs January 15 to 29, so pick a restaurant and book early. The <b>Silver Lake Track Club</b> Tuesday run is free and slow enough to talk, and the gray whales are passing <b>Point Vicente</b> all month. More ideas for starting the year around other people are in <a href=\"/guides/meet-people-los-angeles/\">how to meet people in LA</a>."],
             "out")
    b += placelist(rows("out"))
    b += oneline("If you only do one thing",
        "LA Art Show opening night on Wednesday, January 6, then dinner in Little Tokyo. Two weeks later, come back to the same neighbourhood for the JANM reopening.")
    b += sec("What we could not verify", "Left off on purpose.",
             ["The Kingdom Day Parade and Little Tokyo's New Year celebration had not posted January 2027 dates when we checked. We will add them when they do. Lunar New Year has <a href=\"/guides/lunar-new-year-los-angeles/\">its own guide</a>."])
    b += live_block("tags:culture", "", 4, "On this week",
        "Refreshed every day from the same list that runs on the homepage.", "On this week", cat="ticket")
    b += morelinks([("New Year's Eve →", "/guides/new-years-eve-los-angeles/"),
                    ("Whale watching →", "/guides/whale-watching-los-angeles/"),
                    ("Rainy day plans →", "/guides/rainy-day-things-to-do-los-angeles/"),
                    ("All guides →", "/guides/")])
    b += FOOT
    w(f"guides/{slug}/index.html", b)


# ============================== LUNAR NEW YEAR ==============================
CHECKED_LUNAR = "21 December 2026"
LUNAR = [
 ("dated", "Lunar New Year Festival at The Huntington",
  "San Marino · Sat Feb 6 and Sun Feb 7, 10am–5pm · lion dancers, a mask-changing artist, martial arts and music for the "
  "Year of the Goat · reservations required for everyone, released Jan 7 at 10am.",
  "museum", "https://www.huntington.org/event/lunar-new-year-festival", [("Book Jan 7", "cat")],
  ("2027-02-06T10:00", "2027-02-07T17:00", "The Huntington", "San Marino", False)),
 ("dated", "128th Golden Dragon Parade, Chinatown",
  "Sat Feb 13, 1–4pm · along Hill Street, Bernard Street and North Broadway · run by the Chinese Chamber of Commerce of Los Angeles.",
  "walk", "https://www.lachinesechamber.org/events", [("Feb 13", "cat")],
  ("2027-02-13T13:00", "2027-02-13T16:00", "Chinatown", "Los Angeles", False)),
 ("dated", "L.A. Chinatown Firecracker Run",
  "Chinatown Central Plaza, 943 N Broadway · Sat Feb 20 bike rides from 8am and a dog walk at 9am · Sun Feb 21 5K at 8am, "
  "10K at 8:40am · 5K $60, 10K $72 with fees, rising after Dec 12.",
  "walk", "https://runsignup.com/Race/CA/LosAngeles/LAChinatownFirecracker", [("Sign up early", "cat")],
  ("2027-02-20T08:00", "2027-02-21T11:00", "Chinatown Central Plaza", "Los Angeles", False)),
 ("dated", "Alhambra Lunar New Year Festival",
  "Main Street, Alhambra · Sat Feb 13, as stated on the festival's own site · times and the schedule are not posted yet, so check closer to the day.",
  "food", "https://alhambralunarnewyear.com/", [("San Gabriel Valley", "cat")], None),
 ("tba", "Monterey Park Lunar New Year Festival", "The city's street festival · 2027 dates not announced yet.",
  "food", "https://www.montereypark.ca.gov/", [("Dates to come", "cat")], None),
 ("tba", "Chinese American Museum", "425 N Los Angeles St, El Pueblo · open Tue–Sun 10am–3pm · 2027 Lunar New Year dates not announced yet.",
  "museum", "https://camla.org/", [("Dates to come", "cat")], None),
 ("tba", "USC Pacific Asia Museum", "Pasadena · has held a Lunar New Year festival in past years · 2027 dates not announced yet.",
  "museum", "https://pacificasiamuseum.usc.edu/", [("Dates to come", "cat")], None),
]


def build_lunar():
    slug = "lunar-new-year-los-angeles"
    url = f"{SITE}/guides/{slug}/"
    title = "Lunar New Year 2027 in Los Angeles: Parade and Festivals"
    desc = ("Lunar New Year 2027 in Los Angeles, the Year of the Goat: the Golden Dragon Parade on Feb 13, "
            "the Huntington festival, the Firecracker Run and the San Gabriel Valley.")
    events = [event_node(n, u, *sc) for (g, n, d, c, u, t, sc) in LUNAR if sc]
    nodes = [webpage(title, url, desc, PUB, TODAY), breadcrumb("Lunar New Year", url),
             {"@type": "ItemList", "name": "Lunar New Year in Los Angeles", "url": url,
              "numberOfItems": len(LUNAR), "itemListOrder": "https://schema.org/ItemListUnordered",
              "itemListElement": [{"@type": "ListItem", "position": i, "name": x[1], "url": x[4]}
                                  for i, x in enumerate(LUNAR, 1)]}] + events
    rows = lambda g: [place(n, d, c, u, t) for (gg, n, d, c, u, t, sc) in LUNAR if gg == g]
    b = head(title, desc, url, ld(nodes))
    b += ghero("Los Angeles &middot; February 2027", "Lunar New Year in LA, <em>the Year of the Goat</em>",
               "The new year falls on Saturday, February 6. The parade is a week later.")
    b += facts([("New Year's Day", "Sat Feb 6"), ("Golden Dragon Parade", "Sat Feb 13, 1pm"),
                ("Book ahead", "Huntington, from Jan 7"), ("Checked", CHECKED_LUNAR)])
    b += jump([("Dated", "dated", "clock"), ("Still to be announced", "tba", "map"),
               ("This week", "this-week", "ticket")])
    b += intro(["Lunar New Year in Los Angeles is spread over three weekends and two parts of the county. Chinatown has the parade and the run, the Huntington does a two-day festival, and the San Gabriel Valley, where most of the city's Chinese and Taiwanese restaurants are, has its own street festivals.",
                "Dates were read on each organiser's own page. Several have not announced 2027 yet; they are listed at the bottom and we will update them as they do."])
    b += sec("Dated", "The ones with a day you can put in the calendar.",
             ["The <b>Huntington</b> festival is the most polished and the one that sells out, so set a reminder for January 7 when reservations open. The <b>Golden Dragon Parade</b> is in its 128th year; get to North Broadway early and eat in Chinatown afterwards. The <b>Firecracker Run</b> the following weekend is a good excuse to see Chinatown at eight in the morning."],
             "dated")
    b += placelist(rows("dated"))
    b += sec("Still to be announced", "Worth watching for.",
             ["These usually run around the new year but have not posted 2027 dates yet."],
             "tba")
    b += placelist(rows("tba"))
    b += oneline("If you only do one thing",
        "The Golden Dragon Parade on Saturday, February 13, then a long dim sum lunch in Chinatown or a drive out to the San Gabriel Valley.")
    b += live_block("tags:culture", "", 4, "On this week",
        "Refreshed every day from the same list that runs on the homepage.", "On this week", cat="ticket")
    b += morelinks([("Things to do in January →", "/guides/things-to-do-los-angeles-january/"),
                    ("Date ideas →", "/guides/date-ideas-los-angeles/"),
                    ("All guides →", "/guides/")])
    b += FOOT
    w(f"guides/{slug}/index.html", b)


# ============================== SUPER BOWL WEEK ==============================
CHECKED_SUPERBOWL = "21 December 2026"
NFL_LINEUP = "https://www.nfl.com/news/nfl-unveils-official-lineup-of-super-bowl-lxi-events-across-los-angeles"
NFL_TICKETS = "https://media.nfl.com/news-and-releases/corporate-communications/tickets-now-available-for-super-bowl--experience-presented-by-je"
SUPERBOWL = [
 ("free", "ESPN Beach at the Santa Monica Pier",
  "Sun Feb 7 to Sat Feb 13 · ESPN and ABC broadcast from beachfront sets all week · a free activation on the pier with "
  "games and Disney and ESPN programming, plus beach activities, food and merchandise.",
  "beach", NFL_LINEUP, [("Free", "free")],
  ("2027-02-07", "2027-02-13", "Santa Monica Pier", "Santa Monica", True)),
 ("free", "Flag Football Game on YouTube, Venice Beach",
  "Fri Feb 12 · athletes, musicians and creators on a custom field by the ocean · a limited number of free tickets for "
  "people in LA, first come, first served · the NFL says details come closer to the game.",
  "walk", NFL_LINEUP, [("Free tickets, limited", "free")],
  ("2027-02-12", "2027-02-12", "Venice Beach", "Los Angeles", True)),
 ("free", "Host Committee Watch Party, Union Station",
  "Sun Feb 14 · open to the public, with food from Los Angeles restaurants, live entertainment and the game on screen · "
  "tickets go on sale in January, price not announced.",
  "food", NFL_LINEUP, [("Tickets in January", "cat")],
  ("2027-02-14", "2027-02-14", "Metro Union Station", "Los Angeles", False)),
 ("paid", "Super Bowl Opening Night, SoFi Stadium",
  "Mon Feb 8, 3pm · fans watch both teams' players and coaches take questions from reporters, with two sessions, one for "
  "each conference champion · $20 with no extra fees, free for kids 12 and under · on sale since Dec 15.",
  "ticket", NFL_TICKETS, [("$20", "cat")],
  ("2027-02-08T15:00", "2027-02-08T19:00", "SoFi Stadium", "Inglewood", False)),
 ("paid", "Super Bowl Experience, Convention Center",
  "Wed Feb 10 to Sat Feb 13 · the NFL's football festival: a 40-yard dash on screens, the Lombardi Trophy, all 60 "
  "Super Bowl rings, player and Legends autographs · tickets from $40, free for kids 12 and under · sensory hours Thursday 3–5pm.",
  "ticket", NFL_TICKETS, [("From $40", "cat")],
  ("2027-02-10", "2027-02-13", "Los Angeles Convention Center", "Los Angeles", False)),
 ("paid", "NFL Honors, The Kia Forum",
  "Sat Feb 13 · the awards show, live on Netflix and open to fans in person for the first time · tickets through Ticketmaster.",
  "ticket", NFL_LINEUP, [("Tickets on sale", "cat")],
  ("2027-02-13", "2027-02-13", "The Kia Forum", "Inglewood", False)),
 ("paid", "Taste of the NFL, City Market Social House",
  "Sat Feb 13 · chefs including Andrew Zimmern, Carla Hall and Nancy Silverton, in aid of youth food insecurity · "
  "ticket information not announced yet.",
  "food", NFL_LINEUP, [("Tickets to come", "cat")],
  ("2027-02-13", "2027-02-13", "City Market Social House", "Los Angeles", False)),
]


def build_superbowl():
    slug = "super-bowl-week-los-angeles"
    url = f"{SITE}/guides/{slug}/"
    title = "Super Bowl Week in Los Angeles 2027: Free and Public Events"
    desc = ("Super Bowl LXI week in Los Angeles, Feb 7 to 14, 2027: the free beach activation, the Venice flag football "
            "game, the $20 Opening Night and the public watch party, all from the NFL's own lineup.")
    events = [event_node(n, u, *sc) for (g, n, d, c, u, t, sc) in SUPERBOWL if sc]
    nodes = [webpage(title, url, desc, TODAY, TODAY), breadcrumb("Super Bowl week", url),
             {"@type": "ItemList", "name": "Super Bowl LXI week in Los Angeles", "url": url,
              "numberOfItems": len(SUPERBOWL), "itemListOrder": "https://schema.org/ItemListUnordered",
              "itemListElement": [{"@type": "ListItem", "position": i, "name": x[1], "url": x[4]}
                                  for i, x in enumerate(SUPERBOWL, 1)]}] + events
    rows = lambda g: [place(n, d, c, u, t) for (gg, n, d, c, u, t, sc) in SUPERBOWL if gg == g]
    b = head(title, desc, url, ld(nodes))
    b += ghero("Los Angeles &middot; February 2027", "Super Bowl week in LA, <em>without a game ticket</em>",
               "Super Bowl LXI is Sunday, February 14 at SoFi Stadium. The week around it has more for the public than usual.")
    b += facts([("Week", "Feb 7 to 14"), ("Game", "Sun Feb 14, SoFi"),
                ("Cheapest ticket", "$20, Opening Night"), ("Checked", CHECKED_SUPERBOWL)])
    b += jump([("Free", "free", "ticket"), ("With a ticket", "paid", "music"), ("This week", "this-week", "ticket")])
    b += intro(["The NFL and the Los Angeles host committee published the official lineup on December 3, and said they want this to be the most accessible Super Bowl week yet. The game itself is out of reach for most people, but a good part of the week is free or costs $20.",
                "Everything below comes from the NFL's own announcements, linked on each line. Times and ticket details that have not been announced are marked as such. It is also Valentine's Day on game Sunday; see the <a href=\"/guides/date-ideas-los-angeles/\">date ideas guide</a> if the plan is not football."])
    b += sec("Free or public", "No game ticket needed.",
             ["<b>ESPN Beach</b> on the Santa Monica Pier is the easiest: free, all week, with the broadcast sets on the sand. The <b>Venice flag football game</b> has a limited number of free tickets, so watch the NFL's channels for how to claim one. The <b>watch party at Union Station</b> is the public way to see the game itself."],
             "free")
    b += placelist(rows("free"))
    b += sec("With a ticket", "Priced, and on sale.",
             ["<b>Opening Night</b> at SoFi is the cheapest way inside the stadium at $20. <b>Super Bowl Experience</b> is the family one, with kids 12 and under free. <b>NFL Honors</b> on Netflix is in person at the Kia Forum for the first time."],
             "paid")
    b += placelist(rows("paid"))
    b += oneline("If you only do one thing",
        "ESPN Beach on the Santa Monica Pier. It is free, it runs all week, and you can combine it with a walk down the beach.")
    b += sec("What we could not verify", "Left off on purpose.",
             ["Kickoff time, road closures and transit plans are not in the lineup release. The NFL's Culture Club in Venice and the Studio 61 concerts at the Hollywood Palladium are sold as exclusive or hospitality packages, so they are not listed. We will update this page when the host committee posts more."])
    b += live_block("tags:culture", "", 4, "On this week",
        "Refreshed every day from the same list that runs on the homepage.", "On this week", cat="ticket")
    b += morelinks([("Date ideas →", "/guides/date-ideas-los-angeles/"),
                    ("Things to do in January →", "/guides/things-to-do-los-angeles-january/"),
                    ("All guides →", "/guides/")])
    b += FOOT
    w(f"guides/{slug}/index.html", b)


NEW_GUIDES = [
 ("/guides/things-to-do-los-angeles-january/", "ticket", "January 2027 · checked on each organiser's site", "Things to Do in Los Angeles in January",
  "The Rose Parade, LA Art Show, two closing shows, the JANM reopening, Uchida at Disney Hall and free runs to start the year.",
  "weekly", "0.8"),
 ("/guides/lunar-new-year-los-angeles/", "walk", "February 2027 · checked on each organiser's site", "Lunar New Year in Los Angeles",
  "The Golden Dragon Parade on Feb 13, the Huntington festival, the Chinatown Firecracker Run and the San Gabriel Valley.",
  "weekly", "0.8"),
 ("/guides/super-bowl-week-los-angeles/", "ticket", "February 2027 · from the NFL's own lineup", "Super Bowl Week in Los Angeles",
  "The free beach activation, the Venice flag football game, the $20 Opening Night and the public watch party.",
  "weekly", "0.8"),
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
            "guides/free-things-to-do-in-la-this-weekend/index.html": [("Rainy day plans →", "/guides/rainy-day-things-to-do-los-angeles/")],
            "guides/new-years-eve-los-angeles/index.html": [("Things to do in January →", "/guides/things-to-do-los-angeles-january/")],
            "guides/holiday-things-to-do-los-angeles/index.html": [("Things to do in January →", "/guides/things-to-do-los-angeles-january/")],
            "guides/meet-people-los-angeles/index.html": [("Things to do in January →", "/guides/things-to-do-los-angeles-january/")]}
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
    build_january()
    build_lunar()
    build_superbowl()
    register()
    crosslink()
    print("built whale-watching, rainy-day, January and Lunar New Year guides; registered in index, sitemap, llms.txt")
