#!/usr/bin/env python3
"""
tools/build_writer_stats.py — Generate per-writer stats pages.

For each writer, parses their "Our Writers"/"Our Team" popup in about.html to find
every article they have a byline on, pulls GA4 totals and reader votes/comments for
each one, and writes a standalone page scoped to just that writer's own work — no
other writer's numbers, no Article Status/Decisions Needed, no internal blockers.

Output lives on the `editors` branch only (editors/writer-stats/<token>.html), never
merged into dev2/dev/master. Each writer's token is a random string, persisted in
editors/writer-stats/tokens.json so their URL stays stable across rebuilds (an
unguessable-URL-instead-of-password model — proportionate to what's actually at risk:
a reader's comment may include a name or email they typed into the form, which
shouldn't be casually discoverable or indexed, even though the view/vote counts
themselves aren't secret).

Usage:
    source .venv/bin/activate
    GA4_PROPERTY_ID=523654462 GOOGLE_APPLICATION_CREDENTIALS=tools/credentials.json \
        python3 tools/build_writer_stats.py --anchor david-sweet --anchor aimee-laberge \
            --anchor fabrizio-paco --anchor drake-boehm --anchor minnie-marie-hayes
"""

import os
import re
import sys
import json
import secrets
import argparse
import html as html_lib
from pathlib import Path
from datetime import date, datetime

sys.path.insert(0, os.path.dirname(__file__))
import build_stats_page as bsp

REPO_ROOT = Path(__file__).resolve().parent.parent
ABOUT_HTML = REPO_ROOT / "about.html"
TOKENS_PATH = REPO_ROOT / "editors" / "writer-stats" / "tokens.json"
OUTPUT_DIR = REPO_ROOT / "editors" / "writer-stats"


# ---------------------------------------------------------------------------
# Token persistence
# ---------------------------------------------------------------------------

def load_tokens():
    if TOKENS_PATH.exists():
        return json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    return {}


def save_tokens(tokens):
    TOKENS_PATH.parent.mkdir(parents=True, exist_ok=True)
    TOKENS_PATH.write_text(json.dumps(tokens, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def token_for(anchor, tokens):
    if anchor not in tokens:
        tokens[anchor] = secrets.token_urlsafe(18)
    return tokens[anchor]


# ---------------------------------------------------------------------------
# about.html parsing — find a writer's own popup block and the articles in it
# ---------------------------------------------------------------------------

def extract_popup_block(about_text, anchor):
    """Return the full <div id="articles-{anchor}" ...>...</div> substring, by
    counting div depth rather than a greedy regex (the block contains nested
    divs: articles-popup-heading, articles-grid)."""
    marker = f'id="articles-{anchor}"'
    marker_pos = about_text.find(marker)
    if marker_pos == -1:
        return None
    div_start = about_text.rfind('<div', 0, marker_pos)
    i = div_start
    depth = 0
    n = len(about_text)
    while i < n:
        if about_text.startswith('<div', i):
            depth += 1
            i += 4
        elif about_text.startswith('</div>', i):
            depth -= 1
            i += 6
            if depth == 0:
                return about_text[div_start:i]
        else:
            i += 1
    return None


def extract_writer_name(popup_block):
    m = re.search(r'<div class="articles-popup-heading">(.*?)&rsquo;s Articles</div>', popup_block)
    if m:
        return html_lib.unescape(m.group(1)).strip()
    m = re.search(r'<div class="articles-popup-heading">(.*?)</div>', popup_block)
    return html_lib.unescape(m.group(1)).strip() if m else None


def extract_articles(popup_block):
    """Return [{slug, edition_date, title}] in document order, oldest first is not
    guaranteed — about.html's popups are built up over time, newest usually last."""
    out = []
    for m in re.finditer(
        r'<a href="editions/(\d{4}-\d{2}-\d{2})/([^/"]+)/"\s+class="article-mini">'
        r'.*?<span class="article-mini-title">(.*?)</span>',
        popup_block, re.DOTALL,
    ):
        edition_date, slug, title = m.group(1), m.group(2), html_lib.unescape(m.group(3)).strip()
        out.append({"edition_date": edition_date, "slug": slug, "title": title})
    return out


def writer_articles(anchor):
    about_text = ABOUT_HTML.read_text(encoding="utf-8")
    popup = extract_popup_block(about_text, anchor)
    if popup is None:
        return None, []
    return extract_writer_name(popup), extract_articles(popup)


# ---------------------------------------------------------------------------
# Page generation
# ---------------------------------------------------------------------------

def article_card(client, art, by_article):
    edition_date, slug, title = art["edition_date"], art["slug"], art["title"]
    path_filter = f"/editions/{edition_date}/{slug}/"
    totals = bsp.fetch_totals(client, bsp.SITE_LAUNCH, date.today().strftime("%Y-%m-%d"), path_filter=path_filter)
    ed_label = datetime.strptime(edition_date, "%Y-%m-%d").strftime("%B %-d, %Y")
    url = f"https://chicagoclassicmag.com/editions/{edition_date}/{slug}/"

    cards = "".join([
        bsp.stat_card("Pageviews", f"{totals['pageviews']:,}"),
        bsp.stat_card("Sessions", f"{totals['sessions']:,}"),
        bsp.stat_card("Readers", f"{totals['users']:,}"),
        bsp.stat_card("Avg. Engagement", totals['avgEngagement']),
    ])

    vote_html = '<p class="no-data">No reader votes yet.</p>'
    comments_html = ""
    art_key = (edition_date, slug)
    if art_key in by_article:
        va = by_article[art_key]
        vote_html = bsp.pct_bar(va["yes"], va["no"])
        if va["comments"]:
            comments_html = "<h3>Reader Comments</h3>" + "".join(
                f'<div class="comment-block">&ldquo;{html_lib.escape(c)}&rdquo;</div>' for c in va["comments"]
            )

    return f"""
<div class="edition-card current" style="margin-bottom:28px; padding:20px;">
  <h4 style="font-size:1.1rem; margin-bottom:4px;"><a href="{url}" target="_blank">{title}</a></h4>
  <div class="muted" style="margin-bottom:12px;">{ed_label}</div>
  <div class="stat-row">{cards}</div>
  <h3>Reader Approval</h3>
  {vote_html}
  {comments_html}
</div>"""


def build_writer_page(anchor, client, records):
    name, articles = writer_articles(anchor)
    if name is None:
        print(f"  ⚠ no about.html popup found for anchor '{anchor}' — skipping")
        return None
    if not articles:
        print(f"  ⚠ '{anchor}' has a popup but no articles parsed — skipping")
        return None

    by_article = bsp.tally_votes_comments(records)  # all-time, keyed by (edition_date, slug)

    print(f"  → {name}: {len(articles)} article(s)")
    cards_html = "".join(article_card(client, a, by_article) for a in articles)

    generated_at = datetime.now().strftime("%-m/%-d/%Y at %-I:%M %p")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="noindex, nofollow">
  <title>Your Stats — {name} | Classic Chicago Magazine</title>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Lato:wght@300;400;700&display=swap" rel="stylesheet">
  <style>
{bsp.CSS}
  </style>
</head>
<body>
<div class="container">
  <div class="masthead">
    <h1>Classic Chicago Magazine</h1>
    <div style="font-family:'Playfair Display',serif; font-size:1.1rem; color:#888; margin-top:4px">Your Stats — {name}</div>
    <div class="meta">Generated {generated_at} ET &nbsp;·&nbsp; This page is for you only — please don't share the link.</div>
  </div>
  {cards_html}
  <div class="generated">Data from Google Analytics · Classic Chicago Magazine</div>
</div>
</body>
</html>"""


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--anchor', action='append', required=True,
                         help='about.html team-member id (e.g. david-sweet) — repeatable')
    parser.add_argument('--gmail-cache', default=None,
                         help='Path to persist parsed vote/comment records across runs')
    args = parser.parse_args()

    client = bsp.ga4_client()

    print("Fetching comment/vote data from Gmail…")
    records = bsp.fetch_gmail_votes_comments(cache_path=args.gmail_cache)
    print(f"  → {len(records)} vote/comment records found")

    tokens = load_tokens()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results = []
    for anchor in args.anchor:
        print(f"Building page for '{anchor}'…")
        html = build_writer_page(anchor, client, records)
        if html is None:
            continue
        tok = token_for(anchor, tokens)
        out_path = OUTPUT_DIR / f"{tok}.html"
        out_path.write_text(html, encoding="utf-8")
        results.append((anchor, tok, out_path))
        print(f"  ✓ written to {out_path}")

    save_tokens(tokens)

    print("\nWriter stats URLs:")
    for anchor, tok, out_path in results:
        print(f"  {anchor:25s} → https://2ccmag.com/writer-stats/{tok}")


if __name__ == "__main__":
    main()
