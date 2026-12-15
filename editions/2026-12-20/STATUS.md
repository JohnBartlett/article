# December 20, 2026 Edition — Status

_Updated: 2026-12-15_

Skeleton prepped on dev2 with 7 articles from Judy's tentative lineup. All 7 are placeholders; no article text built yet. John is building the Haggis story himself (Judy's suggestion, accepted Dec 15).

## Judy's official lineup (`1a274823b875c553`, received 2026-12-14)

Nav chain order (hero → last):
1. `bob-glaze-column` — Bob Glaze column by Bob Glaze
2. `newberry-exhibition` — Newberry Library Exhibition by Judy Carmack Bross
3. `libbet-feast-of-the-haggis` — Dancing at the Feast of the Haggis by Elizabeth Dunlop Richter
4. `david-sweet-new-book` — David Sweet's New Book by Judy Carmack Bross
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
| 4 | david-sweet-new-book | David Sweet's New Book | Judy Carmack Bross | Ana |
| 5 | cheryl-anderson-christmas-angel | Christmas Angel | Cheryl Anderson | Annie |
| 6 | todd-schwebel-holidays | Christmas in Chicago: A Photo Essay | Todd Schwebel | Todd → John |
| 7 | joffrey-worlds-fair | Joffrey Ballet's New World's Fair Backdrops | Judy Carmack Bross | Ana |

## Pending Deliveries

- **Bob Glaze column** (Bob Glaze) — Emma owes text and photos. Not received.
- **Newberry Library exhibition** (Judy) — Annie owes the built piece; Judy is sending text and her opening photos to Annie. Newberry promo images and the Crazy Quilt cover candidate already in hand (#862).
- **David Sweet's new book** (Judy) — Ana owes it. Not received.
- **Christmas Angel** (Cheryl Anderson) — Cheryl sent text to Annie; cover photo in hand (#864).
- **Todd Schwebel's photo essay** — Todd sent full-size photos Dec 15 "by airdrop" (#870); not yet found in Gmail or ~/Downloads. Judy's editor's note intro to follow.
- **Todd Schwebel's bio** — needed for about.html; the byline link `about.html#todd-schwebel` is dead until it exists.
- **Joffrey Ballet World's Fair backdrops** (Judy) — Ana owes it. Not received.
- **Haggis photos** (Libbet) — 4 Barry Brecheisen event photos and a larger Nancy Strolle portrait requested Dec 15 (#877). The other 7 PDF photos have full-size originals in her Drive folder (#875). Rehearsal video trimmed to 39 s with a fade: `IMG_3694 2.mp4` + poster, in the article folder.

## Blockers

- **Haggis questions for Libbet** — (1) `IMG_3712` and `IMG_3715` have no captions in her PDF; (2) "Strolle" vs "Stolle" both appear (her HistoricUK email says Strolle); (3) stray bracket in "(the Ghillie Callum])"; (4) "[Stanza one]" kept as written; (5) in the poem only "grace" was roman in the PDF, set italic with the rest; (6) Stuart Miller caption wording: "Stuart Miller reads the Address to a Haggis." added after her caption. Also verbatim, to flag: "fit snuggly", "When executed well. It is", "up to 50 events a year The Feast", "The dress tartans for dancers is".
- **Slot 6 confirmation** — confirm with Judy that Todd's photo essay replaces "Ethan Cotton photo essay or Kipper Lance".
- **Christmas Angel byline** — Judy's lineup reads "Cheryl Anderson Christmas Angel: Judy to John"; byline set to Cheryl Anderson (an existing CCM writer). Confirm.
- **Gmail token expired** — `get_access_token()` returns 400; attachments can't be downloaded until `tools/get_gmail_token.py` is run.

## Articles

| Slug | Title | Author | HTML | Photos | Notes |
|------|-------|--------|------|--------|-------|
| bob-glaze-column | Bob Glaze Column | Bob Glaze | Placeholder | — | Working title; category Weekend Road Trips (his column) |
| newberry-exhibition | Newberry Library Exhibition | Judy Carmack Bross | Placeholder | — | Category Museums (working) |
| libbet-feast-of-the-haggis | Dancing at the Feast of the Haggis | Elizabeth Dunlop Richter | ✓ Built Dec 15 | 12 figures + video | Built from her PDF with `pdftotext`/`pdftohtml` geometry (italics kept); source audit clean. HistoricUK.com (#863) and Stuart Miller (#867) added. **4 photos are TEMPORARY low-res cuts from the PDF** (`LOWRES-pdf-*.jpg`, the Barry Brecheisen shots); swap when full-size arrive (#877). Nancy Strolle portrait `IMG_4130.jpg` is 412x530. Video = trimmed `IMG_3694 2.mp4` in place of the rehearsal photo. Card = `IMG_3715.jpeg` at `center 20%`. |
| david-sweet-new-book | David Sweet's New Book | Judy Carmack Bross | Placeholder | — | Category Books (working) |
| cheryl-anderson-christmas-angel | Christmas Angel | Cheryl Anderson | Placeholder | — | Category Holidays (her Nov 22 category) |
| todd-schwebel-holidays | Christmas in Chicago: A Photo Essay | Todd Schwebel | Placeholder | — | Category Photo Essay (working) |
| joffrey-worlds-fair | Joffrey Ballet's New World's Fair Backdrops | Judy Carmack Bross | Placeholder | — | Category Dance |
| datebook | DateBook | Annie Delfosse | Copied | — | Copied from Dec 13; title/kicker date updated |
| daily-star-december | Astrochart | Victoria Martin | Copied | — | Copied from Dec 13; Dec 6–19 entries removed; coverage runs to Jan 3 |

## Sources

- libbet-feast-of-the-haggis: 1a27033d7a8122df, 1a274faddf28c5ff, 1a2761c21562b5b7
- newberry-exhibition: 1a274b63a687434f
- cheryl-anderson-christmas-angel: 1a27546578882908

## Notes

- Nav chain order (hero → last): bob-glaze-column → newberry-exhibition → libbet-feast-of-the-haggis → david-sweet-new-book → cheryl-anderson-christmas-angel → todd-schwebel-holidays → joffrey-worlds-fair.
- Homepage: Dec 13 moved into Past Editions (Nov 8 dropped, five kept); Dec 13 landing page built with `tools/build_edition_landing.py`.
- Francesco's "New Year's Eve in Tangier" (#868) is held for a later edition, likely Dec 27; Judy's call.
