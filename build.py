#!/usr/bin/env python3
"""Build the MugenPage source index files from sources/*.json.

Each source file carries a "mediaType" (books | lightnovel | fanfiction) that
decides which per-type index it lands in. This script emits:

  index.min.json        all sources           ("MugenPage sources")
  books.min.json        mediaType == books    ("MugenPage - Books")
  lightnovel.min.json   mediaType == lightnovel ("MugenPage - Light Novels")
  fanfiction.min.json   mediaType == fanfiction ("MugenPage - Fan Fiction")

"mediaType" is used only for partitioning and is stripped from the published
output, so the source objects in every index keep the exact shape the app reads.
Sources are sorted by id. Run `python3 build.py` after adding or editing a source.

To add a source: drop sources/<id>.json with a valid "mediaType", then rebuild.
"""
import glob
import json
import os
import sys

MEDIA_TYPES = {
    "books": ("books.min.json", "MugenPage - Books"),
    "lightnovel": ("lightnovel.min.json", "MugenPage - Light Novels"),
    "fanfiction": ("fanfiction.min.json", "MugenPage - Fan Fiction"),
}
ALL_FILE = "index.min.json"
ALL_NAME = "MugenPage sources"

ROOT = os.path.dirname(os.path.abspath(__file__))


def load_sources():
    sources = []
    errors = []
    for path in sorted(glob.glob(os.path.join(ROOT, "sources", "*.json"))):
        fname = os.path.basename(path)
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except json.JSONDecodeError as exc:
            errors.append(f"{fname}: invalid JSON ({exc})")
            continue
        sid = data.get("id")
        if not sid:
            errors.append(f"{fname}: missing 'id'")
            continue
        mt = data.get("mediaType")
        if mt not in MEDIA_TYPES:
            errors.append(
                f"{fname}: mediaType must be one of {sorted(MEDIA_TYPES)}, got {mt!r}"
            )
            continue
        for field in ("schema", "name", "kind", "capabilities"):
            if field not in data:
                errors.append(f"{fname}: missing '{field}'")
        sources.append((mt, data))
    return sources, errors


def published(data):
    """Return a copy of the source object without the build-only mediaType."""
    return {k: v for k, v in data.items() if k != "mediaType"}


def write_index(path, name, objs):
    objs = sorted(objs, key=lambda d: d["id"])
    doc = {"name": name, "sources": objs}
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, separators=(",", ":"))


def main():
    sources, errors = load_sources()
    if errors:
        print("Build failed:", file=sys.stderr)
        for e in errors:
            print("  -", e, file=sys.stderr)
        return 1

    write_index(ALL_FILE, ALL_NAME, [published(d) for _, d in sources])
    counts = {mt: 0 for mt in MEDIA_TYPES}
    for mt, (fname, label) in MEDIA_TYPES.items():
        objs = [published(d) for m, d in sources if m == mt]
        counts[mt] = len(objs)
        write_index(fname, label, objs)

    print(f"OK: {len(sources)} sources")
    print(f"  {ALL_FILE}: {len(sources)}")
    for mt, (fname, _) in MEDIA_TYPES.items():
        print(f"  {fname}: {counts[mt]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
