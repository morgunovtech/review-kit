# AGENTS.md

Rules for coding agents working in this repository (Codex reads this file; Claude reads CLAUDE.md and `~/CLAUDE.md`, which say the same).

- Every change goes through a branch and a PR. Don't open several PRs for alternative attempts at the same task; close what will not be merged.
- No twins: when rewriting or porting a file, delete the old version in the same PR. README.md and README.ru.md change together.
- Never commit secrets (`.env`, credential files). A secret that reached git history is revoked first; rewriting history comes second.
- Nothing here names a real person, a path on someone's machine (the pointer to `~/CLAUDE.md` above aside) or a product under review; reports of trial runs stay out of the repository.
- Run `python3 -I -B scripts/check.py` before a push: it is what CI runs.
- When the project gains a bot, API key, server, DNS record or hosted project, add it to the "What it creates outside the repo" section of README.md.
