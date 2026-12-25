"""Builds pins-feed.xml from content-ops/pin-feed/schedule.csv.
Only pins whose date has arrived are listed. Pinterest reads this feed and publishes new items.
To add pins: add rows to the schedule file (Publish date is UTC)."""
import csv, datetime as dt, os, sys
from email.utils import format_datetime
from urllib.parse import urlsplit
from xml.sax.saxutils import escape, quoteattr

now = dt.datetime.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
items = []
with open("content-ops/pin-feed/schedule.csv", newline="") as f:
    for r in csv.DictReader(f):
        when = dt.datetime.fromisoformat(r["Publish date"])
        if when > now + dt.timedelta(hours=3):
            continue
        image = r["Media URL"]
        local = urlsplit(image).path.lstrip("/")
        # A repeat pin needs its own address, or Pinterest treats it as already posted.
        slug = os.path.splitext(os.path.basename(local))[0]
        # The tracking tag goes before any #section, or the section is lost.
        base, mark, section = r["Link"].partition("#")
        joiner = "&" if "?" in base else "?"
        link = f'{base}{joiner}pin={slug}-{when:%Y%m%d}{mark}{section}'
        items.append((when, f"""  <item>
    <title>{escape(r["Title"])}</title>
    <link>{escape(link)}</link>
    <guid isPermaLink="false">{escape(slug)}-{when:%Y%m%d}</guid>
    <pubDate>{format_datetime(when.replace(tzinfo=dt.timezone.utc))}</pubDate>
    <description>{escape(r["Description"])}</description>
    <enclosure url={quoteattr(image)} type="image/jpeg" length="{os.path.getsize(local)}"/>
  </item>"""))
items.sort()
with open("pins-feed.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>\n'
            "  <title>Sanctuary Grace Pins</title>\n  <link>https://sanctuary-grace.com/</link>\n"
            "  <description>Scripture charts from Sanctuary Grace Ministry (KJV).</description>\n"
            + "".join(i[1] + "\n" for i in items) + "</channel></rss>\n")
print(len(items), "pins in the feed")
