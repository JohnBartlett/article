# December 6, 2026 Edition — Status

_Updated: 2026-12-05 (published to production)_

**LIVE at https://chicagoclassicmag.com.** Staged to dev, source-audited, published to master, and "edition is live" notification sent to Judy and Sig (cc Emma, Annie, Ana) — all Dec 5, 2026. All 8 active articles plus the December Astrochart and DateBook verified Ready; `verify_edition.py`, `edition_checks.py`, and `content_audit.py` all pass clean.

**Nav chain (hero → last):**
1. `david-sweet-geoffrey-baer` — WTTW Mainstay Explores Northern Suburbs in New Show — **Ready**
2. `aimee-laberge-ottawa` — Three Days at the Museum: Building Trust, Bridging Worlds in Canada's Capital — **Ready**
3. `hyde-park-school-of-dance` — Hyde Park School of Dance: The Nutcracker Adventure — **Ready**
4. `auditorium-gala` — The Auditorium's 2026 Gala: A Landmark's Impact Celebrated — **Ready**
5. `fabrizio-potawatomi` — The Potawatomi Tribe's New Display Case at the Field Museum — **Ready**
6. `christophe-legrande` — Christophe's Fine Foods Opened This Week in Lincoln Park — **Ready**
7. `drake-boehm-jane-addams` — Jane Addams Hull House Museum Hosts Book Launch, Celebrating the Legacy of the Hull House Theater — **Ready**
8. `minnie-marie-hayes-tea` — How Tea Changed the World — **Ready**

All four titles above were corrected from their internal working titles to the contributor's actual title (mistake #61) — slugs kept as-is to avoid breaking links built this session; only display titles, `<title>` tags, nav text, and homepage cards changed.

## Articles

| Slug | Title | Author | Status | Notes |
|------|-------|--------|--------|-------|
| david-sweet-geoffrey-baer | WTTW Mainstay Explores Northern Suburbs in New Show | David A. F. Sweet | ✓ Ready | Docx + 3 photos; "premieres" fix applied; embedded trailer link recovered from docx hyperlink. |
| aimee-laberge-ottawa | Three Days at the Museum: Building Trust, Bridging Worlds in Canada's Capital | Aimée Laberge | ✓ Ready | 24 photos (8 attached, 16 from Google Drive). Title corrected from "Ottawa." about.html bio added. |
| hyde-park-school-of-dance | Hyde Park School of Dance: The Nutcracker Adventure | Judy Carmack Bross | ✓ Ready | 12 photos, explicit placement + one caption (Amber Echols) from Annie. |
| auditorium-gala | The Auditorium's 2026 Gala: A Landmark's Impact Celebrated | Judy Carmack Bross | ✓ Ready | 16 photos from Google Drive (Emma), all individually captioned; removed one duplicate (photo 1 = existing cover, byte-identical). |
| fabrizio-potawatomi | The Potawatomi Tribe's New Display Case at the Field Museum | Fabrizio E. Paco | ✓ Ready | Sig's 3 wording edits applied; "tribes represented in" fix applied as an editorial change (John, Dec 4) — no follow-up with Fabrizio needed. |
| christophe-legrande | Christophe's Fine Foods Opened This Week in Lincoln Park | Judy Carmack Bross | ✓ Ready | Docx (Judy's own draft, Emma never responded) + 9 photos (cover attachment + 8 from his Drive folder, excluding 2 PR PDFs and a promotional invite graphic). Title corrected from "Christophe Legrande: New Gourmet Shop." Garbled sentence replaced with Judy's supplied text (Dec 5, #803). Homepage card crop fixed — `object-position: center 15%` (Judy flagged his face was cut off, confirmed via card_crops.py). |
| drake-boehm-jane-addams | Jane Addams Hull House Museum Hosts Book Launch, Celebrating the Legacy of the Hull House Theater | Drake Boehm | ✓ Ready | Cover + 7 photos, all attached directly, explicit captions. This piece came from `dboeh@uic.edu`, not his usual `drakeboehm@icloud.com` — keep watching both (John, Dec 5: keep the icloud address, don't replace it). Title corrected from "Jane Addams Hull-House Museum." |
| minnie-marie-hayes-tea | How Tea Changed the World | MinnieMarie Mitchell Hayes | ✓ Ready | 32 photos (several side-by-side groupings) + bio. New slug, inserted in the slot vacated by Marcy. |
| datebook | DateBook | Annie Delfosse | ✓ Built | November block removed; `Theater of the Mind` and `A Revolution of Values` (both still ongoing) carried forward into December rather than deleted. Added Annie's new December events (Harris Theater x2, Manual Cinema) plus 3 new "Looking Forward to 2027" items (Guarneri Hall, CYSO, Harris Theater gala). Removed 3 single-date December events that had already passed by Dec 6 (FACETS, South Chicago Dance Theatre, Chicago Scots). |
| daily-star-december | Astrochart | Victoria Martin | ✓ Built | 29 day sections, Dec 6, 2026 – Jan 3, 2027, plus December/January highlights. |

## Held (removed from this edition)

See `future-articles.html` for full detail:
- **Irish Georgian Society Dinner** (Kipper Lance) — asked for another week Dec 3, no new date given.
- **Marcy's Picks** (gift guide) — pushed to Dec 14; blast photo/teaser already in hand for that edition.
- Jill Lowe, Francesco's "A Soup in Winter," Sig's Suzette Gala, Breakthrough Ball, 1301 Astor Street — all confirmed for Dec 13 per Judy's Dec 2 schedule.

## Things to flag, not fix silently

Contributor text kept verbatim per house rule — these read as likely typos but weren't corrected:
- Christophe's piece: "vacant 711" / "coolers at the 711" (probably means 7-Eleven) — still as-written, pending Judy's call.
- Drake's piece: "Jane Addam's bedroom" (missing the final s — should likely be "Jane Addams's" or "Jane Addams'").

**Resolved Dec 5 (from Judy's reply, #803):**
- The garbled "Noting that his that the shop..." sentence in Christophe's piece — replaced with Judy's own supplied wording.
- Christophe's homepage card photo cropped off his face at desktop/tablet widths — fixed with `object-position: center 15%`, verified via `card_crops.py` contact sheet.
- Also found and fixed separately: David Sweet's and Fabrizio's homepage teasers were still showing the stale "Coming in the December 6, 2026 edition" placeholder (mistake #60) — missed in the first build pass, caught when John reported "Fabrizio's article is not laid out."

**Resolved Dec 5 (source audit pass, before publish):**
- David Sweet's article was missing italics on 5 show/book titles present in the source docx (*Chicago's Northern Suburbs* x4, *Chicago by Boat*, *The Most Beautiful Places in Chicago*, *10 that Changed America*, *The Great Gatsby* x2) — restored.
- Hyde Park's duplicate photo (hero = first inline figure, byte-identical) — removed the inline duplicate.
- Tea article's Bruce Richardson credit block — moved into a proper `<figcaption>`, fixed book-title italics that had been merged into one run including the dividing comma, and reflowed from 5 forced lines to one flowing line.
- Judy's "chef"/"owner" wording fix in Christophe's piece — applied.

**Resolved Dec 5 (caught during `/stage`/`/publish`, before pushing to production):**
- A stray `about.html` popup entry for the held "Marcy's Picks" article (dated Dec 6, though held to Dec 14) — removed from dev2, dev, and master.
- The internal-nav bar was live (uncommented) on `christophe-legrande` and `david-sweet-geoffrey-baer` on dev and in the master merge — an earlier single-file hotfix (`git checkout dev2 -- <file>`) had brought back dev2's whole uncommented-nav state along with the intended fix. Recommented on both branches.

## Notes

- Nov 29 moved to Past Editions with a landing page; Oct 25 dropped from the homepage.
- Homepage teasers rewritten for all 8 Ready articles (mistake #60).
- Watch both `drakeboehm@icloud.com` (kept, per John) and `dboeh@uic.edu` (this piece's sender) for Drake going forward — don't drop the icloud address.
- Pending (not yet John's call): proposed to Judy (#813, Dec 5) giving writers access to their own stats and reader comments — awaiting her reply.

## Sources

- david-sweet-geoffrey-baer: `1a22982bbafecf9a` (docx + 3 photos), `1a2298fc45b4affd` (premieres fix)
- fabrizio-potawatomi: `1a243790202fba17` (corrected text, used for build)
- aimee-laberge-ottawa: `1a2423104f9d5a59` (article, cover, photos 1-8 + Drive links for 9-24), `1a241ab4736c73b9` (bio)
- hyde-park-school-of-dance: `1a24552d66accc95` (text), `1a24554a501d0024` (12 photos), `1a240ddfc9b68e10` (cover)
- auditorium-gala: `1a246b6fc2e3eee0` (text + 16 Drive photo links), `1a233daea904` (cover, pre-existing)
- christophe-legrande: `1a246b589518645c` (docx text), `1a23ddca9eb5e867` (cover), Drive folder `1aIc_HMrVbv3vfmste986hA-5xdn0AtDr` (9 usable photos)
- drake-boehm-jane-addams: `1a244accb6396bb3` (text + cover + 7 photos, all attached)
- minnie-marie-hayes-tea: `1a2427ba20eddc81` (article, cover, 32 photos), `1a242bdf5cc95c50` (bio + byline correction)
- daily-star-december: `1a23d13506b0abb8` (corrected `DEC 2026 CCM.docx`)
