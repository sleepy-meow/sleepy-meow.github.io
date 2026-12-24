#!/usr/bin/env python3
"""Combine every note listed in the page index into a single markdown file.

Reads `page index.md` - the same note that defines the sidebar - and stitches
its pages together in index order, keeping the index's "# heading" lines as
section headings. The landing page goes in first, as on the site: its heading,
intro line and "work in progress" note from cards.js, then the quote and
story from `cards.md`. Then the card grid, laid out as on the site: the
favorites (the first pages in cards.md's order), then the other pages by
topic, each with its description from cards.md. The table of contents after
it lists the pages in sidebar order, for reference. (Without cards.js, the
landing note goes in as written.) Useful for printing, exporting, or handing the whole thing to something
that wants one file.

Only finished pages go in: an entry needs the "!!" (or "!!!") marker, and one
also marked "?" is still a work in progress and is left out - the same set the
site shows before you flip its "very WIP" switch. Entries commented out with
%%…%% are skipped, and %%…%% inside a note is dropped from its body.
(For the WIP pages as well, run build-combined-wip.py, which reuses this one.)

A copy goes next to it as plain text (combined.txt), for the landing page's
"paste the entire collection" link, and a dated one into "combined archive/"
("combined 2026-12-22 v1.md", then v2, v3… on the same day), so earlier
versions are kept.

Each page is separated from the next by a horizontal rule, its own heading,
and an HTML comment naming the note it came from.

  python3 build-combined.py                 # -> combined.md
  python3 build-combined.py -o ~/notes.md   # somewhere else
  python3 build-combined.py --no-toc        # skip the table of contents
  python3 build-combined.py --no-landing    # skip the landing page
  python3 build-combined.py --all           # every indexed page, WIP included

Nothing here touches files.json or the site - run build-index.py for that.
"""
import argparse
import datetime
import html
import os
import re
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))

# Folders we never scan (same set build-index.py ignores).
IGNORE_DIRS = {".git", ".obsidian", ".github", "node_modules"}
# Files that are never notes in their own right.
IGNORE_FILES = {"README.md", "CLAUDE.md"}
LANDING_FILE = "cards.md"
INDEX_FILE = "page index.md"
# The site's landing page is drawn by this script: its heading, intro line and
# "work in progress" note live in it, while the
# quote and the story still come from the landing note.
CARDS_FILE = "cards.js"

TITLE = "learnings.team"
DEFAULT_OUTPUT = "combined.md"
# Every run also keeps a dated copy here ("combined 2026-12-22 v1.md"), so
# older versions stay around. Each run on the same day adds the next version.
ARCHIVE_DIR = "combined archive"
# Horizontal rule between pages, so one note visibly ends before the next
# begins. Needs a blank line on either side to stay a rule and not turn the
# line above it into a heading.
RULE = "---"

# Heading levels in the combined document. Index sections sit at SECTION_LEVEL,
# note titles one below, and a note's own headings are pushed down to start
# under its title (markdown stops at 6, so deeper ones get clamped).
SECTION_LEVEL = 2
NOTE_LEVEL = SECTION_LEVEL + 1
MAX_LEVEL = 6
# The landing page has no heading of its own - the document title is its
# heading - so its own headings only drop far enough to sit under that.
LANDING_LEVEL = SECTION_LEVEL - 1

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
# Index entry: [[note]] or [[note|alias]] plus its trailing state markers.
# Markers combine and can be spaced freely ("!! ?"), so the whole run is
# captured and read as a set - matching how build-index.py reads them.
ENTRY_RE = re.compile(r"\[\[([^\]|#]+)[^\]]*\]\][ \t]*((?:[!?][ \t]*)*)")
# Obsidian embeds and links, as index.html's renderer understands them.
EMBED_RE = re.compile(r"!\[\[([^\]|]+)(?:\|([^\]]*))?\]\]")
LINK_RE = re.compile(r"(?<!!)\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]")


def strip_comments(text: str) -> str:
    """Remove Obsidian %%comments%% - paired, and an unclosed %% to the end."""
    text = re.sub(r"%%[\s\S]*?%%", "", text)
    return re.sub(r"%%[\s\S]*$", "", text)


def strip_frontmatter(text: str) -> str:
    """Drop a leading YAML frontmatter block, if there is one."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[i + 1:])
    return text


def title_from(name: str) -> str:
    """Turn a file name into a display title - the name exactly, so it matches
    the [[wikilinks]] in the page index ("decision-making" stays hyphenated,
    as build-index.py names notes)."""
    stem = name[:-3] if name.endswith(".md") else name
    return stem.strip()


def slug(text: str) -> str:
    """GitHub-style anchor slug, so the table of contents and the converted
    wikilinks land on the right heading."""
    s = re.sub(r"[^\w\s-]", "", text.strip().lower())
    return re.sub(r"[\s_]+", "-", s)


def find_notes() -> dict:
    """Map every note in the vault: lowercased name -> path on disk.

    Same scan build-index.py does, so a note linked from the index is found
    wherever it lives, not just in learnings/.
    """
    notes = {}
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames
                       if d not in IGNORE_DIRS and not d.startswith(".")]
        for fn in filenames:
            if not fn.endswith(".md") or fn in IGNORE_FILES:
                continue
            if fn in (LANDING_FILE, INDEX_FILE):
                continue
            key = title_from(fn).lower()
            # Match the site index when a draft has the same title.
            if key not in notes or dirpath == os.path.join(ROOT, "learnings"):
                notes[key] = os.path.join(dirpath, fn)
    return notes


def find_assets() -> dict:
    """Map every image/attachment in the vault: lowercased file name -> path.

    Embeds name a file without a folder ("![[Pasted image ….png]]"), the way
    Obsidian does, so the folder has to be looked up.
    """
    assets = {}
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames
                       if d not in IGNORE_DIRS and not d.startswith(".")]
        for fn in filenames:
            if not fn.endswith(".md"):
                assets.setdefault(fn.lower(), os.path.join(dirpath, fn))
    return assets


def find_special(name: str):
    """Absolute path of a special note (landing/index), or None."""
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames
                       if d not in IGNORE_DIRS and not d.startswith(".")]
        if name in filenames:
            return os.path.join(dirpath, name)
    return None


# Which pages to take, read off an index entry's trailing markers. These are
# the site's sidebar switches: "!!"/"!!!" is finished, "?" is a draft.
def keep_done(marker: str) -> bool:
    """Finished pages only - what the site shows by default."""
    return marker.count("!") >= 2 and "?" not in marker


def keep_done_or_wip(marker: str) -> bool:
    """Finished pages plus the drafts - the site's "very WIP" view."""
    return marker.count("!") >= 2


def keep_all(marker: str) -> bool:
    """Every indexed page, whatever it's marked."""
    return True


def parse_index(index_path: str, notes: dict, keep=keep_done):
    """Read the page index into [(section, [(title, path), …]), …].

    "# heading" lines open a section; the [[wikilinks]] under it are its pages,
    in order. Pages above the first heading go in a section with no name,
    as build-index.py does. Unresolved links and repeats are reported and
    skipped.

    `keep` decides which pages make it in, from an entry's trailing markers - 
    by default the finished ones, matching what the site shows before its
    "very WIP" switch is flipped. Entries inside %%…%% are gone before this
    runs, so they never appear either.
    """
    with open(index_path, encoding="utf-8") as fh:
        text = strip_comments(fh.read())

    sections, current, seen, missing, dupes = [], None, set(), [], []
    skipped = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        h = HEADING_RE.match(s)
        if h:
            current = (h.group(2).strip(), [])
            sections.append(current)
            continue
        for m in ENTRY_RE.finditer(s):
            name = m.group(1).strip()
            key = name.lower()
            marker = re.sub(r"[ \t]", "", m.group(2) or "")
            if not keep(marker):
                skipped.append(name)
                continue
            path = notes.get(key)
            if path is None:
                missing.append(name)
                continue
            if current is None:
                current = ("", [])
                sections.append(current)
            if key in seen:
                dupes.append(name)
                continue
            seen.add(key)
            current[1].append((title_from(os.path.basename(path)), path))
    return [s for s in sections if s[1]], missing, dupes, skipped


def convert_embeds(text: str, assets: dict, out_dir: str) -> tuple:
    """Rewrite Obsidian image embeds as plain markdown images.

    "![[name.png|420]]" becomes an <img> (to keep the width) or a markdown
    image, with the path made relative to the output file. Returns the text
    and the names that couldn't be found.
    """
    unresolved = []

    def repl(m):
        name, width = m.group(1).strip(), (m.group(2) or "").strip()
        path = assets.get(name.lower())
        if path is None:
            unresolved.append(name)
            return f"*(missing image: {name})*"
        rel = os.path.relpath(path, out_dir)
        url = urllib.parse.quote(rel.replace(os.sep, "/"))
        if width.isdigit():
            return f'<img src="{url}" alt="{name}" width="{width}">'
        return f"![{name}]({url})"

    return EMBED_RE.sub(repl, text), unresolved


def convert_links(text: str, anchors: dict) -> tuple:
    """Rewrite [[wikilinks]] as links to the anchor of the included page.

    A link to a page that isn't in the index has nowhere to point, so it
    degrades to its plain text. Returns the text and the unresolved targets.
    """
    unresolved = []

    def repl(m):
        target, alias = m.group(1).strip(), m.group(2)
        label = (alias or target).strip()
        anchor = anchors.get(target.lower())
        if anchor is None:
            unresolved.append(target)
            return label
        return f"[{label}](#{anchor})"

    return LINK_RE.sub(repl, text), unresolved


def shift_headings(text: str, by: int) -> str:
    """Push a note's own headings down `by` levels so they nest under its
    title. Headings inside fenced code blocks are left alone."""
    out, in_fence = [], False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        h = HEADING_RE.match(line) if not in_fence else None
        if h:
            level = min(len(h.group(1)) + by, MAX_LEVEL)
            out.append("#" * level + " " + h.group(2))
        else:
            out.append(line)
    return "\n".join(out)


def read_cards():
    """Read the landing page copy and the descriptions keyed by note name."""
    path = os.path.join(ROOT, CARDS_FILE)
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as fh:
        js = fh.read()

    def text(pattern):
        m = re.search(pattern, js, re.S)
        if not m:
            return ""
        # Strip any markup (the note's warning icon) and decode &amp; etc.
        return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()

    descriptions = {}
    note = os.path.join(ROOT, "learnings", "cards.md")
    if os.path.isfile(note):
        with open(note, encoding="utf-8") as fh:
            for section in re.split(r"^##[ \t]+", fh.read(), flags=re.M)[1:]:
                name, _, body = section.partition("\n")
                descriptions[name.strip().lower()] = body.replace("\n", " ").strip()
    # Sidebar topic -> the label its card group gets ("feedback" -> "Feedback").
    topics = {key.lower(): label for key, label in
              re.findall(r"^\s*'([^']+)'\s*:\s*\[\s*'([^']+)'", js, re.M)}
    m = re.search(r"addSection\('Favorites',cards\.slice\(0,(\d+)\)", js)
    skip = re.search(r"a\.hash!=='#([^']+)'", js)
    return {
        "heading": text(r"<h1>(.*?)</h1>"),
        "lead": text(r'<p class="lead">(.*?)</p>'),
        "note": text(r'<span class="progress-note">(.*?)</span>'),
        "descriptions": descriptions,
        "topics": topics,
        "favorites": int(m.group(1)) if m else 6,
        # The page left off the grid (it has its own link in the header).
        "skip": skip.group(1) if skip else "why-this-exists",
    }


def card_layout(cards: dict) -> tuple:
    """Lay the pages out the way cards.js does on the landing page.

    The cards are the published pages in sidebar order (drafts and the
    header's "why this exists" left off), re-sorted by the order of the
    headings in cards.md - unlisted pages keep their sidebar order after the
    listed ones. The first few are the favorites; every card also sits in a
    group named after its sidebar topic, groups in sidebar order.

    Returns (favorites, groups): favorites as [title, …], groups as
    [(label, [title, …]), …] holding only the pages that aren't favorites.
    """
    index_path = find_special(INDEX_FILE)
    if not index_path:
        return [], []
    sidebar, *_ = parse_index(index_path, find_notes(), keep_done)
    pages = [(title, cards["topics"].get(section.lower(), section or "Other"))
             for section, items in sidebar for title, _path in items
             if slug(title) != cards["skip"]]
    order = {name: i for i, name in enumerate(cards["descriptions"])}
    ranked = sorted(pages, key=lambda p: order.get(p[0].lower(), len(order)))
    favorites = [title for title, _ in ranked[:cards["favorites"]]]
    labels = list(dict.fromkeys(label for _, label in pages))
    groups = [(label, [t for t, l in ranked if l == label and t not in favorites])
              for label in labels]
    return favorites, [g for g in groups if g[1]]


def landing_quotes(body: str) -> tuple:
    """The two quotes the card landing page keeps from the landing note: the
    "?"-marked accent quote and the "story" quote, with their markers dropped
    ("&" asides too). Returns (quote, story); either may be empty."""
    quote = story = ""
    for block in re.split(r"\n[ \t]*\n", body):
        # A lone "." is a spacer line, not part of the quote beside it.
        lines = [ln for ln in block.strip().splitlines() if ln.strip() not in ("", ".")]
        if not lines or not all(ln.lstrip().startswith(">") for ln in lines):
            continue
        first = re.sub(r"^\s*>\s?", "", lines[0])
        if first.startswith("?") and not quote:
            quote = "\n".join(["> " + first[1:].lstrip()] + lines[1:])
        elif first.strip().lower() == "story" and not story:
            rest = [re.sub(r"^(\s*>\s*)&&?\s*", r"\1", ln) for ln in lines[1:]]
            story = "\n".join(rest).strip()
    return quote, story


def render_body(path: str, title: str, shift: int, assets: dict,
                anchors: dict, out_dir: str, warnings: list) -> str:
    """Read one note and make it fit the combined document: comments and
    frontmatter gone, embeds and wikilinks converted, headings pushed down
    `shift` levels. Anything that couldn't be resolved is noted in `warnings`."""
    with open(path, encoding="utf-8") as fh:
        body = strip_comments(strip_frontmatter(fh.read()))
    if os.path.basename(path) == LANDING_FILE:
        body = re.split(r"^##[ \t]+", body, maxsplit=1, flags=re.M)[0]
    # The "# below tables" and "# footer" headings are only
    # layout markers for the site (they place and style the text after them) -
    # here they mean nothing, so drop the headings and keep the text in place.
    body = re.sub(r"^#{1,6}[ \t]+(?:below tables|footer)[ \t]*\n", "", body,
                  flags=re.M | re.I)
    body, missing_imgs = convert_embeds(body, assets, out_dir)
    body, missing_links = convert_links(body, anchors)

    for name in missing_imgs:
        warnings.append(f"{title}: image not found - {name}")
    for name in sorted(set(missing_links)):
        warnings.append(f"{title}: link to a page outside the index - [[{name}]]")

    return shift_headings(body, shift).strip()


def source_comment(path: str) -> str:
    """An HTML comment naming the note a chunk came from: invisible once
    rendered, but it makes the raw file easy to trace back to a note."""
    return f"<!-- {os.path.relpath(path, ROOT).replace(os.sep, '/')} -->"


def build(sections, assets, out_dir: str, toc: bool, landing=None) -> tuple:
    """Render the combined document. Returns the text and a warnings list."""
    warnings = []
    cards = read_cards()
    descriptions = cards["descriptions"] if cards else {}

    # Anchors have to be known before any body is converted, so a link from
    # the first page can point at the last one.
    anchors = {}
    for _, pages in sections:
        for title, _path in pages:
            anchors[title.lower()] = slug(title)

    parts = [f"# {TITLE}", ""]

    def add_rule():
        """A rule between top-level chunks - skipped while we're still right
        under the title, or if the last chunk already ended with one."""
        if parts[-2:] not in ([f"# {TITLE}", ""], [RULE, ""]):
            parts.extend([RULE, ""])

    # The landing page opens the document, the way it opens the site - under
    # the title, above the contents. With the card landing page, that's its
    # heading, intro line and note, then the two quotes it keeps from the
    # landing note; without it, the landing note as written.
    if landing:
        body = render_body(landing, title_from(os.path.basename(landing)),
                           LANDING_LEVEL, assets, anchors, out_dir, warnings)
        if cards:
            quote, story = landing_quotes(body)
            parts += [f"<!-- {CARDS_FILE.replace(os.sep, '/')} + "
                      f"{os.path.relpath(landing, ROOT).replace(os.sep, '/')} -->", ""]
            if cards["heading"]:
                parts += ["## " + cards["heading"], ""]
            for chunk in (cards["lead"], cards["note"] and f"*{cards['note']}*",
                          quote, story):
                if chunk:
                    parts += [chunk, ""]

            # The card grid below the intro: the favorites, then every other
            # page in its topic group - each with its description.
            def card_line(title):
                link = (f"[{title}](#{anchors[title.lower()]})"
                        if title.lower() in anchors else title)
                desc = descriptions.get(title.lower())
                return f"- {link}" + (f" - {desc}" if desc else "")

            favorites, groups = card_layout(cards)
            if favorites:
                parts += ["### favorites", ""]
                parts += [card_line(t) for t in favorites] + [""]
            if groups:
                parts += ["### other pages", ""]
                for label, titles in groups:
                    parts += [f"**{label}**", ""]
                    parts += [card_line(t) for t in titles] + [""]
        elif body:
            parts += [source_comment(landing), "", body, ""]

    if toc:
        add_rule()
        # The pages below follow the page index, so this is also the order
        # they're in on the sidebar. The landing page above already gives each
        # page's description, so they're left off here.
        parts += ["## contents", "", "*In sidebar order, for reference.*", ""]
        for section, pages in sections:
            # An unnamed section's pages are listed at the top level.
            indent = "  " if section else ""
            if section:
                parts.append(f"- **{section}**")
            for title, _path in pages:
                if landing and cards:
                    parts.append(f"{indent}- [{title}](#{slug(title)})")
                else:
                    # No landing page to carry the descriptions - keep them here.
                    q = descriptions.get(title.lower())
                    parts.append(f"{indent}- [{title}](#{slug(title)})" +
                                 (f" - {q}" if q else ""))
        parts.append("")

    for section, pages in sections:
        add_rule()
        # Without a section heading, an unnamed section's pages take its place.
        level = NOTE_LEVEL if section else SECTION_LEVEL
        if section:
            parts += ["#" * SECTION_LEVEL + f" {section}", ""]
        for i, (title, path) in enumerate(pages):
            # Pages inside a section are only told apart by their title, so
            # they get a rule between them; the first one already has the
            # section heading above it.
            if i:
                parts += [RULE, ""]
            body = render_body(path, title, level, assets, anchors,
                               out_dir, warnings)
            parts += [source_comment(path), "",
                      "#" * level + f" {title}", "", body, ""]

    return "\n".join(parts).rstrip() + "\n", warnings


def main(keep=keep_done, default_output: str = DEFAULT_OUTPUT,
         description: str = __doc__, exclude=(), landing: bool = True) -> None:
    """Run the combine. `keep` and `default_output` let a sibling script reuse
    all of this with a different set of pages - see build-combined-wip.py.
    `exclude` names pages to leave out whatever they're marked, and
    `landing=False` drops the landing page - see build-combined-no-intro.py."""
    ap = argparse.ArgumentParser(description=description,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-o", "--output", default=os.path.join(ROOT, default_output),
                    help=f"where to write the combined file (default: {default_output})")
    ap.add_argument("--no-toc", dest="toc", action="store_false",
                    help="leave out the table of contents")
    ap.add_argument("--no-landing", dest="landing", action="store_false",
                    help=f"leave out {LANDING_FILE}")
    ap.add_argument("--all", dest="all_pages", action="store_true",
                    help="include every indexed page, whatever it's marked")
    args = ap.parse_args()

    index_path = find_special(INDEX_FILE)
    if not index_path:
        raise SystemExit(f"{INDEX_FILE} not found - nothing to combine.")

    notes = find_notes()
    sections, missing, dupes, skipped = parse_index(
        index_path, notes, keep_all if args.all_pages else keep)
    excluded = {name.lower() for name in exclude}
    sections = [(section, [(t, p) for t, p in pages if t.lower() not in excluded])
                for section, pages in sections]
    sections = [s for s in sections if s[1]]
    if not sections:
        raise SystemExit(f"{INDEX_FILE} lists no notes that exist.")

    landing_path = find_special(LANDING_FILE) if args.landing and landing else None

    out_path = os.path.abspath(args.output)
    out_dir = os.path.dirname(out_path) or "."
    assets = find_assets()
    text, warnings = build(sections, assets, out_dir, args.toc, landing_path)

    # The same text again as .txt, which the landing page links to: a browser
    # shows it as plain text, ready to copy and paste into an AI assistant.
    txt_path = os.path.splitext(out_path)[0] + ".txt"
    os.makedirs(out_dir, exist_ok=True)
    for path in (out_path, txt_path):
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)

    # The dated archive copy is built again rather than copied: image paths
    # are relative to the file, and the archive sits in its own folder.
    stem = os.path.splitext(os.path.basename(out_path))[0]
    archive_dir = os.path.join(ROOT, ARCHIVE_DIR)
    os.makedirs(archive_dir, exist_ok=True)
    base = f"{stem} {datetime.date.today().isoformat()}"
    version_re = re.compile(re.escape(base) + r" v(\d+)\.md$")
    taken = [int(m.group(1)) for fn in os.listdir(archive_dir)
             if (m := version_re.match(fn))]
    archive_path = os.path.join(archive_dir, f"{base} v{max(taken, default=0) + 1}.md")
    with open(archive_path, "w", encoding="utf-8") as fh:
        fh.write(build(sections, assets, archive_dir, args.toc, landing_path)[0])

    pages = sum(len(p) for _, p in sections)
    words = len(text.split())
    rel = os.path.relpath(out_path, ROOT)
    lead = " + the landing page" if landing_path else ""
    print(f"Wrote {rel} (+ {os.path.relpath(txt_path, ROOT)}) - {len(sections)} section(s), "
          f"{pages} page(s){lead}, {words} words.")
    print(f"  archived as {os.path.relpath(archive_path, ROOT)}")
    if skipped:
        print(f"  left out {len(skipped)} unfinished page(s): "
              + ", ".join(sorted(skipped)))

    if args.landing and landing and not landing_path:
        warnings.insert(0, f"{LANDING_FILE} not found - left out")
    for name in missing:
        warnings.insert(0, f"{INDEX_FILE}: [[{name}]] has no matching note - skipped")
    for name in dupes:
        warnings.insert(0, f"{INDEX_FILE}: [[{name}]] listed more than once - included once")
    for w in warnings:
        print(f"  warning: {w}")


if __name__ == "__main__":
    main()
