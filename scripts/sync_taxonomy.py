#!/usr/bin/env python3
"""Copy prototype/taxonomy.json into tool/index.html, between the TAXONOMY markers.

The page is a single file with no build step, so it carries its own copy of the
taxonomy. This script keeps that copy identical to the JSON the Python rule layer
reads. Run it after editing taxonomy.json.

  python3 scripts/sync_taxonomy.py          rewrite tool/index.html
  python3 scripts/sync_taxonomy.py --check  exit 1 if the page is out of date
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAXONOMY = os.path.join(ROOT, "prototype", "taxonomy.json")
PAGE = os.path.join(ROOT, "tool", "index.html")
BEGIN = "// TAXONOMY:BEGIN generated from prototype/taxonomy.json by scripts/sync_taxonomy.py, do not edit by hand\n"
END = "// TAXONOMY:END\n"


def block():
    with open(TAXONOMY, encoding="utf-8") as f:
        mechs = json.load(f)["mechanisms"]
    rows = []
    for m in mechs:
        row = json.dumps(m, ensure_ascii=False, separators=(",", ":"))
        rows.append(" " + row.replace("</", "<\\/"))  # never close the script tag early
    return BEGIN + "const TAX = [\n" + ",\n".join(rows) + "\n];\n" + END


def synced(page):
    start, end = page.index(BEGIN), page.index(END) + len(END)
    return page[:start] + block() + page[end:]


def main(argv):
    with open(PAGE, encoding="utf-8") as f:
        page = f.read()
    new = synced(page)
    if "--check" in argv:
        if new != page:
            print("tool/index.html is out of date. Run: python3 scripts/sync_taxonomy.py")
            return 1
        print("tool/index.html matches prototype/taxonomy.json")
        return 0
    with open(PAGE, "w", encoding="utf-8") as f:
        f.write(new)
    print("tool/index.html updated")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
