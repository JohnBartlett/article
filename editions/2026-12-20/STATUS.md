# December 20, 2026 Edition — Status

_Updated: 2026-12-19, evening (Mac Studio session)_

**All 7 articles built and Ready** (`verify_edition.py`). Quality gate run Dec 19 evening: `edition_checks.py`, `content_audit.py`, `branch_drift.py` clean; `card_crops.py` checked by eye (no cut heads); `source_audit.py` reviewed, every text difference is a layout label or a fix in John's typo list to Judy (#918), Cheryl's article diffed by hand (audit could not read its body). Typo fixes from #918 applied and confirmed to Judy.

**Still open before `/stage`:**
- **Todd Schwebel's About card** still reads `[Role pending]` / `[Bio pending]` (#72 blocks staging). No bio in any of Todd's emails. Waiting on John's wording.
- **Haggis hi-res (#907):** Barry's 5 files were downloaded via Chrome on the **MacBook** (the Chrome extension is attached there), not on the Studio. Copy them to the Studio, then match to the 4 `LOWRES-pdf-*.jpg` stand-ins and swap. Nancy Strolle portrait `IMG_4130.jpg` is still 412x530.

**Waiting on Judy (can publish without):** "(And a final editor's note:)" in Joffrey (#918 Q22); whether Christmas Angel should lead instead of Bob Glaze (asked Dec 16; current order keeps Bob Glaze first). Haggis "[Stanza one]" still unanswered by Libbet.

**Todd's essay, Dec 19 evening:** the three iCloud Mail Drop links in Christmas Joys #1, #2 and #4 carried the full-size originals of 13 of the 15 photos set aside on Dec 18. Downloaded and added in Todd's sent order (grid now 42 photos; same-shape neighbours paired, unpaired photos full width). All Todd photos resized to 2400 px long side, filenames unchanged (folder 86 MB -> 34 MB). Still small and not used: `IMG_8317.JPEG` (#3, 327 KB, no Mail Drop) and `762A1AAF…` (only a 75 KB copy).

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
| 1 | bob-glaze-column | My Top New Restaurant Finds in Chicago | Bob Glaze | ✓ Built Dec 19 | 24 figures | Emma's email (#914); hero card `photo 23.jpg`; #918 fixes 1-11 applied (Adam and Tom, Dario Monni) |
| newberry-exhibition | Can You Find the Grasshoppers at the Newberry Library? | Judy Carmack Bross | ✓ Built Dec 19 | 11 figures | Annie's layout (#915); card = 1898 Crazy Quilt; #918 fixes 23-26 applied |
| libbet-feast-of-the-haggis | Dancing at the Feast of the Haggis | Elizabeth Dunlop Richter | ✓ Built, Libbet's fixes applied Dec 16 | 12 figures + video | **4 photos still TEMPORARY low-res cuts from the PDF** (`LOWRES-pdf-*.jpg`); swap when Barry's files reach the Studio. `IMG_4130.jpg` is 412x530. "[Stanza one]" unanswered. Card = `IMG_3715.jpeg` at `center 20%`. |
| winter-club-125 | The Winter Club at 125: Still a Place for Kids to Be Kids | Judy Carmack Bross | ✓ Built Dec 19 | 8 figures | Ana's layout (#908); photos 6 and 7 uncaptioned per Ana; #918 fixes 27-29 applied (David Sweet caption) |
| cheryl-anderson-christmas-angel | Nürnberg's Golden Angel | Cheryl Anderson | ✓ Built Dec 19 | 5 figures | Annie's layout (#916), no captions; card `3-.jpeg`; #918 fixes 12-17 applied |
| todd-schwebel-holidays | Treasures Past and Present Make Holiday Magic | Todd Schwebel | ✓ Built; title, Editor's Note, grid Dec 19 | 42 figures | Judy's title and note with Todd's closing line (#911); cover/card/navthumb `IMG_0495.jpeg` (#912); 13 Mail Drop originals added Dec 19 evening; all at 2400 px. About card still `[pending]`. |
| joffrey-worlds-fair | The Joffrey's Nutcracker and the World's Fair of 1893 | Judy Carmack Bross | ✓ Built Dec 19 | 14 figures | Ana's layout (#909) + image 14 (#913); photos at 2000 px; #918 fixes 18-21 applied; Q22 "(And a final editor's note:)" pending Judy |
| datebook | DateBook | Annie Delfosse | Copied | — | Copied from Dec 13; title/kicker date updated |
| daily-star-december | Astrochart | Victoria Martin | Copied | — | Copied from Dec 13; Dec 6–19 entries removed; coverage runs to Jan 3 |

## Sources

- bob-glaze-column: 1a28aa92af42f27e
- winter-club-125: 1a289bb720ec1926
- todd-schwebel-holidays: 1a27f3fa148f3942, 1a27f41c2b45b8b2, 1a27f428f1e3b0f1, 1a27f4888ce3ff2b, 1a27f4b56040c509, 1a27ab4fe8f0d504, 1a28c0ebb68bccd7

- libbet-feast-of-the-haggis: 1a27033d7a8122df, 1a274faddf28c5ff, 1a2761c21562b5b7
- newberry-exhibition: 1a28ddb3e82403c2, 1a274b63a687434f
- cheryl-anderson-christmas-angel: 1a27546578882908, 1a28df26d1c41fd1
- joffrey-worlds-fair: 1a289df07060ac9c, 1a28b6bb4d30fcdb

## Notes

- Nav chain order (hero → last): bob-glaze-column → newberry-exhibition → libbet-feast-of-the-haggis → winter-club-125 → cheryl-anderson-christmas-angel → todd-schwebel-holidays → joffrey-worlds-fair.
- Homepage: Dec 13 moved into Past Editions (Nov 8 dropped, five kept); Dec 13 landing page built with `tools/build_edition_landing.py`.
- Francesco's "New Year's Eve in Tangier" (#868) is held for a later edition, likely Dec 27; Judy's call.
