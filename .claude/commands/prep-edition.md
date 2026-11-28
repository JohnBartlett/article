# /prep-edition

Run when Judy sends the article list for a new edition. Creates the full folder skeleton,
article stubs, nav chain, homepage shell, and STATUS.md before any content arrives. This is
always the first step — before `/new-edition`, before any emails are processed.

## Input

Judy's article list — titles, authors, and publication order. Usually arrives as a plain-text
email. Example:

    May 3 edition:
    1. Bill Kurtis — David Sweet
    2. Origami exhibition — Jen Huang
    3. St. James Episcopal — Judy
    4. Facets — Sydney Armstrong
    5. Philip Vidal About the Town
    6. DateBook — Annie

## Step 0 — Reconcile lineup emails

On dev2, read the latest `### Check` header in `EMAIL_LOG.md`. Search `subject:"Line up"` and Judy's "tentative order" emails since the last edition published. List every article present in one lineup but not another and ask Judy about the gaps in one message. Use coordinators and authors from the earlier lineup before asking her for them.

## Step 1 — Parse the list

Convert Judy's list into a structured table:

| Order | Slug | Working Title | Author ID | Status |
|---|---|---|---|---|
| 1 | bill-kurtis | Bill Kurtis | david-sweet | Active |
| 2 | origami | Origami Exhibition | jen-huang | Active |
| 3 | st-james | St. James Episcopal | judycbross | Active |
| 4 | facets | Facets Children's Programs | sydney-armstrong | Active |
| 5 | about-the-town | About the Town | philip-vidal | Active |
| 6 | datebook | DateBook | annie-delfosse | Active |

Rules:
- Slug = lowercase, hyphenated, 3–4 words max
- Author ID = matches existing `about.html#` anchor
- Order = keyboard nav order; hero = 1
- DateBook always gets slug `datebook`
- Articles Judy marks as "hold", "TBD", or "not yet" = Status: Held
- If an author/subject in the list is ambiguous (e.g. unclear who's actually writing a piece
  about a named person), don't guess — hold that slot as Status: Pending Clarification and
  flag it in STATUS.md rather than assigning a folder/slug you might have to rename later

**Held articles:** Log in `future-articles.html` only — do NOT create a folder or stub.

**Check new authors:** For any author not previously published, verify their `about.html#anchor`
exists: `grep -n "id=\"author-id\"" about.html`. If missing, flag it — the byline link will be
broken until it's added.

## Step 2 — Create edition folder, copy DateBook and Astrochart

```bash
EDITION=2026-05-03
PREV=2026-04-26
mkdir -p editions/$EDITION
```

Copy the DateBook and Astrochart folders from the previous edition — both are persistent and must exist in every edition:

```bash
cp -r editions/$PREV/datebook editions/$EDITION/datebook
cp -r editions/$PREV/daily-star-MONTH editions/$EDITION/daily-star-MONTH
```

Update the title/date in both `index.html` files. If the Astrochart folder name changes (e.g. `daily-star-may` → `daily-star-june`), rename accordingly.

**Do not skip this step.** A missing datebook or daily-star folder causes a live 404 on nav links in every article.

For each active article, copy the template and fill in the stub:

```bash
mkdir -p editions/$EDITION/bill-kurtis
cp _template/article.html editions/$EDITION/bill-kurtis/index.html
```

Fill in each stub:
- `<title>` and `<h1>` — working title
- Byline — author name linked to `../../../about.html#author-id`
- Prev/next nav — correct slugs in order:
  - First article: prev → `../../../index.html` (root homepage), next → `../second-slug/`
  - Middle articles: prev → `../prev-slug/`, next → `../next-slug/`
  - Last article: prev → `../prev-slug/`, next → `../../../index.html` (root homepage)
- Nav thumbnails — include `<img src="../thumb-placeholder.jpg">` in each prev/next link so verify_edition.py doesn't flag them as missing
- Hero image — omit `src` or use a placeholder
- Body — `<p style="color:#999; font-style:italic;">[Article text coming soon]</p>`
- GA4 disabled (already in template — do not change)
- `<!-- dev2-only -->` internal nav block

## Step 3 — Update root index.html

- Change date line to new edition date
- Replace hero with article #1 (placeholder image OK); hero meta = `By [Author Name]` only — no date
- Replace card grid with all active articles (placeholder images OK)
- Move previous current edition to Past Editions footer (keep ~4 past editions)
- Update DateBook nav link: `editions/YYYY-MM-DD/datebook/`
- Update Astrochart nav link: `editions/YYYY-MM-DD/daily-star-MONTH/`

Verify both links point to the new edition: `grep -E "datebook|daily-star" index.html`

## Step 4 — Log articles in future-articles.html

Update the pending table with every article — active and held:

| Article | Author | Status | Source | Notes |
|---|---|---|---|---|
| Bill Kurtis | David Sweet | Pending | Email | |
| Origami | Jen Huang | Pending | Email via Annie | |
| DateBook | Annie Delfosse | Pending | Email | Arrives last |
| [Held article] | Author | Held | — | Reason if known |

## Step 5 — Create editions/YYYY-MM-DD/STATUS.md

This is the live source of truth for the edition's build progress — replaces the old
`editors/edition.html`/`editors/index.html` pages (removed Jun 22, 2026; do not recreate them
on dev2). It's read directly by `editors/dashboard.html` on the `editors` branch and by anyone
picking up the edition mid-build.

**Three of these headings are machine-parsed — get them exactly right.**
`tools/build_editors_dashboard.py`'s `parse_status_md()` reads `## Lineup`,
`## Pending Deliveries`, and `## Blockers`, and nothing else. Miss them and the dashboard
silently falls back to a bare folder scan: slugs auto-titled from directory names, `—` in the
Author and Coordinator columns, and "Nothing tracked" under Decisions Needed. Every STATUS.md
before Sept 13, 2026 was missing them, which is why the live Article Status table showed blank
authors for months. Structure:

```markdown
# [Month Day, Year] Edition — Status

_Updated: YYYY-MM-DD_

[One-line summary of where the edition stands.]

## Judy's official lineup (`msg-id`, received YYYY-MM-DD)

Nav chain order (hero → last):
1. `slug` — Title by Author
2. ...

## Lineup

| Order | Slug | Title | Author | Coordinator |
|---|---|---|---|---|
| 1 | slug | Title | Author Name | Who is sending it (Emma / Annie / Ana / Judy to John) |

## Pending Deliveries

- **Title** (Author) — who owes it and what's still missing. Not received.
- **New author's bio** — needed for about.html; the byline link is dead until it exists.

## Blockers

- **Anything that stops the build** — ambiguous authorship, an unanswered editorial question,
  a lineup that hasn't been finalized, missing Astrochart content for next month.

## Articles

| Slug | Title | Author | HTML | Photos | Notes |
|------|-------|--------|------|--------|-------|
| slug | Title | Author | Placeholder | — | Awaiting content from X |

## Notes

- Nav chain order (hero → last): ...
- Any pending clarifications (e.g. ambiguous authorship), decisions needed, held articles
```

Parser requirements, all of which are easy to break by hand:

- `## Lineup` must have **exactly five columns** in that order (`Order | Slug | Title | Author |
  Coordinator`). Fewer and the row is skipped silently.
- It needs a header row **and** a separator row — the parser drops the first two rows.
- No `|` inside a cell, and no em-dash-only slug: `datebook`, `astrochart`, and anything
  starting `daily-star` are filtered out deliberately, so leave them out of this table (they
  still belong in `## Articles`).
- `## Pending Deliveries` and `## Blockers` need a **blank line after the heading**, then
  `-` bullets. `**bold**` is converted to `<strong>`; nothing else is.
- Both sections stop at the next `## ` heading, so don't nest anything under them.

`## Articles` and `## Notes` are for humans only — the dashboard ignores them. Keep the fuller
per-article detail (message IDs, photo counts, caption decisions) there.

At prep time, every article row starts as `Placeholder` / `—`. Update this file every time
content arrives during `/new-edition` — this is how progress gets tracked now, not a separate
editors page. Prune `## Pending Deliveries` and `## Blockers` as items land or get answered;
they're what the editors dashboard shows under Decisions Needed, so a stale entry there reads
as an open blocker to everyone looking at the page.

**Verify the parse before moving on** — a broken table looks fine in Markdown:

```bash
source .venv/bin/activate   # build_editors_dashboard imports the GA4 client at module load
python3 -c "
import sys; sys.path.insert(0, 'tools')
import build_editors_dashboard as bed
ed = bed.find_current_edition(); sd = bed.parse_status_md(ed)
print('edition:', ed, '| lineup rows:', len(sd['lineup']),
      '| pending:', len(sd['pending']), '| blockers:', len(sd['blockers']))
[print('  ', e['order'], e['slug'], '|', e['author'], '|', e['coordinator']) for e in sd['lineup']]
"
```

`lineup rows` must equal the number of articles in the nav chain, and every row must show a
real author and coordinator. If it prints 0 rows, the table shape is wrong.

## Step 5b — No leftover template placeholders (CLAUDE.md mistake #65)

```bash
grep -rlE 'ARTICLE_(TITLE|SUBTITLE)|INTRO_PARAGRAPH|AUTHOR_(NAME|ANCHOR)|EDITION_DATE|(PREV|NEXT)_(SLUG|TITLE)|HERO_(IMAGE|ALT|CAPTION)|BODY_CONTENT|daily-star-MONTH' editions/$EDITION/
```

Must return nothing. Delete unused placeholder lines (e.g. `<p class="article-subtitle">ARTICLE_SUBTITLE</p>`,
`<p class="article-intro">INTRO_PARAGRAPH</p>`) rather than leaving them; replace `daily-star-MONTH` with the real
folder name. `WRITER_THRESHOLD` is a real JS variable — leave it.

## Step 6 — Commit and push

```bash
git add editions/$EDITION/ index.html future-articles.html
git commit -m "Prep YYYY-MM-DD edition: skeleton + stubs for N articles"
git push origin dev2
```

## Step 7 — Deploy Vercel preview

```bash
PREVIEW_URL=$(vercel deploy --yes 2>&1 | grep -oE 'https://article-[a-z0-9]+-johns-projects-e5fce345\.vercel\.app' | head -1)
vercel alias set ${PREVIEW_URL} article-dev2.vercel.app
```

The stable alias `https://article-dev2.vercel.app` always points to the latest dev2 deploy —
no per-article or per-edition preview links to update anywhere else.

## Step 8 — Email Judy

Draft a confirmation email and **show it to the user before sending**:

**To:** judycbross@aol.com
**Subject:** Classic Chicago — [Month Day] Edition Structure Ready

Body: confirm edition is prepped, list each article with its author and expected source,
note any held or pending-clarification articles, include the dev2 preview URL. Style:
`Dear Judy,` / `Cheers, John` / first person.

Ask: "Should I send this?" — do not send until confirmed.

## Notes

- **Articles already built before prep (Nov 28, 2026):** skip the stubs. Rewrite each article's `edition-nav` block and `prevUrl`/`nextUrl` from the order; make each `navthumb.jpg` as a 140×140 crop of the card photo (`ImageOps.exif_transpose` first; centred for landscape, from 30% down for portrait); update the homepage (date line, hero, cards, Past Editions: add last week, keep five) and the root pages' DateBook/Astrochart links; run `tools/build_edition_landing.py <last week>`. If `about.html` has another session's uncommitted edits, follow CLAUDE.md #88 before `edition_checks.py` writes its popups.
- Never wait for content before running prep — the skeleton enables parallel work
- Nav chain must be wired correctly from the start; don't leave it for Build
- If Judy's list changes after prep (article added, held, or slug renamed): update stubs,
  rewire nav chain for affected articles, update edition homepage, root index.html, and STATUS.md
- If an article is held after its folder was created: remove the folder, rewire nav chain,
  move to future-articles.html as Held, remove its row from STATUS.md
- `editors/edition.html` and `editors/index.html` no longer exist — do not recreate them on
  dev2. The `editors` branch's `editors/dashboard.html` reads STATUS.md and `verify_edition.py`
  directly; nothing on dev2 needs to be updated to keep it current.
