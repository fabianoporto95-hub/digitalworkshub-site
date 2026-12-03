"""Write feed.xml with the pins whose release date has arrived. Runs daily in GitHub Actions (stdlib only)."""
import datetime as dt
import html
import json
import os
from email.utils import format_datetime

BASE = "https://fabianoporto95-hub.github.io/digitalworkshub-site"
now = dt.datetime.now(dt.timezone.utc)
pins = json.load(open("pins.json"))
live = [p for p in pins if dt.datetime.fromisoformat(p["date"]).replace(tzinfo=dt.timezone.utc) <= now]
live.sort(key=lambda p: p["date"], reverse=True)
items = []
for p in live:
    when = dt.datetime.fromisoformat(p["date"]).replace(tzinfo=dt.timezone.utc)
    size = os.path.getsize(os.path.join("pins", p["file"]))
    items.append(
        "  <item>\n"
        f"    <title>{html.escape(p['title'])}</title>\n"
        f"    <link>{html.escape(p['link'])}</link>\n"
        f"    <description>{html.escape(p['description'])}</description>\n"
        f"    <guid isPermaLink=\"false\">dwh-{p['file']}</guid>\n"
        f"    <pubDate>{format_datetime(when)}</pubDate>\n"
        f"    <enclosure url=\"{BASE}/pins/{p['file']}\" type=\"image/jpeg\" length=\"{size}\"/>\n"
        "  </item>")
feed = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n<channel>\n'
        "  <title>DigitalWorksHub - Budget &amp; Debt Spreadsheet Templates</title>\n"
        f"  <link>{BASE}/</link>\n"
        "  <description>Google Sheets templates for budgeting and paying off debt.</description>\n"
        + "\n".join(items) + "\n</channel>\n</rss>\n")
open("feed.xml", "w").write(feed)
print(f"{len(live)} of {len(pins)} pins live")
