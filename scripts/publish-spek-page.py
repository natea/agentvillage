#!/usr/bin/env python3
"""place a built Spek page in the GitHub Pages site folder for a branch.

usage: publish-spek-page.py <branch> <page> <site> <title>

main goes to <site>/main/index.html and any other branch to
<site>/branches/<branch>/index.html. A branch name with a segment that is
empty, starts with a dot or dash, or holds anything but letters, digits, dot,
dash and underscore is refused and nothing is written.

It replaces only that one index.html, then rebuilds <site>/index.html as a
list of every published page, and always writes <site>/.nojekyll.
"""

import html
import shutil
import sys
from pathlib import Path
import re

# one segment of a branch name: no leading dot or dash, nothing a shell could read as code
SEGMENT = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._-]*")


def target(branch):
    """the page's folder inside the site, or None for a branch that gets no page"""
    if branch == "main":
        return Path("main")
    segments = branch.split("/")
    if all(SEGMENT.fullmatch(s) for s in segments):
        return Path("branches", *segments)
    return None


def published(site):
    """(label, relative url) for every page in the site, main first"""
    pages = []
    if (site / "main" / "index.html").is_file():
        pages.append(("main", "main/"))
    branches = site / "branches"
    if branches.is_dir():
        for page in sorted(branches.rglob("index.html")):
            folder = page.parent.relative_to(branches).as_posix()
            pages.append((folder, f"branches/{folder}/"))
    return pages


def write_index(site, title):
    items = "\n".join(
        f'      <li><a href="{html.escape(url)}">{html.escape(label)}</a></li>' for label, url in published(site)
    )
    (site / "index.html").write_text(
        f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{html.escape(title)}</title>
    <style>
      :root {{ color-scheme: light dark; --fg: #1c1c1c; --bg: #fafaf8; --link: #b4461e; }}
      @media (prefers-color-scheme: dark) {{ :root {{ --fg: #e8e6e1; --bg: #161616; --link: #f08a5d; }} }}
      body {{ font: 16px/1.5 system-ui, sans-serif; color: var(--fg); background: var(--bg); max-width: 40rem; margin: 3rem auto; padding: 0 16px; }}
      a {{ color: var(--link); }}
    </style>
  </head>
  <body>
    <h1>{html.escape(title)}</h1>
    <p>OpenSpec specs and changes, one page per branch, built with <a href="https://github.com/spekhq/spek">Spek</a>.</p>
    <ul>
{items}
    </ul>
  </body>
</html>
"""
    )


def main(argv):
    if len(argv) != 5:
        print("usage: publish-spek-page.py <branch> <page> <site> <title>", file=sys.stderr)
        return 2
    branch, page, site, title = argv[1], Path(argv[2]), Path(argv[3]), argv[4]
    folder = target(branch)
    if folder is None:
        print(f"no page for branch {branch!r}: its name has a segment that isn't allowed", file=sys.stderr)
        return 1
    if not page.is_file():
        print(f"no built page at {page}", file=sys.stderr)
        return 1
    destination = site / folder / "index.html"
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(page, destination)
    write_index(site, title)
    (site / ".nojekyll").touch()
    print(f"published {branch} at {folder.as_posix()}/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
