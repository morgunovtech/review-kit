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

# The sections of the two READMEs, in order: English, Russian. A section added, renamed or moved in one
# file is added, renamed or moved in the other and here.
SECTIONS = [
    ("What it does", "Что делает"),
    ("How to run", "Как запустить"),
    ("In which order", "В каком порядке"),
    ("How to take screenshots for the UX review", "Как снять скриншоты для UX"),
    ("Page source for the SEO check", "Код страницы для проверки SEO"),
    ("What to do with the report", "Что делать с отчётом"),
    ("What the checks do not do", "Чего эти проверки не делают"),
    ("Where this comes from", "Откуда это"),
    ("Privacy", "Приватность"),
    ("Tech stack", "Стек"),
    ("Run locally", "Запуск локально"),
    ("Tests", "Тесты"),
    ("Deploy", "Деплой"),
    ("What it creates outside the repo", "Что проект создаёт снаружи"),
]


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

for readme, column in (("README.md", 0), ("README.ru.md", 1)):
    want = ["## " + pair[column] for pair in SECTIONS]
    check(headings(ROOT / readme) == want, f"{readme}: its sections are not those of SECTIONS, in that order")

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
