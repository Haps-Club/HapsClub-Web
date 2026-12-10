#!/usr/bin/env python3
"""
Build issues.json for publish_issue.py from sent MailerLite campaigns. Run from the repo root.

    python3 scripts/issues_from_mailerlite.py > issues.json            # CI: needs MAILERLITE_API_KEY
    python3 scripts/issues_from_mailerlite.py --html email.html --sent 2026-11-03 > issues.json

The API mode lists sent campaigns whose name starts with "Haps Weekly" (so [TEST] sends and
one-off emails like the AMRE crossover heads-up are skipped), drops any whose date already has
a folder in archive/, and reads each email from its public MailerLite preview page, because the
API does not return email HTML. --html parses one saved email instead (no API key needed).

Parses the Design F email template (Nov 2026): hidden preheader -> dek, "TUESDAY · NOV 3" -> date,
p.mega -> title, the 23px paragraph after it -> intro, "(01) ..." mono labels -> section labels,
then each pick: mono meta line, title, description, link. The lead pick's bullets, DRESS and
TICKETS cells fold into its body. Stops at "The full list is on the site" / the sponsors.
Weekday names in the email are checked against the calendar; mismatches print to stderr.
Prints [] when nothing is new.
"""
import datetime
import html
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://connect.mailerlite.com/api"
PREFIX = "Haps Weekly"
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
DAYS = {"mon": 0, "tue": 1, "wed": 2, "thu": 3, "fri": 4, "sat": 5, "sun": 6}
ACRONYMS = {"RSVP", "DTLA", "LA", "BYOB", "DJ", "LACMA", "MOCA", "USC", "UCLA"}
SMALL = {"a", "an", "and", "at", "for", "in", "of", "off", "on", "or", "the", "to", "am", "pm"}


def txt(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<br\s*/?>", " ", re.sub(r"<(?!br)[^>]+>", "", h)))).strip()


def clean(h):
    """Keep only links and inline emphasis; drop MailerLite's tracking attributes and styles."""
    h = re.sub(r"\s+", " ", h)
    h = re.sub(r"<(?!/?(a|strong|em|b|i)\b)[^>]+>", "", h)
    h = re.sub(r"<(strong|em|b|i)\b[^>]*>", r"<\1>", h)
    h = re.sub(r'<a\b[^>]*?(href="[^"]*")[^>]*>', r"<a \1>", h)
    return h.strip()


def title_case(s):
    """'FRI DEC 11 · 9 PM–MIDNIGHT · EATALY, CENTURY CITY' -> 'Fri Dec 11 · 9 pm–Midnight · Eataly, Century City'"""
    out, prev = [], ""
    for i, w in enumerate(re.split(r"(\s+|–|-|/)", s)):
        core = w.strip(",.:").lower()
        if not w.strip():
            out.append(w)
            continue
        if prev == "code" or core.upper() in ACRONYMS:      # discount codes and acronyms stay as written
            out.append(w)
        elif (core in SMALL or core in ("code", "required", "midnight", "noon")) and i and prev != "·":
            out.append(w.lower())
        else:
            out.append(w[:1].upper() + w[1:].lower())
        prev = core
    return "".join(out)


def slugify(s):
    s = s.lower().replace("'", "").replace("’", "")
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s)).strip("-")


def check_weekdays(text, year, where):
    # "Sat Nov 21" and ranges like "Fri–Sat Nov 6–7" (each weekday checked against its own date)
    day = r"(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?"
    pat = rf"\b{day}(?:\s*–\s*{day})?\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{{1,2}})(?:\s*–\s*(\d{{1,2}}))?\b"
    for m in re.finditer(pat, text, re.I):
        mon = MONTHS.index(m.group(3).lower()[:3]) + 1
        for wd, dd in ((m.group(1), m.group(4)), (m.group(2), m.group(5))):
            if not (wd and dd):
                continue
            try:
                d = datetime.date(year, mon, int(dd))
            except ValueError:
                continue
            if d.weekday() != DAYS[wd.lower()[:3]]:
                print(f"warning: {where}: '{m.group(0)}' but {d:%b %-d %Y} is a {d:%A}", file=sys.stderr)


def blocks(doc):
    """Leaf blocks in document order: (kind, class, font-size, inner html).
    Images come through as ("img", "", 0, '<img ...>')."""
    body = doc[doc.find("<body"):]
    pat = re.compile(r"<p\b([^>]*)>(.*?)</p>|<td\b([^>]*)>((?:(?!<td\b|<table\b|<p\b).)*?)</td>|(<img\b[^>]*>)", re.S)
    for m in pat.finditer(body):
        if m.group(5):
            yield ("img", "", 0, m.group(5))
            continue
        attrs, inner = (m.group(1), m.group(2)) if m.group(1) is not None else (m.group(3), m.group(4))
        if not txt(inner):
            continue
        cls = (re.search(r'class="([^"]*)"', attrs) or [None, ""])[1]
        fs = int((re.search(r"font-size:(\d+)px", attrs) or [None, 0])[1])
        yield ("p" if m.group(1) is not None else "td", cls, fs, inner)


MERGE = {r"\{\$name\|default\('([^']*)'\)\}": r"\1", r"\{\$name\}": "there"}
FACT_HEADS = {"DRESS", "TICKETS", "WHERE", "PRICE", "COST", "AGES", "DOORS"}
STOP = ("The full list is on the site", "SPONSORED")


def is_heading(kind, cls, fs):
    return (kind == "p" and fs >= 20 and cls.split()[:1] != ["m"] and "stat" not in cls
            and not HEADLINE & set(cls.split()))


HEADLINE = {"mega", "hl"}          # Design F used p.mega; the Dec 2026 weekly template uses p.t.hl
SKIP_LINES = ("ADD TO GOOGLE CALENDAR",)


def is_group(t):
    """A plain sub-heading inside a section, like MUSIC / VENUES / MEET AND MINGLE."""
    return bool(re.fullmatch(r"[A-Z][A-Z &’'+-]{2,30}", t))


def split_trailing_link(inner):
    """'Some text. <a href=..>Details →</a>' -> ('Some text.', '<a href=..>Details</a>') or (inner, None)."""
    m = re.search(r'\s*<a\b[^>]*href="([^"]+)"[^>]*>((?:(?!</a>).)*?→\s*)</a>\s*$', inner, re.S)
    if not m or not txt(inner[:m.start()]):
        return inner, None
    href = html.escape(html.unescape(m.group(1)))
    return inner[:m.start()], f'<a href="{href}">{html.escape(txt(m.group(2)))}</a>'


def parse(doc, sent):
    """-> issue dict for publish_issue.py, or None if this isn't a Design F weekly."""
    for pat, rep in MERGE.items():
        doc = re.sub(pat, rep, doc)
    pre = re.search(r"<div[^>]*display:none[^>]*>(.*?)</div>", doc, re.S)
    dek = txt(pre.group(1)) if pre else ""
    dm = re.search(r"\b(MON|TUE|WED|THU|FRI|SAT|SUN)[A-Z]*\s*·\s*([A-Z]{3})\s+(\d{1,2})\b", doc)
    mega = re.search(r'<p[^>]*class="[^"]*\b(?:mega|hl)\b[^"]*"[^>]*>(.*?)</p>', doc, re.S)
    if not (dm and mega):
        return None
    sent_d = datetime.date.fromisoformat(sent)
    date = datetime.date(sent_d.year, MONTHS.index(dm.group(2).lower()) + 1, int(dm.group(3)))
    if abs((date - sent_d).days) > 7:                    # header month is Dec, sent in early Jan, etc.
        date = date.replace(year=sent_d.year + (1 if date < sent_d else -1))
    if date.strftime("%a").upper() != dm.group(1):
        print(f"warning: header says {dm.group(1)} but {date} is a {date:%A}", file=sys.stderr)
    title = txt(mega.group(1)).replace(" .", ".").rstrip(".")

    bl = list(blocks(doc))
    start = next(i for i, b in enumerate(bl) if HEADLINE & set(b[1].split())) + 1
    stop = next((i for i in range(start, len(bl)) if txt(bl[i][3]).startswith(STOP)), len(bl))
    body = bl[start:stop]

    def next_real(i):
        """The next block after i that isn't a badge or an image."""
        for j in range(i + 1, len(body)):
            k, c, f, h = body[j]
            if k != "img" and not txt(h).startswith("●"):
                return body[j]
        return None

    intro, stats, secs, label, cur, img, parent = [], [], [], None, None, None, ""
    for i, (kind, cls, fs, inner) in enumerate(body):
        t = txt(inner)
        mono = cls.split()[:1] == ["m"]
        if t.upper().startswith(SKIP_LINES):
            continue
        if kind == "img":
            if label is not None:
                m = re.search(r'src="([^"]+)"', inner)
                alt = (re.search(r'alt="([^"]*)"', inner) or [None, ""])[1]
                if m and "logo" not in m.group(1):
                    img = {"src": html.unescape(m.group(1)), "alt": html.unescape(alt)}
            continue
        if mono and re.match(r"^\(\d+\)\s", t):             # (01) ONE OF OURS · THE HAPS PICK
            label = parent = title_case(re.sub(r"^\(\d+\)\s*", "", t))
            cur, img = None, None
            continue
        if label is None:                                    # intro, plus the optional stats strip
            if "stat" in cls:
                stats.append([t, ""])
            elif mono and stats and not stats[-1][1]:
                stats[-1][1] = t.lower()
            elif kind == "p" and fs >= 15:                  # 15px: the grey "Last time" box
                intro.append(clean(inner))
            continue
        if mono:
            if t.startswith("●"):                            # "● 30+ GOING" badge
                continue
            nxt = next_real(i)
            if is_group(t) and nxt is not None and nxt[1].split()[:1] == ["m"]:
                label, cur, img = f"{parent} · {title_case(t)}", None, None  # (03) ... · Music
                continue
            opens_pick = nxt is not None and is_heading(nxt[0], nxt[1], nxt[2])
            line = txt(re.sub(r"<br\s*/?>", " · ", inner))
            if cur and not opens_pick:                       # address / DRESS / TICKETS after the title
                head, _, rest = t.partition(" ")                 # "DRESS<br>JAZZ AGE, REQUIRED"
                if cur["h2"] and head in FACT_HEADS and rest:
                    cur["extra"].append(f"{head.title()}: {title_case(rest)}")
                else:
                    cur["extra"].append(title_case(line))
                continue
            cur = {"lbl": label, "h2": "", "tagline": "", "meta": title_case(line), "body": [],
                   "bul": [], "extra": [], "lead": False}
            if img:
                cur["img"], img = img, None
            secs.append(cur)
            continue
        if is_heading(kind, cls, fs) and (cur is None or cur["h2"]):
            cur = {"lbl": label, "h2": "", "tagline": "", "meta": "", "body": [], "bul": [], "extra": [], "lead": False}
            if img:
                cur["img"], img = img, None
            secs.append(cur)
        if cur is None:
            continue
        if not cur["h2"] and is_heading(kind, cls, fs):
            cur["h2"] = t
            cur["lead"] = "lead" in cls
            continue
        if t.startswith("•"):
            cur["bul"].append(clean(inner).lstrip("• ").strip())
            continue
        a = re.search(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', inner, re.S)
        if a and txt(inner) == txt(a.group(2)):              # a lone "Get tickets →" link
            href = html.escape(html.unescape(a.group(1)))
            cur["body"].append(f'<a href="{href}">{html.escape(txt(a.group(2)))}</a>')
            continue
        inner, link = split_trailing_link(inner)             # "... Details →" at the end of a paragraph
        if not cur["tagline"]:
            cur["tagline"] = clean(inner)
        else:
            cur["body"].append(clean(inner))
        if link:
            cur["body"].append(link)

    sections = []
    for s in secs:
        if not s["h2"]:
            continue
        paras = [b for b in s["body"] if not b.startswith("<a ")]
        links = [b for b in s["body"] if b.startswith("<a ")]
        bullets = s["bul"]
        if s["extra"]:
            s["meta"] = " · ".join([m for m in [s["meta"]] + s["extra"] if m])
        if bullets and s["extra"]:                           # lead pick: bullets read as one paragraph
            bullets = ["; ".join((b if not i else b[:1].lower() + b[1:]).rstrip(".") for i, b in enumerate(bullets)) + "."]
        body_out = paras + bullets + links
        out = {"lbl": s["lbl"], "h2": s["h2"], "tagline": s["tagline"], "meta": s["meta"], "body": body_out}
        if s["lead"]:
            out["lead"] = True
        if s.get("img"):
            out["img"] = s["img"]
        sections.append(out)
        check_weekdays(s["meta"], date.year, s["h2"])

    if stats:
        intro.append(" &middot; ".join(f"<b>{html.escape(v)}</b> {html.escape(l)}".strip() for v, l in stats))

    # sign-off after the sponsors: the first plain 18–20px paragraph
    outro = [clean(h) for k, c, f, h in bl[stop:] if k == "p" and 17 <= f <= 20 and c.split()[:1] != ["m"]
             and not txt(h).startswith("Michael")][:2]

    iss = {"date": date.isoformat(), "slug": slugify(title), "title": title,
           "pretty": date.strftime("%A, %B ") + str(date.day) + date.strftime(", %Y"),
           "adate": date.strftime("%b ") + str(date.day) + date.strftime(", %Y"),
           "dek": dek, "intro": intro, "sections": sections}
    if outro:
        iss["outro"] = outro
    iss["_missing"] = missing(body, iss)
    return iss


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", html.unescape(s).lower())


def missing(body, iss):
    """Text from the email (between the headline and the sponsors) that didn't make it into the issue.
    Anything listed here would silently vanish from the archive page."""
    blob = _norm(txt(json.dumps(iss, ensure_ascii=False).replace("\\\"", '"')))
    lost = []
    for kind, cls, fs, inner in body:
        if kind == "img":
            continue
        t = txt(split_trailing_link(inner)[0])
        t = re.sub(r"^\(\d+\)\s*", "", t)                  # "(04) " section numbers aren't kept
        if t.startswith("●") or len(_norm(t)) < 3 or t.upper().startswith(SKIP_LINES):
            continue
        if _norm(t) not in blob:
            lost.append(t)
    return lost


LOSSY = []


def report_missing(iss, name):
    """Print what the parser dropped. True (and the run exits 1) when anything was dropped,
    so a half-empty archive page never goes live without someone noticing."""
    lost = iss.pop("_missing", [])
    if not lost:
        return False
    LOSSY.append(name)
    print(f"::error::{name}: {len(lost)} piece(s) of the email would be missing from the archive page; "
          "not publishing it. Fix scripts/issues_from_mailerlite.py for this layout.", file=sys.stderr)
    for t in lost:
        print(f"  missing: {t[:120]}", file=sys.stderr)
    return True


def get(url, key=None):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 haps-archive",
                                               **({"Authorization": f"Bearer {key}"} if key else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def archived_dates():
    return {d[:10] for d in os.listdir(os.path.join(ROOT, "archive")) if re.match(r"\d{4}-\d{2}-\d{2}-", d)}


def from_api(key):
    camps, url = [], f"{API}/campaigns?filter[status]=sent&limit=50"
    while url:
        page = json.loads(get(url, key))
        camps += page["data"]
        url = (page.get("links") or {}).get("next")
    done, issues = archived_dates(), []
    for c in camps:
        if not c["name"].startswith(PREFIX) or not c.get("finished_at"):
            continue
        emails = c["emails"]
        email = next((e for e in emails if e.get("is_winner")), emails[0])
        iss = parse(get(email["preview_url"]), c["finished_at"][:10])
        if iss and report_missing(iss, c["name"]):
            continue
        if not iss:
            print(f"warning: could not parse campaign {c['name']!r}", file=sys.stderr)
        elif iss["date"] not in done:
            issues.append(iss)
            done.add(iss["date"])
    return issues


def main():
    a = sys.argv[1:]
    if "--html" in a:
        doc = open(a[a.index("--html") + 1], encoding="utf-8").read()
        iss = parse(doc, a[a.index("--sent") + 1])
        if iss and report_missing(iss, a[a.index("--html") + 1]) and "--allow-missing" not in a:
            iss = None
        issues = [iss] if iss and iss["date"] not in archived_dates() else []
    else:
        key = os.environ.get("MAILERLITE_API_KEY")
        if not key:
            sys.exit("MAILERLITE_API_KEY is not set")
        issues = from_api(key)
    print(json.dumps(issues, ensure_ascii=False, indent=1))
    if LOSSY:
        sys.exit(1)


if __name__ == "__main__":
    main()
