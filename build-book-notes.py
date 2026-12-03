#!/usr/bin/env python3
"""Combine the book notes from the Obsidian vault into a single markdown file.

Every note in the vault's "book notes" folder goes in, alphabetically, each
under its own heading with a horizontal rule before it and an HTML comment
naming the note it came from. "book notes.md" (the Waypoint index) and notes
starting with "_" (lists and reference pages) are left out.

Notes are cleaned up the same way build-combined.py does it, using its code:
frontmatter and %%comments%% dropped, headings pushed down under the note's
title. [[wikilinks]] and ![[embeds]] of other book notes become links to that
note's heading; anything else (images, notes outside the folder) is left as
its plain name, since those files don't live in this repo.

  python3 build-book-notes.py                  # -> book-notes.md
  python3 build-book-notes.py -o ~/notes.md    # somewhere else
  python3 build-book-notes.py --src ~/vault/x  # another folder
  python3 build-book-notes.py --no-toc         # skip the table of contents
"""
import argparse
import importlib.util
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))

DEFAULT_SRC = os.path.expanduser("~/Documents/mainvault/book notes")
DEFAULT_OUTPUT = "book-notes.md"
TITLE = "book notes"
# Notes in the folder that aren't book notes in their own right.
SKIP_FILES = {"book notes.md"}
SKIP_PREFIX = "_"

NOTE_LEVEL = 2
# Any [[link]] or ![[embed]], with an optional folder, #section and |alias.
WIKI_RE = re.compile(r"!?\[\[(?:[^\]|#]*/)?([^\]|#/]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]")


def load_combined():
    """Import build-combined.py for its helpers. It can't be imported by
    name — the hyphen isn't a legal identifier — so it's loaded from its path."""
    path = os.path.join(ROOT, "build-combined.py")
    spec = importlib.util.spec_from_file_location("build_combined", path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"can't load {path} — is it still next to this script?")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bc = load_combined()


def link_label(text: str) -> str:
    """Escape brackets so a title like "[GDC TALK] …" stays one link."""
    return text.replace("[", r"\[").replace("]", r"\]")


def find_notes(src: str) -> list:
    """[(title, path), …] for every book note in `src`, sorted by title."""
    notes = []
    for fn in os.listdir(src):
        if not fn.endswith(".md") or fn in SKIP_FILES or fn.startswith(SKIP_PREFIX):
            continue
        notes.append((fn[:-3], os.path.join(src, fn)))
    return sorted(notes, key=lambda n: n[0].lower())


def convert_wikilinks(text: str, anchors: dict) -> str:
    """Point links/embeds of other book notes at their heading; anything else
    becomes its plain name."""
    def repl(m):
        target, alias = m.group(1).strip(), m.group(2)
        label = (alias or target).strip()
        anchor = anchors.get(target.lower())
        return f"[{link_label(label)}](#{anchor})" if anchor else label

    return WIKI_RE.sub(repl, text)


def build(notes: list, toc: bool) -> str:
    anchors = {title.lower(): bc.slug(title) for title, _ in notes}
    parts = [f"# {TITLE}", ""]

    if toc:
        parts += ["## contents", ""]
        parts += [f"- [{link_label(title)}](#{bc.slug(title)})" for title, _ in notes]
        parts.append("")

    for title, path in notes:
        with open(path, encoding="utf-8") as fh:
            body = bc.strip_comments(bc.strip_frontmatter(fh.read()))
        body = bc.shift_headings(convert_wikilinks(body, anchors), NOTE_LEVEL)
        parts += [bc.RULE, "", f"<!-- {os.path.basename(path)} -->", "",
                  "#" * NOTE_LEVEL + f" {title}", "", body.strip(), ""]

    return "\n".join(parts).rstrip() + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", default=DEFAULT_SRC,
                    help=f"folder of notes to combine (default: {DEFAULT_SRC})")
    ap.add_argument("-o", "--output", default=os.path.join(ROOT, DEFAULT_OUTPUT),
                    help=f"where to write the combined file (default: {DEFAULT_OUTPUT})")
    ap.add_argument("--no-toc", dest="toc", action="store_false",
                    help="leave out the table of contents")
    args = ap.parse_args()

    if not os.path.isdir(args.src):
        raise SystemExit(f"{args.src} not found — nothing to combine.")
    notes = find_notes(args.src)
    if not notes:
        raise SystemExit(f"no notes in {args.src}.")

    text = build(notes, args.toc)
    out_path = os.path.abspath(args.output)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"Wrote {os.path.relpath(out_path, ROOT)} — {len(notes)} note(s), "
          f"{len(text.split())} words.")


if __name__ == "__main__":
    main()
