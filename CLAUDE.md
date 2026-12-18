# CLAUDE.md — review-kit

General rules for every project (branches and PRs, worktrees, no twins, repos in `~`, secrets) live in `~/CLAUDE.md`. What the kit is and how to use it: README.md.

## Commands

- Build the archives: `python3 build.py` (writes `dist/`, which is not committed).
- Check, the same as CI: `python3 -I -B scripts/check.py`.

## Rules

- Every change goes through a branch and a PR; a release adds a CHANGELOG.md entry (`## X.Y.Z — YYYY-MM-DD`); `land` tags it and attaches the archives built from the merged commit (its `assets` in `REPOS`).
- An instruction file in `prompts/` is self-contained: one Markdown file with `name` and `description` in its frontmatter, readable by an assistant with no terminal. It is written in English; the report it asks for is in the user's language.
- A check an assistant cannot make is reported as not checked, never as a finding and never as fine. A rule added to one file's "What you can see" or "Rules" is weighed for the other three.
- Nothing in the repository names a real person, a path on someone's machine (the pointer to `~/CLAUDE.md` above aside), the owner's infrastructure or anyone's product under review. Examples are invented. Reports of trial runs are not committed.
- README.md and README.ru.md are twins: the same sections in the same order (`SECTIONS` in `scripts/check.py` lists them). The part between `<!-- repo-only -->` marks stays out of the guide page in the archive.
- The guide page is opened from an archive, often offline: it inlines the `--v4-*` design tokens and loads nothing from the network; no font-weight 700, square corners, no shadows.
- Keep the README section "What it creates outside the repo" current.
