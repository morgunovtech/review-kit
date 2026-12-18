#!/usr/bin/env python3
"""The repository's own check, the one CI runs: the instruction files, the archives and the two READMEs."""
import pathlib
import re
import subprocess
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROMPTS = sorted((ROOT / "prompts").glob("*.md"))
GUIDE = "review-kit/Как пользоваться.html"
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def frontmatter(path):
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    return match.group(1) if match else ""


def headings(path):
    return [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("## ")]


check(len(PROMPTS) == 4, f"prompts/ holds {len(PROMPTS)} files, the READMEs describe 4")
for p in PROMPTS:
    head = frontmatter(p)
    check(re.search(rf"^name: {re.escape(p.stem)}$", head, re.M), f"{p.name}: frontmatter name is not {p.stem}")
    check(re.search(r"^description: ", head, re.M), f"{p.name}: no description in the frontmatter")
    for readme in ("README.md", "README.ru.md"):
        check(f"`{p.name}`" in (ROOT / readme).read_text(encoding="utf-8"), f"{readme} does not name {p.name}")

en, ru = headings(ROOT / "README.md"), headings(ROOT / "README.ru.md")
check(len(en) == len(ru), f"README.md has {len(en)} sections, README.ru.md has {len(ru)}")

built = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "build.py")], capture_output=True, text=True)
check(built.returncode == 0, f"build.py failed: {built.stderr.strip()[-300:]}")
if built.returncode == 0:
    with zipfile.ZipFile(ROOT / "dist" / "review-kit.zip") as z:
        names = set(z.namelist())
        want = {f"review-kit/{p.name}" for p in PROMPTS} | {GUIDE}
        check(names == want, f"review-kit.zip holds {sorted(names)}, expected {sorted(want)}")
        if GUIDE in names:
            page = z.read(GUIDE).decode("utf-8")
            check("repo-only" not in page and "<h2>" in page, "the guide page kept a repo-only block or lost its sections")
            check(not re.search(r'(src|href)="https?://[^"]*\.(css|js|woff2?)', page), "the guide page loads a file from the network")
    for p in PROMPTS:
        with zipfile.ZipFile(ROOT / "dist" / f"{p.stem}.skill.zip") as z:
            check(z.namelist() == [f"{p.stem}/SKILL.md"], f"{p.stem}.skill.zip does not hold {p.stem}/SKILL.md alone")

for e in errors:
    print("FAIL", e)
print("ok" if not errors else f"{len(errors)} problem(s)")
sys.exit(1 if errors else 0)
