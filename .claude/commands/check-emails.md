# /check-emails

Check all editorial emails and FormSubmit votes, apply any changes, and commit to dev2.
Run at the start of every session and any time Judy may have sent instructions.
This skill runs independently of the edition cycle — it feeds into whichever phase is active.

## Email Sources

### Tier 1 — CCM staff and coordinators (checked by address)
- Judy Carmack Bross (`judycbross@aol.com`, also occasionally `judycbross@icloud.com`) — editorial instructions, article text, bio updates, article replacements, holds
- Annie Delfosse (`aedelfosse1@gmail.com`) — DateBook updates, article content (also relays Katherine Harvey's articles)
- Ana Baca (`anabaca8@gmail.com`) — photos and article content for Philip Vidal's About the Town
- Emma Muhleman (`emuhl2@uic.edu`, `muhlemane2@gmail.com`) — article content and photos (intern, coordinator)
- Sig (`sigalina@aol.com`) — article submissions
- Victoria Martin (`viccimartin@gmail.com`) — monthly Astro Chart / Daily Star content (Word doc attachment). **Added 2026-08-29** after her Sept chart (sent Aug 26) was missed by a full check-emails pass and only surfaced when John asked directly — she wasn't in this list before.
- Adrian Naves (`niceguyfatz@gmail.com`) — layout and writing
- Libbet (Elizabeth Dunlop Richter, `erichter5453@gmail.com`), Jill Lowe (`jill.lowe@mac.com`), Fabrizio E. Paco (`fabrizioepaco@outlook.com`) — writers who email John directly. Added Nov 7, 2026: Jill's Oct 29 and Libbet's Nov 5 emails were missed because they were not in this filter. Libbet uploads photos to the LIBBET Drive folder (`1YwqdFGp2CpAsqGTnjMkKV3vYvvymM_HK`); list it when she mentions photos.
- Todd Schwebel (`tschwebel@aol.com`, `toddschwebel@icloud.com`) — photo essays (Dec 20, 2026). Added Dec 15, 2026: his 43 photos came from the iCloud address, which no search covered. Drop folder for full-size uploads: `1CGB-zil3Vsa4mQzf7rPk7d2DeGlN-Clu`.
- Marcy Carmack (`marcycarmack@icloud.com`) — Fashion Trends writer; in the Tier 1 query since Dec 15, 2026.
- Ethan Cotton (`ethan.cotton@gmail.com`) — landscape photography column, debuting Dec 27, 2026; in the Tier 1 query since Dec 16, 2026.
- **When anyone on this list (or any writer, contributor, editor or staff member) writes from an address not listed here, add that address to this list, to the Tier 1 query below, and to their entry in CLAUDE.md, in the same session** (John, Dec 15, 2026).

**Not in tier1 search:**
- Marcy Carmack (`marcycarmack@icloud.com`) — writer/contributor; caught by tier2 keyword search
- Reader forms (`Classic Chicago Forms <john.bartlett@gmail.com>`, from `api/submit-form.js`, not FormSubmit; CLAUDE.md #82) — reader votes/comments. FormSubmit (`submissions@formsubmit.co`) now sends only New Subscriber emails

### Tier 2 — Unknown writers (keyword search)
- Search recent emails mentioning "Classic Chicago" or "article" from senders not in Tier 1
- **Never filter by `is:unread`** — John often opens emails in Gmail before the session, so read state means nothing. Filter by date (`after:` the last EMAIL_LOG.md entry) and dedupe against message IDs already in the log instead.
- Catches writers emailing directly: Bob Glaze, Katherine Harvey, Susan Aurinko, David Sweet, Lee Hamilton, Sophie Bross, Sydney Armstrong, Philip Vidal, Elizabeth Dunlop Richter, etc.
- Report any matches with sender + subject; apply changes only if content is unambiguous

## Step 0 — Branch

Run `git branch --show-current`. If it is not `dev2`, run `git fetch origin dev2 && git checkout dev2` and re-read this skill from dev2 before continuing (`actions` carries stale copies).

## Step 1 — Determine the search cutoff date

**Before fetching any emails**, read `EMAIL_LOG.md` and find the date of the most recent entry. Use the epoch time in the latest `### Check` header (or, if none, that entry's date) as the `after:` cutoff, e.g. `after:1792406892` — do NOT use a fixed `newer_than:Nd` window, which re-fetches already-logged emails.

```python
# Read EMAIL_LOG.md, find last entry date, format as YYYY/MM/DD for Gmail
# Example: if last log entry is "Jun 28", cutoff = "2026/06/28"
after_date = "YYYY/MM/DD"  # replace with actual last-log date
```

Then fetch:

```python
import sys; sys.path.insert(0, 'tools')
from gmail_api import get_access_token, search_messages, get_metadata, get_body, get_html_body, parse_formsubmit, list_attachments, download_attachment

token = get_access_token()

# Tier 1 — known addresses, only after last processed date
tier1_messages = search_messages(token,
    f"from:(judycbross@aol.com OR judycbross@icloud.com OR aedelfosse1@gmail.com OR anabaca8@gmail.com OR emuhl2@uic.edu OR muhlemane2@gmail.com OR sigalina@aol.com OR viccimartin@gmail.com OR niceguyfatz@gmail.com OR erichter5453@gmail.com OR jill.lowe@mac.com OR fabrizioepaco@outlook.com OR marcycarmack@icloud.com OR tschwebel@aol.com OR toddschwebel@icloud.com OR ethan.cotton@gmail.com) after:{after_date}")

# Tier 2 — keyword search for writers (no is:unread — read state is meaningless,
# John may have opened emails in Gmail already; dedupe against EMAIL_LOG.md msg IDs)
tier2_messages = search_messages(token,
    f"(\"Classic Chicago\" OR article) after:{after_date} -category:promotions -category:social -category:updates -category:forums -from:(judycbross@aol.com OR judycbross@icloud.com OR aedelfosse1@gmail.com OR anabaca8@gmail.com OR emuhl2@uic.edu OR muhlemane2@gmail.com OR sigalina@aol.com OR viccimartin@gmail.com OR submissions@formsubmit.co)")
# The category exclusions matter: without them this query matches every newsletter containing the
# word "article" (about 200 results on Oct 8, 2026). Also search named occasional senders and
# anything copied to Judy:  {from:jill.lowe@mac.com from:fabrizioepaco@outlook.com cc:judycbross@aol.com to:judycbross@aol.com}
```

Fetch metadata first (From, Subject, Date, Snippet), then full body for actionable messages.

**For any message with attachments, pull it locally instead of opening it through the Gmail connector**
(the connector returns a long ID for every attachment in every format):

```bash
source .venv/bin/activate
python3 tools/pull_msg.py <message-id> <scratch-dir>   # plain.txt, body.html, atts/, plus links and emphasis
```

`tools/mailhtml.py` turns `body.html` into paragraphs that keep bold, italic and links (mistake #62);
`tools/fetch_drive.py <file-id> <dir>` downloads Drive-linked photos of any size with the local token;
`tools/fetch_maildrop.py <dir> <message-id>…` downloads Apple Mail Drop PDFs.

## Step 2 — Process each email type

**Messages from John:** a `from:me` search also returns drafts. Read each message's `labelIds`: `DRAFT` means unsent, so log it as a draft and never report it as a sent reply; only `SENT` is sent (CLAUDE.md #87).

### Judy — new article list for upcoming edition
- This triggers `/prep-edition` — do not build stubs here, just report it
- Note the edition date, article titles, authors, and any holds

### Judy — article text
- If `/prep-edition` has already run: fill in the existing stub at `editions/YYYY-MM-DD/slug/index.html`
- If prep has not run yet: note the content and report — run `/prep-edition` first
- **Check the HTML body, not just the plain-text body, for formatting.** When extracting article text from a Gmail message, fetch `FULL_CONTENT` and check the HTML body for `<i>`/`<b>`/`<em>`/`<strong>` tags or inline italic/bold styles before finalizing — plain-text extraction silently drops all such formatting with no visible gap (see CLAUDE.md mistake #62). This applies in addition to the existing docx/PDF fidelity checks (mistakes #43-47).
- **Verify the H1/title against the source, not just Judy's lineup name.** Compare the article's actual title (source email subject line or in-body headline) against the working title assigned during `/prep-edition` — if they differ, treat it as an open question requiring confirmation before marking Ready, the same as an ambiguous photo placement (see CLAUDE.md mistake #61).
- **Check `_attachment-staging/<message-id>/` first.** An hourly GitHub Actions workflow
  (`fetch-email-attachments.yml`) pre-downloads every Tier-1 contributor's image/PDF/docx
  attachments there (see `_attachment-staging/README.md`) — this is what lets a cloud session
  without local Gmail credentials (the Gmail MCP connector can read email text but not download
  attachments) still get the actual files. If the folder exists, copy the files into
  `editions/YYYY-MM-DD/slug/` (preserve filenames exactly) and delete the now-consumed staging
  folder in the same commit.
- If running with real local Gmail API credentials (`tools/gmail_api.py`) instead, download
  attached photos directly using the original filename — never rename:
  ```python
  for att in list_attachments(token, msg_id):
      download_attachment(token, msg_id, att['attachmentId'],
          f'editions/YYYY-MM-DD/slug/{att["filename"]}')
  ```
- If neither the staging folder nor local credentials are available yet, note in STATUS.md that
  photo extraction is pending — it should appear in `_attachment-staging/` within the hour.
- **Never rename contributor image files.** The original filename is the permanent link between a photo and its caption/position. Renaming to `photo-01.jpeg` etc. severs that link.
- **Before placing any `<figure>` HTML**, build an explicit photo map: `filename → caption (verbatim from email) → placement (after which sentence/paragraph)`. If any field is unknown, stop and find it — never infer captions or placement.
- **COVER photos** (filename contains "COVER"): use as the homepage card image only. Do not place in the article body unless the contributor explicitly says to AND it has a caption.
- **Caption vs. placement label**: a label appearing before a photo in an email may be a caption or a placement instruction (e.g. "Photo 1", "Cover"). Verify from context before using as `<figcaption>`. When uncertain, ask.
- After placing all photos: count `<figure>` elements vs. photos on disk (excluding COVER-only files); for 6+ photo articles, read through the HTML sequentially and confirm each figure is at its specified anchor.

### Judy — bio updates
- Locate the author in `about.html` and append the quoted text after the existing bio sentence
- Format: `<p>` italicized or blockquoted, appended — do NOT replace existing bio

### Judy — article holds or replacements
- **Hold:** log in `future-articles.html` as Held; if folder exists, note it for removal in next `/new-edition` pass
- **Replace:** create new article folder if it doesn't exist; mark old article as "Replaced" in `editors/edition.html`; do NOT delete old folder

### Judy — text corrections
- Find the relevant passage in the article HTML and apply the fix exactly as specified

### Annie / Ana / Emma / Marcy / Sig / Adrian — article content or photos
- Apply to the existing stub for the correct article; download all photo attachments
- If photos arrive without article text: update badge in `editors/edition.html` to "Photos Only"

### Tier 2 — Unknown writers
- Report sender + subject for review
- Apply only if content is unambiguous and sender is a known contributor writing from an unexpected address

### Reader forms — votes and comments
Search for votes since the last update date noted in `editors/stats.html` (check the data-note line):

```
subject:"Classic Chicago" newer_than:7d
```

Tally Yes/No counts by article. Fetch body of "Classic Chicago Reader Comment" threads to check for non-empty `comment:` fields.

**Update `reader-comments.html`** (always):
- If the current edition section exists: add vote tally cards, bar chart, and Votes by Article list. Add comment cards for any non-empty comments.
- If the section doesn't exist yet: create it with the current edition header, tally, and vote log. Use the same edition-block pattern as the existing June 7 section.
- Add "Late Votes — Other Editions" sub-section for any votes that arrived for older articles.

**Update `editors/stats.html`** (always):
- Update the Reader Approval KPI (Yes count, No count, total, approval %). **Do this in the same edit as any row update — never update a row without also updating the KPI.**
- Update the data-note "Reader votes updated" date to today.
- Prepend new edition rows to the Reader Votes table (use the section-header row pattern from the June 7 block).
- Add any late-vote rows near the bottom of their original edition's entries.

After updating both files, commit and push to dev2.

## Step 2.5 — Log the check immediately

After reading and **before** processing any email, append to `EMAIL_LOG.md` and commit that file on its own (`git add EMAIL_LOG.md && git commit -m "Log check <date>" && git push origin dev2`):

```
### Check — YYYY-MM-DD HH:MM ET (branch dev2, cutoff <previous cutoff> / epoch <this check's start, seconds>)
- Sources searched: Tier 1 addresses, Tier 2 keywords, FormSubmit votes/comments
- Queries: `after:<epoch> from:(...)`, ...
- Found: N Tier 1 threads, N FormSubmit, N unknown writers
- Texts: read from chat.db, <result>; calls/voicemail: asked John, <answer>
- Result: N actionable, N spam, N already logged
```

Then one ⏳ row per actionable email (message ID, sender, subject, one-line content), ⬛ for spam. Rows move to ✅ or 🔁 as work is done. The epoch recorded is the time this check **began**, so nothing arriving mid-check is skipped next time.

Read texts yourself (CLAUDE.md #74: `chat.db`, magazine keywords only, since the cutoff) and log them without phone numbers. End the report to John with the cutoff used and: "Did anything arrive by phone call or voicemail since then? I read your texts."

**Before adding any row,** grep its message ID in `EMAIL_LOG.md` (`grep -c <id> EMAIL_LOG.md`) and skip it if present. Take every time you quote from the message's `internalDate`, never from memory (CLAUDE.md #78). Count reader forms only where `internalDate` ≥ the cutoff: a date search returns the whole day, including forms already logged (Dec 20, 2026: 14 counted, 12 new).

## Step 3 — Update EMAIL_LOG.md

After processing each email, update `EMAIL_LOG.md` at the repo root.

**Pull dev2 immediately before appending, and number from the current last item.** Parallel sessions and
the cloud routine append too — on Sept 26, 2026 two sessions both logged a #259.

- **New actionable email not yet in the log** → add a row under the correct edition section with status ⏳
- **Action fully applied this session** → update status to ✅ and add a note describing what was done
- **Action started but blocked** (waiting on another email, missing photos, needs Judy input) → status 🔁, note what's missing
- **Irrelevant / spam / activation email** → status ⬛, brief note

Row format:
```
| Jun 5 | Judy | Short subject summary | `msgid` | ✅ | What was done |
```

If no edition section exists yet for the emails being processed, create one (e.g. `## June 14 Edition`).

After updating EMAIL_LOG.md, also update the relevant `editions/YYYY-MM-DD/STATUS.md` if it exists (only active/upcoming editions have one — do not create it for past editions):
- Mark article rows as ✅ if now complete
- Check off any action items that were completed this session
- Add new action items if the email revealed something outstanding

## Step 4 — Update the edition's STATUS.md

`editors/edition.html` and `editors/index.html` no longer exist (removed Jun 22, 2026) — do
not recreate them on dev2. Progress now lives in `editions/YYYY-MM-DD/STATUS.md` (only
active/upcoming editions have one) and is read live by `editors/dashboard.html` on the
`editors` branch — nothing else needs updating to keep that dashboard current.

After applying all changes:
- Update article rows to reflect newly completed content (text/photos)
- Note any holds, replacements, or outstanding decisions in STATUS.md's Notes section

## Step 5 — Commit and push

```bash
git add <changed files>
git commit -m "Check emails: [summary of what changed — votes logged, bio updated, etc.]"
git push origin dev2
```

## Step 6 — Close open "awaiting" items (CLAUDE.md #76, #77)
Before ending a check, list every "awaiting X" item in the current `STATUS.md` and the latest `EMAIL_LOG.md` entries. For each X, run `from:<X> after:<date of my last message to them>` and mark the item answered or still open from what the search returns. Add a row to `EMAIL_LOG.md` for every email sent or reply received during the session and commit that file alone. Read the original submission before drafting any reply about it.

## Key conventions
- Always work on dev2 — never commit to dev or master
- GA4 disabled in all new article HTML
- Relative paths from articles: `../../../` root assets, `../<sibling>/` siblings
- Email replies to Judy: `Dear Judy,` / `Cheers, John` / first person (I/me not we/us)
- To send email: `from gmail_api import send_email` then `send_email(token, to, subject, body, cc)`
