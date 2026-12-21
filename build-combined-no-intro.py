#!/usr/bin/env python3
"""Combine the finished notes into one markdown file - without the intro.

The same job build-combined.py does, minus the site's introduction: the
landing page and "why this exists" are both left out. So the result starts
straight at the contents and the notes themselves - for handing the material
to someone who doesn't need to be told what the site is.

Everything else - which pages count as finished, index order, section
headings, wikilink and image conversion, the table of contents - is
build-combined.py's code, imported from it, so the two can't drift apart.
Links from other pages to "why this exists" have nowhere to point, so they
become plain text (and are listed as warnings).

  python3 build-combined-no-intro.py                 # -> combined-no-intro.md
  python3 build-combined-no-intro.py -o ~/notes.md   # somewhere else
  python3 build-combined-no-intro.py --no-toc        # skip the table of contents
  python3 build-combined-no-intro.py --all           # every indexed page, WIP included

Nothing here touches files.json or the site - run build-index.py for that.
"""
import importlib.util
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

OUTPUT = "combined-no-intro.md"
# Pages left out on top of the landing page, by note name.
EXCLUDE = ["why this exists"]


def load_combined():
    """Import build-combined.py. It can't be imported by name - the hyphen
    isn't a legal identifier - so it's loaded from its path."""
    path = os.path.join(ROOT, "build-combined.py")
    spec = importlib.util.spec_from_file_location("build_combined", path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"can't load {path} - is it still next to this script?")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if __name__ == "__main__":
    combined = load_combined()
    combined.main(default_output=OUTPUT,
                  description=__doc__,
                  exclude=EXCLUDE,
                  landing=False)
