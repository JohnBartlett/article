# December 13, 2026 Edition — Status

_Updated: 2026-12-12 (7 of 7 articles built and Ready)_

Skeleton prepped on dev2 with 7 confirmed articles. **All 7 are now Ready** (content + photos, verified via `verify_edition.py`): 1301 Astor, Sig's Blast, Osculation, Breakthrough Ball, David Sweet, Francesco's Soup in Winter (English translation — see Blockers, now resolved), Marcy's gift guide (all 22 picks now have a photo — see Blockers for sourcing detail). Kipper's Georgian Society Dinner and the Newberry exhibition are held — no content in hand for either, not stubbed. A full week of check gap (Dec 5–12) meant this material sat unprocessed; see `EMAIL_LOG.md` #815–833 for the catch-up.

## Judy's official lineup (`1a24d1657771372d`, received 2026-12-06)

Nav chain order (hero → last):
1. `1301-astor-art-deco` — David Adler Art Deco And the Chicago Icons Who Loved It by Judy Carmack Bross
2. `sig-aips-benefit` — Artists in Public Schools Benefit by Sigalit Zetouni
3. `jill-lowe-osculation` — Osculation – A Kiss Is Just A Kiss by Jill Lowe
4. `breakthrough-ball` — The Breakthrough Ball: The Odyssey of An Epic Success by Judy Carmack Bross
5. `david-sweet-sporting-life` — Moustaches, Mules, and Memories: Nancy Finley and Her Days with the Oakland A's by David A. F. Sweet
6. `francesco-soup-winter` — A Soup in Winter by Francesco Bianchini
7. `marcys-gift-guide` — Marcy's Picks: The Holiday Edit by Marcy Carmack

Held, not stubbed: Kipper Lance's Irish Georgian Society Dinner (Judy's own lineup marked it "(?)"), the Newberry Library exhibition piece (Annie hasn't sent it).

## Lineup

| Order | Slug | Title | Author | Coordinator |
|---|---|---|---|---|
| 1 | 1301-astor-art-deco | David Adler Art Deco And the Chicago Icons Who Loved It | Judy Carmack Bross | Ana → John |
| 2 | sig-aips-benefit | Artists in Public Schools Benefit | Sigalit Zetouni | Sig → Judy/John |
| 3 | jill-lowe-osculation | Osculation – A Kiss Is Just A Kiss | Jill Lowe | Jill → John |
| 4 | breakthrough-ball | The Breakthrough Ball: The Odyssey of An Epic Success | Judy Carmack Bross | Emma |
| 5 | david-sweet-sporting-life | Moustaches, Mules, and Memories: Nancy Finley and Her Days with the Oakland A's | David A. F. Sweet | Judy → John |
| 6 | francesco-soup-winter | A Soup in Winter | Francesco Bianchini | Judy → John |
| 7 | marcys-gift-guide | Marcy's Picks: The Holiday Edit | Marcy Carmack | Marcy → John |

## Pending Deliveries

- **Kipper's Georgian Society Dinner** — confirmed held by Judy, Dec 12 9:25pm: "now Kipper (she is missing in action)." Not stubbed.
- **Newberry Library exhibition piece** — confirmed held by Judy, Dec 12 9:25pm: "No Newberry." Not stubbed.
- ~~**Editor's Page reprint**~~ — done. Built on `editorial.html` Dec 12 with Judy's intro and the full Niki Fox interview reprint.
- **December DateBook additions** — carried forward from Dec 6 unchanged; no new December-only events added yet for this edition.
- **All 7 article bodies/photos** — content is in hand by email for all 7 (see Articles table below) but not yet built into the stubs. `/new-edition` still needs to run.

## Blockers

- ~~**Francesco's "A Soup in Winter" was written entirely in Italian**~~ — resolved Dec 12, 9:55pm: Francesco confirmed the Italian file was sent by mistake and attached his real English version ("carefully revised with Dan"), apologizing for the mix-up. Swapped in; built, verified Ready, and live. John's earlier translation (same session, same day) is superseded — kept only in git history.
- **Francesco's English version is missing a paragraph present in the Italian original** — his English docx opens directly with "There is no dark mood..."; the Italian original has one more paragraph before that, introducing a friend named Silvia at the Friday market, that never made it into the English. Could be an intentional cut made with his editor Dan, or a dropped paragraph — not guessed on either way. Ask Francesco directly before staging.
- ~~**Francesco's AI-generated illustrations**~~ — resolved Dec 12: Judy replied "I would love to stick to photos only." No AI illustrations used.
- ~~**Marcy's gift guide format**~~ — resolved. All 22 picks have a photo; Marcy saw the preview and sent her own replacement photos for 5 picks (Polo RL flag sweater, TASCHEN Pucci, STAUD Goodnight Moon bag, Tory Burch Reva charm, Zaha Hadid salt/pepper set — matched by image content, her replies had no labels), all swapped in and confirmed live. Reply sent.

**Resolved during this session (no longer blockers):**
- **1301 Astor cover photo** — Ana's `COVER 1301.jpg` and Judy's separately-sent `IMG_2194.jpg` are byte-identical (confirmed via md5). Used `COVER 1301.jpg`. Not actually two different candidates.
- **1301 Astor duplicate photo** — `1 Marble.jpg` (used as hero, caption "Suzette Morton Davidson with Aegean columns...") and `6 Columns.jpg` (same caption) are also the same file as the cover. Placed once as the hero; the Photo 6 slot was dropped per mistake #71 ("when two numbered photos are the same file, place it once").
- **1301 Astor's final line** ("If you are interested in learning more, contact Maggie Baczkowski at 312-500-5178") — a real estate contact with a phone number. Left out of the published body; flag to Judy whether this should run at all in a public magazine.
- **David Sweet's title/category** — his docx's actual headline (32pt-styled first line) is "Moustaches, Mules, and Memories: Nancy Finley and Her Days with the Oakland A's," not the lineup nickname "The Sporting Life." His established column is **Unsung Gems** (same as his Dec 6 piece), not "Weekend Road Trips" (that's Bob Glaze's column — my own prep-stage error). Corrected everywhere; slug left unchanged.
- **Jill Lowe's title/category** — her PDF's actual title is "Osculation – A Kiss Is Just A Kiss" under her established **Facts and Froth** column (confirmed from her Oct 11 and Nov 8 pieces), not "Culture." Corrected everywhere.
- **"Guests caped off their Odyssey"** in the Breakthrough Ball piece is almost certainly a typo for "capped off" — left verbatim per house rule (never silently correct contributor text); flag to Judy/Emma.

## Articles

| Slug | Title | Author | HTML | Photos | Notes |
|------|-------|--------|------|--------|-------|
| 1301-astor-art-deco | David Adler Art Deco And the Chicago Icons Who Loved It | Judy Carmack Bross | ✓ Ready | 20 (19 real + navthumb) | Full text built verbatim, including the Maggie Baczkowski contact line (John confirmed keeping it in). Dec 12 update from Judy: swapped the mismatched B&W "David Adler" photo for her color elevator-entry shot, wove in 3 more from her Dropbox folder (columns/dining area, 2 gallery-wall shots) per her explicit picks (#1, #8, #18, #24). Dec 12, John's own follow-up: wove in 5 more current-apartment photos (exterior, living room, kitchen, dining room, library) from the same Dropbox folder, with new connective paragraphs in Judy's voice tying each present-day room back to her original historical narrative — John's call, to make the piece a stronger current-listing showcase (possible @properties outreach). Dec 12, 6:23pm: Judy flagged the wallpaper line as factually wrong (it's the *same* wallpaper Davidson brought over, not merely similar) — corrected. Judy also mentioned (6:59pm) a dev-page photo of Suzette "cuts off her head" — checked hero, homepage card, and navthumb crops at every breakpoint and found no cropping issue; may be a stale cache view from before the object-position fixes. Flagged back to her rather than guessing at a fix. All of Judy's own text is unchanged. |
| sig-aips-benefit | Better Believe | Sigalit Zetouni | ✓ Ready | 9 (8 real + navthumb) | Dec 12, 6:22pm: Sig sent her real full article text ("Better Believe") replacing the short placeholder paragraph built earlier. 2 source-citation links preserved. Dec 12, 7:00-7:19pm: 4 more photos arrived across 2 emails (interactive canvas, silent-auction table, live auction, group photo of both co-chairs + honoree + founder) — all placed at their matching paragraphs. Her first photo+credit re-arrived byte-identical, already in place. John's call: use her 41-second iPhone video (Guitars Over Guns performing "Better Believe") — re-encoded from 60MB HEVC/Dolby Vision to 9.2MB H.264 and embedded with native HTML5 `<video controls>` at the performance paragraph. First video ever used on this site. Dec 12, 8:27-8:40pm: 2 more photos (artist Dorian Sylvain portrait, full view of the finished interactive canvas) arrived after a numbering mixup on her end ("Image and credit 6" sent twice, then corrected to 6 and 7) — both placed near the existing close-up canvas shot. |
| jill-lowe-osculation | Osculation – A Kiss Is Just A Kiss | Jill Lowe | ✓ Ready | 22 (21 real + navthumb) | Built from PDF (`pdftotext -layout` + page-image mapping); all 21 photos verified 1:1 against rendered PDF pages in order. |
| breakthrough-ball | The Breakthrough Ball: The Odyssey of An Epic Success | Judy Carmack Bross | ✓ Ready | 16 (15 real + navthumb) | 13 Drive photos downloaded (4 were 25–40MB, compressed to under 1.1MB each per mistake #26); all EXIF-upright. Dec 12, 8:02-8:06pm, Judy's final-look reply: the "Bridget and David Rahr and David Polayes" caption on photo 5 was wrong (she wasn't sure of the name) -- swapped for her unlabeled replacement photo, used without a name caption per her go-ahead. Also added her separately-suggested photo of Jeffrey Rathmell, Fumi and Sola Olapade. |
| david-sweet-sporting-life | Moustaches, Mules, and Memories: Nancy Finley and Her Days with the Oakland A's | David A. F. Sweet | ✓ Ready | 4 (3 real + navthumb) | Docx used `<w:br/>` line breaks instead of real paragraphs — extracted accordingly. One photo was sideways (EXIF), fixed. |
| francesco-soup-winter | A Soup in Winter | Francesco Bianchini | ✓ Ready | 4 (3 real + navthumb) | Dec 12, 9:55pm: Francesco replied that the Italian file was sent by mistake and attached his real "carefully revised with Dan" English version. Verified it's genuinely English (not the Italian relabeled) by downloading and extracting it directly. Swapped it in for my translation; "Translated from the original Italian" note removed. His English docx has 7 paragraphs vs. 8 in the Italian original — missing the opening "Silvia at the Friday market" paragraph. Left out, not silently restored; flagged to him directly (see Blockers). |
| marcys-gift-guide | Marcy's Picks: The Holiday Edit | Marcy Carmack | ✓ Ready | 26 (22 products + navthumb) | Built from docx field-code hyperlinks (22 shop links). All 22 picks now have a photo: 21 pulled directly from the shop links; the 5 Neiman Marcus ones (blocked as bot activity after the first fetch — not worked around) were sourced by John directly and verified against each product description before placing. |
| datebook | DateBook | Annie Delfosse | Built | — | Copied forward from Dec 6 unchanged; no new December content added yet. |
| daily-star-december | Astrochart | Victoria Martin | Built | — | Copied forward from Dec 6 unchanged; already covers through Jan 3, 2027, so no extension needed yet. |

## Sources

- 1301-astor-art-deco: `1a263059e3da570b` (original text + 9 photos), `1a2558409fcdb944` (duplicate cover, resolved), `1a26c262b0b2e8ca` (Judy's Dec 12 photo-swap instructions), `1a26c3365b972e3b` (Judy's Dropbox folder + 4 picks), `1a26c91bd261325e` (Judy's wallpaper correction) -- current text is the original plus John's own added current-apartment paragraphs/photos, by design (see STATUS notes); the audit's text diff against the original-only source is expected, not an error
- sig-aips-benefit: `1a25b5145f17de57`/`1a25b5d7104f8ff4` (superseded short placeholder, no longer current), `1a26c90a80d39018` (Sig's real full "Better Believe" text, the current source), `1a26ca5447864663` (images 2-4 + credit), `1a26cc55e8b6b7ae` (image 5 + credit), video texted directly (not emailed, no message ID)
- jill-lowe-osculation: `1a24604ea03deda7` (PDF), `1a246057b2edd411` (21 ordered photos)
- breakthrough-ball: `1a2684adbfcbcfc1` (text + captions + 13 Drive links)
- david-sweet-sporting-life: `1a2526f13f5ff99e` (docx + 3 photos)
- francesco-soup-winter: `1a2047e556686127` (original Italian docx, superseded, no longer current), `1a26c40eb3558235` (Francesco's reply explaining the mix-up, with his real English docx attached -- this is the current source)
- marcys-gift-guide: `1a267f6bc5e7fb8e` (docx), `1a26ac31404cc79f` (closing paragraph), `1a26c7fc724fef1e` (4 replacement photos), `1a26c8720a4de891` (5th replacement photo)

## Notes

- Nav chain order (hero → last): 1301-astor-art-deco → sig-aips-benefit → jill-lowe-osculation → breakthrough-ball → david-sweet-sporting-life → francesco-soup-winter → marcys-gift-guide.
- David Sweet's "maybe #2?" suggestion (#818) was not applied — kept at official lineup position #5 (John's call, Dec 12).
- Homepage hero/cards updated with real photos and teasers for all 5 Ready articles; Francesco's and Marcy's still show placeholder image/teaser (expected — not yet built/no photo).
- navthumb.jpg (300×300) generated and nav-thumb links rewired for all 5 Ready articles, replacing the generic thumb-placeholder.jpg.
- A separate, unrelated gap found and fixed during this prep: `editions/2026-12-06/index.html` (the edition's own landing page) didn't exist — mistake #48's exact failure mode. Built it this session; also found and removed a stray, unlinked `editions/2026-12-06/marcy-gift-guide/` stub left over from an earlier Dec 6 prep pass (superseded by minnie-marie-hayes-tea) that was confusing the landing-page builder.
- Also noticed: the dev2 homepage's `<!-- dev2-only -->` internal-nav bar (standing links to Reader Comments / Future Articles / etc., per CLAUDE.md) appears to be entirely missing from `index.html`'s current body — not rebuilt as part of this prep since it's a pre-existing, unrelated gap. Flagged to John; needs its own fix.
- `source_audit.py` and `card_crops.py` both run. card_crops found and fixed 2 real homepage crop issues (sig-aips-benefit heads cut off, david-sweet-sporting-life framed too low). source_audit found and fixed 1 real issue: marcys-gift-guide had 10 bolded friend names (Jane, Stephanie, Hana, Ray, Linda, DeAnna, Laura, Jim, Ann, Stanley) and one italicized publication name (The New York Times) dropped during docx extraction -- restored. All other audit flags were false positives (stale source message IDs predating later updates, PDF/docx caption-label artifacts, or deliberate CCM layout choices like the breakthrough-ball pull-quote blockquote) -- reviewed individually, not acted on.
