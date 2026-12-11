#!/usr/bin/env python3
"""Build the library's website from its signed manifest.

    python site/build.py . --out _site

Reads MANIFEST.json, which lists what the library proved and signed, and for each
entry the .kab file and the .md exegesis beside it. Writes one page per entry,
laid out like a paper, and an index of them all.

Only what the manifest covers is published. A file whose checksum differs from
the manifest stops the build, and a file the manifest does not list is ignored.

An exegesis is someone's prose, and it is not trusted: everything in it is
escaped, and only the plain subset of Markdown below is given any meaning.

Standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import html
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

BOOKS = ("Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy")

#: Words in a formal statement that only point at a place in the text; the rest are the operations.
_POINTERS = {"torah", "word", "words", "verse", "verses", "length", "word_count", "letter", "letters"}

ABOUT = "A shared library of proved theorems about the letters of the Torah"

#: Where the checker lives.
REMEZ = "https://github.com/timhwang/remez"

#: Whom to ask about becoming a collaborator: the name shown, and where it leads.
CONTACT = ("@timhwang", "https://x.com/timhwang")


class BuildError(Exception):
    pass


# -- Markdown, the plain subset ---------------------------------------------------------------------------------

_ITEM = re.compile(r"^(\s{0,3})([-*+]|\d{1,9}[.)])\s+(.*)$")
_HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
_FENCE = re.compile(r"^\s{0,3}(```+|~~~+)")
_RULE = re.compile(r"^\s{0,3}([-*_])(\s*\1){2,}\s*$")
_DIVIDER = re.compile(r"^\s*\|?\s*:?-{1,}:?\s*(\|\s*:?-{1,}:?\s*)*\|?\s*$")


def _starts_block(line: str) -> bool:
    return bool(_HEADING.match(line) or _FENCE.match(line) or _RULE.match(line) or _ITEM.match(line)
                or line.lstrip().startswith(">"))


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def blocks(text: str) -> list[tuple]:
    """Markdown as a list of blocks: heading, para, code, list, quote, table, rule."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out: list[tuple] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        fence = _FENCE.match(line)
        if fence:
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(fence.group(1)):
                body.append(lines[i])
                i += 1
            i += 1
            out.append(("code", "\n".join(body)))
            continue
        heading = _HEADING.match(line)
        if heading:
            out.append(("heading", len(heading.group(1)), heading.group(2)))
            i += 1
            continue
        if _RULE.match(line):
            out.append(("rule",))
            i += 1
            continue
        if line.lstrip().startswith(">"):
            body = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                body.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append(("quote", blocks("\n".join(body))))
            continue
        item = _ITEM.match(line)
        if item:
            ordered = item.group(2)[0].isdigit()
            items = []
            while i < len(lines):
                found = _ITEM.match(lines[i])
                if not found or found.group(2)[0].isdigit() != ordered:
                    break
                body = [found.group(3)]
                i += 1
                while i < len(lines):
                    indented = lines[i].startswith(("  ", "\t")) and lines[i].strip()
                    if indented:
                        body.append(re.sub(r"^( {1,4}|\t)", "", lines[i]))
                    elif not lines[i].strip() and i + 1 < len(lines) and lines[i + 1].startswith(("  ", "\t")) \
                            and lines[i + 1].strip():
                        body.append("")
                    elif lines[i].strip() and not _starts_block(lines[i]):
                        body.append(lines[i].strip())
                    else:
                        break
                    i += 1
                items.append(blocks("\n".join(body)))
            out.append(("list", ordered, items))
            continue
        if "|" in line and i + 1 < len(lines) and "-" in lines[i + 1] and _DIVIDER.match(lines[i + 1]):
            head = _cells(line)
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip() and "|" in lines[i]:
                rows.append(_cells(lines[i]))
                i += 1
            out.append(("table", head, rows))
            continue
        body = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not _starts_block(lines[i]):
            body.append(lines[i].strip())
            i += 1
        out.append(("para", " ".join(body)))
    return out


def _safe(url: str) -> bool:
    scheme = re.match(r"^\s*([a-zA-Z][a-zA-Z0-9+.\-]*):", html.unescape(url))
    return scheme is None or scheme.group(1).lower() in ("http", "https", "mailto")


def _spans(escaped: str) -> str:
    def link(found: re.Match) -> str:
        return f'<a href="{found.group(2)}">{found.group(1)}</a>' if _safe(found.group(2)) else found.group(1)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, escaped)
    text = re.sub(r"&lt;(https?://[^\s&]+)&gt;", r'<a href="\1">\1</a>', text)
    text = re.sub(r"\*\*(?!\s)(.+?)(?<!\s)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"(?<![*\w])\*(?![\s*])(.+?)(?<![\s*])\*(?![*\w])", r"<em>\1</em>", text)


_HEBREW = re.compile(r"(<[^>]*>)|([\u0590-\u05FF]+(?: [\u0590-\u05FF]+)*)")


def isolate(markup: str) -> str:
    """Set each run of Hebrew apart, so that what surrounds it keeps its own order.

    Without this a browser lays out `permutation(תמים, מתים)` with the two words exchanged, and draws
    a number that follows a Hebrew word on the wrong side of it.
    """
    return _HEBREW.sub(lambda found: found.group(1) or f'<bdi lang="he">{found.group(2)}</bdi>', markup)


def escape(text: str) -> str:
    """Plain text as HTML, with its Hebrew set apart."""
    return isolate(html.escape(text))


def inline(text: str) -> str:
    """One line of Markdown as HTML: code, bold, italic and links. Everything else is escaped."""
    out, last = [], 0
    for code in re.finditer(r"(`+)(.+?)\1", text):
        out.append(_spans(html.escape(text[last:code.start()])))
        out.append(f'<code dir="ltr">{html.escape(code.group(2).strip())}</code>')
        last = code.end()
    out.append(_spans(html.escape(text[last:])))
    return isolate("".join(out))


def plain(text: str) -> str:
    """One line of Markdown with its marks removed, for titles and search."""
    text = re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", text)
    return re.sub(r"(\*\*|`|(?<![\w*])\*(?!\s)|(?<!\s)\*(?![\w*]))", "", text).strip()


def _direction(text: str) -> str:
    hebrew = len(re.findall(r"[֐-׿]", text))
    return ' dir="rtl" lang="he"' if hebrew > len(re.findall(r"[A-Za-z]", text)) else ""


def render(items: list[tuple], lowest: int = 3) -> str:
    """Blocks as HTML. A heading inside is set no higher than <h{lowest}>."""
    out = []
    for block in items:
        kind = block[0]
        if kind == "para":
            out.append(f"<p{_direction(block[1])}>{inline(block[1])}</p>")
        elif kind == "code":
            out.append(f'<pre dir="ltr"><code>{escape(block[1])}</code></pre>')
        elif kind == "heading":
            level = min(6, max(lowest, block[1]))
            out.append(f"<h{level}>{inline(block[2])}</h{level}>")
        elif kind == "rule":
            out.append("<hr>")
        elif kind == "quote":
            out.append(f"<blockquote>{render(block[1], lowest)}</blockquote>")
        elif kind == "list":
            tag = "ol" if block[1] else "ul"
            rows = []
            for item in block[2]:
                tight = len(item) == 1 and item[0][0] == "para"
                rows.append("<li>" + (inline(item[0][1]) if tight else render(item, lowest)) + "</li>")
            out.append(f"<{tag}>" + "".join(rows) + f"</{tag}>")
        elif kind == "table":
            head = "".join(f"<th>{inline(cell)}</th>" for cell in block[1])
            rows = "".join("<tr>" + "".join(f"<td>{inline(cell)}</td>" for cell in row) + "</tr>" for row in block[2])
            out.append(f'<div class="scroll"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    return "\n".join(out)


# -- an exegesis as a paper: title, opening, numbered sections --------------------------------------------------

def paper(markdown: str) -> dict:
    """Split an exegesis into its title, what comes before the first section, and its sections."""
    items = blocks(markdown)
    title = None
    if items and items[0][0] == "heading" and items[0][1] == 1:
        title = items[0][2]
        items = items[1:]
    levels = [block[1] for block in items if block[0] == "heading"]
    top = min(levels) if levels else None
    opening, sections = [], []
    for block in items:
        if block[0] == "heading" and block[1] == top:
            sections.append({"title": block[2], "body": []})
        elif sections:
            sections[-1]["body"].append(block)
        else:
            opening.append(block)
    return {"title": title, "opening": opening, "sections": sections, "top": top}


def _sections(sections: list[dict], top: int | None) -> tuple[str, list[tuple]]:
    """Numbered sections as HTML, and the table of contents: (anchor, number, title, depth)."""
    out, contents = [], []
    for number, section in enumerate(sections, 1):
        anchor = f"S{number}"
        contents.append((anchor, str(number), plain(section["title"]), 0))
        body, sub = [], 0
        for block in section["body"]:
            if block[0] == "heading" and top is not None and block[1] == top + 1:
                sub += 1
                contents.append((f"{anchor}.{sub}", f"{number}.{sub}", plain(block[2]), 1))
                body.append(f'<h3 id="{anchor}.{sub}"><span class="tag">{number}.{sub}</span>{inline(block[2])}</h3>')
            else:
                body.append(render([block], lowest=4))
        out.append(f'<section id="{anchor}">\n<h2><span class="tag">{number}</span>{inline(section["title"])}</h2>\n'
                   + "\n".join(body) + "\n</section>")
    return "\n".join(out), contents


# -- what the manifest says ---------------------------------------------------------------------------------------

def _day(stamp: str | None) -> str:
    if not stamp:
        return ""
    try:
        when = datetime.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    except ValueError:
        return ""
    return f"{when.day} {when.strftime('%b %Y')}"


def added(root: pathlib.Path, file: str) -> tuple[str | None, str | None]:
    """When a file first entered the repository and in which commit, from git: (time, commit).

    A file that was later renamed is followed back to where it first appeared. (None, None) if git
    cannot tell.
    """
    try:
        found = subprocess.run(["git", "-C", str(root), "log", "--follow", "--diff-filter=A", "--format=%aI %H",
                                "--", file], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None, None
    lines = found.stdout.strip().splitlines()
    if found.returncode != 0 or not lines:
        return None, None
    stamp, _, commit = lines[-1].partition(" ")
    return stamp, commit or None


def repository_of(root: pathlib.Path) -> str:
    """The library's repository on GitHub as owner/name, or '' if that cannot be told."""
    named = os.environ.get("GITHUB_REPOSITORY", "")
    if not named:
        try:
            found = subprocess.run(["git", "-C", str(root), "remote", "get-url", "origin"],
                                   capture_output=True, text=True, timeout=30)
            named = found.stdout.strip() if found.returncode == 0 else ""
        except (OSError, subprocess.SubprocessError):
            named = ""
    found = re.search(r"(?:^|github\.com[:/])([A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+?)(?:\.git)?/?$", named)
    return found.group(1) if found else ""


def contributor(repository: str, commit: str | None) -> str | None:
    """The GitHub name of whoever submitted an entry, or None if that cannot be told.

    ``commit`` is the commit in which the entry first appeared. GitHub is asked which pull request
    that commit came from and who opened it; failing that, whose account the commit belongs to. This
    needs the gh command and access to the repository; without them the site is built with no
    attribution. The name in the git history is not used: it is often a person's full name and email
    address, which they did not choose to publish.
    """
    if not repository or not commit or not re.fullmatch(r"[0-9a-f]{7,64}", commit):
        return None
    for path, field in ((f"repos/{repository}/commits/{commit}/pulls", ".[0].user.login // empty"),
                        (f"repos/{repository}/commits/{commit}", ".author.login // empty")):
        try:
            found = subprocess.run(["gh", "api", path, "--jq", field], capture_output=True, text=True, timeout=30)
        except (OSError, subprocess.SubprocessError):
            return None
        login = found.stdout.strip()
        if found.returncode == 0 and re.fullmatch(r"[A-Za-z0-9-]+(\[bot\])?", login):
            return login
    return None


def order(passage: str | None) -> tuple:
    """Where a passage falls in the Torah, for sorting. Unplaced passages come last."""
    found = re.match(r"^\s*(\w+)(?:\s+(\d+))?(?::(\d+))?", passage or "")
    if not found or found.group(1) not in BOOKS:
        return (len(BOOKS), 0, 0)
    return (BOOKS.index(found.group(1)), int(found.group(2) or 0), int(found.group(3) or 0))


def operations(statements: list[str]) -> list[str]:
    """The operations a theorem's statements use, in order of first appearance."""
    seen: list[str] = []
    for statement in statements:
        for name in re.findall(r"(?<![\w?])([a-z][a-z0-9_]*)\(", statement):
            if name not in _POINTERS and name not in seen:
                seen.append(name)
    return seen


def rests_on(theorems: list[dict]) -> list[str]:
    """What the theorems of an entry depend on, in plain words."""
    out: list[str] = []
    for theorem in theorems:
        for basis in theorem.get("rests_on") or []:
            if basis.get("kind") == "text":
                edition = re.sub(r",?\s*sha256\s+\S+", "", str(basis.get("value") or "")).strip()
                said = f"the text of {basis.get('name')}" + (f" ({edition})" if edition else "")
            else:
                said = " ".join(str(basis.get(key)) for key in ("kind", "name") if basis.get(key)) \
                    + (f": {basis['value']}" if basis.get("value") else "")
            if said not in out:
                out.append(said)
    return out


def _comments(kab: str) -> list[str]:
    """The comment lines that open a theorem file, without its Title and Passage lines."""
    out = []
    for line in kab.splitlines():
        if not line.startswith("--"):
            break
        said = line[2:].strip()
        if said and not re.match(r"^(Title|Passage):", said):
            out.append(said)
    return out


def load(root: pathlib.Path, manifest: dict, repository: str = "") -> list[dict]:
    """Every entry of the manifest, with its files read and checked against it."""
    entries = []
    for listed in manifest["contents"]:
        stamp, commit = added(root, listed["file"])
        kab = root / listed["file"]
        if not kab.is_file():
            raise BuildError(f"{listed['file']} is in the manifest and not in the folder")
        if hashlib.sha256(kab.read_bytes()).hexdigest() != listed["sha256"]:
            raise BuildError(f"{listed['file']} is not the file the manifest lists")
        entry = {"id": listed["id"], "number": listed["number"], "stem": kab.stem, "file": listed["file"],
                 "sha256": listed["sha256"], "title": listed.get("title") or kab.stem,
                 "passage": listed.get("passage") or "", "theorems": listed.get("theorems") or [],
                 "imports": listed.get("imports") or [], "kab": kab.read_text(encoding="utf-8"),
                 "exegesis": None, "paper": None, "added": stamp, "by": contributor(repository, commit)}
        exegesis = listed.get("exegesis")
        if exegesis:
            md = root / exegesis["file"]
            if not md.is_file() or hashlib.sha256(md.read_bytes()).hexdigest() != exegesis["sha256"]:
                raise BuildError(f"{exegesis['file']} is not the file the manifest lists")
            entry["exegesis"] = dict(exegesis)
            entry["paper"] = paper(md.read_text(encoding="utf-8"))
        entry["said"] = _said(entry)
        entry["standing"] = _standing(entry)
        entries.append(entry)
    return sorted(entries, key=lambda entry: entry["number"])


def _said(entry: dict) -> str:
    """The entry's claim in plain words: the exegesis's first paragraph, or the file's own comments."""
    if entry["paper"]:
        for block in entry["paper"]["opening"]:
            if block[0] == "para":
                return block[1]
    comments = _comments(entry["kab"])
    return max(comments, key=len) if comments else ""


def _standing(entry: dict) -> str:
    """'known', 'unconfirmed' (said to be known, with no source confirmed) or 'new', if the exegesis says; else ''.

    The line has been worded several ways as drash has changed, and all of them are read here.
    """
    for block in (entry["paper"] or {}).get("opening", []):
        found = block[0] == "para" and re.match(r"^\*Known or new\.\*\s*(.*)", block[1])
        if found:
            said = found.group(1).lower()
            if said.startswith(("new", "no earlier source")):
                return "new"
            if said.startswith("said to be"):
                return "unconfirmed"
            return "known" if said.startswith("a known") else ""
    return ""


def retold(root: pathlib.Path, entry: dict) -> str:
    """The proofs of an entry in plain English, if remez is installed here. '' if not."""
    try:
        from remez import proving
        from remez.narration import readable
        report = proving.file_report(root / entry["file"])
        if report["error"]:
            return ""
        return "\n\n".join(readable(certificate) for certificate in report["certificates"])
    except Exception:  # the site is still worth building without the retelling
        return ""


# -- pages ----------------------------------------------------------------------------------------------------------

#: Where the site is served from; set by build(). The card that link previews show needs a full address.
_ADDRESS = ""


def address_of(repository: str) -> str:
    """Where GitHub Pages serves a repository's site, or '' if the repository is not known."""
    owner, _, name = repository.partition("/")
    return f"https://{owner.lower()}.github.io/{name}/" if owner and name else ""


def _preview(title: str, description: str) -> str:
    """What a link to the page shows when it is shared: a title, a line, and the library's card."""
    tags = [f'<meta property="og:title" content="{html.escape(title, quote=True)}">',
            f'<meta property="og:description" content="{html.escape(description, quote=True)}">',
            '<meta property="og:type" content="website">', '<meta property="og:site_name" content="masorah">']
    if _ADDRESS:
        tags += [f'<meta property="og:image" content="{html.escape(_ADDRESS, quote=True)}social-card.png">',
                 '<meta property="og:image:width" content="1280">', '<meta property="og:image:height" content="640">',
                 '<meta name="twitter:card" content="summary_large_image">']
    return "\n".join(tags)


def _shell(title: str, body: str, description: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
{_preview(title, description)}
<link rel="stylesheet" href="style.css">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="favicon.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
</head>
<body>
<header class="bar">
<a class="mark" href="index.html">masorah <span lang="he" dir="rtl">מסורה</span></a>
</header>
{body}
</body>
</html>
"""


def _library_section(entry: dict, manifest: dict, number: int, name: str, by: str = "") -> str:
    """What the library itself records of an entry: its theorems' names, the check, how to cite it, its files."""
    checked = manifest.get("checked_by", {})
    names = "<br>".join(f'<code dir="ltr">{escape(theorem["name"])}</code>' for theorem in entry["theorems"])
    files = [entry["file"]] + ([entry["exegesis"]["file"]] if entry["exegesis"] else [])
    links = "<br>".join(f'<a href="{html.escape(file)}">{html.escape(pathlib.PurePosixPath(file).name)}</a>' for file in files)
    return (f'<section id="library" class="library">\n<h2><span class="tag">{number}</span>In the library</h2>\n'
            '<dl class="facts">'
            f'<dt>{"Theorem" if len(entry["theorems"]) == 1 else "Theorems"}</dt><dd>{names}</dd>'
            f'<dt>Checked</dt><dd>Proved by the kernel of remez (kernel {html.escape(str(checked.get("kernel", "?")))}, '
            f'remez {html.escape(str(checked.get("remez", "?")))}) on {_day(manifest.get("generated"))}.</dd>'
            f'<dt>To cite it</dt><dd><code dir="ltr">import "{html.escape(name)}/{html.escape(entry["stem"])}"</code></dd>'
            f'<dt>Files</dt><dd>{links}</dd>'
            + (f'<dt>Checked in by</dt><dd>{by}</dd>' if by else "")
            + '</dl>\n</section>')


def entry_page(entry: dict, manifest: dict, before: dict | None, after: dict | None, retelling: str = "") -> str:
    name = manifest.get("library", "masorah")
    doc = entry["paper"]
    if doc:
        heading = doc["title"] or entry["title"]
        theorem_first = bool(re.match(r"^the theorem\s*:", plain(heading), re.I))
        title = re.sub(r"^the theorem\s*:\s*", "", heading, flags=re.I)
        opening = list(doc["opening"])
        sections, top = list(doc["sections"]), doc["top"]
    else:
        title, theorem_first, top = entry["title"], True, 2
        opening = [("para", line) for line in _comments(entry["kab"]) if line != entry["title"]]
        sections = [{"title": "The proof in plain words", "body": [("code", retelling)]}] if retelling else []

    # Attribution goes in the exegesis's own Record if it has one, and in the library's section if not.
    by = f'[{entry["by"]}](https://github.com/{entry["by"]})' if entry["by"] else ""
    in_record = False
    if by:
        for position, section in enumerate(sections):
            if plain(section["title"]).strip().lower() == "record":
                body = list(section["body"])
                item = [("para", f"Checked in by: {by}")]
                if body and body[-1][0] == "list" and not body[-1][1]:
                    body[-1] = ("list", False, list(body[-1][2]) + [item])
                else:
                    body.append(("list", False, [item]))
                sections[position] = {"title": section["title"], "body": body}
                in_record = True
                break

    # under the title: the passage, and beside it whoever submitted the entry
    byline = " · ".join(part for part in (html.escape(entry["passage"]), inline(by)) if part)

    abstract = []
    labelled = False
    for block in opening:
        if block[0] == "para" and not labelled and not block[1].startswith("*"):
            label = "Theorem." if theorem_first else "Abstract."
            abstract.append(f"<p{_direction(block[1])}><strong>{label}</strong> {inline(block[1])}</p>")
            labelled = True
        else:
            abstract.append(render([block], lowest=4))

    body, contents = _sections(sections, top)
    last = len(sections) + 1
    contents.append(("library", str(last), "In the library", 0))
    toc = "".join(f'<li class="depth{depth}"><a href="#{anchor}"><span class="tag">{number}</span>{html.escape(text)}</a></li>'
                  for anchor, number, text, depth in contents)
    meta = f'{html.escape(name)}:{entry["id"]}' + (f' <span>[{html.escape(entry["passage"])}]</span>' if entry["passage"] else "") \
        + (f' {_day(entry["added"])}' if entry["added"] else "")
    pager = '<nav class="pager">' \
        + (f'<a rel="prev" href="{html.escape(before["stem"])}.html">← {before["id"]}. {html.escape(before["title"])}</a>' if before else "<span></span>") \
        + (f'<a rel="next" href="{html.escape(after["stem"])}.html">{after["id"]}. {html.escape(after["title"])} →</a>' if after else "<span></span>") \
        + "</nav>"
    page = f"""<div class="page">
<nav class="toc" aria-label="Contents"><ol>{toc}</ol></nav>
<main>
<article>
<p class="meta">{meta}</p>
<h1>{inline(title)}</h1>
{f'<p class="passage">{byline}</p>' if byline else ""}
<div class="abstract">
{chr(10).join(abstract)}
</div>
{body}
{_library_section(entry, manifest, last, name, "" if in_record else inline(by))}
</article>
{pager}
</main>
</div>"""
    return _shell(f'{plain(title)} · {name} {entry["id"]}', page, plain(entry["said"])[:300])


_SCRIPT = """<script>
(function () {
  var list = document.querySelector('.entries'), filter = document.getElementById('filter'),
      order = document.getElementById('order'), count = document.getElementById('count');
  var rows = Array.prototype.slice.call(list.children);
  function show() {
    var words = filter.value.toLowerCase().split(/\\s+/).filter(Boolean), shown = 0;
    rows.forEach(function (row) {
      var text = row.getAttribute('data-text');
      var match = words.every(function (word) { return text.indexOf(word) !== -1; });
      row.hidden = !match; shown += match;
    });
    count.textContent = words.length ? shown + ' of ' + rows.length + ' shown' : '';
  }
  function sort() {
    var by = order.value;
    rows.sort(function (a, b) {
      if (by === 'passage') return a.getAttribute('data-order').localeCompare(b.getAttribute('data-order')) || a.dataset.number - b.dataset.number;
      return by === 'newest' ? b.dataset.number - a.dataset.number : a.dataset.number - b.dataset.number;
    }).forEach(function (row) { list.appendChild(row); });
  }
  filter.addEventListener('input', show); order.addEventListener('change', sort);
})();
</script>"""


def index_page(entries: list[dict], manifest: dict, repository: str = "") -> str:
    name = manifest.get("library", "masorah")
    checked = manifest.get("checked_by", {})
    rows = []
    for entry in reversed(entries):  # newest first, which is the order the page opens in
        statements = [theorem["statement"] for theorem in entry["theorems"]]
        tags = [f'<span class="tag op">{html.escape(op)}</span>' for op in operations(statements)]
        if entry["standing"]:
            tags.append('<span class="tag">' + {"known": "a known teaching", "unconfirmed": "said to be known",
                                                "new": "new"}[entry["standing"]] + "</span>")
        if len(entry["theorems"]) > 1:
            tags.append(f'<span class="tag">{len(entry["theorems"])} theorems</span>')
        basis = rests_on(entry["theorems"])
        books = [found.group(1) for found in (re.match(r"the text of (\w+)", said) for said in basis) if found]
        tags.append(f'<span class="tag">rests on {html.escape(", ".join(books))}</span>' if books else
                    '<span class="tag">rests on the letters alone</span>' if not basis else
                    f'<span class="tag">rests on {len(basis)} assumptions</span>')
        tags.append('<span class="tag">with exegesis</span>' if entry["exegesis"] else '<span class="tag">theorem only</span>')
        key = "%02d.%04d.%04d" % order(entry["passage"])
        text = " ".join([entry["id"], entry["title"], entry["passage"], plain(entry["said"]), " ".join(statements),
                         entry["standing"], " ".join(theorem["name"] for theorem in entry["theorems"])]).lower()
        said = plain(entry["said"])
        rows.append(
            f'<li data-number="{entry["number"]}" data-order="{key}" data-text="{html.escape(text, quote=True)}">'
            f'<a class="num" href="{html.escape(entry["stem"])}.html">{entry["id"]}</a>'
            '<div class="what">'
            f'<h2><a href="{html.escape(entry["stem"])}.html">{escape(entry["title"])}</a></h2>'
            + (f'<p class="said"{_direction(said)}>{escape(said)}</p>' if said else "")
            + "".join(f'<pre class="formal" dir="ltr"><code>{escape(statement)}</code></pre>' for statement in statements)
            + f'<p class="tags">{"".join(tags)}</p>'
            '</div>'
            f'<div class="where"><span class="passage">{html.escape(entry["passage"])}</span>'
            f'<span class="date">{_day(entry["added"])}</span></div>'
            '</li>')
    total = sum(len(entry["theorems"]) for entry in entries)
    signed = (f'<a href="https://github.com/{html.escape(repository)}">signed library</a>' if repository
              else "signed library")
    page = f"""<header class="masthead">
<h1>{html.escape(ABOUT)}</h1>
<p class="meta">{total} {"theorem" if total == 1 else "theorems"} · verified with remez {html.escape(str(checked.get("remez", "?")))}</p>
</header>
<main class="index">
<div class="tools">
<input type="search" id="filter" placeholder="Filter by word, passage or operation" aria-label="Filter the theorems" autocomplete="off">
<label>Order <select id="order"><option value="newest">newest first</option><option value="number">by number</option><option value="passage">by passage</option></select></label>
<span id="count" aria-live="polite"></span>
</div>
<ol class="entries">
{chr(10).join(rows)}
</ol>
<section class="use">
<h2>Use it</h2>
<p>Install <a href="{REMEZ}">remez</a>, download the {signed}, verify it, and build on any entry by citing it:</p>
<pre dir="ltr"><code>pip install remez
remez library sync
remez library list --search <bdi lang="he">ישראל</bdi></code></pre>
</section>
<footer class="foot">
<p>Anyone can read and cite the library. Theorems are added only by its collaborators: pull requests are open to
people who have been added to {f'<a href="https://github.com/{html.escape(repository)}">the repository</a>' if repository else "the repository"}.
To become a collaborator, send a direct message to <a href="{CONTACT[1]}">{CONTACT[0]}</a> on Twitter.</p>
</footer>
</main>
{_SCRIPT}"""
    return _shell(f"{name}: proved theorems about the letters of the Torah", page, ABOUT)


def build(root: pathlib.Path, out: pathlib.Path, manifest_path: pathlib.Path | None = None,
          repository: str | None = None, address: str | None = None) -> list[str]:
    """Write the site to ``out`` and return the pages written.

    ``repository`` is the library's repository on GitHub, as owner/name. It is linked from the front
    page and asked who submitted each entry. Left out, it is read from the folder's git remote.
    ``address`` is where the site will be served, for the card shown in link previews. Left out, it is
    the repository's GitHub Pages address.
    """
    global _ADDRESS
    manifest_path = manifest_path or root / "MANIFEST.json"
    if not manifest_path.is_file():
        raise BuildError(f"no manifest at {manifest_path}: build from the signed copy, or pass --manifest")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    repository = repository_of(root) if repository is None else repository
    _ADDRESS = (address_of(repository) if address is None else address).rstrip("/") + "/" if (address or repository) else ""
    entries = load(root, manifest, repository)

    if out.exists():
        shutil.rmtree(out)
    (out / "theorems").mkdir(parents=True)
    written = []
    for position, entry in enumerate(entries):
        before = entries[position - 1] if position else None
        after = entries[position + 1] if position + 1 < len(entries) else None
        retelling = "" if entry["paper"] else retold(root, entry)
        (out / f"{entry['stem']}.html").write_text(entry_page(entry, manifest, before, after, retelling), encoding="utf-8")
        written.append(f"{entry['stem']}.html")
        shutil.copyfile(root / entry["file"], out / entry["file"])
        if entry["exegesis"]:
            shutil.copyfile(root / entry["exegesis"]["file"], out / entry["exegesis"]["file"])
    (out / "index.html").write_text(index_page(entries, manifest, repository), encoding="utf-8")
    written.append("index.html")
    shutil.copyfile(pathlib.Path(__file__).parent / "style.css", out / "style.css")
    for picture in ("social-card.png", "favicon.ico", "favicon.png", "apple-touch-icon.png"):
        if (pathlib.Path(__file__).parent / picture).is_file():
            shutil.copyfile(pathlib.Path(__file__).parent / picture, out / picture)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the library's website from its signed manifest.")
    parser.add_argument("root", nargs="?", default=".", help="the library's folder (default: here)")
    parser.add_argument("--out", default="_site", help="where to write the site (default: _site)")
    parser.add_argument("--manifest", help="the manifest to build from (default: MANIFEST.json in the folder)")
    parser.add_argument("--repository", metavar="OWNER/NAME",
                        help="the library's repository on GitHub (default: the folder's git remote)")
    parser.add_argument("--address", metavar="URL",
                        help="where the site is served, e.g. a custom domain (default: the repository's "
                             "GitHub Pages address)")
    args = parser.parse_args(argv)
    try:
        written = build(pathlib.Path(args.root), pathlib.Path(args.out),
                        pathlib.Path(args.manifest) if args.manifest else None, args.repository, args.address)
    except BuildError as error:
        print(f"site: {error}", file=sys.stderr)
        return 1
    print(f"site: wrote {len(written)} pages to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
