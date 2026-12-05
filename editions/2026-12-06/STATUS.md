# December 6, 2026 Edition — Status

_Updated: 2026-12-04 night (build session)_

**4 of 9 articles built and verified Ready:** David Sweet, Fabrizio Potawatomi, Aimée Laberge (Ottawa), MinnieMarie Mitchell Hayes (Tea). `verify_edition.py` and `edition_checks.py` both pass clean on these four (the only remaining `edition_checks.py` flag is unrelated: a stale November DateBook month block, see Notes).

**Lineup changed structurally this session:**
- **Kipper Lance's Irish Georgian Society Dinner is removed** from the nav chain and homepage (asked Judy for another week on Dec 3, #756, no new date given — folder deleted, logged as Held in `future-articles.html`).
- **Marcy's gift guide is removed** from the nav chain and homepage (pushed to Dec 14, #767/#771 — folder kept on disk with her blast photo/teaser, unlinked, logged as Held in `future-articles.html`).
- **MinnieMarie Mitchell Hayes' tea article is new**, built into the slot vacated by Marcy (last position in the chain). This was an editorial placement choice (Judy said "feel free to change around" when she suggested a different order) — not a literal replication of her Dec 3 reordering email.
- **Aimée Laberge's real title is "Three Days at the Museum: Building Trust, Bridging Worlds in Canada's Capital"**, not "Ottawa" (the old working title) — fixed everywhere (H1, `<title>`, homepage card, about.html, sibling nav links).

**Current nav chain (hero → last):**
1. `david-sweet-geoffrey-baer` — WTTW Mainstay Explores Northern Suburbs in New Show — **Ready**
2. `aimee-laberge-ottawa` — Three Days at the Museum: Building Trust, Bridging Worlds in Canada's Capital — **Ready**
3. `hyde-park-school-of-dance` — Hyde Park School of Dance Performance — placeholder text, cover photo in hand
4. `auditorium-gala` — The Auditorium Gala — placeholder text, cover photo in hand
5. `fabrizio-potawatomi` — The Potawatomi Tribe's New Display Case at the Field Museum — **Ready** (one open wording question, see Blockers)
6. `christophe-legrande` — Christophe Legrande/Lagrange: New Gourmet Shop — no text yet, cover + his own photos in hand
7. `drake-boehm-jane-addams` — Jane Addams Hull-House Museum — not received
8. `minnie-marie-hayes-tea` — How Tea Changed the World — **Ready**

(Slug `aimee-laberge-ottawa` kept as-is — renaming it would break every inbound link built this session; only the display title changed.)

## Articles

| Slug | Title | Author | Status | Notes |
|------|-------|--------|--------|-------|
| david-sweet-geoffrey-baer | WTTW Mainstay Explores Northern Suburbs in New Show | David A. F. Sweet | ✓ Ready | Built from docx + 3 captioned photos; "premieres" fix applied; embedded trailer link recovered from docx hyperlink. |
| aimee-laberge-ottawa | Three Days at the Museum: Building Trust, Bridging Worlds in Canada's Capital | Aimée Laberge | ✓ Ready | Built from full text + 24 numbered photos (8 attached, 16 fetched from Google Drive) + bio. Title corrected from "Ottawa." about.html bio added. |
| fabrizio-potawatomi | The Potawatomi Tribe's New Display Case at the Field Museum | Fabrizio E. Paco | ✓ Ready | Built with Sig's 3 wording edits applied. One open item: see Blockers. |
| minnie-marie-hayes-tea | How Tea Changed the World | MinnieMarie Mitchell Hayes | ✓ Ready | Built from full text + 32 numbered photos (several side-by-side groupings) + bio (trimmed per Judy's "shave what you want"). about.html bio added. New slug, inserted in the slot vacated by Marcy. |
| hyde-park-school-of-dance | Hyde Park School of Dance Performance | Judy Carmack Bross | Placeholder | Text/photos with Annie, not yet forwarded to John. Cover `Toys MM .jpeg` in hand. |
| auditorium-gala | The Auditorium Gala | Judy Carmack Bross | Placeholder | Text/photos with Emma, not yet forwarded to John. Cover `Jared Dixon, Rod Dixon.jpeg` in hand. |
| christophe-legrande | Christophe Legrande/Lagrange: New Gourmet Shop | Judy Carmack Bross | Placeholder | Cover + his own Drive-linked photos in hand (#760/#761); story text still not received. Spelling still inconsistent across Judy's emails — ask once it arrives. |
| drake-boehm-jane-addams | Jane Addams Hull-House Museum | Drake Boehm | Placeholder | Not received; due Fri Dec 5 (email format, inline captioned photos). |
| datebook | DateBook | Annie Delfosse | Copied | Carries a stale November month block — needs Annie's December update + curation pass (not a mechanical prune; several listings run into December). |
| daily-star-december | Astrochart | Victoria Martin | ✓ Built | Built from `DEC 2026 CCM.docx` (#758): 29 day sections, Dec 6, 2026 through Jan 3, 2027, plus December and January-preview highlights. Old Nov 29–Dec 5 bridge days removed per mistake #21 (dates before the edition date). Two day-header/time splits and one missing aspect fixed by hand against the source. |

## Held (removed from this edition)

See `future-articles.html` for full detail:
- **Irish Georgian Society Dinner** (Kipper Lance) — asked for another week Dec 3, no new date.
- **Marcy's Picks** (gift guide) — pushed to Dec 14.
- Jill Lowe, Francesco's "A Soup in Winter," Sig's Suzette Gala, Breakthrough Ball, 1301 Astor Street — all confirmed for Dec 13 per Judy's Dec 2 schedule.

## Blockers

- **Fabrizio's missing-word question is still unanswered.** His "corrected version" (#788) applied Sig's three edits but left "the Indigenous tribes that some of the exhibit's showcases" exactly as before, no comment either way. The published sentence uses his verbatim (ungrammatical) text — needs a direct, specific follow-up, then a one-sentence patch once he answers.
- **Christophe Legrande / Lagrange spelling** — inconsistent across Judy's emails. Ask once his story text arrives.
- **Annie's DateBook** — needs her December update; current page still carries a November month block `edition_checks.py` flags every run.
- **Francesco's AI-illustrations question** (#678) — still unanswered by Judy; moot for Dec 6, relevant whenever his piece runs.
- **Marcy's teaser complaint** — Joe says she's been subscribed since 2020, suggested she check Junk. Not yet confirmed with Marcy.

## Sources

- david-sweet-geoffrey-baer: `1a22982bbafecf9a` (docx + 3 photos), `1a2298fc45b4affd` (premieres fix)
- fabrizio-potawatomi: `1a23e502279264e9` (original text + 4 photos), `1a243790202fba17` (corrected text, used for build)
- aimee-laberge-ottawa: `1a2423104f9d5a59` (article, cover, photos 1-8), `1a241ab4736c73b9` (bio); photos 9-24 fetched from Google Drive links in the same email
- minnie-marie-hayes-tea: `1a2427ba20eddc81` (article, cover, 32 photos), `1a242bdf5cc95c50` (bio + byline correction)
- hyde-park-school-of-dance: `1a231c762f7dfc5e` (cover)
- auditorium-gala: `1a233daea902178c` (cover)
- christophe-legrande: `1a23ddca9eb5e867` (cover), `1a23dde3a5a85da2` (his photos via Drive, not yet downloaded — text still pending)
- marcy-gift-guide (held, Dec 14): `1a231e7604ba257f` (blast photo, teaser)

## Notes

- Nov 29 moved to Past Editions with a landing page; Oct 25 dropped from the homepage.
- Homepage teasers are prep placeholders; rewrite each when the article is built (mistake #60) — done for the 4 Ready articles.
- Build order for what's left: Christophe (once text arrives), Hyde Park and Auditorium (once forwarded from Annie/Emma), Drake (due Dec 5).
