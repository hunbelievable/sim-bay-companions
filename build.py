"""Build the web page: wrap src/sim-bay-companions.html into docs/index.html.

The source is written without the outer page wrapper (the Claude artifact viewer adds its own),
so the same file serves both places. Run `python build.py` after editing it; commit both files.
Standard library only.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "src" / "sim-bay-companions.html"
OUTPUT = HERE / "docs" / "index.html"

DESCRIPTION = ("Free companions for golf simulators running GSPro: live TV, floor projection, "
               "tablet remote, scoreboard and an API.")
ICON = ("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>"
        "<circle cx='16' cy='16' r='13' fill='%233355e0'/></svg>")
# What the artifact viewer provides and the page's own styles rely on.
BASE = ("<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}"
        "body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>")


def build(source):
    head, end, body = source.partition("</style>\n")
    if not end:
        raise SystemExit("the source has no <style> block to split on")
    head = "".join(line for line in (head + end).splitlines(True)
                   if 'name="claude:' not in line)
    return ("<!doctype html>\n"
            '<html lang="en">\n'
            "<head>\n"
            '<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            '<meta name="description" content="%s">\n'
            '<link rel="icon" href="%s">\n'
            "%s\n"
            "%s"
            "</head>\n"
            "<body>\n"
            "%s"
            "</body>\n"
            "</html>\n") % (DESCRIPTION, ICON, BASE, head, body)


if __name__ == "__main__":
    page = build(SOURCE.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(page, encoding="utf-8", newline="\n")
    print("built", OUTPUT.relative_to(HERE), len(page), "characters")
