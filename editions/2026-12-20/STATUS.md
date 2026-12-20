# December 20, 2026 Edition — Status

_Updated: 2026-12-16_

Skeleton prepped on dev2 with 7 articles from Judy's tentative lineup. Haggis is built (John). The other 6 are still placeholders pending text from their authors/coordinators. Judy's Dec 16 lineup update (`1a27ebd94f369323`) confirmed the order and pushed Ethan Cotton/Kipper Lance to Dec 27; she asked whether Cheryl Anderson's Christmas Angel should lead instead of Bob Glaze — **open, unanswered**.

**New, unstubbed article flagged Dec 16 — needs a decision:** Judy sent two candidate cover photos for a "Winter Club" piece (`1a2811fd82e3dfaa`, `1a28122939cbd78f`) that is not in any lineup email or in this file. No text yet, no slot assigned. Candidates downloaded to `editions/2026-12-20/_winter-club-NEW-not-stubbed/` (not a real article folder — rename/move once this is resolved). Ask Judy whether this is a real 8th piece for Dec 20, a replacement for an existing slot, or meant for Dec 27.

## Judy's official lineup (`1a274823b875c553`, received 2026-12-14)

Nav chain order (hero → last):
1. `bob-glaze-column` — Bob Glaze column by Bob Glaze
2. `newberry-exhibition` — Newberry Library Exhibition by Judy Carmack Bross
3. `libbet-feast-of-the-haggis` — Dancing at the Feast of the Haggis by Elizabeth Dunlop Richter
4. `winter-club-125` — David Sweet's New Book by Judy Carmack Bross
5. `cheryl-anderson-christmas-angel` — Christmas Angel by Cheryl Anderson
6. `todd-schwebel-holidays` — Christmas in Chicago: A Photo Essay by Todd Schwebel
7. `joffrey-worlds-fair` — Joffrey Ballet's New World's Fair Backdrops by Judy Carmack Bross

Slot 6 in Judy's list was "Ethan Cotton Photo essay or Kipper Lance's Irish Georgian". Her Dec 15 email (`1a279558ec2b3f68`) says Todd Schwebel will do "the photo essay for December 20", so Todd fills slot 6 (John's call, Dec 15). Not stubbed: Ethan Cotton, Kipper Lance, Francesco's "New Year's Eve in Tangier" (not in the lineup).

## Lineup

| Order | Slug | Title | Author | Coordinator |
|---|---|---|---|---|
| 1 | bob-glaze-column | Bob Glaze Column | Bob Glaze | Emma |
| 2 | newberry-exhibition | Newberry Library Exhibition | Judy Carmack Bross | Annie |
| 3 | libbet-feast-of-the-haggis | Dancing at the Feast of the Haggis | Elizabeth Dunlop Richter | Libbet → John |
| 4 | winter-club-125 | David Sweet's New Book | Judy Carmack Bross | Ana |
| 5 | cheryl-anderson-christmas-angel | Christmas Angel | Cheryl Anderson | Annie |
| 6 | todd-schwebel-holidays | Christmas in Chicago: A Photo Essay | Todd Schwebel | Todd → John |
| 7 | joffrey-worlds-fair | Joffrey Ballet's New World's Fair Backdrops | Judy Carmack Bross | Ana |

## Pending Deliveries

- **Bob Glaze column** (Bob Glaze) — Emma owes text and photos. Not received.
- **Newberry Library exhibition** (Judy) — Annie owes the built piece; Judy is sending text and her opening photos to Annie. Newberry promo images and the Crazy Quilt cover candidate already in hand (#862).
- **David Sweet's new book** (Judy) — Ana owes it. Not received.
- **Christmas Angel** (Cheryl Anderson) — Cheryl sent text to Annie; cover photo in hand (#864).
- **Todd Schwebel's photo essay** — built Dec 18 with the 28 full-size photos (John's call); Judy's introduction still owed (placeholder line at the top of the article). 14 photos only came at 640 px or less and 1 (`762A1AAF…`) was never resent; set aside, not used.
- **Todd Schwebel's bio** — needed for about.html; the byline link `about.html#todd-schwebel` is dead until it exists.
- **Joffrey Ballet World's Fair backdrops** (Judy) — cover photo in hand (`Planning and Constructing the Fair 2.png`, downloaded). Text promised "early tomorrow" as of Judy's Dec 16 email; not yet received.
- **Haggis photos** (Libbet) — 4 Barry Brecheisen event photos and a larger Nancy Strolle portrait still needed; Libbet forwarded the request to the Chicago Scots (Dawn Miller/Barry Brecheisen) Dec 16, Barry agreed to save higher-res copies once told which ones, Libbet sent the list — still awaiting delivery as of 3:08 PM Dec 16. The other 7 PDF photos have full-size originals already placed. Rehearsal video trimmed to 39 s with a fade: `IMG_3694 2.mp4` + poster, in the article folder.

## Blockers

- **Haggis — resolved by Libbet Dec 15–16:** "Strolle" confirmed correct (fixed, 2 occurrences); no captions needed on the two group photos; the added Stuart Miller caption wording confirmed correct; typo fixes applied (stray bracket, "snugly", "well, it is", missing period, "tartans... are"). **Still open:** "[Stanza one]" — Libbet did not address this when asked; kept as-is pending a direct follow-up.
- **Slot 6 confirmation** — resolved: Judy's Dec 16 lineup update confirms Todd's photo essay fills slot 6; Ethan Cotton and Kipper Lance are pushed to Dec 27.
- **Christmas Angel byline** — Judy's lineup reads "Cheryl Anderson Christmas Angel: Judy to John"; byline set to Cheryl Anderson (an existing CCM writer). Confirm.
- **Lead article** — Judy's Dec 16 lineup email asked whether Cheryl Anderson's Christmas Angel should lead instead of Bob Glaze, "because of its holiday message." Unanswered — decide before nav chain is finalized.
- **New Winter Club article** — see note at top of this file; needs a decision from Judy on whether/where it runs.
- **New contributor: Ethan Cotton** (`ethan.cotton@gmail.com`) — confirmed by Judy for the **Dec 27** edition (landscape-photography column), not Dec 20. Needs adding to CLAUDE.md's writer roster and check-emails.md's Tier 1 query (standing rule, not yet done this session).
- **Gmail token** — working again as of Dec 16 evening (was expired/400 earlier in the week).

## Articles

| Slug | Title | Author | HTML | Photos | Notes |
|------|-------|--------|------|--------|-------|
| bob-glaze-column | Bob Glaze Column | Bob Glaze | Placeholder | — | Working title; category Weekend Road Trips (his column) |
| newberry-exhibition | Newberry Library Exhibition | Judy Carmack Bross | Placeholder | — | Category Museums (working) |
| libbet-feast-of-the-haggis | Dancing at the Feast of the Haggis | Elizabeth Dunlop Richter | ✓ Built, Libbet's fixes applied Dec 16 | 12 figures + video | Built from her PDF with `pdftotext`/`pdftohtml` geometry (italics kept); source audit clean. HistoricUK.com (#863), Stuart Miller (#867), Strolle spelling, and 5 typo fixes all applied and confirmed by Libbet. **4 photos are still TEMPORARY low-res cuts from the PDF** (`LOWRES-pdf-*.jpg`, the Barry Brecheisen shots); swap when full-size arrive from Chicago Scots. Nancy Strolle portrait `IMG_4130.jpg` is 412x530, still needs a larger copy. Video = trimmed `IMG_3694 2.mp4` in place of the rehearsal photo. Card = `IMG_3715.jpeg` at `center 20%`. |
| winter-club-125 | David Sweet's New Book | Judy Carmack Bross | Placeholder | — | Category Books (working) |
| cheryl-anderson-christmas-angel | Christmas Angel | Cheryl Anderson | Placeholder | — | Category Holidays (her Nov 22 category); possible lead — see Blockers |
| todd-schwebel-holidays | Christmas in Chicago: A Photo Essay | Todd Schwebel | ✓ Built Dec 18 (intro pending) | 28 figures | Order = Todd's sends: Christmas Joys #1–#4, then "If needed/wanted?" (Todd by the tree) last. No captions sent; alt text only. 20 photos saved upright (EXIF 6). Card/navthumb = `IMG_0541.jpeg` (tree) at `center 40%`. **Title "Christmas in Chicago" is the prep working title; Todd's subject lines say "Christmas Joys" and the photos are a home, not Chicago scenes — confirm with Judy (#61).** |
| joffrey-worlds-fair | Joffrey Ballet's New World's Fair Backdrops | Judy Carmack Bross | Placeholder (text due) | Cover downloaded | Category Dance; cover = `Planning and Constructing the Fair 2.png` |
| datebook | DateBook | Annie Delfosse | Copied | — | Copied from Dec 13; title/kicker date updated |
| daily-star-december | Astrochart | Victoria Martin | Copied | — | Copied from Dec 13; Dec 6–19 entries removed; coverage runs to Jan 3 |

## Sources

- bob-glaze-column: 1a28aa92af42f27e
- winter-club-125: 1a289bb720ec1926
- todd-schwebel-holidays: 1a27f3fa148f3942, 1a27f41c2b45b8b2, 1a27f428f1e3b0f1, 1a27f4888ce3ff2b, 1a27f4b56040c509, 1a27ab4fe8f0d504

- libbet-feast-of-the-haggis: 1a27033d7a8122df, 1a274faddf28c5ff, 1a2761c21562b5b7
- newberry-exhibition: 1a28ddb3e82403c2, 1a274b63a687434f
- cheryl-anderson-christmas-angel: 1a27546578882908, 1a28df26d1c41fd1
- joffrey-worlds-fair: 1a289df07060ac9c, 1a28b6bb4d30fcdb

## Notes

- Nav chain order (hero → last): bob-glaze-column → newberry-exhibition → libbet-feast-of-the-haggis → winter-club-125 → cheryl-anderson-christmas-angel → todd-schwebel-holidays → joffrey-worlds-fair.
- Homepage: Dec 13 moved into Past Editions (Nov 8 dropped, five kept); Dec 13 landing page built with `tools/build_edition_landing.py`.
- Francesco's "New Year's Eve in Tangier" (#868) is held for a later edition, likely Dec 27; Judy's call.
