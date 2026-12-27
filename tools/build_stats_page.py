#!/usr/bin/env python3
"""
tools/build_stats_page.py — Generate static GA4 + comment stats dashboard for dev2.

Usage:
    source .venv/bin/activate
    GA4_PROPERTY_ID=523654462 GOOGLE_APPLICATION_CREDENTIALS=tools/credentials.json \
        python3 tools/build_stats_page.py [--edition YYYY-MM-DD] [--output editors/stats.html]

Generates a static HTML page with:
    Section 1 — Current Edition Spotlight
    Section 2 — Edition History (last 4 editions)
    Section 3 — All-Time Site Stats
    Section 4 — Comment & Vote Stats for Current Edition
    Section 5 — All-Time Comment Leaderboard
    Section 6 — Heritage Auctions Ad Impressions
"""

import os
import sys
import re
import json
import argparse
import html as html_lib
from pathlib import Path
from datetime import datetime, timedelta, date
import time

# The GitHub runner's clock is UTC; every date and time here ("today", which editions are published,
# "Generated at") is meant as Chicago-desk Eastern time (John, Nov 15, 2026).
os.environ["TZ"] = "America/New_York"
time.tzset()

sys.path.insert(0, os.path.dirname(__file__))

# ---------------------------------------------------------------------------
# GA4
# ---------------------------------------------------------------------------

from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import (
    DateRange, Dimension, Metric, RunReportRequest, OrderBy,
    FilterExpression, FilterExpressionList, Filter
)

PROPERTY_ID = os.environ.get("GA4_PROPERTY_ID", "523654462")
SITE_LAUNCH  = "2026-02-08"

# Heritage Auctions ad impressions fire this GA4 event once per article load.
# The event only exists on production (master) — dev/dev2 have GA4 disabled.
HA_AD_EVENT = "ha_ad_impression"


def ga4_client():
    return BetaAnalyticsDataClient()


def run_report(client, start, end, dimensions=None, metrics=None, filters=None, limit=20, order_by_metric=None,
               extra_filter=None):
    req = RunReportRequest(
        property=f"properties/{PROPERTY_ID}",
        dimensions=[Dimension(name=d) for d in (dimensions or [])],
        metrics=[Metric(name=m) for m in (metrics or [])],
        date_ranges=[DateRange(start_date=start, end_date=end)],
        limit=limit,
    )
    exprs = []
    if filters:
        exprs.append(FilterExpression(
            filter=Filter(
                field_name="pagePath",
                string_filter=Filter.StringFilter(match_type="CONTAINS", value=filters)
            )
        ))
    if extra_filter is not None:
        exprs.append(extra_filter)
    if len(exprs) == 1:
        req.dimension_filter = exprs[0]
    elif exprs:
        req.dimension_filter = FilterExpression(and_group=FilterExpressionList(expressions=exprs))
    if order_by_metric:
        req.order_bys = [OrderBy(metric=OrderBy.MetricOrderBy(metric_name=order_by_metric), desc=True)]
    return client.run_report(req)


def fmt_duration(seconds_float):
    """Convert seconds to m:ss string."""
    try:
        secs = int(float(seconds_float))
        return f"{secs // 60}:{secs % 60:02d}"
    except:
        return "—"


def slug_to_title(path):
    """Convert a GA4 pagePath to a readable article title."""
    # /editions/2026-06-28/soma-roy/ → Soma Roy
    m = re.search(r'/editions/\d{4}-\d{2}-\d{2}/([^/]+)/', path)
    if m:
        return m.group(1).replace('-', ' ').title()
    return path


def edition_label(edition_date_str):
    """'2026-06-28' → 'June 28'"""
    d = datetime.strptime(edition_date_str, "%Y-%m-%d")
    return d.strftime("%-m/%-d")


def fetch_totals(client, start, end, path_filter=None, extra_filter=None):
    """Return dict with activeUsers, newUsers, sessions, pageviews, avgEngagement."""
    r = run_report(client, start, end,
                   dimensions=[],
                   metrics=["activeUsers", "newUsers", "sessions",
                            "screenPageViews", "userEngagementDuration"],
                   filters=path_filter, extra_filter=extra_filter)
    if not r.rows:
        return {"users": 0, "newUsers": 0, "sessions": 0, "pageviews": 0, "avgEngagement": "—"}
    row = r.rows[0]
    vals = [v.value for v in row.metric_values]
    sessions = int(vals[2]) or 1
    total_eng = float(vals[4])
    avg_eng = total_eng / sessions
    return {
        "users":         int(vals[0]),
        "newUsers":      int(vals[1]),
        "sessions":      int(vals[2]),
        "pageviews":     int(vals[3]),
        "avgEngagement": fmt_duration(avg_eng),
    }


REPO_ROOT = Path(__file__).resolve().parent.parent


def real_page(path):
    """(normalized path, title) when the path is a real page in the repo, else None.

    Cloudflare serves the homepage, with status 200, for any address that doesn't exist (CLAUDE.md #79), and a
    visitor or bot on such a copy follows its relative links into compounded addresses such as
    /2026-03-15/writers/editions/editions/2026-11-15/openlands-luncheon. GA4 records those with the homepage's
    title, so they showed up as "Classic Chicago – Sunday Edition" rows (Nov 15, 2026). Only addresses that
    exist on disk count, and the name comes from the page's own <title>.
    """
    rel = path.split('?')[0].strip('/')
    if '..' in rel:
        return None
    for cand, norm in ((REPO_ROOT / rel / 'index.html', '/' + rel + '/'), (REPO_ROOT / rel, '/' + rel)):
        if rel and cand.is_file() and cand.suffix == '.html':
            m = re.search(r'<title>(.*?)</title>', cand.read_text(encoding='utf-8', errors='replace'), re.S)
            title = html_lib.unescape(m.group(1)).strip() if m else ''
            return norm, re.sub(r'\s*\|\s*Classic Chicago.*$', '', title).strip() or slug_to_title(norm)
    return None


def fetch_top_articles(client, start, end, path_filter, limit=10, extra_filter=None):
    """Return list of {path, title, pageviews, users, avgTime} dicts, real pages only, merged per page."""
    r = run_report(client, start, end,
                   dimensions=["pagePath"],
                   metrics=["screenPageViews", "activeUsers", "userEngagementDuration", "sessions"],
                   filters=path_filter, extra_filter=extra_filter,
                   order_by_metric="screenPageViews",
                   limit=max(50, limit * 4))
    merged = {}
    for row in r.rows:
        path = row.dimension_values[0].value
        if any(x in path for x in ["/datebook/", "/daily-star", "/editors/"]):
            continue
        page = real_page(path)
        if not page:
            continue
        norm, title = page
        a = merged.setdefault(norm, {"path": norm, "title": title, "pageviews": 0, "users": 0, "eng": 0.0, "sess": 0})
        a["pageviews"] += int(row.metric_values[0].value)
        a["users"] += int(row.metric_values[1].value)  # "/x" and "/x/" rarely share a reader; close enough
        a["eng"] += float(row.metric_values[2].value)
        a["sess"] += int(row.metric_values[3].value)
    articles = sorted(merged.values(), key=lambda a: -a["pageviews"])[:limit]
    for a in articles:
        a["avgTime"] = fmt_duration(a.pop("eng") / (a.pop("sess") or 1))
    return articles


# ---------------------------------------------------------------------------
# Heritage Auctions ad impressions
# ---------------------------------------------------------------------------

def _ha_ad_filter(path_filter=None):
    """Dimension filter for ha_ad_impression events, optionally scoped to a path."""
    event_filter = FilterExpression(
        filter=Filter(
            field_name="eventName",
            string_filter=Filter.StringFilter(value=HA_AD_EVENT)
        )
    )
    if not path_filter:
        return event_filter
    return FilterExpression(
        and_group=FilterExpressionList(expressions=[
            event_filter,
            FilterExpression(
                filter=Filter(
                    field_name="pagePath",
                    string_filter=Filter.StringFilter(match_type="CONTAINS", value=path_filter)
                )
            ),
        ])
    )


def fetch_ha_ad_total(client, start, end, path_filter=None):
    """Total HA ad impressions in a date range. Queried without a dimension so
    the number is a true total, not a sum of however many rows fit the limit."""
    req = RunReportRequest(
        property=f"properties/{PROPERTY_ID}",
        metrics=[Metric(name="eventCount")],
        date_ranges=[DateRange(start_date=start, end_date=end)],
        dimension_filter=_ha_ad_filter(path_filter),
    )
    r = client.run_report(req)
    if not r.rows:
        return 0
    return int(r.rows[0].metric_values[0].value)


def fetch_ha_ad_by_page(client, start, end, path_filter=None, limit=15):
    """HA ad impressions broken down by page, highest first.
    Returns [{path, title, impressions}]."""
    req = RunReportRequest(
        property=f"properties/{PROPERTY_ID}",
        dimensions=[Dimension(name="pagePath")],
        metrics=[Metric(name="eventCount")],
        date_ranges=[DateRange(start_date=start, end_date=end)],
        dimension_filter=_ha_ad_filter(path_filter),
        order_bys=[OrderBy(metric=OrderBy.MetricOrderBy(metric_name="eventCount"), desc=True)],
        limit=limit,
    )
    r = client.run_report(req)
    merged = {}
    for row in r.rows:
        page = real_page(row.dimension_values[0].value)  # skip homepage-fallback addresses (see real_page)
        if not page:
            continue
        a = merged.setdefault(page[0], {"path": page[0], "title": page[1], "impressions": 0})
        a["impressions"] += int(row.metric_values[0].value)
    return sorted(merged.values(), key=lambda a: -a["impressions"])


# ---------------------------------------------------------------------------
# Detect edition dates from folder structure
# ---------------------------------------------------------------------------

def pub_start(edition_date_str):
    """First GA4 day of an edition: the Saturday before its Sunday date. John pushes each edition to production
    around 8 PM Saturday (Nov 15, 2026), so its launch traffic falls on the Saturday."""
    return (datetime.strptime(edition_date_str, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")


# Editions go live around 8 PM Saturday Eastern. The GA4 property clock is Central (Chicago): the Nov 15 edition was
# pushed 8:28 PM ET and GA4 logged its first views in hour 19. So 8 PM Eastern = hour 19 in GA4.
PUSH_HOUR = 19


def since_push_filter(edition_date_str):
    """GA4 filter that drops the push Saturday's hours before PUSH_HOUR. Used as a filter (dateHour is not a report
    dimension), so users and sessions stay de-duplicated across the whole range."""
    sat = pub_start(edition_date_str).replace("-", "")
    early = [f"{sat}{h:02d}" for h in range(PUSH_HOUR)]
    return FilterExpression(not_expression=FilterExpression(filter=Filter(
        field_name="dateHour", in_list_filter=Filter.InListFilter(values=early))))


def log_first_edition_hour(client, edition_date_str):
    """Log the first hour the edition's pages had views on push Saturday — checks GA4's clock agrees with PUSH_HOUR."""
    try:
        sat = pub_start(edition_date_str)
        r = run_report(client, sat, sat, dimensions=["dateHour"], metrics=["screenPageViews"],
                       filters=f"/editions/{edition_date_str}/", limit=24)
        hours = sorted((row.dimension_values[0].value[-2:], row.metric_values[0].value) for row in r.rows
                       if int(row.metric_values[0].value) > 0)
        print(f"    edition {edition_date_str}: views by hour on {sat} (GA4 property time, PUSH_HOUR={PUSH_HOUR}): "
              + (", ".join(f"{h}h={v}" for h, v in hours) or "none"))
    except Exception as e:
        print(f"    first-hour check failed: {e}")


def edition_is_live(edition_date_str):
    """True if the production homepage already links this edition (it has been pushed). False on any error."""
    import urllib.request
    try:
        url = f"https://chicagoclassicmag.com/?cb={int(time.time())}"
        req = urllib.request.Request(url, headers={"User-Agent": "ccm-editors-dashboard", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return f"editions/{edition_date_str}/" in r.read().decode("utf-8", "replace")
    except Exception as e:
        print(f"    live check for {edition_date_str} failed: {e}")
        return False


def detect_editions(n=5):
    """Return last n published edition dates (desc). An edition dated tomorrow counts once the production homepage
    links it (the Saturday-night push); other future editions are excluded."""
    editions_dir = os.path.join(os.path.dirname(__file__), '..', 'editions')
    today = date.today()
    all_dates = [d for d in os.listdir(editions_dir) if re.match(r'\d{4}-\d{2}-\d{2}$', d)]
    dates = [d for d in all_dates if datetime.strptime(d, "%Y-%m-%d").date() <= today]
    tomorrow = (today + timedelta(days=1)).strftime("%Y-%m-%d")
    if tomorrow in all_dates and edition_is_live(tomorrow):
        dates.append(tomorrow)
    return sorted(dates, reverse=True)[:n]


# ---------------------------------------------------------------------------
# Comment / vote parsing from Gmail
# ---------------------------------------------------------------------------

def fetch_gmail_votes_comments(cache_path=None):
    """Pull FormSubmit emails and return parsed vote/comment records.

    With cache_path, this is incremental: previously-fetched records are
    loaded from cache_path (keyed by Gmail message id) and only messages
    newer than the latest cached one are fetched from Gmail, instead of
    re-querying and re-parsing the full 365-day window every run. Without
    cache_path, behaves as before (full fetch, no persistence) -- used for
    local one-off runs where there's no persistent checkout to cache into.

    This was the dashboard refresh's actual bottleneck (12-16 min/run,
    thousands of sequential Gmail API calls every single run even though
    most of that history never changes) -- see CLAUDE.md's editors-dashboard
    section, 2026-09-14.
    """
    try:
        from gmail_api import get_access_token, search_messages, get_body, get_metadata
    except ImportError:
        return []

    token = get_access_token()

    cached_by_id = {}
    query_suffix = 'newer_than:365d'
    if cache_path and os.path.exists(cache_path):
        try:
            with open(cache_path, 'r', encoding='utf-8') as f:
                cache = json.load(f)
            cached_by_id = {r['msg_id']: r for r in cache.get('records', []) if r.get('msg_id')}
            last_date = cache.get('last_internal_date')
            if last_date:
                # 3-day overlap buffer in case messages land out of send-order
                # or a prior run was interrupted mid-page; dedup by msg_id
                # below makes re-fetching a few already-cached messages safe.
                cutoff = datetime.fromtimestamp(int(last_date) / 1000) - timedelta(days=3)
                query_suffix = f'after:{cutoff.strftime("%Y/%m/%d")}'
        except (json.JSONDecodeError, KeyError, OSError) as exc:
            print(f"  ⚠ cache at {cache_path} unreadable ({exc}), falling back to full fetch")
            cached_by_id = {}

    # Anchor ALL terms to the subject line — an unscoped "(vote OR comment OR ...)"
    # searches the whole message, so any unrelated email with "Classic Chicago"
    # in its subject and the word "comment" anywhere in a long body (e.g. a
    # forwarded article/story) gets swept in and parses into a blank record.
    msgs = search_messages(
        token,
        '(subject:"Classic Chicago Quick Vote" OR subject:"Classic Chicago Reader Comment" '
        f'OR subject:"Classic Chicago Form Submission") {query_suffix}'
    )

    skipped = 0
    newest_internal_date = 0
    for m in msgs:
        if m['id'] in cached_by_id:
            continue  # already parsed in a prior run
        # get_metadata/get_body already retry transient 5xx errors, but if a
        # single message still fails after retries (e.g. a persistently
        # malformed message), skip it rather than losing the whole run.
        try:
            meta = get_metadata(token, m['id'])
            body = get_body(token, m['id'])
        except Exception as exc:
            skipped += 1
            print(f"  ⚠ skipping message {m['id']}: {exc}")
            continue
        subject = meta.get('Subject', '')
        date_str = meta.get('Date', '')
        internal_date = int(meta.get('internalDate', 0)) if meta.get('internalDate') else 0
        newest_internal_date = max(newest_internal_date, internal_date)

        rec = parse_formsubmit(body, subject, date_str)
        if rec:
            rec['msg_id'] = m['id']
            rec['internal_date'] = internal_date
            cached_by_id[m['id']] = rec
    if skipped:
        print(f"  ⚠ skipped {skipped} of {len(msgs)} messages after retries failed")

    records = list(cached_by_id.values())

    if cache_path:
        last_internal_date = max(
            [r.get('internal_date', 0) for r in records] + [newest_internal_date]
        )
        os.makedirs(os.path.dirname(cache_path) or '.', exist_ok=True)
        with open(cache_path, 'w', encoding='utf-8') as f:
            json.dump({'last_internal_date': last_internal_date, 'records': records}, f)

    return records


def parse_formsubmit(body, subject, date_str):
    """Parse a FormSubmit email body into a structured record."""
    def field(name, text):
        # [ \t]* (not \s*) so an empty field doesn't swallow the newline and
        # bleed into the next field's label (e.g. blank "comment:" followed
        # by "email:" would otherwise capture "email:" as the comment).
        m = re.search(rf'^{name}:[ \t]*(.+)$', text, re.MULTILINE | re.IGNORECASE)
        return m.group(1).strip() if m else ''

    def multiline_field(name, text, next_labels=('email', 'Page', 'Environment')):
        # Comments can legitimately span multiple lines (e.g. a signature on
        # its own line); capture everything up to the next known field label
        # or end of text, instead of stopping at the first newline.
        stop = '|'.join(re.escape(l) for l in next_labels)
        m = re.search(
            rf'^{name}:[ \t]*(.*?)(?:\r?\n(?:{stop}):|\Z)',
            text, re.MULTILINE | re.IGNORECASE | re.DOTALL
        )
        return m.group(1).strip() if m else ''

    env = field('Environment', body)
    if env.lower() == 'dev2':
        return None  # test submission

    vote    = field('vote', body)
    comment = multiline_field('comment', body)
    page    = field('Page', body)
    article_slug = field('article', body)   # old format: article: versailles-jun28

    # Extract URL from Page field: "Title — https://..."
    url = ''
    url_m = re.search(r'https?://\S+', page)
    if url_m:
        url = url_m.group(0).rstrip('/')

    # Extract edition date and slug from URL or article field
    edition_date = ''
    slug = ''
    if url:
        path_m = re.search(r'/editions/(\d{4}-\d{2}-\d{2})/([^/]+)', url)
        if path_m:
            edition_date = path_m.group(1)
            slug = path_m.group(2)
    elif article_slug:
        # Old format: versailles-jun28, sigalit-jun28, etc.
        # Try to map to 2026-06-28
        old_m = re.match(r'^(.+)-(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)(\d+)$', article_slug, re.IGNORECASE)
        if old_m:
            mon_map = {'jan':'01','feb':'02','mar':'03','apr':'04','may':'05','jun':'06',
                       'jul':'07','aug':'08','sep':'09','oct':'10','nov':'11','dec':'12'}
            mon = mon_map.get(old_m.group(2).lower(), '00')
            day = old_m.group(3).zfill(2)
            edition_date = f"2026-{mon}-{day}"
            slug = old_m.group(1)

    # Extract article title from Page field (before " — ")
    title = ''
    if page:
        # Titles contain hyphens and en dashes ("Forty-Seven Sundays", "Home Alone – A …"), so split only
        # on the " | " before the site name, or on the " — " before the URL in older submissions.
        title_m = re.match(r'^(.+?)\s+\|\s', page) or re.match(r'^(.+?)\s+—\s', page)
        if title_m:
            title = title_m.group(1).strip()
        else:
            title = page[:60]
    if not title and slug:
        title = slug.replace('-', ' ').title()

    record_type = 'comment' if comment else 'vote'
    if 'Quick Vote' in subject or 'Form Submission' in subject:
        record_type = 'vote' if not comment else 'comment'

    return {
        "type":         record_type,
        "edition_date": edition_date,
        "slug":         slug,
        "title":        title,
        "vote":         vote.lower() if vote else '',
        "comment":      comment if comment else '',
        "url":          url,
        "raw_date":     date_str,
    }


_TITLE_CACHE = {}


def article_title(edition_date, slug):
    """The article's own <h1> title from the checkout, or '' if the file isn't there.
    Cached vote records keep whatever title was parsed when they were fetched (some were cut at the
    first hyphen: "Forty-Seven Sundays" became "Forty"), so the article file is the better source."""
    key = (edition_date, slug)
    if key not in _TITLE_CACHE:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'editions', edition_date or '', slug or '', 'index.html')
        title = ''
        try:
            with open(path, encoding='utf-8') as f:
                m = re.search(r'<h1 class="article-title">(.*?)</h1>', f.read(), re.S)
            if m:
                title = html_lib.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()
        except OSError:
            pass
        _TITLE_CACHE[key] = title
    return _TITLE_CACHE[key]


def tally_votes_comments(records, edition_date=None):
    """
    Returns:
        by_article: {slug: {title, edition, yes, no, comments: [str]}}
        all_time_leaderboard: [{slug, title, edition, total_comments, yes, no}]
    """
    by_article = {}

    for rec in records:
        if rec is None:
            continue
        # Defensive: a record with no slug couldn't be matched to any article
        # (e.g. an unrelated email that slipped past the Gmail query, or a
        # malformed submission) — skip rather than showing a blank leaderboard row.
        if not rec['slug']:
            continue
        if edition_date and rec['edition_date'] != edition_date:
            continue
        key = (rec['edition_date'], rec['slug'])
        if key not in by_article:
            by_article[key] = {
                "title": article_title(rec['edition_date'], rec['slug']) or rec['title'],
                "edition": rec['edition_date'],
                "slug": rec['slug'],
                "url": rec['url'],
                "yes": 0, "no": 0,
                "comments": []
            }
        art = by_article[key]
        if rec['vote'] == 'yes':
            art['yes'] += 1
        elif rec['vote'] == 'no':
            art['no'] += 1
        # Dedupe: readers sometimes double-submit the same comment (double
        # click, form retry) — only show each distinct comment text once.
        if rec['comment'] and rec['comment'] not in art['comments']:
            art['comments'].append(rec['comment'])
        if rec['url'] and not art['url']:
            art['url'] = rec['url']

    return by_article


# ---------------------------------------------------------------------------
# HTML generation helpers
# ---------------------------------------------------------------------------

def pct_bar(yes, no):
    total = yes + no
    if total == 0:
        return '<span class="muted">No votes</span>'
    pct = round(yes / total * 100)
    return f'''<div class="vote-bar">
      <div class="vote-yes" style="width:{pct}%"></div>
    </div>
    <span class="vote-label">{yes} Yes · {no} No · {pct}% positive</span>'''


def article_row(art, rank=None):
    rank_html = f'<span class="rank">#{rank}</span> ' if rank else ''
    link = f'<a href="https://chicagoclassicmag.com{art["path"]}" target="_blank">{art["title"]}</a>' if art.get("path") else art["title"]
    avg = art.get("avgTime", "—")
    return f'<tr><td>{rank_html}{link}</td><td class="num">{art["pageviews"]:,}</td><td class="num">{art["users"]:,}</td><td class="num">{avg}</td></tr>'


def stat_card(label, value, sub=None):
    sub_html = f'<div class="stat-sub">{sub}</div>' if sub else ''
    return f'<div class="stat-card"><div class="stat-val">{value}</div><div class="stat-label">{label}</div>{sub_html}</div>'


CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Lato', sans-serif; background: #f7f5f0; color: #1a1a1a; line-height: 1.6; }
.container { max-width: 960px; margin: 0 auto; padding: 32px 20px; }
h1 { font-family: 'Playfair Display', serif; font-size: 2rem; letter-spacing: -0.5px; }
h3 { font-size: 0.78rem; text-transform: uppercase; letter-spacing: 1px; color: #888; margin: 24px 0 10px; }
h3:first-child { margin-top: 0; }
.masthead { border-bottom: 3px double #1a1a1a; padding-bottom: 16px; margin-bottom: 0; }
.masthead .meta { font-size: 0.8rem; color: #888; margin-top: 6px; }
.red { color: #c41e3a; }
/* Tab nav */
.tab-nav { display: flex; gap: 0; border-bottom: 2px solid #1a1a1a; margin-bottom: 28px; margin-top: 24px; flex-wrap: wrap; }
.tab-btn { background: none; border: none; cursor: pointer; padding: 10px 18px;
           font-family: 'Lato', sans-serif; font-size: 0.82rem; font-weight: 700;
           text-transform: uppercase; letter-spacing: 0.8px; color: #888;
           border-bottom: 3px solid transparent; margin-bottom: -2px;
           transition: color 0.15s, border-color 0.15s; white-space: nowrap; }
.tab-btn:hover { color: #1a1a1a; }
.tab-btn.active { color: #c41e3a; border-bottom-color: #c41e3a; }
.tab-label { display: block; font-size: 0.65rem; font-weight: 400; color: #bbb; letter-spacing: 0.5px;
             text-transform: none; margin-top: 1px; }
.tab-btn.active .tab-label { color: #e07080; }
/* Tab panels */
.tab-panel { display: none; }
.tab-panel.active { display: block; }
/* Stat cards */
.stat-row { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 24px; }
.stat-card { background: #fff; border: 1px solid #e0ddd8; border-radius: 4px;
             padding: 14px 18px; min-width: 120px; flex: 1; }
.stat-val { font-family: 'Playfair Display', serif; font-size: 1.7rem; color: #1a1a1a; }
.stat-label { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.8px; color: #888; margin-top: 2px; }
.stat-sub { font-size: 0.75rem; color: #aaa; margin-top: 3px; }
/* Tables */
table { width: 100%; border-collapse: collapse; font-size: 0.9rem; }
thead tr { border-bottom: 2px solid #1a1a1a; }
th { text-align: left; padding: 6px 10px; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.8px; color: #888; }
th.num { text-align: center; }
td { padding: 7px 10px; border-bottom: 1px solid #eee; vertical-align: top; }
td.num { text-align: center; color: #555; }
tr:last-child td { border-bottom: none; }
a { color: #c41e3a; text-decoration: none; }
a:hover { text-decoration: underline; }
.rank { color: #aaa; font-size: 0.8rem; }
/* Edition history cards */
.edition-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 12px; margin-bottom: 24px; }
.edition-card { background: #fff; border: 1px solid #ddd; border-radius: 4px; padding: 14px; }
.edition-card h4 { font-family: 'Playfair Display', serif; font-size: 1rem; margin-bottom: 8px; }
.edition-card.current { border-color: #c41e3a; border-width: 2px; }
.edition-mini-stat { display: flex; justify-content: space-between; font-size: 0.82rem;
                     padding: 3px 0; border-bottom: 1px solid #eee; }
.edition-mini-stat:last-of-type { border-bottom: none; }
.edition-top { margin-top: 10px; font-size: 0.78rem; color: #555; }
.edition-top li { padding: 2px 0; }
/* Votes */
.vote-bar { height: 6px; background: #eee; border-radius: 3px; margin: 4px 0; overflow: hidden; display: inline-block; width: 120px; }
.vote-yes { height: 100%; background: #2a7a2a; border-radius: 3px; }
.vote-label { font-size: 0.78rem; color: #666; }
/* Comments */
.comment-block { background: #fafafa; border-left: 3px solid #c41e3a; padding: 10px 14px;
                 margin: 8px 0; font-size: 0.88rem; font-style: italic; color: #444; border-radius: 0 4px 4px 0; }
.article-vote-row { padding: 12px 0; border-bottom: 1px solid #eee; }
.article-vote-row:last-child { border-bottom: none; }
.article-vote-title { font-weight: 700; font-size: 0.9rem; margin-bottom: 6px; }
.no-data { color: #aaa; font-size: 0.88rem; font-style: italic; padding: 12px 0; }
.muted { color: #aaa; font-size: 0.8rem; }
.generated { font-size: 0.75rem; color: #bbb; text-align: right; margin-top: 32px; }
"""

TAB_JS = """
<script>
function showTab(id) {
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  document.querySelector('[data-tab="' + id + '"]').classList.add('active');
  if (history.replaceState) history.replaceState(null, '', '#' + id);
}
window.addEventListener('DOMContentLoaded', function() {
  var hash = location.hash.replace('#','');
  var valid = ['tab1','tab2','tab3','tab4','tab5','tab6'];
  showTab(valid.includes(hash) ? hash : 'tab1');
});
</script>
"""


def _push_label(start):
    return datetime.strptime(start, "%Y-%m-%d").strftime("%b %-d")


def build_section1(client, current_edition, today_str):
    """Current Edition Spotlight."""
    ed_label = datetime.strptime(current_edition, "%Y-%m-%d").strftime("%-m/%-d")
    path_filter = f"/editions/{current_edition}/"

    today = fetch_totals(client, "today", "today")
    start = pub_start(current_edition)
    since = since_push_filter(current_edition)
    log_first_edition_hour(client, current_edition)
    site  = fetch_totals(client, start, today_str, extra_filter=since)
    week  = fetch_totals(client, start, today_str, path_filter=path_filter, extra_filter=since)
    top   = fetch_top_articles(client, start, today_str, path_filter, limit=8, extra_filter=since)

    today_cards = "".join([
        stat_card("Pageviews", f"{today['pageviews']:,}"),
        stat_card("Sessions",  f"{today['sessions']:,}"),
        stat_card("Users",     f"{today['users']:,}"),
        stat_card("Avg. Engagement", today['avgEngagement']),
    ])

    site_cards = "".join([
        stat_card("Pageviews", f"{site['pageviews']:,}"),
        stat_card("Sessions",  f"{site['sessions']:,}"),
        stat_card("Users",     f"{site['users']:,}"),
        stat_card("New Users", f"{site['newUsers']:,}"),
        stat_card("Avg. Engagement", site['avgEngagement']),
    ])

    week_cards = "".join([
        stat_card("Pageviews", f"{week['pageviews']:,}"),
        stat_card("Sessions",  f"{week['sessions']:,}"),
        stat_card("Users",     f"{week['users']:,}"),
        stat_card("New Users", f"{week['newUsers']:,}"),
        stat_card("Avg. Engagement", week['avgEngagement']),
    ])

    top_rows = "\n".join(article_row(a, i+1) for i, a in enumerate(top[:8]))

    return f"""
    <h3>Today ({today_str}) — whole site</h3>
    <div class="stat-row">{today_cards}</div>

    <h3>Since Publication (Saturday {_push_label(start)}, 8 PM – now) — whole site</h3>
    <div class="stat-row">{site_cards}</div>

    <h3>Since Publication — this edition's articles only</h3>
    <div class="stat-row">{week_cards}</div>
    <p class="no-data">"Whole site" counts every page: homepage, DateBook, Astrochart, About and older editions.
    "This edition's articles" counts only pages under /editions/{current_edition}/, so it is always the smaller number.
    Both count from 8 PM Eastern on the Saturday the edition went live.</p>

    <h3>Top Articles This Edition</h3>
    <table>
      <thead><tr><th>Article</th><th class="num">Pageviews</th><th class="num">Users</th><th class="num">Avg. Time</th></tr></thead>
      <tbody>{top_rows}</tbody>
    </table>
"""


def build_section2(client, editions_list, today_str):
    """Edition History — last 4 editions."""
    cards_html = ""

    for i, ed in enumerate(editions_list[:4]):
        ed_date = ed
        start   = pub_start(ed)  # Saturday push through the Friday before the next edition's push
        ed_end  = min(today_str, (datetime.strptime(editions_list[i-1], "%Y-%m-%d") - timedelta(days=2)).strftime("%Y-%m-%d")
                      ) if i else today_str
        label = datetime.strptime(ed_date, "%Y-%m-%d").strftime("%-m/%-d")
        pf = f"/editions/{ed_date}/"
        totals = fetch_totals(client, start, ed_end, path_filter=pf)
        top3   = fetch_top_articles(client, start, ed_end, pf, limit=5)[:3]

        is_current = "current" if i == 0 else ""
        current_tag = '<span class="red"> ← current</span>' if i == 0 else ""

        mini_stats = "".join(f'<div class="edition-mini-stat"><span>{k}</span><span>{v}</span></div>'
            for k, v in [
                ("Pageviews",   f"{totals['pageviews']:,}"),
                ("Sessions",    f"{totals['sessions']:,}"),
                ("New Users",   f"{totals['newUsers']:,}"),
                ("Avg. Engage", totals['avgEngagement']),
            ])

        top_items = "".join(
            f'<li>{a["title"]} <span class="muted">({a["pageviews"]} pv · {a["avgTime"]})</span></li>'
            for a in top3
        )

        cards_html += f"""
<div class="edition-card {is_current}">
  <h4>{label}{current_tag}</h4>
  {mini_stats}
  <div class="edition-top"><strong>Top articles:</strong><ol style="padding-left:16px;margin-top:4px">{top_items}</ol></div>
</div>"""

    return f"""
    <div class="edition-grid">{cards_html}</div>
"""


def build_section3(client, today_str):
    """All-Time Site Stats."""
    totals = fetch_totals(client, SITE_LAUNCH, today_str)
    top10  = fetch_top_articles(client, SITE_LAUNCH, today_str, "/editions/", limit=12)[:10]

    cards = "".join([
        stat_card("Total Pageviews", f"{totals['pageviews']:,}", f"since {SITE_LAUNCH}"),
        stat_card("Total Users",     f"{totals['users']:,}"),
        stat_card("Total Sessions",  f"{totals['sessions']:,}"),
    ])

    rows = "\n".join(article_row(a, i+1) for i, a in enumerate(top10))

    return f"""
    <div class="stat-row">{cards}</div>
    <h3>All-Time Top 10 Articles by Pageviews</h3>
    <table>
      <thead><tr><th>Article</th><th class="num">Pageviews</th><th class="num">Users</th><th class="num">Avg. Time</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
"""


def build_section4(records, current_edition):
    """Comment & Vote Stats for Current Edition."""
    ed_label = datetime.strptime(current_edition, "%Y-%m-%d").strftime("%-m/%-d")
    by_article = tally_votes_comments(records, edition_date=current_edition)

    if not by_article:
        body = '<p class="no-data">No votes or comments recorded yet for this edition.</p>'
    else:
        body = ""
        for key, art in sorted(by_article.items(), key=lambda x: -(x[1]['yes']+x[1]['no'])):
            title_link = f'<a href="{art["url"]}" target="_blank">{art["title"]}</a>' if art.get("url") else art["title"]
            comments_html = ""
            if art['comments']:
                comments_html = "".join(f'<div class="comment-block">{c}</div>' for c in art['comments'])
            else:
                comments_html = '<span class="muted">No written comments.</span>'

            body += f"""
<div class="article-vote-row">
  <div class="article-vote-title">{title_link}</div>
  {pct_bar(art['yes'], art['no'])}
  <div style="margin-top:8px">{comments_html}</div>
</div>"""

    return body


def build_section5(records):
    """All-Time Comment Leaderboard."""
    all_articles = tally_votes_comments(records)  # no edition filter

    if not all_articles:
        body = '<p class="no-data">No comment data available.</p>'
    else:
        ranked = sorted(all_articles.values(), key=lambda x: -(len(x['comments'])))
        rows = ""
        for i, art in enumerate(ranked[:20]):
            ed = art['edition']
            ed_label = datetime.strptime(ed, "%Y-%m-%d").strftime("%-m/%-d") if ed else "?"
            title_link = f'<a href="{art["url"]}" target="_blank">{art["title"]}</a>' if art.get("url") else art["title"]
            rows += f"""<tr>
  <td><span class="rank">#{i+1}</span> {title_link}</td>
  <td class="num">{ed_label}</td>
  <td class="num">{len(art['comments'])}</td>
  <td class="num">{art['yes']}</td>
  <td class="num">{art['no']}</td>
</tr>"""

        body = f"""<table>
  <thead><tr>
    <th>Article</th><th class="num">Edition</th>
    <th class="num">Comments</th><th class="num">Yes</th><th class="num">No</th>
  </tr></thead>
  <tbody>{rows}</tbody>
</table>"""

    return body


def build_section6(client, current_edition, today_str):
    """Heritage Auctions Ad Impressions — folds in tools/ha_ad_report.py.

    Impressions only fire on production, so a fresh property (or an edition
    whose articles carry no ad) legitimately reports zero — say so rather
    than showing an empty table.
    """
    thirty_days_ago = (date.today() - timedelta(days=30)).strftime("%Y-%m-%d")

    all_time = fetch_ha_ad_total(client, SITE_LAUNCH, today_str)
    if all_time == 0:
        return ('<p class="no-data">No Heritage Auctions ad impressions recorded. '
                'The <code>ha_ad_impression</code> event only fires on production '
                '(GA4 is disabled on dev and dev2).</p>')

    last_30  = fetch_ha_ad_total(client, thirty_days_ago, today_str)
    edition  = fetch_ha_ad_total(client, pub_start(current_edition), today_str,
                                 path_filter=f"/editions/{current_edition}/") if current_edition else 0
    by_page  = fetch_ha_ad_by_page(client, thirty_days_ago, today_str, limit=15)

    ed_label = datetime.strptime(current_edition, "%Y-%m-%d").strftime("%-m/%-d") if current_edition else "—"

    cards = "".join([
        stat_card("This Edition", f"{edition:,}", f"edition {ed_label}, since publication"),
        stat_card("Last 30 Days", f"{last_30:,}", f"{thirty_days_ago} – {today_str}"),
        stat_card("All-Time",     f"{all_time:,}", f"since {SITE_LAUNCH}"),
    ])

    if by_page:
        rows = "\n".join(
            f'<tr><td><span class="rank">#{i+1}</span> '
            f'<a href="https://chicagoclassicmag.com{p["path"]}" target="_blank">{p["title"]}</a></td>'
            f'<td class="num">{p["impressions"]:,}</td></tr>'
            for i, p in enumerate(by_page)
        )
        table = f"""
    <h3>Impressions by Page — Last 30 Days</h3>
    <table>
      <thead><tr><th>Page</th><th class="num">Impressions</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>"""
    else:
        table = '<p class="no-data">No impressions in the last 30 days.</p>'

    return f"""
    <div class="stat-row">{cards}</div>{table}
"""


# ---------------------------------------------------------------------------
# Video views (Francesco's Iguazú video, Nov 15, 2026, and any later article video)
# ---------------------------------------------------------------------------
# The article's player sends GA4 events named video_* (see
# editions/2026-11-15/francesco-iguazu/index.html). Custom definitions registered in GA4 on Nov 14, 2026:
# dimensions customEvent:video_percent, customEvent:method, customEvent:article; metric customEvent:seconds_watched.
# They only count from that date and GA4 reports lag about a day, so every breakdown degrades to a note.

VIDEO_SINCE = "2026-11-14"
VIDEO_OTHER_EVENTS = [
    ("video_pause", "Pauses"), ("video_resume", "Resumes"), ("video_seek", "Skips (seek)"),
    ("video_unmute", "Sound turned up/on"), ("video_mute", "Muted"), ("video_fullscreen", "Full screen"),
    ("video_pip", "Picture-in-picture"), ("video_speed", "Speed changes"), ("video_error", "Playback errors"),
]


def _video_filter(event_name=None):
    f = Filter(field_name="eventName",
               string_filter=(Filter.StringFilter(value=event_name) if event_name
                              else Filter.StringFilter(match_type="BEGINS_WITH", value="video_")))
    return FilterExpression(filter=f)


def _report(client, dims, metrics, start, end, flt, limit=200):
    req = RunReportRequest(
        property=f"properties/{PROPERTY_ID}",
        dimensions=[Dimension(name=d) for d in dims],
        metrics=[Metric(name=m) for m in metrics],
        date_ranges=[DateRange(start_date=start, end_date=end)],
        dimension_filter=flt,
        limit=limit,
    )
    return client.run_report(req).rows


def fetch_video_events(client, start, end):
    """{pagePath: {"title": str, "events": {eventName: (count, users)}}} for every page that sent video_* events."""
    out = {}
    for row in _report(client, ["pagePath", "pageTitle", "eventName"], ["eventCount", "totalUsers"],
                       start, end, _video_filter()):
        path, title, ev = (v.value for v in row.dimension_values)
        real = real_page(path)
        if not real:  # homepage-fallback address (see real_page); the player only exists on real pages
            continue
        path, title = real
        page = out.setdefault(path, {"title": title, "events": {}})
        c, u = (int(v.value) for v in row.metric_values)
        oc, ou = page["events"].get(ev, (0, 0))
        page["events"][ev] = (oc + c, max(ou, u))  # a page can appear under two titles; users can't be summed safely
    return out


def _video_breakdown(client, event, dim, start, end, path):
    """{dimension value: users} for one video event on one page, or None if the custom dimension isn't queryable."""
    flt = FilterExpression(and_group=FilterExpressionList(expressions=[
        _video_filter(event),
        FilterExpression(filter=Filter(field_name="pagePath", string_filter=Filter.StringFilter(value=path))),
    ]))
    try:
        rows = _report(client, [dim], ["totalUsers"], start, end, flt)
    except Exception as e:  # custom definition missing or not yet populated
        print(f"    video breakdown {event}/{dim} unavailable: {e}")
        return None
    return {r.dimension_values[0].value: int(r.metric_values[0].value) for r in rows}


def _video_seconds(client, start, end, path):
    flt = FilterExpression(and_group=FilterExpressionList(expressions=[
        _video_filter("video_watch_time"),
        FilterExpression(filter=Filter(field_name="pagePath", string_filter=Filter.StringFilter(value=path))),
    ]))
    try:
        rows = _report(client, [], ["customEvent:seconds_watched"], start, end, flt)
    except Exception as e:
        print(f"    video seconds unavailable: {e}")
        return None
    return int(float(rows[0].metric_values[0].value)) if rows else 0


def _pct(n, d):
    return f"{round(100 * n / d)}%" if d else "—"


def _mmss(seconds):
    return f"{seconds // 60}:{seconds % 60:02d}"


def build_video_section(client, today_str):
    """Video Views — one block per article page that has a video."""
    try:
        pages = fetch_video_events(client, VIDEO_SINCE, today_str)
    except Exception as e:
        print(f"    video events unavailable: {e}")
        return '<p class="no-data">Video stats could not be loaded from GA4 this run.</p>'
    if not pages:
        return ('<p class="no-data">No video views recorded yet. Video events only fire on the live site, '
                'and GA4 reports usually lag several hours to a day behind.</p>')

    blocks = []
    for path, page in sorted(pages.items(), key=lambda kv: -kv[1]["events"].get("video_start", (0, 0))[1]):
        ev = page["events"]
        seen = ev.get("video_impression", (0, 0))[1]
        started = ev.get("video_start", (0, 0))[1]
        plays = ev.get("video_start", (0, 0))[0]
        finished = ev.get("video_complete", (0, 0))[1]
        seconds = _video_seconds(client, VIDEO_SINCE, today_str, path)
        title = page["title"].split(" | ")[0]

        cards = "".join([
            stat_card("Saw the Video", f"{seen:,}", "readers who scrolled to it"),
            stat_card("Pressed Play", f"{started:,}", f"{_pct(started, seen)} of those who saw it · {plays:,} plays"),
            stat_card("Watched to the End", f"{finished:,}", f"{_pct(finished, started)} of viewers"),
            stat_card("Time Watched", _mmss(seconds) if seconds is not None else "—",
                      (f"avg {_mmss(seconds // started)} per viewer" if seconds and started else "minutes:seconds, all viewers")),
        ])

        prog = _video_breakdown(client, "video_progress", "customEvent:video_percent", VIDEO_SINCE, today_str, path)
        if prog:
            steps = [("Started", started)] + [(f"{m}%", prog.get(str(m), 0)) for m in (10, 25, 50, 75, 90)] + [("End", finished)]
            top = max([n for _, n in steps] + [1])
            bars = "".join(
                f'<tr><td>{lbl}</td><td><div style="background:#c41e3a;height:10px;border-radius:2px;'
                f'width:{max(2, round(100 * n / top))}%"></div></td><td class="num">{n:,}</td></tr>'
                for lbl, n in steps)
            funnel = f"""
    <h3>How Far Viewers Watched</h3>
    <table><thead><tr><th>Reached</th><th style="width:60%"></th><th class="num">Viewers</th></tr></thead>
      <tbody>{bars}</tbody></table>"""
        else:
            funnel = '<p class="no-data">How-far-watched breakdown not available yet (GA4 custom dimension still filling in).</p>'

        meth = _video_breakdown(client, "video_start", "customEvent:method", VIDEO_SINCE, today_str, path)
        labels = {"play_button": "Red play button", "controls": "Player controls"}
        meth_html = ""
        if meth:
            meth_html = "<h3>How Viewers Started It</h3><table><tbody>" + "".join(
                f'<tr><td>{labels.get(k, k)}</td><td class="num">{n:,}</td></tr>'
                for k, n in sorted(meth.items(), key=lambda kv: -kv[1]) if k not in ("(not set)", "")) + "</tbody></table>"

        others = "".join(
            f'<tr><td>{lbl}</td><td class="num">{ev[e][0]:,}</td><td class="num">{ev[e][1]:,}</td></tr>'
            for e, lbl in VIDEO_OTHER_EVENTS if e in ev)
        other_html = (f"<h3>Other Interactions</h3><table><thead><tr><th>Action</th><th class=\"num\">Times</th>"
                      f"<th class=\"num\">Readers</th></tr></thead><tbody>{others}</tbody></table>") if others else ""

        blocks.append(f"""
    <h3 style="margin-top:6px"><a href="https://chicagoclassicmag.com{path}" target="_blank">{title}</a></h3>
    <div class="stat-row">{cards}</div>{funnel}{meth_html}{other_html}""")

    return "\n".join(blocks) + (f'\n    <p class="no-data" style="margin-top:10px">Since {VIDEO_SINCE}. '
                                'Readers are counted per event, so a reader who watched twice counts once. '
                                'GA4 reports lag several hours to a day.</p>')


# ---------------------------------------------------------------------------
# How far readers got (read-depth.js, live from Nov 15, 2026)
# ---------------------------------------------------------------------------
# Article pages load /read-depth.js, which sends article_open and article_read_25/_50/_75/_100 (the bottom of the
# screen passed that share of .article-body). The milestone is in the event name, so no custom definitions are
# needed. Time reading is GA4's built-in userEngagementDuration (foreground time) per page, available for any date.

READ_SINCE = "2026-11-15"
READ_MARKS = [("article_read_25", "25%"), ("article_read_50", "Halfway"), ("article_read_75", "75%"),
              ("article_read_100", "Finished")]


def _path_prefix_filter(prefix):
    return FilterExpression(filter=Filter(field_name="pagePath",
                                          string_filter=Filter.StringFilter(match_type="BEGINS_WITH", value=prefix)))


def fetch_read_depth(client, start, end, prefix):
    """{pagePath: {eventName: users}} for article_* events on pages under prefix."""
    flt = FilterExpression(and_group=FilterExpressionList(expressions=[
        FilterExpression(filter=Filter(field_name="eventName",
                                       string_filter=Filter.StringFilter(match_type="BEGINS_WITH", value="article_"))),
        _path_prefix_filter(prefix),
    ]))
    out = {}
    for row in _report(client, ["pagePath", "eventName"], ["totalUsers"], start, end, flt, limit=1000):
        path, ev = (v.value for v in row.dimension_values)
        real = real_page(path)
        if not real:
            continue
        page = out.setdefault(real[0], {})
        page[ev] = max(page.get(ev, 0), int(row.metric_values[0].value))  # /x and /x/ can both appear
    return out


def fetch_reading_time(client, start, end, prefix):
    """{pagePath: (title, engaged seconds, active users)} for real pages under prefix."""
    out = {}
    for row in _report(client, ["pagePath"], ["userEngagementDuration", "activeUsers"], start, end,
                       _path_prefix_filter(prefix), limit=500):
        real = real_page(row.dimension_values[0].value)
        if not real:
            continue
        path, title = real
        secs, users = float(row.metric_values[0].value), int(row.metric_values[1].value)
        _, os_, ou = out.get(path, (title, 0.0, 0))
        out[path] = (title, os_ + secs, ou + users)
    return out


def build_reading_section(client, edition_date, today_str):
    """How Far Readers Got — one row per article in the latest published edition."""
    prefix = f"/editions/{edition_date}/"
    skip = ("/datebook", "/daily-star")
    try:
        times = fetch_reading_time(client, pub_start(edition_date), today_str, prefix)
        depth = fetch_read_depth(client, max(READ_SINCE, pub_start(edition_date)), today_str, prefix)
    except Exception as e:
        print(f"    reading stats unavailable: {e}")
        return '<p class="no-data">Reading stats could not be loaded from GA4 this run.</p>'
    paths = [p for p in set(times) | set(depth) if p.rstrip("/") != prefix.rstrip("/") and not any(s in p for s in skip)]
    if not paths:
        return '<p class="no-data">No article reading recorded yet for this edition. GA4 reports lag several hours to a day.</p>'

    def opened(p):
        return depth.get(p, {}).get("article_open", 0)

    rows = []
    for p in sorted(paths, key=lambda p: (-opened(p), -times.get(p, ("", 0, 0))[2])):
        title, secs, users = times.get(p, (slug_to_title(p), 0, 0))
        title = title.split(" | ")[0]
        d, o = depth.get(p, {}), opened(p)
        cells = "".join(
            f'<td class="num">{d.get(ev, 0):,}<br><span style="font-size:0.75rem;color:#999">{_pct(d.get(ev, 0), o)}</span></td>' if o
            else '<td class="num">—</td>' for ev, _ in READ_MARKS)
        avg = _mmss(int(secs // users)) if users else "—"
        rows.append(f'<tr><td><a href="https://chicagoclassicmag.com{p}" target="_blank">{html_lib.escape(title)}</a></td>'
                    f'<td class="num">{o:,}</td>{cells}<td class="num">{avg}</td></tr>')
    head = "".join(f'<th class="num">{lbl}</th>' for _, lbl in READ_MARKS)
    return f"""
    <table><thead><tr><th>Article</th><th class="num">Opened</th>{head}<th class="num">Avg time reading</th></tr></thead>
      <tbody>{''.join(rows)}</tbody></table>
    <p class="no-data" style="margin-top:10px">Opened, 25%, Halfway, 75% and Finished count readers since {READ_SINCE},
    when tracking began; percentages are of readers who opened the article. "Finished" means they scrolled to its
    last line. Avg time reading is time with the page open and in front, per reader (minutes:seconds), over the
    whole edition. GA4 reports lag several hours to a day.</p>"""


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--edition', default=None, help='Edition date YYYY-MM-DD (default: most recent)')
    parser.add_argument('--output',  default='editors/stats.html', help='Output HTML file path')
    args = parser.parse_args()

    today_str = date.today().strftime("%Y-%m-%d")

    # Detect editions
    editions = detect_editions(5)
    if not editions:
        print("Error: no edition folders found in editions/")
        sys.exit(1)

    current_edition = args.edition or editions[0]
    print(f"→ Current edition: {current_edition}")
    print(f"→ Today: {today_str}")
    print(f"→ Building stats page…")

    client = ga4_client()

    print("  Fetching Section 1 (Current Edition Spotlight)…")
    s1 = build_section1(client, current_edition, today_str)

    print("  Fetching Section 2 (Edition History)…")
    s2 = build_section2(client, editions, today_str)

    print("  Fetching Section 3 (All-Time Stats)…")
    s3 = build_section3(client, today_str)

    print("  Fetching comment/vote data from Gmail…")
    records = fetch_gmail_votes_comments()
    print(f"  → {len(records)} vote/comment records found")

    print("  Building Section 4 (Comment Stats)…")
    s4 = build_section4(records, current_edition)

    print("  Building Section 5 (All-Time Leaderboard)…")
    s5 = build_section5(records)

    print("  Fetching Section 6 (Heritage Auctions Ad)…")
    s6 = build_section6(client, current_edition, today_str)

    generated_at = datetime.now().strftime("%-m/%-d/%Y at %-I:%M %p ") + time.strftime("%Z")
    ed_label = datetime.strptime(current_edition, "%Y-%m-%d").strftime("%B %-d, %Y")

    ed_label_short = edition_label(current_edition)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Stats Dashboard — {ed_label} | Classic Chicago Magazine</title>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Lato:wght@300;400;700&display=swap" rel="stylesheet">
  <style>{CSS}</style>
</head>
<body>
<div class="container">
  <div class="masthead">
    <h1>Classic Chicago Magazine</h1>
    <div style="font-family:'Playfair Display',serif; font-size:1.1rem; color:#888; margin-top:4px">Stats Dashboard</div>
    <div class="meta">Current edition: <strong>{ed_label}</strong> &nbsp;·&nbsp; Generated {generated_at}</div>
  </div>

  <nav class="tab-nav">
    <button class="tab-btn active" data-tab="tab1" onclick="showTab('tab1')">
      Current Edition<span class="tab-label">Edition {ed_label_short}</span>
    </button>
    <button class="tab-btn" data-tab="tab2" onclick="showTab('tab2')">
      Edition History<span class="tab-label">Last 4 editions</span>
    </button>
    <button class="tab-btn" data-tab="tab3" onclick="showTab('tab3')">
      All-Time Stats<span class="tab-label">Since launch</span>
    </button>
    <button class="tab-btn" data-tab="tab4" onclick="showTab('tab4')">
      Votes &amp; Comments<span class="tab-label">Edition {ed_label_short}</span>
    </button>
    <button class="tab-btn" data-tab="tab5" onclick="showTab('tab5')">
      Comment Leaderboard<span class="tab-label">All editions</span>
    </button>
    <button class="tab-btn" data-tab="tab6" onclick="showTab('tab6')">
      Heritage Auctions Ad<span class="tab-label">Impressions</span>
    </button>
  </nav>

  <div id="tab1" class="tab-panel active">{s1}</div>
  <div id="tab2" class="tab-panel">{s2}</div>
  <div id="tab3" class="tab-panel">{s3}</div>
  <div id="tab4" class="tab-panel">{s4}</div>
  <div id="tab5" class="tab-panel">{s5}</div>
  <div id="tab6" class="tab-panel">{s6}</div>

  <div class="generated">Data from GA4 Property 523654462 · dev2 internal only</div>
</div>
{TAB_JS}
</body>
</html>"""

    output_path = args.output
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else '.', exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"✓ Written to {output_path}")


if __name__ == "__main__":
    main()
