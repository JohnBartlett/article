# December 13, 2026 Edition — Status

_Updated: 2026-12-12_

Skeleton prepped on dev2 with 7 confirmed articles, all with content already in hand. Kipper's Georgian Society Dinner and the Newberry exhibition are held — no content in hand for either, not stubbed. A full week of check gap (Dec 5–12) meant this material sat unprocessed; see `EMAIL_LOG.md` #815–833 for the catch-up.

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

- **Kipper's Georgian Society Dinner** — Judy herself flagged this "(?)" in the lineup. No content received since his Dec 3 request for another week. Not stubbed.
- **Newberry Library exhibition piece** — Annie hasn't sent it. Not stubbed.
- **Editor's Page reprint** — Judy's intro paragraph for the Village Chicago/Niki Fox interview reprint is in hand (#825), but the actual interview text to reprint has not been sent. Not a nav-chain article; goes on `editorial.html`.
- **December DateBook additions** — carried forward from Dec 6 unchanged; no new December-only events added yet for this edition.
- **All 7 article bodies/photos** — content is in hand by email for all 7 (see Articles table below) but not yet built into the stubs. `/new-edition` still needs to run.

## Blockers

- **1301 Astor cover photo** — two different candidates sent: Ana's `COVER 1301.jpg` (B&W Suzette Morton Davidson, per Judy's description) vs. Judy's separately-sent `IMG_2194.jpg` (#830/#831). Needs reconciling before building — don't guess.
- **Francesco's AI-generated illustrations** — he asked (in his original Nov 22 email, re-surfaced #819) whether CCM wants 1–3 AI-generated B&W illustrations run alongside the real photos for "A Soup in Winter." Never answered by Judy or John.
- **Marcy's gift guide format** — her final copy has no photos this time, just text + links; she asked John's opinion on that approach and wants to see the layout once built.

## Articles

| Slug | Title | Author | HTML | Photos | Notes |
|------|-------|--------|------|--------|-------|
| 1301-astor-art-deco | David Adler Art Deco And the Chicago Icons Who Loved It | Judy Carmack Bross | Placeholder | — | Full text + 9 named photos in hand (#829, Dec 11). Cover ambiguity — see Blockers. |
| sig-aips-benefit | Artists in Public Schools Benefit | Sigalit Zetouni | Placeholder | — | Text + 1 photo + credit in hand (#823, Dec 9). No real title given yet — "Blast" style recap. |
| jill-lowe-osculation | Osculation – A Kiss Is Just A Kiss | Jill Lowe | Placeholder | — | Full article + photos in hand (Dec 5), plus a separate photo-order email. |
| breakthrough-ball | The Breakthrough Ball: The Odyssey of An Epic Success | Judy Carmack Bross | Placeholder | — | Full text, captions, 13 Drive-linked photos in hand (#827/#828, Dec 11–12). Cover = Jennifer Rhind (photo 1). Photos not yet downloaded. |
| david-sweet-sporting-life | Moustaches, Mules, and Memories: Nancy Finley and Her Days with the Oakland A's | David A. F. Sweet | Placeholder | — | Docx + 3 photos in hand (#818, Dec 7), captions given in order. |
| francesco-soup-winter | A Soup in Winter | Francesco Bianchini | Placeholder | — | Docx + 3 photos in hand. AI-illustration question open — see Blockers. |
| marcys-gift-guide | Marcy's Picks: The Holiday Edit | Marcy Carmack | Placeholder | — | Final docx in hand (#826, Dec 11–12). No photos, text + links instead. |
| datebook | DateBook | Annie Delfosse | Built | — | Copied forward from Dec 6 unchanged; no new December content added yet. |
| daily-star-december | Astrochart | Victoria Martin | Built | — | Copied forward from Dec 6 unchanged; already covers through Jan 3, 2027, so no extension needed yet. |

## Notes

- Nav chain order (hero → last): 1301-astor-art-deco → sig-aips-benefit → jill-lowe-osculation → breakthrough-ball → david-sweet-sporting-life → francesco-soup-winter → marcys-gift-guide.
- David Sweet's "maybe #2?" suggestion (#818) was not applied — kept at official lineup position #5 (John's call, Dec 12).
- Homepage hero/cards currently show placeholder images and "Coming in the December 13, 2026 edition." teasers for all 7 — must be replaced once each article is built (mistake #60).
- A separate, unrelated gap found and fixed during this prep: `editions/2026-12-06/index.html` (the edition's own landing page) didn't exist — mistake #48's exact failure mode. Built it this session; also found and removed a stray, unlinked `editions/2026-12-06/marcy-gift-guide/` stub left over from an earlier Dec 6 prep pass (superseded by minnie-marie-hayes-tea) that was confusing the landing-page builder.
- Also noticed: the dev2 homepage's `<!-- dev2-only -->` internal-nav bar (standing links to Reader Comments / Future Articles / etc., per CLAUDE.md) appears to be entirely missing from `index.html`'s current body — not rebuilt as part of this prep since it's a pre-existing, unrelated gap. Flagged to John; needs its own fix.
