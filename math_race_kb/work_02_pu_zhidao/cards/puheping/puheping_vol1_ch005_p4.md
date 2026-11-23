# 卡片: puheping_vol1_ch005_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第4章 多元函数微分学
卷/分册: vol1 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\frac{\partial z}{\partial y} = z\left( 1 + 2y \cdot \frac{\partial w}{\partial u} - \frac{1}{y^{2}} \cdot \frac{\partial w}{\partial v} \right).$
- $z\left( \frac{x}{y^{2}} - \frac{y}{x^{2}} \right) \cdot \frac{\partial w}{\partial v} = 0$
- $$
\left\{ \begin{matrix}
dz = e^{w + x + y}(dw + dx + dy) \\
dw = \frac{\partial w}{\partial u}du + \frac{\partial w}{\partial v}dv \\
du = 2xdx + 2ydy \\
dv = - \frac{1}{x^{2}}dx - \frac{1}{y^{2}}dy
\end{matrix} \right.\
$$
- $dz = e^{w + x + y}\left\lbrack \left( 1 + 2x\frac{\partial w}{\partial u} - \frac{1}{x^{2}}\frac{\partial w}{\partial v} \right)dx + \left( 1 + 2y\frac{\partial w}{\partial u} - \frac{1}{y^{2}}\frac{\partial w}{\partial v} \right)dy \right\rbrack,$
- $f_{xx} + f_{xy}\frac{dy}{dx} + \left( f_{yx} + f_{yy}\frac{dy}{dx} \right)\frac{dy}{dx} + f_{y}\frac{d^{2}y}{dx^{2}} = 0$
- $$
\begin{matrix}
f_{xx} - \frac{2f_{x}f_{xy}}{f_{y}} + \frac{f_{yy}\left( f_{x} \right)^{2}}{\left( f_{y} \right)^{2}} + f_{y}\frac{d^{2}y}{dx^{2}} = 0, \\
\frac{d^{2}y}{dx^{2}} = - \frac{f_{xx}\left( f_{y} \right)^{2} - 2f_{x}f_{y}f_{xy} + f_{yy}\left( f_{x} \right)^{2}}{\left( f_{y} \right)^{3}}
\end{matrix}
$$
- $\frac{\partial x}{\partial y} = - \frac{F_{y}}{F_{x}} = - \frac{f_{y}}{f_{x}},\quad\frac{\partial x}{\partial z} = - \frac{F_{z}}{F_{x}} = \frac{1}{f_{x}}$
- $$
\begin{aligned}
\frac{\partial^{2}x}{\partial y^{2}} & = \frac{\left( f_{yx}\frac{\partial x}{\partial y} + f_{yy} \right)f_{x} - \left( f_{xx}\frac{\partial x}{\partial y} + f_{xy} \right)f_{y}}{\left( f_{x} \right)^{2}} \\
 & = - \frac{2f_{yx}f_{x}f_{y} - f_{xx}\left( f_{y} \right)^{2} - f_{yy}\left( f_{x} \right)^{2}}{\left( f_{x} \right)^{3}},
\end{aligned}
$$
- $\frac{\partial^{2}x}{\partial z^{2}} = - \frac{f_{xx}\frac{\partial x}{\partial z}}{\left( f_{x} \right)^{2}} = - \frac{f_{xx}}{\left( f_{x} \right)^{3}},$
- $\frac{\partial^{2}x}{\partial y\partial z} = \frac{\partial^{2}x}{\partial z\partial y} = - \frac{f_{xx}\frac{\partial x}{\partial y} + f_{xy}}{\left( f_{x} \right)^{2}} = \frac{f_{xx}f_{y} - f_{xy}f_{x}}{\left( f_{x} \right)^{3}}$
- $$
\begin{aligned}
\frac{\partial^{2}x}{\partial y^{2}}\frac{\partial^{2}x}{\partial z^{2}} - \left( \frac{\partial^{2}x}{\partial y\partial z} \right)^{2} & = \frac{2f_{yx}f_{x}f_{y} - f_{xx}(f_{y})^{2} - f_{yy}(f_{x})^{2}}{(f_{x})^{3}} \cdot \frac{f_{xx}}{(f_{x})^{3}} - \frac{(f_{xx}f_{y} - f_{xy}f_{x})^{2}}{(f_{x})^{6}} \\
 & = - \frac{(f_{x})^{2}f_{xx}f_{yy} - (f_{xy})^{2}(f_{x})^{2}}{(f_{x})^{6}} = 0
\end{aligned}
$$
- $\frac{\partial z}{\partial x} = \frac{1}{1 - y\varphi'(z)},\quad\frac{\partial z}{\partial y} = \frac{\varphi(z)}{1 - y\varphi'(z)} = \varphi(z)\frac{\partial z}{\partial x}$
- $\frac{\partial u}{\partial x} = f'(z)\frac{\partial z}{\partial x},\frac{\partial u}{\partial y} = f'(z)\frac{\partial z}{\partial y} = f'(z)\varphi(z)\frac{\partial z}{\partial x} = \varphi(z)\frac{\partial u}{\partial x}$
- $$
\begin{aligned}
\frac{\partial^{n + 1}u}{\partial y^{n + 1}} & = \frac{\partial}{\partial y}\frac{\partial^{n - 1}}{\partial x^{n - 1}}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial u}{\partial x} \right\} = \frac{\partial^{n - 1}}{\partial x^{n - 1}}\frac{\partial}{\partial y}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial u}{\partial x} \right\} \\
 & = \frac{\partial^{n - 1}}{\partial x^{n - 1}}\left\{ n\left\lbrack \varphi(z) \right\rbrack^{n - 1}\varphi'(z)\frac{\partial z}{\partial y}\frac{\partial u}{\partial x} + \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial^{2}u}{\partial x\partial y} \right\} \\
 & = \frac{\partial^{n - 1}}{\partial x^{n - 1}}\frac{\partial}{\partial x}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial u}{\partial y} \right\} = \frac{\partial^{n}}{\partial x^{n}}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial u}{\partial y} \right\} = \frac{\partial^{n}}{\partial x^{n}}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n + 1}\frac{\partial u}{\partial x} \right\}
\end{aligned}
$$
- $$
\begin{matrix}
\lim_{x \rightarrow 0}\frac{1}{x}\int_{0}^{x}\lbrack 1 + f(t - \sin t + 1,\sqrt{1 + t^{3}} + 1)\rbrack^{\frac{1}{\ln(1 + t^{3})}}dt \\
 = \lim_{x \rightarrow 0}\lbrack 1 + f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\rbrack^{\frac{1}{\ln(1 + x^{3})}} = e^{\lim_{x \rightarrow 0}\frac{\ln\lbrack 1 + f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\rbrack}{\ln(1 + x^{3})}},
\end{matrix}
$$
- $$
\begin{matrix}
\lim_{x \rightarrow 0}\frac{\ln\lbrack 1 + f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\rbrack}{\ln(1 + x^{3})} = \lim_{x \rightarrow 0}\frac{f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)}{x^{3}} \\
 = \frac{1}{3}\lim_{x \rightarrow 0}\frac{\frac{d}{dx}f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)}{x^{2}} \\
 = \frac{1}{3}\lim_{x \rightarrow 0}\frac{f_{u}(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)(1 - \cos x) + f_{v}(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\frac{3x^{2}}{2\sqrt{1 + x^{3}}}}{x^{2}} \\
 = \frac{1}{3}\left\lbrack \lim_{x \rightarrow 0}f_{u}(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\frac{1 - \cos x}{x^{2}} + \lim_{x \rightarrow 0}f_{v}(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\frac{3}{2\sqrt{1 + x^{3}}} \right\rbrack \\
 = \frac{1}{3}\left\lbrack f_{u}(1,2) \times \frac{1}{2} + f_{v}(1,2) \times \frac{3}{2} \right\rbrack
\end{matrix}
$$
- $f_{1}(tu,tv)u + f_{2}(tu,tv)v = 2tf(u,v)$
- $f_{1}(1,2) \cdot 1 + f_{2}(1,2) \cdot 2 = 2f(1,2)$
- $f_{v}(1,2) = f_{2}(1,2) = f(1,2) - \frac{1}{2}f_{1}(1,2) = 0 - \frac{1}{2} \times 3 = - \frac{3}{2}$
- $\lim_{x \rightarrow 0}\frac{\ln\lbrack 1 + f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\rbrack}{\ln(1 + x^{3})} = \frac{1}{3}\left\lbrack 3 \times \frac{1}{2} + \left( - \frac{3}{2} \right) \times \frac{3}{2} \right\rbrack = - \frac{1}{4}$

## 二级结论与解题套路
- 方法2 在等式 $z = \mathbf{e}^{w + x + y}$ $w = w(u,\nu)$ $u = x^{2} + y^{2}$ ， $\nu = \frac{1}{x} + \frac{1}{y}$ 两边取微分得
- 由此可求得 $\frac{\partial z}{\partial x}$ 与 $\frac{\partial z}{\partial y}$ ，以下同方法1.
- 评注 由于微分运算是将各变量地位平等对待，所以对函数结构较复杂（方程组所确定的隐函数）的求导问题，采用微分运算会更为简洁. 读者可考虑对例15用微分运算的方法.
- 分析 这是一元函数的极限问题. 极限为 $\frac{0}{0}$ 型，可考虑用洛必达法则与等价无穷小代替等方法计算. 求导时要注意利用具有多个中间变量的全导数公式
- 评注 极限 $\lim_{x \rightarrow 0}\frac{f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)}{x^{3}}$ 也可利用泰勒公式作计算.

## 典型例题一句话思路索引 (书名 | 章节)
- 例15 用微分运算的方法 — 明：对任意常数 $f(x,y) = C$ 为一直线的充分必要条件是 $f_{xx}(f_{y})^{2} - 2f_{x}f_{y}f_{xy} + f_{yy}(f_{x})^{2} = 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 17 设函数 $z = f(x,y)$ 具有二阶连续偏导数， $\frac{\partial f}{\partial y} \neq 0,$ ,C， — 明：对任意常数 $f(x,y) = C$ 为一直线的充分必要条件是 $f_{xx}(f_{y})^{2} - 2f_{x}f_{y}f_{xy} + f_{yy}(f_{x})^{2} = 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例18 已知函数 $z = f(x,y)$ 有连续的二阶偏导数，且 $f_{x}(x,y) \neq 0,\frac{{\wi — $\frac{\partial^{2}x}{\partial y^{2}}\frac{\partial^{2}x}{\partial z^{2}} - \left( \frac{\partial^{2}x}{\partial y\partial z} \right)^{2} = 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 19 设 $u = f(z)$ ，而 z 是由方程 $z = x + y\varphi(z)$ 确定 — 明. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例20 设二元函数 $f(u,\nu)$ 具有连续的偏导数，且对任意实数t满足 $f(tu,t\nu) = t^{2}f(u — 极限为 $\frac{0}{0}$ 型，由洛必达法则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]

---
*字符数: 11591 | 切片: puheping_vol1_ch005_p4*