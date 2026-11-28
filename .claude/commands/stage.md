# /stage

Promote the current dev2 work to `dev` for Vercel preview. Run this when an edition is
ready for staging review — after `/edition-checks` has passed.

## Step 0 — Pre-flight checks

Before merging, run these on dev2:

**No dangling git submodules:**
```bash
git ls-files --stage | grep "^160000"
```
No output = clean. If any output: `git rm --cached <folder>`, commit, then proceed.

**No oversized images:**
```bash
find editions/ -name "*.jpg" -o -name "*.jpeg" -o -name "*.JPG" | while read f; do [ $(stat -c%s "$f") -gt 26214400 ] && echo "$f"; done
```
Compress any hits before staging — Cloudflare will reject files over 25 MB.

**No drift between dev2 and dev (CLAUDE.md #85):**
```bash
.venv/bin/python tools/branch_drift.py
```
Every "real content difference" or "file only on origin/dev" must be resolved first: put the right version on dev2, and patch dev directly when git will not carry a dev2 fix (the file counts as already merged).

**No open log rows (CLAUDE.md #74):**
```bash
grep -n '⏳' EMAIL_LOG.md
```
Every ⏳ row since the last published edition must be resolved. Close rows that a later row already resolved (mark them ✅ with the closing row's number) before staging.

**Tooling-only commits don't need staging:** If the only changes since last stage are to `.claude/commands/`, `CLAUDE.md`, `tools/`, or `_template/` (no article HTML, photos, or homepage changes), skip staging. Tooling changes are harmless on dev2 and will flow through naturally with the next edition's content.

## Step 1 — Switch to dev and merge

```bash
git checkout dev
git merge -X theirs dev2
```

If there are modify/delete conflicts (files deleted in dev but still in dev2), those are
dev2-only files — remove them:

```bash
git rm <conflicted-file>
```

**Known dev2-only files to always remove if they appear:**
- `editions/*/demo*/index.html` — layout demo pages
- `editions/*/datebook2.html`, `datebook3.html`, `datebook4.html` — draft datebook iterations
- `future-articles/*/index.html` — unpublished drafts held in future-articles/

**`EMAIL_LOG.md` and anything under `review/` come back as modify/delete conflicts on every stage.** Resolve them with `git rm`: both are dev2-only (`review/` holds the unlinked author's previews).

**Always remove the `editors/` folder from dev — it is internal-only:**
```bash
git rm -rf editors/
```
The `editors/` folder contains the internal editors' hub and must never appear on dev or master.

**Always remove `john-article-ideas/` from dev — John's private article planning notes:**
```bash
git rm -rf --ignore-unmatch john-article-ideas/
```
Plain Markdown would be publicly fetchable on Cloudflare if it reached master.

## Step 2 — Comment out all internal-nav blocks

The `<!-- dev2-only -->` internal editors menu must **not** appear on dev or master.
This applies to **all HTML files** — index.html AND every article file.

```bash
python3 tools/comment_internal_nav.py
git add -u
```

The script converts every instance of:
```html
<!-- dev2-only -->
<div class="internal-nav">...</div>
```
to:
```html
<!-- dev2-only
<div class="internal-nav">...</div>
-->
```

Verify the result, not the script's count. This must print 0:
```bash
git grep -l '<!-- dev2-only -->' -- '*.html' | wc -l
```
On Nov 7, 2026 the script reported 0 files changed while the May 24 DateBook's styled menu was still visible (the pattern has since been widened).

## Step 3 — Disable GA4 on dev

```bash
python3 tools/disable_ga4.py
git add -u
```

Verify the file count looks right (should match all HTML files in the repo).

## Step 4 — Verify internal-only pages are not surfaced

The following pages exist on dev2 for internal use only. They must **not** be linked from
any public-facing page on dev or master:

- `reader-comments.html`
- `future-articles.html`
- `comments.html`
- Any edition-specific planning or draft pages

These files may exist in the repo — that's fine. They just must not be linked from any public nav.

```bash
grep -r "reader-comments\|future-articles\|comments\.html" \
  index.html about.html editions/ --include="index.html" \
  | grep -v "internal-nav\|<!-- dev2-only\|<!--"
```

Any output that is not inside a comment block is a live public link — remove it.

## Step 4b — Strip internal-only files (run LAST, after the tools/ scripts above)

dev and master must contain only reader-facing files. Until Sept 26, 2026 this step didn't exist,
so every stage/publish carried `EMAIL_LOG.md` (contributor and subscriber email addresses),
`CLAUDE.md`, `tools/`, `.claude/`, `_attachment-staging/*/meta.json` and `STATUS.md` files onto
the live site, where Cloudflare served them publicly.

```bash
bash tools/strip_internal_files.sh
git ls-files | grep -E '^[^/]+\.md$|^(tools|\.claude|_template|_attachment-staging|_bios|docs|dashboard|editors|john-article-ideas|demos|_archive)/|/STATUS\.md$' \
  && echo "STOP: internal files still on dev" || echo "clean"
git grep -l 'name="ccm-retrospective" content="dev2-only"' -- writers/ \
  && echo "STOP: a dev2-only writer retrospective is on this branch" || echo "no dev2-only retrospectives"
```

The merge in Step 1 will usually re-add these (dev2 keeps changing them), often as
modify/delete conflicts; resolve those with `git rm`, then this step removes the rest.
It deletes `tools/` from dev, so it must run after Steps 2–3.

## Step 5 — Commit and push

```bash
git add -u
git commit -m "Stage <edition date> edition for dev preview

Merges dev2 into dev: <brief list of what's new>
Removes dev2-only experimental files; comments out internal-nav; disables GA4.

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"

git push origin dev
```

## Step 6 — (removed)

`editors/index.html` no longer exists (removed Jun 22, 2026; CLAUDE.md mistake #13). Nothing on dev2 needs updating after staging.

## Step 7 — Ask about production push time

Ask the user: **"What time should this go to production?"**

If they give a time, use `CronCreate` to schedule the `/publish` skill at that time.
Confirm the scheduled time back to the user.

If they say "now" or "manually", skip scheduling.

## Step 8 — Verify deployment and return preview URL

After pushing to dev, Vercel auto-deploys within ~1–2 minutes. Verify it succeeded:

```bash
curl -s -o /dev/null -w "%{http_code}" https://article-git-dev-johns-projects-e5fce345.vercel.app
```

200 = deployed. If not yet up, wait 60 seconds and retry before reporting to user.

The Vercel staging preview URL is:

**https://article-git-dev-johns-projects-e5fce345.vercel.app**

Return this URL as the final output — easy to copy and send to Judy.

## Notes

- **Manual dev preview deploy (Vercel's own build of `dev` is blocked, "commit author doesn't have permission"; Oct 31, 2026).** Do this after the push, from a worktree of `origin/dev`: (1) copy `.vercel/project.json` from the main checkout into the worktree's `.vercel/` first, or Vercel creates a stray project (it created "dev-wt", since deleted); (2) if the build still says "commit author doesn't have permission", move the worktree's `.git` file aside and deploy again; (3) use `vercel deploy --yes --archive=tgz` and run it in the background (a plain deploy hung for 25 minutes); (4) wait about 5 minutes for `Ready`, then `vercel alias set <new-url> article-git-dev-johns-projects-e5fce345.vercel.app`; (5) check the home page shows the new date, the pages load, and `EMAIL_LOG.md`/`CLAUDE.md` return the homepage fallback, not file contents (judge by `<title>`, see mistake #79). Then restore `.git`, remove the worktree and delete any stray Vercel project you created (`vercel project ls`).

- **Run the merge in a temporary worktree** so the dev2 checkout is never switched:
  `git worktree add /tmp/stage-wt origin/dev -B stage-wt`, work there, push `stage-wt:dev`, then
  `git worktree remove --force /tmp/stage-wt && git branch -D stage-wt`. `tools/` is not on dev or master, so run
  `comment_internal_nav.py` / `disable_ga4.py` / `enable_ga4.py` / `strip_internal_files.sh` from the dev2
  checkout's `tools/` while inside the worktree — they all operate on the current directory.
- **Push the merge commit as is (CLAUDE.md mistake #69):** give the message with `git merge -m` (a clean
  merge commits itself — a follow-up `git commit` fails and, in an `&&` chain, silently skips the push);
  never `git pull --rebase` it; confirm `origin/dev` still equals `HEAD^1`, then push. Rename-detection
  conflicts (a deleted internal file "renamed" into an article, `.DS_Store`) resolve to dev's content.

- Never commit directly to `master` — dev → master happens only via `/publish`
- Hotfixes (dev2 → dev → master bypassing full stage) skip the `editors/` removal and internal-nav commenting — those files end up on master but are unlinked and harmless. Run a full `/stage` on the next edition to clean them up.
- Hotfixes that pull individual files via `git checkout dev -- <file>` onto master also bring the GA4-disabled wrapper (dev's form) — always grep for `GA4-disabled` in every pulled file and manually re-enable before committing. This was missed zero times only because it was checked deliberately each time on 2026-09-20; treat it as a required step, not a spot-check (see CLAUDE.md mistake #64).
- The `<!-- dev2-only -->` block in `index.html` must always be commented out before any push to dev or master
- GA4 must be disabled on dev and dev2; re-enabled only by `/publish` on master
- If the merge produces unexpected content conflicts (not just modify/delete): resolve manually, preferring dev2's version for all edition content
