#!/usr/bin/env python3
"""
build_guides_jazz.py — evergreen guide added 2026-12-06.

    python3 scripts/build_guides_jazz.py     # writes the page and registers it
    python3 scripts/sweep.py                 # fills the live event block, layout, feeds, hashes

  /guides/live-jazz-los-angeles/   where to hear live jazz, by the kind of night you want

Same rules as the other guides: every fact below was read on the venue's own site on the CHECKED date
and the venue is linked next to it. Anything the site does not state is left out or listed under
"What we could not verify". RE-CHECK monthly: prices, nights and set times change; update CHECKED.
Separate file from build_guides.py on purpose (re-running that file rolls back hand corrections).
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_guides import (head, ghero, facts, jump, intro, sec, place, placelist, oneline, table,
                          live_block, morelinks, breadcrumb, webpage, ld, w, FOOT)
import build_guides_best as best

SITE = "https://haps.club"
PUB = "2026-12-06"
CHECKED = "6 December 2026"
TODAY = datetime.date.today().isoformat()
HREF = "/guides/live-jazz-los-angeles/"

# (anchor-group, name, detail, url, tags, street address, locality)
VENUES = [
 ("listen", "Sam First",
  "6171 W Century Blvd, a short walk from the LAX terminals · Tuesday to Saturday · two sets, around 7:30pm and 9:30pm · "
  "$33.60 to $39.20 a set, fee included · one ticket covers one set.",
  "https://www.samfirstbar.com/", [("Listening room", "cat")], "6171 W Century Blvd #180", "Los Angeles"),
 ("listen", "The World Stage",
  "4321 Degnan Blvd, Leimert Park · concerts most Friday and Saturday evenings · Thursday instrumental jam 8 to 11pm, "
  "$5 suggested donation · Sunday vocal jam 8 to 11pm, $5 suggested donation.",
  "https://www.theworldstage.org/", [("$5 jams", "free"), ("100 seats", "cat")], "4321 Degnan Blvd", "Los Angeles"),
 ("dinner", "Catalina Jazz Club",
  "6725 Sunset Blvd, Hollywood · Tuesday to Sunday · show 8:30pm, dinner from 7pm (Sunday 7:30pm, dinner from 6pm) · "
  "ticket plus an entree or two-item minimum · your ticket is your reservation · parking $8.",
  "https://catalinajazzclub.com/", [("Supper club", "cat")], "6725 Sunset Blvd", "Los Angeles"),
 ("dinner", "Vibrato Grill Jazz",
  "2930 Beverly Glen Circle, Bel Air · Tuesday to Sunday · cover $20 to $75 depending on the artist · "
  "$50 dining minimum at a table, $30 at the bar · reserve on Resy · dress code enforced.",
  "https://www.vibratogrilljazz.com/", [("Supper club", "cat")], "2930 Beverly Glen Circle", "Los Angeles"),
 ("dinner", "Blue Note Los Angeles",
  "6372 W Sunset Blvd, Hollywood · most nights, usually 7pm and 9:30pm · $20 food and drink minimum at tables, "
  "one drink at the bar · everyone needs a ticket · seating is first come, first served.",
  "https://www.bluenotejazz.com/la/", [("Big names", "cat")], "6372 W Sunset Blvd", "Los Angeles"),
 ("late", "The Baked Potato",
  "3787 Cahuenga Blvd, Studio City · open nightly 6pm to 1am · sets at 8pm and 10pm · "
  "most nights $20 to $50 a set inside, plus a $6.25 fee · all ages.",
  "https://www.thebakedpotato.com/", [("Fusion", "cat"), ("Nightly", "cat")], "3787 Cahuenga Blvd", "Studio City"),
 ("late", "The Lighthouse Cafe",
  "30 Pier Ave, Hermosa Beach · jazz jam Mondays at 8pm · jazz brunch Sundays at 10am · "
  "21 and over, except Sunday brunch until 1pm.",
  "https://www.thelighthousecafe.net/", [("Since 1949", "cat")], "30 Pier Avenue", "Hermosa Beach"),
]


def build():
    url = SITE + HREF
    title = "Live Jazz in Los Angeles: 7 Clubs and What Each Costs"
    desc = ("Where to hear live jazz in Los Angeles: seven clubs sorted by the night you want, "
            "with nights, set times, covers and minimums read off each club's own site.")
    nodes = [webpage(title, url, desc, PUB, TODAY), breadcrumb("Live jazz", url),
             {"@type": "ItemList", "name": "Where to hear live jazz in Los Angeles", "url": url,
              "numberOfItems": len(VENUES), "itemListOrder": "https://schema.org/ItemListUnordered",
              "itemListElement": [
                  {"@type": "ListItem", "position": i, "item": {
                      "@type": "MusicVenue", "name": v[1], "url": v[3],
                      "address": {"@type": "PostalAddress", "streetAddress": v[5], "addressLocality": v[6],
                                  "addressRegion": "CA", "addressCountry": "US"}}}
                  for i, v in enumerate(VENUES, 1)]}]
    rows = lambda g: [place(n, d, "music", u, t) for (gg, n, d, u, t, _, _) in VENUES if gg == g]
    b = head(title, desc, url, ld(nodes))
    b += ghero("Los&nbsp;Angeles &middot; citywide", "Live jazz in LA, <em>by the night you want</em>",
               "Seven rooms with music most nights, and what each one actually costs.")
    b += facts([("Cheapest night", "World Stage jam, $5"), ("Most nights", "The Baked Potato, nightly"),
                ("Best first visit", "Sam First"), ("Checked", CHECKED)])
    b += jump([("Just listen", "listen", "music"), ("Dinner and a show", "dinner", "food"),
               ("Late and loose", "late", "drink"), ("What it costs", "cost", "ticket"),
               ("This week", "this-week", "clock")])
    b += intro(["You can hear live jazz in Los&nbsp;Angeles almost any night of the week, and most people who live here never do. The clubs are small, spread out, and each one works differently: some sell a ticket per set, some add a dinner minimum, one asks for five dollars at the door.",
                "So this is sorted by the kind of night you want, not ranked. Every night, time and price below was read on the club's own site, and each club is linked so you can check tonight's lineup."])
    b += sec("Just listen", "Two rooms built for the music.",
             ["<b>Sam First</b> is the one to start with. It is a nonprofit listening room a short walk from the LAX terminals, with no raised stage, so the band is at eye level a few feet away. Two sets a night, Tuesday to Saturday, and you buy a ticket for one set at a time. Tuesdays are hosted by pianist Gerald Clayton: a house band set at 7:30pm, then a jam session.",
              "<b>The World Stage</b> in Leimert Park was founded in 1989 by drummer Billy Higgins and poet Kamau Daaood, and it holds 100 people. Concerts are mostly Friday and Saturday evenings. The Thursday instrumental jam and the Sunday vocal jam both run 8 to 11pm for a $5 suggested donation, which makes them the least expensive good night on this list."],
             "listen")
    b += placelist(rows("listen"))
    b += sec("Dinner and a show", "A table, a meal and a set.",
             ["<b>Catalina Jazz Club</b> has been a Hollywood supper club since October 1986. Shows run Tuesday to Sunday. You buy a show ticket, and everyone also orders an entree or two items. The entrance is on the interior courtyard, reached through the parking garage on McCadden.",
              "<b>Vibrato Grill Jazz</b> is Herb Alpert's supper club on Beverly Glen Circle in Bel Air, with a show every open night, Tuesday to Sunday. Budget for the cover plus a $50 dining minimum at a table, or sit at the bar for a $30 minimum. Check the calendar before you book: a good share of the nights are tribute and soul acts.",
              "<b>Blue Note Los&nbsp;Angeles</b> on Sunset is the big-name room, with two shows most nights at 7pm and 9:30pm. Seating is first come, first served, so doors matter: 5pm for the early show, 9pm for the late one. Its calendar mixes jazz with R&amp;B and hip-hop, so read the listing."],
             "dinner")
    b += placelist(rows("dinner"))
    b += sec("Late and loose", "Louder rooms, later sets.",
             ["<b>The Baked Potato</b> in Studio City has been a musicians' club since 1970 and is open nightly. It leans fusion, funk and guitar. Sets are at 8pm and 10pm and each set is its own ticket. The patio ticket is cheaper, but it is a live video feed, not a seat inside the club.",
              "<b>The Lighthouse Cafe</b> in Hermosa Beach has had jazz since a Sunday jam session started there on May 29, 1949. Today most of its calendar is cover bands and DJs. The jazz is the Monday night jam at 8pm and the Sunday jazz brunch at 10am, which is also the one time it is open to all ages."],
             "late")
    b += placelist(rows("late"))
    b += sec("What it costs", "The ticket is only part of it.",
             ["The price on the listing is rarely the whole bill. Here is how each club charges, so the night costs what you expected."], "cost")
    b += table(["Club", "You pay", "On top of that"], [
        ["Sam First", "$33.60 to $39.20 a set", "Nothing required. One ticket is one set."],
        ["The World Stage", "$5 suggested for jams, $15 to $20 for concerts", "Nothing required."],
        ["Catalina Jazz Club", "Show ticket, most $41 to $83", "Entree or two-item minimum per person."],
        ["Vibrato Grill Jazz", "Cover, $20 to $75", "$50 dining minimum at a table, $30 at the bar."],
        ["Blue Note Los&nbsp;Angeles", "Show ticket, sold through TicketWeb", "$20 food and drink minimum at tables."],
        ["The Baked Potato", "Most nights $20 to $50 a set", "$6.25 fee per ticket."]])
    b += oneline("If you only do one thing",
        "The early set at Sam First on a Friday or Saturday. Buy the 7:30pm ticket, sit close, and you are out by nine with the rest of the night still open.")
    b += sec("What we could not verify", "Left off on purpose.",
             ["<b>Jazz at LACMA</b>, the free Friday evening series, runs from May to October and no 2027 start date has been posted, so it is not on the list until it returns. Blue Note prints ticket prices only on TicketWeb, and Vibrato shows each night's cover only on Resy, so we give the range each club states. The Lighthouse does not post a cover for its jazz nights and lists its opening hours two different ways; call before you drive down.",
              "If you spot something that has changed, <a href=\"/about#tip\">tell us</a> and it gets fixed on the next check."])
    b += live_block("tags:music", "", 4, "Live music this week",
        "Refreshed every day from the same list that runs on the homepage.", "Music this week", cat="music")
    b += morelinks([("Date ideas →", "/guides/date-ideas-los-angeles/"),
                    ("Supper clubs →", "/guides/supper-clubs-los-angeles/"),
                    ("All guides →", "/guides/")])
    b += FOOT
    w("guides/live-jazz-los-angeles/index.html", b)


if __name__ == "__main__":
    build()
    best.NEW_GUIDES = [(HREF, "music", "Citywide · checked on each club's site", "Live Jazz in Los Angeles",
                        "Seven clubs sorted by the night you want, with nights, set times, covers and minimums.",
                        "monthly", "0.8")]
    best.register()
    print("built guides/live-jazz-los-angeles; registered in index, sitemap, llms.txt")
