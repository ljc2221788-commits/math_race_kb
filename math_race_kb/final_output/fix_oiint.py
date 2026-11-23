# -*- coding: utf-8 -*-
import subprocess
import os

with open(r'D:\math_race_kb\final_output\build_hongbaoshu_tex.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Add \usepackage{esint} for \oiint
code = code.replace(r'\usepackage{amsmath,amssymb,amsthm,mathtools}', r'\usepackage{amsmath,amssymb,amsthm,mathtools}' + '\n' + r'\usepackage{esint}')

# 2. Refine \Stars to use beautiful math symbols \bigstar and \star
old_star = r"""\newcommand{\Stars}[1]{%
  \begingroup\kaishu
  \ifcase#1 ☆☆☆☆☆%
  \or ★☆☆☆☆%
  \or ★★☆☆☆%
  \or ★★★☆☆%
  \or ★★★★☆%
  \or ★★★★★%
  \fi\endgroup
}"""

new_star = r"""\newcommand{\Stars}[1]{%
  \ensuremath{%
  \ifcase#1 \star\star\star\star\star%
  \or \bigstar\star\star\star\star%
  \or \bigstar\bigstar\star\star\star%
  \or \bigstar\bigstar\bigstar\star\star%
  \or \bigstar\bigstar\bigstar\bigstar\star%
  \or \bigstar\bigstar\bigstar\bigstar\bigstar%
  \fi}%
}"""
code = code.replace(old_star, new_star)

# Also fix the index table stars
code = code.replace('★☆☆☆☆', r'$\bigstar\star\star\star\star$')
code = code.replace('★★☆☆☆', r'$\bigstar\bigstar\star\star\star$')
code = code.replace('★★★☆☆', r'$\bigstar\bigstar\bigstar\star\star$')
code = code.replace('★★★★☆', r'$\bigstar\bigstar\bigstar\bigstar\star$')
code = code.replace('★★★★★', r'$\bigstar\bigstar\bigstar\bigstar\bigstar$')

# 3. Break long Stokes formula cleanly
old_stokes = r"""\[
\oint_{\Gamma^+} P\,dx + Q\,dy + R\,dz = \iint_\Sigma \left[\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\cos\alpha + \left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\cos\beta + \left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\cos\gamma\right]dS
\]"""

new_stokes = r"""\begin{align*}
\oint_{\Gamma^+} P\,dx + Q\,dy + R\,dz &= \iint_\Sigma \left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right) dydz + \left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right) dzdx + \left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right) dxdy \\
&= \iint_\Sigma \left[\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\cos\alpha + \left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\cos\beta + \left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\cos\gamma\right]dS
\end{align*}"""

code = code.replace(old_stokes, new_stokes)

with open(r'D:\math_race_kb\final_output\build_hongbaoshu_tex.py', 'w', encoding='utf-8') as f:
    f.write(code)

print('Updated build_hongbaoshu_tex.py')
