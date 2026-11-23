# -*- coding: utf-8 -*-
"""Split concatenated markdown volumes into <=12000-char chunks, aligned to example boundaries.

Usage: python chunk.py <book_key> <config.json> <out_dir> <raw1.md> <raw2.md> ...
"""
import json
import os
import re
import sys

SOFT = 8600      # flush before a new example/section once we passed this
LIMIT = 11200    # hard ceiling target
HARD = 11800

START_RE = re.compile(r"^(?:例\s*\d+\s*[−\-–]\s*\d+|题型\s*\d+\s*[−\-–]\s*\d+|\d+\.\d+\s|[一二三四五六七八九十]+、|#{1,6}\s)")


def split_paras(text):
    return [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]


def main():
    key, cfgpath, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    raw = sys.argv[4:]
    cfg = json.load(open(cfgpath, encoding="utf-8"))
    title = cfg["title"]
    chapmap = {str(k): v for k, v in cfg.get("chapters", {}).items()}

    paras = []
    for p in raw:
        with open(p, encoding="utf-8") as f:
            for b in split_paras(f.read()):
                paras.append((os.path.basename(p), b))

    chunks, cur, curlen = [], [], 0
    for src, b in paras:
        blen = len(b) + 2
        is_start = bool(START_RE.match(b))
        if cur and (curlen + blen > LIMIT or (is_start and curlen >= SOFT)):
            chunks.append(cur)
            cur, curlen = [], 0
        if blen > HARD:
            for i in range(0, len(b), HARD - 200):
                if cur:
                    chunks.append(cur)
                    cur, curlen = [], 0
                chunks.append([(src, b[i:i + HARD - 200])])
            continue
        cur.append((src, b))
        curlen += blen
    if cur:
        chunks.append(cur)

    def chap_tags(txt):
        cnt = {}
        for pat in (r"例\s*(\d+)\s*[−\-–]\s*\d+", r"题型\s*(\d+)\s*[−\-–]\s*\d+"):
            for m in re.finditer(pat, txt):
                cnt[m.group(1)] = cnt.get(m.group(1), 0) + 1
        for m in re.finditer(r"(?:^|\n)(\d+)\.\d+\s", txt):
            cnt[m.group(1)] = cnt.get(m.group(1), 0) + 1
        ranked = sorted(cnt.items(), key=lambda kv: -kv[1])
        out = []
        for num, c in ranked[:3]:
            label = chapmap.get(num, num)
            out.append("%s(%d)" % (label, c))
        return out, (chapmap.get(ranked[0][0], ranked[0][0]) if ranked else "")

    MEDIA_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "raw", "media")).replace("\\", "/")

    def fix_img(txt):
        return re.sub(r"!\[\]\(([^)]+)\)", lambda m: "![](%s/%s)" % (MEDIA_ROOT, m.group(1).lstrip("/")), txt)

    os.makedirs(outdir, exist_ok=True)
    index = []
    last_chap = ""
    for n, body in enumerate(chunks, 1):
        txt = fix_img("\n\n".join(b for _, b in body))
        cid = "%s/%03d" % (key, n)
        tags, chap = chap_tags(txt)
        if chap:
            last_chap = chap
        elif last_chap and not tags:
            tags = [last_chap + "(inherit)"]
        hdr = ["---", "book: %s" % title, "chunk_id: %s" % cid,
               "chars: %d" % len(txt),
               "chapter_tags: [%s]" % ", ".join('"%s"' % t.replace('"', "'") for t in tags),
               "sources: [%s]" % ", ".join(sorted({s for s, _ in body})),
               "---", ""]

        with open(os.path.join(outdir, "%03d.md" % n), "w", encoding="utf-8") as f:
            f.write("\n".join(hdr) + txt + "\n")
        index.append((cid, len(txt), ", ".join(tags)))
    with open(os.path.join(outdir, "_index.tsv"), "w", encoding="utf-8") as f:
        f.write("chunk_id\tchars\tchapter_tags\n")
        for cid, cl, ch in index:
            f.write("%s\t%d\t%s\n" % (cid, cl, ch))
    print("%s: %d chunks, %d chars total" % (key, len(chunks), sum(c[1] for c in index)))
    for cid, cl, ch in index:
        print("  %s %5d  %s" % (cid, cl, ch[:100]))


if __name__ == "__main__":
    main()
