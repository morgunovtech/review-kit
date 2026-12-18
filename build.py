#!/usr/bin/env python3
"""Rebuilds dist/ from prompts/: one zipped skill per check, and one archive to hand to a person
(the four instruction files and the Russian guide as a page that opens in any browser)."""
import html
import pathlib
import re
import shutil
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
DIST = ROOT / "dist"
GUIDE = "Как пользоваться.html"
REPO_ONLY = re.compile(r"<!-- repo-only -->.*?<!-- /repo-only -->\n?", re.S)


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)


def to_html(markdown):
    """Markdown of the guide to HTML: headings, paragraphs, lists, tables. Nothing else is used there."""
    out, lines, i = [], markdown.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            out.append(f"<h{level}>{inline(line[level:].strip())}</h{level}>")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>")
            out += ["<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body]
            out.append("</tbody></table>")
        elif re.match(r"(-|\d+\.) ", line):
            tag = "ul" if line.startswith("- ") else "ol"
            items = []
            while i < len(lines) and lines[i].strip() and (re.match(r"(-|\d+\.) ", lines[i]) or lines[i].startswith(" ")):
                if lines[i].startswith(" "):
                    items[-1] += " " + lines[i].strip()
                else:
                    items.append(re.sub(r"^(-|\d+\.) ", "", lines[i]))
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#|\||- |\d+\. )", lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


# The page is opened from an archive, often offline: it loads nothing from the network. Colours are the
# morgunov.tech design tokens (ds/v1/tokens.css), inlined; IBM Plex is used where it is installed.
PAGE = """<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Как пользоваться</title>
<style>
:root{{--v4-bg:#edeae5;--v4-paper:#f5f2ed;--v4-fg:#14110d;--v4-line:#c9c5bd;--v4-orange-text:#b03e10;
--v4-mono:"IBM Plex Mono",ui-monospace,"SF Mono",Menlo,monospace;
--v4-sans:"IBM Plex Sans",ui-sans-serif,-apple-system,"Segoe UI",sans-serif;color-scheme:light dark}}
@media (prefers-color-scheme:dark){{:root{{--v4-bg:#14130f;--v4-paper:#1c1a16;--v4-fg:#ece7dd;
--v4-line:#3a3530;--v4-orange-text:#ff6a2e}}}}
body{{font:400 17px/1.55 var(--v4-sans);max-width:46rem;margin:0 auto;padding:1.25rem;
color:var(--v4-fg);background:var(--v4-bg)}}
h1,h2,th,strong{{font-weight:600}}h1{{font-size:1.6rem;line-height:1.25}}h2{{font-size:1.25rem;margin-top:2rem}}
a{{color:var(--v4-orange-text)}}
table{{border-collapse:collapse;width:100%;display:block;overflow-x:auto}}
th,td{{border:1px solid var(--v4-line);padding:.5rem .6rem;text-align:left;vertical-align:top}}
code{{font:400 .88em var(--v4-mono);background:var(--v4-paper);border:1px solid var(--v4-line);padding:0 .25em}}
li{{margin:.35rem 0}}
</style></head><body>
{body}
</body></html>
"""


def main():
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir()
    prompts = sorted((ROOT / "prompts").glob("*.md"))
    for p in prompts:
        with zipfile.ZipFile(DIST / f"{p.stem}.skill.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.write(p, f"{p.stem}/SKILL.md")
    source = REPO_ONLY.sub("", (ROOT / "README.ru.md").read_text(encoding="utf-8"))
    guide = PAGE.format(body=to_html(source.replace("# review-kit: ч", "# Ч", 1)))
    (DIST / GUIDE).write_text(guide, encoding="utf-8")
    with zipfile.ZipFile(DIST / "review-kit.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in prompts:
            z.write(p, f"review-kit/{p.name}")
        z.writestr(f"review-kit/{GUIDE}", guide)
    # The guide's name is Cyrillic: a console in another encoding prints it escaped instead of failing.
    sys.stdout.reconfigure(errors="backslashreplace")
    for f in sorted(DIST.iterdir()):
        print(f.name, f.stat().st_size)


if __name__ == "__main__":
    main()
