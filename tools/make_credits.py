"""Regenerate CREDITS.md from assets/photos/credits.json.

Run:  python tools/make_credits.py
Every photograph in the app is listed with its Commons file, author, licence
and source URL. Items that still show a drawn illustration are listed by name,
so the gap is visible rather than implied.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

import content  # noqa: E402

PHOTOS = os.path.join(HERE, "assets", "photos")
CREDITS = os.path.join(PHOTOS, "credits.json")
OUT = os.path.join(HERE, "CREDITS.md")


def slug_for(name: str, kind: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return f"{kind}-{s}"[:48]


def main() -> None:
    credits = json.load(open(CREDITS, encoding="utf-8"))
    foods = sorted({f["name"] for s in content.STAGES.values() for f in s["foods"]})
    activities = sorted({a["title"] for s in content.STAGES.values() for a in s["activities"]})

    rows = {"food": [], "activity": []}
    missing = {"food": [], "activity": []}
    for kind, names in (("food", foods), ("activity", activities)):
        for name in names:
            slug = slug_for(name, kind)
            if slug in credits:
                rows[kind].append((name, credits[slug]))
            else:
                missing[kind].append(name)

    lines = [
        "# Credits",
        "",
        "## Illustrations",
        "",
        "The pixel illustrations in `assets/icons/` are drawn in code by",
        "`tools/build_assets.py` and are original work released with this project.",
        "",
        "## Photographs",
        "",
        "Photographs come from Wikimedia Commons. For every file the licence was",
        "read from that file's own metadata and only CC0, public domain, CC BY and",
        "CC BY-SA were accepted. Share-alike files are marked, because a modified",
        "version of one has to carry the same licence.",
        "",
        f"{len(rows['food'])} food items and {len(rows['activity'])} activities "
        "have a photograph. The rest keep the drawn illustration.",
        "",
    ]
    for kind, title in (("food", "Food"), ("activity", "Activities")):
        lines += [f"### {title} photographs", "",
                  "| Item | Commons file | Author | Licence | Source |",
                  "| --- | --- | --- | --- | --- |"]
        for name, c in rows[kind]:
            lines.append(
                f"| {name} | {c['title'].replace('|', '/')} | "
                f"{c['author'].replace('|', '/')} | {c['licence']} | {c['page']} |"
            )
        lines.append("")

    lines += ["## Items still shown as an illustration", ""]
    for kind, title in (("food", "Food"), ("activity", "Activities")):
        lines += [f"### {title} ({len(missing[kind])})", ""]
        if missing[kind]:
            lines += [f"- {n}" for n in missing[kind]]
        else:
            lines += ["- none"]
        lines.append("")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"{len(rows['food'])} food + {len(rows['activity'])} activity photos, "
          f"{len(missing['food'])} food + {len(missing['activity'])} activity illustrations")


if __name__ == "__main__":
    main()
