# -*- coding: utf-8 -*-
"""Validate cards, build index, and report per-chunk progress.

Usage:
  python card_index.py            # report only
  python card_index.py --index    # also write cards/_index.tsv
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NODES = {
    "M1-01", "M1-02", "M1-03", "M2-01", "M2-02", "M2-03", "M3-01", "M3-02", "M3-03",
    "M3-04", "M4-01", "M4-02", "M4-03", "M5-01", "M5-02", "M5-03", "M6-01", "M6-02",
    "M7-01", "M7-02", "M8-01", "M8-02",
}
REQ = ["id", "book", "chapter", "section", "module", "node", "title", "source_chunk"]


def parse(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", txt, re.S)
    if not m:
        return None, txt
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, txt[m.end():]


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "cards", "*", "*.md")))
    cards, bad = [], []
    for f in files:
        if os.path.basename(f).startswith("_"):
            continue
        fm, body = parse(f)
        if fm is None:
            bad.append((f, "no front matter"))
            continue
        miss = [k for k in REQ if not fm.get(k)]
        if miss:
            bad.append((f, "missing " + ",".join(miss)))
        if fm.get("node") and fm["node"] not in NODES:
            bad.append((f, "bad node " + fm["node"]))
        if len(body.strip()) < 120:
            bad.append((f, "body too short (%d)" % len(body.strip())))
        cards.append((fm, f))

    done = {}
    for fm, f in cards:
        m = re.search(r"chunks/(\w+)/(\d+)\.md", fm.get("source_chunk", ""))
        if m:
            done.setdefault("%s/%s" % (m.group(1), m.group(2)), []).append(fm["id"])

    chunks = {}
    for book in ("jingjiang", "wujie"):
        for p in sorted(glob.glob(os.path.join(ROOT, "chunks", book, "*.md"))):
            n = os.path.basename(p)[:3]
            chunks["%s/%s" % (book, n)] = len(open(p, encoding="utf-8").read())

    missing = [c for c in chunks if c not in done]
    print("cards: %d   chunks covered: %d/%d   missing: %d" % (len(cards), len(done), len(chunks), len(missing)))
    if bad:
        print("PROBLEMS (%d):" % len(bad))
        for f, r in bad[:40]:
            print("  %-60s %s" % (os.path.relpath(f, ROOT), r))
    by_node = {}
    for fm, f in cards:
        by_node[fm.get("node", "?")] = by_node.get(fm.get("node", "?"), 0) + 1
    print("by node:", " ".join("%s:%d" % (k, v) for k, v in sorted(by_node.items())))
    if missing:
        print("missing chunks:", " ".join(sorted(missing)))
    if "--index" in sys.argv:
        out = os.path.join(ROOT, "cards", "_index.tsv")
        with open(out, "w", encoding="utf-8") as f:
            f.write("id\tmodule\tnode\ttitle\tbook\tchapter\tsection\tsource_chunk\n")
            for fm, p in cards:
                f.write("\t".join(fm.get(k, "") for k in
                                  ("id", "module", "node", "title", "book", "chapter", "section", "source_chunk")) + "\n")
        print("wrote", out)


if __name__ == "__main__":
    main()
