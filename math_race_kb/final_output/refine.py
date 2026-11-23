# -*- coding: utf-8 -*-
with open(r'D:\math_race_kb\final_output\build_hongbaoshu_tex.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace unicode emoji ⚠️
code = code.replace('⚠️ \\textbf{易错点}：', r'\textbf{【高频陷阱】}：')
code = code.replace('⚠️ ', '')

# Fix \quad in chapter titles for hyperref bookmark compatibility
code = code.replace(r'\chapter*{附录 A\quad 考前 7 天', r'\chapter*{附录 A\texorpdfstring{\quad}{ }考前 7 天')
code = code.replace(r'\addcontentsline{toc}{chapter}{附录 A\quad 考前 7 天', r'\addcontentsline{toc}{chapter}{附录 A 考前 7 天')
code = code.replace(r'\markboth{附录 A\quad 考前 7 天', r'\markboth{附录 A 考前 7 天')

code = code.replace(r'\chapter*{附录 B\quad 三轮复习', r'\chapter*{附录 B\texorpdfstring{\quad}{ }三轮复习')
code = code.replace(r'\addcontentsline{toc}{chapter}{附录 B\quad 三轮复习', r'\addcontentsline{toc}{chapter}{附录 B 三轮复习')
code = code.replace(r'\markboth{附录 B\quad 三轮复习', r'\markboth{附录 B 三轮复习')

# Use \kaishu for Stars so Chinese font renders ★ and ☆
old_star = r"""\newcommand{\Stars}[1]{%
  \ifcase#1 ☆☆☆☆☆%
  \or ★☆☆☆☆%
  \or ★★☆☆☆%
  \or ★★★☆☆%
  \or ★★★★☆%
  \or ★★★★★%
  \fi
}"""

new_star = r"""\newcommand{\Stars}[1]{%
  \begingroup\kaishu
  \ifcase#1 ☆☆☆☆☆%
  \or ★☆☆☆☆%
  \or ★★☆☆☆%
  \or ★★★☆☆%
  \or ★★★★☆%
  \or ★★★★★%
  \fi\endgroup
}"""
code = code.replace(old_star, new_star)

with open(r'D:\math_race_kb\final_output\build_hongbaoshu_tex.py', 'w', encoding='utf-8') as f:
    f.write(code)
print('Optimized build_hongbaoshu_tex.py successfully.')
