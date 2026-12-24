#!/usr/bin/env python3
"""Scan the vault for markdown files and write files.json (the site manifest).

GitHub Pages has no directory listing, so the site needs a manifest of which
folders and .md files exist. Re-run this whenever you add, rename, or remove
notes:  python3 build-index.py
"""
import json
import os
import re
import subprocess
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.abspath(__file__))

# Folders we never want to publish / index.
IGNORE_DIRS = {".git", ".obsidian", ".github", "node_modules"}
# Files we never want to list (meta / config, not site content).
IGNORE_FILES = {"README.md", "CLAUDE.md"}
# This note is rendered as the landing/welcome page, not listed as a note.
LANDING_FILE = "landing page.md"
# This note fills the "page summaries" box on the landing page. Its path goes
# in the manifest even when the page index doesn't list it.
SUMMARIES_FILE = "annotated table of contents.md"
# This note defines the site's network page: groups of ideas and how they
# connect (the note itself explains the format).
NETWORK_FILE = "network.md"
# If present, this note defines the whole sidebar: each "# heading" is a
# category and the [[wikilinks]] under it are that category's pages, in order.
INDEX_FILE = "page index.md"
# This note ends with a generated list of every external link on the site.
# Everything below LINKS_HEADING is rewritten on each run - edit above it.
LINKS_FILE = "links & resource.md"
LINKS_HEADING = "# all links mentioned on the page"
# Readable names for links whose own text doesn't stand alone in a list
# ("source", "wiki", a phrase lifted from mid-sentence), keyed by URL.
LINK_LABELS = {
    "https://en.wikipedia.org/wiki/List_of_cognitive_biases": "list of cognitive biases (wikipedia)",
    "https://en.wikipedia.org/wiki/Anti-pattern": "anti-patterns (wikipedia)",
    "https://en.wikipedia.org/wiki/List_of_fallacies": "list of fallacies (wikipedia)",
    "https://en.wikipedia.org/wiki/Diffusion_of_responsibility": "diffusion of responsibility (wikipedia)",
    "https://growth.design/psychology": "growth.design - psychology",
    "https://brenebrown.com/resources/the-engaged-feedback-checklist/": "the engaged feedback checklist (brené brown)",
    "https://medium.com/@damjangataric/ai-teams-and-the-common-information-effect-5dad5c78304f": "AI teams and the common information effect",
    "http://www.allancohen.com/": "allan cohen",
    "https://open.spotify.com/episode/11pvNbFqM2T5woIbFtFn7h?si=P3z90f1xQ8m272KRr5Kbpg&utm_source=copy-link": "BS disclaimers, invisible armies, and the importance of the words we choose (the curiosity shop podcast)",
    "https://open.spotify.com/episode/0iBQFU9NuiYOYa5s3ByZXR?si=6e54f47b478f4cc6": "can conflict actually make our relationships stronger? (the curiosity shop podcast)",
    "https://ics.uci.edu/~gmark/chi08-mark.pdf": "the cost of interrupted work (gloria mark)",
    "https://news.ubisoft.com/en-us/article/4MdbqYqnJ4Mk2PGD5hjdYf/gdc-2023-unlocking-the-power-of-neurodiversity-in-game-development": "unlocking the power of neurodiversity in game development (GDC 2023)",
    "https://readingraphics.com/book-summary-team-of-teams/": "team of teams - book summary",
    "https://beaugordon.medium.com/key-takeaways-from-team-of-teams-by-general-stanley-mcchrystal-eac0b37520b9": "team of teams - key takeaways",
    "https://psychsafety.com/psychological-safety-behaviours/": "psychological safety behaviours",
}
# Sidebar category order (by lowercase name); anything else follows, sorted.
# Only used for the folder-based fallback when there's no INDEX_FILE.
CATEGORY_ORDER = ["practical tools", "learnings", "books"]

# Obsidian inline tag: "#" + tag, where the tag starts with a letter and may
# contain word chars, "-", "_" and "/" (nested tags). Must not follow a word
# char (so "foo#bar" / URL fragments aren't matched) and the char after "#"
# must not be a space (that would be a Markdown heading, not a tag).
TAG_RE = re.compile(r"(?:^|(?<=\s))#([A-Za-z][\w/-]*)")
# Lines inside fenced code blocks shouldn't be scanned for tags.
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def title_from(name: str) -> str:
    """Turn a file/folder name into a display title."""
    stem = name[:-3] if name.endswith(".md") else name
    return stem.replace("-", " ").replace("_", " ").strip()


def extract_tags(path: str) -> list:
    """Collect Obsidian-style tags from a note, in first-seen order.

    Handles inline #tags and a YAML frontmatter `tags:` list/CSV.
    """
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except (OSError, UnicodeDecodeError):
        return []

    tags = []

    def add(t):
        t = t.strip().lstrip("#")
        if t and t not in tags:
            tags.append(t)

    lines = text.splitlines()
    # YAML frontmatter (--- ... ---) at the very top.
    body_start = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                body_start = i + 1
                fm = "\n".join(lines[1:i])
                m = re.search(r"^tags:\s*(.*)$", fm, re.MULTILINE)
                if m:
                    inline = m.group(1).strip()
                    if inline and not inline.startswith("#"):
                        # tags: a, b  OR  tags: [a, b]
                        for t in re.split(r"[,\[\]]", inline):
                            add(t)
                    # YAML list form: "- tag" on following lines
                    for ln in fm.splitlines():
                        lm = re.match(r"\s*-\s*(.+)$", ln)
                        if lm:
                            add(lm.group(1))
                break

    in_fence = False
    for ln in lines[body_start:]:
        if FENCE_RE.match(ln):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in TAG_RE.finditer(ln):
            add(m.group(1))

    return tags


def extract_headings(path: str) -> list:
    """Collect a note's top-level section headings, in order, as plain text -
    for the landing page's table of contents - each with its sub-headings.
    "Top-level" is the highest level the note actually uses, so a note
    written in "## " sections still lists them. "### " and deeper are never
    included. Skips fenced code and %%comments%%, and strips simple inline
    markdown (emphasis, code, [[wikilink|alias]], [text](url))."""
    try:
        with open(path, encoding="utf-8") as fh:
            text = strip_comments(fh.read())
    except (OSError, UnicodeDecodeError):
        return []

    headings, in_fence = [], False
    for ln in text.splitlines():
        if FENCE_RE.match(ln):
            in_fence = not in_fence
            continue
        m = None if in_fence else re.match(r"(#{1,6})\s+(.+?)\s*#*\s*$", ln)
        if not m:
            continue
        h = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", m.group(2))
        h = re.sub(r"\[\[([^\]]+)\]\]", r"\1", h)
        h = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", h)
        h = re.sub(r"[*_`]", "", h).strip()
        # "# footer" / "# below tables" are layout markers, not sections.
        if h and h.lower() not in ("footer", "below tables"):
            headings.append((len(m.group(1)), h))
    # Only "# " and "## " make it into the table of contents - "### " and
    # deeper are left out entirely.
    headings = [(lvl, h) for lvl, h in headings if lvl <= 2]
    # Each top-level section carries the headings one level below it (its
    # "## "s under a "# "), as "sub" - omitted when it has none.
    top = min((lvl for lvl, _ in headings), default=0)
    sections = []
    for lvl, h in headings:
        if lvl == top:
            sections.append({"title": h})
        elif lvl == top + 1 and sections:
            sections[-1].setdefault("sub", []).append(h)
    return sections


def folder_note_order(path: str):
    """If `path` is a folder note (its non-empty lines are all wikilinks),
    return the ordered list of linked note names (lowercased). Else None.
    """
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except (OSError, UnicodeDecodeError):
        return None

    targets, has_prose = [], False
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("%%"):
            continue
        links = re.findall(r"\[\[([^\]|#]+)", s)
        for l in links:
            targets.append(l.strip().lower())
        # Whatever remains after removing links and list markers - if there's
        # real text, this isn't a pure index/folder note.
        rest = re.sub(r"\[\[[^\]]*\]\]", "", s)
        rest = re.sub(r"^[-*+]|\d+[.)]", "", rest).strip()
        if rest:
            has_prose = True
    return targets if targets and not has_prose else None


def order_files(files: list, order: list) -> None:
    """Sort `files` by the order list (matched on lowercased name); names not
    listed keep to the end, alphabetically."""
    def key(f):
        name = f["name"].lower()
        return (order.index(name) if name in order else len(order), name)
    files.sort(key=key)


def strip_comments(text: str) -> str:
    """Remove Obsidian %%comments%% - paired, and an unclosed %% to the end."""
    text = re.sub(r"%%[\s\S]*?%%", "", text)
    return re.sub(r"%%[\s\S]*$", "", text)


def find_note_index():
    """Build a map of every publishable note: lowercased name -> info dict.

    Excludes meta files, the landing page, and the index note itself. Notes in
    the wip/ folder aren't copied to the site, so they won't appear here.
    """
    notes = {}
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith(".")]
        for fn in filenames:
            if not fn.endswith(".md") or fn in IGNORE_FILES:
                continue
            if fn in (LANDING_FILE, INDEX_FILE):
                continue
            fpath = os.path.join(dirpath, fn)
            rel = os.path.relpath(fpath, ROOT).replace(os.sep, "/")
            # Keyed and named by the file name exactly, so [[wikilinks]] in
            # the page index match - title_from() would turn "decision-making"
            # into "decision making" and the link would never resolve.
            name = fn[:-3]
            # Prefer the site copy over a draft with the same title.
            if notes.get(name.lower(), {}).get("path", "").startswith("learnings/"):
                continue
            notes[name.lower()] = {
                "name": name,
                "path": rel,
                "tags": extract_tags(fpath),
                "headings": extract_headings(fpath),
            }
    return notes


def slugify(text: str) -> str:
    """Match the site's slugify(): lowercase, runs of anything but letters and
    digits become one "-", trimmed."""
    return re.sub(r"[\W_]+", "-", text.lower()).strip("-")


def add_note_links(notes: dict) -> None:
    """Give each note "links": the other notes it links to, as paths, from
    [[wikilinks]] and "#note" hash links in its visible text (not %%comments%%
    or fenced code). The site's network page draws them. The links page is
    left out - it links to everything, so it says nothing about how topics
    connect."""
    by_slug = {slugify(n["name"]): n["path"] for n in notes.values()}
    links_page = find_special(LINKS_FILE)
    for note in notes.values():
        if note["path"] == links_page:
            continue
        try:
            with open(os.path.join(ROOT, note["path"]), encoding="utf-8") as fh:
                text = strip_comments(fh.read())
        except (OSError, UnicodeDecodeError):
            continue
        text = re.sub(r"^\s*(```|~~~)[\s\S]*?^\s*\1", "", text, flags=re.M)
        found = [notes[t.strip().lower()]["path"]
                 for t in re.findall(r"(?<!!)\[\[([^\]|#]+)", text)
                 if t.strip().lower() in notes]
        found += [by_slug[s] for s in
                  (slugify(unquote(h).split(":")[0])
                   for h in re.findall(r"\]\(#([^)\s]+)\)", text))
                  if s in by_slug]
        links = []
        for path in found:
            if path != note["path"] and path not in links:
                links.append(path)
        if links:
            note["links"] = links


def folders_from_index(index_path: str, notes: dict):
    """Parse the page-index note into ordered categories.

    "# heading" lines start a category; [[wikilinks]] beneath become its pages
    (resolved against `notes`, unresolved links skipped). Trailing markers set
    a page's state for the site's sidebar switches: "?" → "draft": true (work
    in progress, greyed out), "!!" → "done": true (finished, the only ones
    shown by default), "!!!" → "done" plus "star": true (a highlight - done,
    and called out in colour), "<3" → "heart": true (its name a little brighter in the
    sidebar). Markers combine, so "!! ?" is a done page still marked as a
    draft. Links above the first heading go in a category with no name,
    shown in the sidebar without a title. Returns None if the file can't be
    read.
    """
    try:
        with open(index_path, encoding="utf-8") as fh:
            text = strip_comments(fh.read())
    except (OSError, UnicodeDecodeError):
        return None

    folders, current = [], None
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        h = re.match(r"#{1,6}\s+(.+)$", s)
        if h:
            current = {"name": h.group(1).strip(), "files": []}
            folders.append(current)
            continue
        # Markers may be combined and spaced freely ("!! ?"), so grab the whole
        # trailing run and read each state out of it.
        for m in re.finditer(r"\[\[([^\]|#]+)[^\]]*\]\][ \t]*((?:(?:[!?]|<3)[ \t]*)*)", s):
            note = notes.get(m.group(1).strip().lower())
            if not note:
                continue
            if current is None:
                current = {"name": "", "files": []}
                folders.append(current)
            entry = dict(note)          # copy: a note may be listed twice
            marker = re.sub(r"[ \t]", "", m.group(2))
            if "<3" in marker:
                entry["heart"] = True
                marker = marker.replace("<3", "")
            if "?" in marker:
                entry["draft"] = True
            bangs = marker.count("!")
            if bangs >= 3:              # "!!!" - done, and highlighted
                entry["done"] = True
                entry["star"] = True
            elif bangs == 2:
                entry["done"] = True
            if entry not in current["files"]:
                current["files"].append(entry)
    return [f for f in folders if f["files"]]


# [text](url) or [text](<url>) - text may hold one level of [brackets].
MD_LINK_RE = re.compile(
    r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\((?:<(https?://[^>]+)>|(https?://[^)\s]+))\)")
BARE_URL_RE = re.compile(r"<?(https?://[^\s<>\]]+)>?")


def page_links(path: str) -> list:
    """External links in a note, in order, as (text, url) - text is "" for a
    bare URL. Skips %%comments%%, fenced code and images."""
    try:
        with open(path, encoding="utf-8") as fh:
            text = strip_comments(fh.read())
    except (OSError, UnicodeDecodeError):
        return []
    text = re.sub(r"^\s*(```|~~~)[\s\S]*?^\s*\1", "", text, flags=re.M)
    links = [(m.start(), m.group(2), m.group(3) or m.group(4))
             for m in MD_LINK_RE.finditer(text) if not m.group(1)]
    # Blank out the markdown links so their URLs aren't found again as bare.
    rest = MD_LINK_RE.sub(lambda m: " " * len(m.group(0)), text)
    links += [(m.start(), "", m.group(1).rstrip(".,;:"))
              for m in BARE_URL_RE.finditer(rest)]
    return [(t, u) for _, t, u in sorted(links)]


def write_links_section(folders) -> None:
    """Rewrite everything below LINKS_HEADING in LINKS_FILE with every
    external link from the indexed pages, grouped by page in sidebar order,
    inside a collapsed callout. Each URL is listed once, under the first page
    that uses it. Does nothing if the note or the heading is missing."""
    rel = find_special(LINKS_FILE)
    if not rel:
        return
    path = os.path.join(ROOT, rel)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    at = re.search(r"^" + re.escape(LINKS_HEADING) + r"[ \t]*$", text, re.M)
    if not at:
        return

    seen_pages, seen_urls, groups, total = set(), set(), [], 0
    for folder in folders:
        for f in folder["files"]:
            if f["path"] in seen_pages or f["path"] == rel:
                continue
            seen_pages.add(f["path"])
            rows = []
            for label, url in page_links(os.path.join(ROOT, f["path"])):
                label = LINK_LABELS.get(url) or re.sub(r"[*_]{2}", "", label).strip() or url
                url = re.sub(r"[?&]utm_source=chatgpt\.com$", "", url)
                if url in seen_urls:
                    continue
                seen_urls.add(url)
                if "(" in url or " " in url:
                    url = "<" + url + ">"
                rows.append(f"- [{label}]({url})")
            if rows:
                groups.append(f"**[[{f['name']}]]**\n" + "\n".join(rows))
                total += len(rows)

    body = "\n\n".join(groups)
    callout = (f"> [!LINK]- {total} links from {len(groups)} pages\n" +
               "\n".join(("> " + ln) if ln else ">" for ln in body.splitlines()))
    new = text[:at.end()] + "\n\n" + callout + "\n"
    if new != text:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"Updated {rel} - {total} link(s) from {len(groups)} page(s).")


def find_special(name: str):
    """Return the site-relative path of a special note (landing/index), or None."""
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith(".")]
        if name in filenames:
            return os.path.relpath(os.path.join(dirpath, name), ROOT).replace(os.sep, "/")
    return None


def main() -> None:
    landing = find_special(LANDING_FILE)

    # Preferred: build the sidebar from the page-index note, if present.
    index_path = find_special(INDEX_FILE)
    if index_path:
        notes = find_note_index()
        add_note_links(notes)
        folders = folders_from_index(os.path.join(ROOT, index_path), notes)
        write_links_section(folders)
        write_manifest(folders, landing)
        return

    # Fallback: derive categories from the folder structure.
    folders = []
    for entry in sorted(os.listdir(ROOT)):
        full = os.path.join(ROOT, entry)
        if not os.path.isdir(full) or entry in IGNORE_DIRS or entry.startswith("."):
            continue

        files = []
        order = None
        for dirpath, dirnames, filenames in os.walk(full):
            dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith(".")]
            for fn in sorted(filenames):
                if not fn.endswith(".md") or fn in IGNORE_FILES:
                    continue
                fpath = os.path.join(dirpath, fn)
                rel = os.path.relpath(fpath, ROOT)
                if fn == LANDING_FILE:
                    landing = rel.replace(os.sep, "/")
                    continue
                # A folder note (an all-wikilinks index) at the category root
                # defines note order and is itself hidden from the list.
                if order is None and dirpath == full:
                    fn_order = folder_note_order(fpath)
                    if fn_order is not None:
                        order = fn_order
                        continue
                files.append({
                    "name": title_from(fn),
                    "path": rel.replace(os.sep, "/"),
                    "tags": extract_tags(fpath),
                })

        if files:
            if order:
                order_files(files, order)
            else:
                files.sort(key=lambda f: f["name"].lower())
            folders.append({"name": title_from(entry), "files": files})

    # Also pick up any top-level markdown files (outside a subfolder).
    loose = []
    for fn in sorted(os.listdir(ROOT)):
        if fn.endswith(".md") and fn not in IGNORE_FILES and os.path.isfile(os.path.join(ROOT, fn)):
            if fn == LANDING_FILE:
                landing = fn
                continue
            loose.append({
                "name": title_from(fn),
                "path": fn,
                "tags": extract_tags(os.path.join(ROOT, fn)),
            })
    if loose:
        folders.insert(0, {"name": "Notes", "files": loose})

    # Order categories: those in CATEGORY_ORDER first (in that order), rest A–Z.
    def cat_key(folder):
        name = folder["name"].lower()
        rank = CATEGORY_ORDER.index(name) if name in CATEGORY_ORDER else len(CATEGORY_ORDER)
        return (rank, name)

    folders.sort(key=cat_key)

    write_manifest(folders, landing)


def write_review_baseline(manifest):
    """Keep the previous visible text of edited articles out of the public manifest."""
    target = os.path.join(ROOT, ".wip-review.json")
    paths = {f["path"] for group in manifest["folders"] for f in group["files"]}
    if manifest.get("summaries"):
        paths.add(manifest["summaries"])

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT, stderr=subprocess.DEVNULL).decode()

    try:
        head = git("rev-parse", "--verify", "HEAD").strip()
        tracked = set(git("ls-tree", "-r", "--name-only", "-z", head).split("\0"))
        edited = set(git("diff", "--no-renames", "--name-only", "-z", head, "--").split("\0"))
        previous = {}
        for path in sorted(paths):
            if path not in tracked:
                previous[path] = None
            elif path in edited:
                old = strip_comments(git("show", head + ":" + path))
                with open(os.path.join(ROOT, path), encoding="utf-8") as note:
                    if old != strip_comments(note.read()):
                        previous[path] = old
        with open(target, "w", encoding="utf-8") as out:
            json.dump({"head": head, "previous": previous}, out, ensure_ascii=False)
    except (OSError, subprocess.CalledProcessError, UnicodeError):
        # The site can also be built without a Git checkout.
        if os.path.isfile(target):
            os.remove(target)


def write_alternative():
    """Keep /alt/ a static entry point with the same article reader as /."""
    from pathlib import Path
    root = Path(ROOT)
    alt = root / "alt"
    alt.mkdir(exist_ok=True)
    html = (root / "index.html").read_text(encoding="utf-8")
    # Keep fragment links local to /alt/ and resolve shared assets one level up.
    html = html.replace('<html lang="en">', '<!-- Generated by build-index.py from index.html. Original landing page. -->\n<html lang="en">')
    html = html.replace('content="https://learnings.team/"', 'content="https://learnings.team/alt/"')
    html = html.replace('src="icon.png"', 'src="../icon.png"')
    html = html.replace("const src = 'pasted images/", "const src = '../pasted images/")
    html = html.replace("fetch(", "fetchSiteFile(")
    # Leave the rendered landing note intact instead of converting it to cards.
    html = html.replace('<link rel="stylesheet" href="alt/cards.css">\n', '')
    html = html.replace('<script src="alt/cards.js"></script>\n', '')
    html = html.replace('        renderCards(wel);\n', '')
    assets = """<script>
function fetchSiteFile(path, options) {
  return fetch('../' + path, options);
}
</script>
"""
    html = html.replace('</head>', assets + '</head>')
    (alt / "index.html").write_text(html, encoding="utf-8")


def write_manifest(folders, landing) -> None:
    manifest = {"title": "learnings.team", "folders": folders}
    if landing:
        manifest["landing"] = landing
    # Shown in a box on the landing page whether or not the page index lists
    # it, so it can stay out of the sidebar.
    summaries = find_special(SUMMARIES_FILE)
    if summaries:
        manifest["summaries"] = summaries
    network = find_special(NETWORK_FILE)
    if network:
        manifest["network"] = network
    with open(os.path.join(ROOT, "files.json"), "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        f.write("\n")

    write_review_baseline(manifest)
    write_alternative()
    total = sum(len(fo["files"]) for fo in folders)
    print(f"Wrote files.json - {len(folders)} folder(s), {total} file(s).")


if __name__ == "__main__":
    main()
