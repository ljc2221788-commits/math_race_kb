# -*- coding: utf-8 -*-
"""Minimal, dependency-free DOCX -> Markdown converter with OMML -> LaTeX.

Usage:  python docx2md.py <in.docx> <out.md> <media_dir>
Writes markdown to out.md and referenced images to media_dir/<rId>.<ext>.
Paragraphs that are mostly math become $$...$$ display blocks.
"""
import os
import re
import shutil
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
PIC = "{http://schemas.openxmlformats.org/drawingml/2006/picture}"

SYM = {
    # greek
    "α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta", "ε": r"\varepsilon",
    "ϵ": r"\epsilon", "ζ": r"\zeta", "η": r"\eta", "θ": r"\theta", "ϑ": r"\vartheta",
    "ι": r"\iota", "κ": r"\kappa", "λ": r"\lambda", "μ": r"\mu", "ν": r"\nu", "ξ": r"\xi",
    "π": r"\pi", "ρ": r"\rho", "σ": r"\sigma", "ς": r"\varsigma", "τ": r"\tau",
    "υ": r"\upsilon", "φ": r"\varphi", "ϕ": r"\phi", "χ": r"\chi", "ψ": r"\psi", "ω": r"\omega",
    "Γ": r"\Gamma", "Δ": r"\Delta", "Θ": r"\Theta", "Λ": r"\Lambda", "Ξ": r"\Xi",
    "Π": r"\Pi", "Σ": r"\Sigma", "Υ": r"\Upsilon", "Φ": r"\Phi", "Ψ": r"\Psi", "Ω": r"\Omega",
    # operators / relations
    "≤": r"\le", "≥": r"\ge", "≠": r"\ne", "≈": r"\approx", "≡": r"\equiv", "∼": r"\sim",
    "≅": r"\cong", "∝": r"\propto", "≪": r"\ll", "≫": r"\gg", "±": r"\pm", "∓": r"\mp",
    "×": r"\times", "÷": r"\div", "·": r"\cdot", "⋅": r"\cdot", "∘": r"\circ", "∗": "*",
    "∞": r"\infty", "∂": r"\partial", "∇": r"\nabla", "∆": r"\Delta",
    "∫": r"\int", "∬": r"\iint", "∭": r"\iiint", "∮": r"\oint", "∑": r"\sum", "∏": r"\prod",
    "∐": r"\coprod", "√": r"\sqrt", "∀": r"\forall", "∃": r"\exists", "∈": r"\in",
    "∉": r"\notin", "⊂": r"\subset", "⊃": r"\supset", "⊆": r"\subseteq", "⊇": r"\supseteq",
    "∪": r"\cup", "∩": r"\cap", "∅": r"\varnothing", "∖": r"\setminus", "∖": r"\setminus",
    "→": r"\to", "←": r"\leftarrow", "↔": r"\leftrightarrow", "⇒": r"\Rightarrow",
    "⇐": r"\Leftarrow", "⇔": r"\Leftrightarrow", "↦": r"\mapsto", "↑": r"\uparrow",
    "↓": r"\downarrow", "⊥": r"\perp", "∥": r"\parallel", "∠": r"\angle", "°": r"^{\circ}",
    "…": r"\ldots", "⋯": r"\cdots", "⋮": r"\vdots", "⋱": r"\ddots",
    "′": r"'", "″": r"''", "‴": r"'''", "∘": r"\circ", "⟨": r"\langle", "⟩": r"\rangle",
    "⌊": r"\lfloor", "⌋": r"\rfloor", "⌈": r"\lceil", "⌉": r"\rceil",
    "‖": r"\|", "∣": r"|", "¬": r"\neg", "∧": r"\wedge", "∨": r"\vee",
    "ℝ": r"\mathbb{R}", "ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℚ": r"\mathbb{Q}",
    "ℂ": r"\mathbb{C}", "ℓ": r"\ell", "ℏ": r"\hbar", "∎": r"\blacksquare",
    "∖": r"\setminus", "≈": r"\approx", "≡": r"\equiv", "≐": r"\doteq",
    "⊙": r"\odot", "⊕": r"\oplus", "⊗": r"\otimes", "∨": r"\vee",
    "″": r"''", "∼": r"\sim", "⁡": "", "​": "",
}

BIGOP = {r"\int", r"\iint", r"\iiint", r"\oint", r"\sum", r"\prod", r"\coprod", r"\bigcup", r"\bigcap"}

FUNCS = {"sin", "cos", "tan", "cot", "sec", "csc", "arcsin", "arccos", "arctan", "sinh", "cosh",
         "tanh", "ln", "log", "lg", "exp", "lim", "max", "min", "sup", "inf", "det", "arg",
         "Re", "Im", "sgn", "dim", "ker", "Pr", "gcd"}


def esc_text(s):
    s = s.replace("\\", r"\backslash ")
    for ch, rep in (("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"), ("$", r"\$")):
        s = s.replace(ch, rep)
    return s


def conv_text(s):
    """Convert unicode math text into LaTeX-safe text."""
    out = []
    for ch in s:
        if ch in SYM:
            rep = SYM[ch]
            # trailing space keeps control words from gluing onto the next token
            out.append(rep + (" " if rep.startswith("\\") and rep[-1:].isalpha() else ""))
            continue
        elif ch == "{":
            out.append(r"\{")
        elif ch == "}":
            out.append(r"\}")
        elif ch == "\u2212":
            out.append("-")
        elif ch in "&%#":
            out.append("\\" + ch)
        elif ch == "\\":
            out.append(r"\backslash ")
        else:
            out.append(ch)
    return "".join(out)


def txt(el):
    """Plain text of an OMML/wml node (no math conversion)."""
    return "".join(t.text or "" for t in el.iter(M + "t")) + "".join(
        t.text or "" for t in el.iter(W + "t"))


def children(el, tag):
    return [c for c in el if c.tag == tag]


def math(el):
    """OMML -> LaTeX."""
    tag = el.tag
    if tag in (M + "oMath", M + "oMathPara", M + "e", M + "num", M + "den", M + "sub", M + "sup",
               M + "lim", M + "fName", M + "box", M + "borderBox", M + "phant", M + "deg"):
        return "".join(math(c) for c in el if c.tag not in (
            M + "oMathParaPr", M + "ctrlPr", M + "argPr", M + "fPr", M + "sSupPr", M + "sSubPr",
            M + "sSubSupPr", M + "sPrePr", M + "radPr", M + "naryPr", M + "dPr", M + "funcPr",
            M + "limLowPr", M + "limUppPr", M + "accPr", M + "barPr", M + "groupChrPr", M + "mPr",
            M + "eqArrPr", M + "boxPr", M + "borderBoxPr", M + "phantPr", M + "rPr"))
    if tag == M + "r":
        # respect w:rPr vertAlign inside math runs
        out = []
        for c in el:
            if c.tag == M + "t":
                out.append(conv_text(c.text or ""))
            elif c.tag == W + "rPr":
                continue
        return "".join(out)
    if tag == M + "t":
        return conv_text(el.text or "")
    if tag == M + "f":
        num = "".join(math(c) for c in children(el, M + "num"))
        den = "".join(math(c) for c in children(el, M + "den"))
        return r"\frac{%s}{%s}" % (num, den)
    if tag == M + "sSup":
        e = "".join(math(c) for c in children(el, M + "e"))
        s = "".join(math(c) for c in children(el, M + "sup"))
        return "%s^{%s}" % (e, s)
    if tag == M + "sSub":
        e = "".join(math(c) for c in children(el, M + "e"))
        s = "".join(math(c) for c in children(el, M + "sub"))
        return "%s_{%s}" % (e, s)
    if tag == M + "sSubSup":
        e = "".join(math(c) for c in children(el, M + "e"))
        sub = "".join(math(c) for c in children(el, M + "sub"))
        sup = "".join(math(c) for c in children(el, M + "sup"))
        return "%s_{%s}^{%s}" % (e, sub, sup)
    if tag == M + "sPre":
        e = "".join(math(c) for c in children(el, M + "e"))
        sub = "".join(math(c) for c in children(el, M + "sub"))
        sup = "".join(math(c) for c in children(el, M + "sup"))
        return "{}_{%s}^{%s}{%s}" % (sub, sup, e)
    if tag == M + "rad":
        e = "".join(math(c) for c in children(el, M + "e"))
        deg = "".join(math(c) for c in children(el, M + "deg"))
        if deg.strip():
            return r"\sqrt[%s]{%s}" % (deg, e)
        return r"\sqrt{%s}" % e
    if tag == M + "nary":
        chr_ = r"\int"
        sub = sup = ""
        for pr in children(el, M + "naryPr"):
            for c in pr:
                if c.tag == M + "chr":
                    v = c.get(M + "val") or ""
                    chr_ = SYM.get(v, conv_text(v))
                elif c.tag == M + "subHide" and (c.get(M + "val") or "1") != "0":
                    sub = None
                elif c.tag == M + "supHide" and (c.get(M + "val") or "1") != "0":
                    sup = None
        if sub is not None:
            sub = "".join(math(c) for c in children(el, M + "sub"))
        if sup is not None:
            sup = "".join(math(c) for c in children(el, M + "sup"))
        e = "".join(math(c) for c in children(el, M + "e"))
        s = chr_
        if sub:
            s += "_{%s}" % sub
        if sup:
            s += "^{%s}" % sup
        return s + " " + e
    if tag == M + "d":
        beg, end, sep = "(", ")", "|"
        for pr in children(el, M + "dPr"):
            for c in pr:
                v = c.get(M + "val")
                if v is None:
                    continue
                if c.tag == M + "begChr":
                    beg = v
                elif c.tag == M + "endChr":
                    end = v
                elif c.tag == M + "sepChr":
                    sep = v
        if beg == "{" and end == "}":
            beg, end = r"\{", r"\}"
        if beg == "⟨":
            beg, end = r"\langle", r"\rangle"
        if beg == "‖":
            beg, end = r"\|", r"\|"
        inner = [math(e2) for e2 in children(el, M + "e")]
        sepL = " | " if sep == "|" and beg not in ("|", r"\|") else (sep if sep != "|" else "|")
        if beg == "|" and sep == "|":
            sepL = r"\mid "
        return "%s%s%s" % (beg, (" " + sepL + " ").join(inner), end)
    if tag == M + "func":
        fn = "".join(math(c) for c in children(el, M + "fName"))
        e = "".join(math(c) for c in children(el, M + "e"))
        fn = fn.strip()
        if fn.startswith("lim_"):
            return "\\lim_%s %s" % (fn[4:], e)
        if fn in FUNCS:
            return "\\%s %s" % (fn, e)
        return "%s %s" % (fn, e)
    if tag == M + "limLow":
        e = "".join(math(c) for c in children(el, M + "e")).strip()
        lim = "".join(math(c) for c in children(el, M + "lim"))
        lim = re.sub(r"^\\?([a-zA-Z]+)$", r"\\\1", lim) if lim in FUNCS else lim
        if e in FUNCS:
            return "\\%s_{%s}" % (e, lim)
        return "%s_{%s}" % (e, lim)
    if tag == M + "limUpp":
        e = "".join(math(c) for c in children(el, M + "e"))
        lim = "".join(math(c) for c in children(el, M + "lim"))
        return "%s^{%s}" % (e, lim)
    if tag == M + "acc":
        e = "".join(math(c) for c in children(el, M + "e"))
        ch = "\u0302"
        for pr in children(el, M + "accPr"):
            for c in pr:
                if c.tag == M + "chr":
                    ch = c.get(M + "val") or ch
        m = {"\u0302": r"\hat", "\u0304": r"\bar", "\u0305": r"\overline", "\u20d7": r"\vec",
             "\u0307": r"\dot", "\u0308": r"\ddot", "\u0303": r"\tilde", "\u0301": r"\acute",
             "\u030c": r"\check"}
        cmd = m.get(ch, r"\hat")
        return "%s{%s}" % (cmd, e)
    if tag == M + "bar":
        e = "".join(math(c) for c in children(el, M + "e"))
        pos = "bot"
        for pr in children(el, M + "barPr"):
            for c in pr:
                if c.tag == M + "pos":
                    pos = c.get(M + "val") or "bot"
        return (r"\underline{%s}" if pos == "bot" else r"\overline{%s}") % e
    if tag == M + "groupChr":
        e = "".join(math(c) for c in children(el, M + "e"))
        ch = "\u23df"
        for pr in children(el, M + "groupChrPr"):
            for c in pr:
                if c.tag == M + "chr":
                    ch = c.get(M + "val") or ch
        return e
    if tag == M + "m":
        rows = []
        for mr in children(el, M + "mr"):
            rows.append(" & ".join(math(e) for e in children(mr, M + "e")))
        if rows and all("&" not in r for r in rows) and len(rows) > 1:
            return r"\begin{array}{l} %s \end{array}" % r" \\ ".join(rows)
        return r"\begin{matrix} %s \end{matrix}" % r" \\ ".join(rows)
    if tag == M + "eqArr":
        rows = [math(e).replace(r"\&", "&") for e in children(el, M + "e")]
        if len(rows) == 1:
            return rows[0]
        return r"\begin{aligned} %s \end{aligned}" % r" \\ ".join(rows)
    return "".join(math(c) for c in el)


def heading_level(p):
    for c in p:
        if c.tag == W + "pPr":
            for pr in c:
                if pr.tag == W + "pStyle":
                    v = (pr.get(W + "val") or "").lower()
                    m = re.search(r"(?:heading|标题)\s*(\d)", v)
                    if m:
                        return int(m.group(1))
                    if "heading1" in v or v in ("1", "title"):
                        return 1
                    if "heading2" in v:
                        return 2
                    if "heading3" in v:
                        return 3
                if pr.tag == W + "outlineLvl":
                    v = pr.get(W + "val") or ""
                    if v.isdigit():
                        return min(int(v) + 1, 6)
    return 0


class Ctx:
    def __init__(self, zf, media_dir, prefix):
        self.zf = zf
        self.media_dir = media_dir
        self.prefix = prefix
        self.rels = {}
        try:
            root = ET.fromstring(zf.read("word/_rels/document.xml.rels"))
            for rel in root:
                self.rels[rel.get("Id")] = rel.get("Target")
        except KeyError:
            pass
        self.saved = {}

    def image(self, rid):
        tgt = self.rels.get(rid)
        if not tgt:
            return ""
        name = os.path.basename(tgt)
        dst = os.path.join(self.media_dir, name)
        if rid not in self.saved:
            try:
                data = self.zf.read("word/" + tgt.lstrip("/").replace("word/", ""))
            except KeyError:
                try:
                    data = self.zf.read(tgt.lstrip("/"))
                except KeyError:
                    return ""
            os.makedirs(self.media_dir, exist_ok=True)
            with open(dst, "wb") as f:
                f.write(data)
            self.saved[rid] = dst
        return os.path.relpath(dst, os.path.dirname(self.media_dir)).replace("\\", "/")


def run_text(run, ctx, out, math_mode=False):
    """Append markdown for one w:r (or m:r) to out."""
    for c in run:
        if c.tag == W + "rPr" or c.tag == M + "rPr":
            continue
        if c.tag in (W + "t", M + "t"):
            s = c.text or ""
            out.append(conv_text(s))
        elif c.tag == W + "tab":
            out.append(" ")
        elif c.tag in (W + "br", W + "cr"):
            out.append("\n")
        elif c.tag == W + "drawing" or c.tag == PIC + "pic":
            for im in c.iter(A + "blip"):
                rid = im.get(R + "embed") or im.get(R + "link")
                p = ctx.image(rid)
                if p:
                    out.append("\n\n![](%s)\n\n" % p)
        elif c.tag == W + "pict":
            for im in c.iter("{http://schemas.openxmlformats.org/vml}imagedata"):
                rid = im.get(R + "id")
                p = ctx.image(rid)
                if p:
                    out.append("\n\n![](%s)\n\n" % p)
        elif c.tag == W + "object":
            continue


def para(p, ctx):
    lvl = heading_level(p)
    out = []
    math_chars = 0
    text_chars = 0
    has_img = False
    listmark = ""
    for pr in children(p, W + "pPr"):
        for c in pr:
            if c.tag == W + "numPr":
                ilvl = 0
                for q in c:
                    if q.tag == W + "ilvl":
                        ilvl = int(q.get(W + "val") or 0)
                listmark = "  " * ilvl + "- "
            if c.tag == W + "jc" and (c.get(W + "val") == "center"):
                pass
    for c in p:
        if c.tag == W + "pPr":
            continue
        if c.tag == W + "r":
            before = len("".join(out))
            run_text(c, ctx, out)
            seg = "".join(out)
            math_chars += 0
        elif c.tag == M + "oMath":
            s = math(c)
            math_chars += len(s)
            out.append("$" + s + "$")
        elif c.tag == M + "oMathPara":
            s = "".join(math(x) for x in c if x.tag == M + "oMath")
            math_chars += len(s)
            out.append("@@DISPLAY@@" + s + "@@END@@")
        elif c.tag == W + "hyperlink":
            for r in c:
                if r.tag == W + "r":
                    run_text(r, ctx, out)
        elif c.tag == W + "ins":
            for r in c:
                if r.tag == W + "r":
                    run_text(r, ctx, out)
        elif c.tag in (W + "bookmarkStart", W + "bookmarkEnd", W + "proofErr"):
            continue
        elif c.tag == W + "commentReference":
            continue
    s = "".join(out)
    if "![](" in s:
        has_img = True
    # superscript / subscript runs handled via vertAlign marker below
    s = s.replace("\n", " ").strip()
    if not s:
        return ""
    text_chars = len(re.sub(r"\$[^$]*\$", "", s))
    disp = "@@DISPLAY@@" in s
    if disp:
        s = s.replace("@@DISPLAY@@", "$$ ").replace("@@END@@", " $$")
        s = re.sub(r"\$\$\s*(.*?)\s*\$\$", lambda m: "$$ %s $$" % m.group(1).strip(), s, flags=re.S)
        return s.strip() + "\n"
    # paragraph that is essentially one formula
    if text_chars == 0 and math_chars > 0 and len(re.findall(r"\$[^$]*\$", s)) == 1 and not has_img:
        s = s.strip("$")
        return "$$ %s $$\n" % s.strip()
    if lvl:
        return "#" * min(lvl, 6) + " " + s.strip() + "\n"
    if listmark:
        return listmark + s.strip() + "\n"
    return s.strip() + "\n"


def table(tbl, ctx):
    rows = []
    for tr in tbl.iter(W + "tr"):
        cells = []
        for tc in tr:
            if tc.tag != W + "tc":
                continue
            parts = []
            for p in tc.iter(W + "p"):
                ps = para(p, ctx)
                if ps.strip():
                    parts.append(ps.strip())
            cells.append(" ".join(parts).replace("|", r"\|"))
        if cells:
            rows.append(cells)
    if not rows:
        return ""
    n = max(len(r) for r in rows)
    rows = [r + [""] * (n - len(r)) for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * n]
    for r in rows[1:]:
        out.append("| " + " | ".join(r) + " |")
    return "\n".join(out) + "\n"


def postfix_functions(s):
    """Make bare 'lim'/'sin'/'ln' etc. proper LaTeX operators."""
    for fn in ("lim", "ln", "lg", "exp", "sin", "cos", "tan", "cot", "sec", "csc",
               "arcsin", "arccos", "arctan", "max", "min", "sup", "inf", "det", "sgn"):
        s = re.sub(r"(?<![A-Za-z\\])" + fn + r"(?=[A-Za-z_(\\^])", r"\\" + fn + " ", s)
    return s


def main():
    src, dst, media_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    zf = zipfile.ZipFile(src)
    root = ET.fromstring(zf.read("word/document.xml"))
    body = root.find(W + "body")
    ctx = Ctx(zf, media_dir, "")
    lines = []
    for el in body:
        if el.tag == W + "p":
            lines.append(para(el, ctx))
        elif el.tag == W + "tbl":
            lines.append(table(el, ctx))
        elif el.tag == W + "sdt":
            for p in el.iter(W + "p"):
                lines.append(para(p, ctx))
    md = "\n".join(x for x in lines if x.strip())
    md = postfix_functions(md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(md)
    print("chars=%d imgs=%d -> %s" % (len(md), len(ctx.saved), dst))


if __name__ == "__main__":
    main()
