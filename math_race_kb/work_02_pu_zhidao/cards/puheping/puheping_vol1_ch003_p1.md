# 卡片: puheping_vol1_ch003_p1
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 2 章 一元函数微分学
卷/分册: vol1 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId38.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
f(x) = \frac{1}{2}f(x + 1) = \frac{1}{2}(x + 1)\lbrack 1 - (x + 1)^{2}\rbrack = \frac{1}{2}(x + 1)( - 2x - x^{2}) \\
f_{-}'(0) = \lim_{x \rightarrow 0^{-}}\frac{f(x) - f(0)}{x - 0} = \lim_{x \rightarrow 0^{-}}\frac{- \frac{1}{2}x(1 + x)(2 + x)}{x} = 1 \\
f_{+}'(0) = \lim_{x \rightarrow 0^{+}}\frac{f(x) - f(0)}{x - 0} = \lim_{x \rightarrow 0^{+}}\frac{x(1 - x^{2})}{x} = 1
\end{matrix}
$$
- $f(x) = x + xA + x^{2}f'(0)$
- $A = \int_{0}^{1}\lbrack t + tA + t^{2}f'(0)\rbrack dt = \frac{1}{2} + \frac{1}{2}A + \frac{1}{3}f'(0),\text{即}A = 1 + \frac{2}{3}f'(0)$
- $$
g(x) = \left| f(x) \right| = \left\{ \begin{matrix}
f(x), & x \geq a \\
 - f(x), & x < a
\end{matrix} \right.\
$$
- $$
\begin{matrix}
g_{-}'(a) = \lim_{x \rightarrow a^{-}}\frac{- f(x) - f(a)}{x - a} = \lim_{x \rightarrow a^{-}}\frac{- f(x)}{x - a} = - f'(a) \\
g_{+}'(a) = \lim_{x \rightarrow a^{+}}\frac{f(x) - f(a)}{x - a} = f'(a)
\end{matrix}
$$
- $f(1 + \sin x) - 3f(1 - \sin x) = 8x + \alpha(x)$
- $f(1) - 3f(1) = 0,f(1) = 0$
- $\lim_{x \rightarrow 0}\frac{f(1 + \sin s) - 3f(1 - \sin x)}{\sin x} = \lim_{x \rightarrow 0}\left\lbrack \frac{8x}{\sin x} + \frac{\alpha(x)}{x} \cdot \frac{x}{\sin x} \right\rbrack = 8,$
- $\lim_{x \rightarrow 0}\frac{f(1 + \sin s) - 3f(1 - \sin x)}{\sin x} = \lim_{x \rightarrow 0}\frac{f(1 + t) - f(1)}{t} + 3\lim_{x \rightarrow 0}\frac{f(1 - t) - f(1)}{- t} = 4f'(1)$
- $\frac{f(x + y) - f(x)}{y} = \frac{f(y)}{y} \cdot \frac{1 + f^{2}(x)}{1 - f(x)f(y)},\forall x,y \in ( - \delta,\delta)$
- $f'(x) = 1 + f^{2}(x)$
- $\lim_{n \rightarrow \infty}\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} = f'\left( x_{0} \right).$
- $\left| \frac{f(x) - f(x_{0})}{x - x_{0}} - f'(x_{0}) \right| < \varepsilon$
- $$
\begin{matrix}
\left| \frac{f(a_{n}) - f(x_{0})}{a_{n} - x_{0}} - f'(x_{0}) \right| < \varepsilon,\quad\left| \frac{f(b_{n}) - f(x_{0})}{b_{n} - x_{0}} - f'(x_{0}) \right| < \varepsilon \\
\left| f(b_{n}) - f(a_{n}) - (b_{n} - a_{n})f'(x_{0}) \right| \\
 = \left\lbrack \left\lbrack f(b_{n}) - f(x_{0}) - (b_{n} - x_{0}) - f'(x_{0}) \right\rbrack \right| - \left\lbrack f(a_{n}) - f(x_{0}) - (a_{n} - x_{0})f'(x_{0}) \right\rbrack \\
 \leq \left| f(b_{n}) - f(x_{0}) - (b_{n} - x_{0})f'(x_{0}) \right| + \left| f(a_{n}) - f(x_{0}) - (a_{n} - x_{0})f'(x_{0}) \right| \\
 \leq \varepsilon|b_{n} - x_{0}| + \varepsilon|a_{n} - x_{0}| = \varepsilon(b_{n} - a_{n})
\end{matrix}
$$
- $\left| \frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} - f'(x_{0}) \right| < \varepsilon,$
- $\lim_{n \rightarrow \infty}\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} - f'(x_{0}).$
- $f(x_{0} + \Delta x) = f(x_{0}) + \lambda\Delta x + o(\Delta x),$
- $$
\begin{matrix}
f(b_{n}) = f(x_{0}) + \lambda(b_{n} - x_{0}) + o(b_{n} - x_{0}), \\
f(a_{n}) = f(x_{0}) + \lambda(a_{n} - x_{0}) + o(a_{n} - x_{0}).
\end{matrix}
$$
- $\frac{o\left( b_{n} - x_{0} \right) + o\left( a_{n} - x_{0} \right)}{b_{n} - a_{n}} = \frac{o\left( b_{n} - x_{0} \right)}{b_{n} - x_{0}} \cdot \frac{b_{n} - x_{0}}{b_{n} - a_{n}} + \frac{o\left( a_{n} - x_{0} \right)}{a_{n} - x_{0}} \cdot \frac{a_{n} - x_{0}}{b_{n} - a_{n}}$
- $$
\begin{matrix}
\lim_{n \rightarrow \infty}\frac{o(b_{n} - x_{0}) + o(a_{n} - x_{0})}{b_{n} - a_{n}} = 0, \\
o(b_{n} - x_{0}) + o(a_{n} - x_{0}) = o(b_{n} - a_{n}).
\end{matrix}
$$

## 二级结论与解题套路
- 函数的导数与微分分别反映了由自变量的微小变化所引起的函数变化的相对快慢程度（变化率）与绝对变化大小（线性近似）两方面的问题. 这两个概念有一定的区别也有很强的联系. 在计算上知道其中一个就能立即写出另一个. 所以我们往往以研究导数为主. 函数的常见形式有：显函数（包括分段函数、反函数）、隐函数、参数式函数以及积分变限函数（积分变限函数的导数将在第3章中讨论），虽然不同形式函数的求导方法有所不同，但最基本的法则仍是导数的四则运算法则与复合
- 评注 由此可知\|x\|，\|sin x\|， $\left| \ln(1 + x) \right|$ 等在 $x = 0$ 点不可导；但 $\mid x^{n} \mid (n > 1)\ ,\  \mid x\sin x \mid ,\  \mid x\ln(1 + x) \mid$ 等在x=0点可导，并且 $\mid x^{n} \mid$ 在 x=0 点具有 n - 1 阶导数.
- 令 $y0$ 并注意到 $\lim_{y \rightarrow 0}\frac{f(y)}{y} = f'(0) = 1$ 可得到
- 所以f( )x 在( , )-δ δ 内处处可导. 解上面微分方程并注意到 $f(0) = 0$ ，可得 $f(x) = \tan x$ 例 \${ \\bf 6 }\$ 设 f ( ) x 在点 $x_{0}$ 可导， $a_{n} < x_{0} < b_{n}$ 且 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}b_{n} = x_{0}$ . 证明：
- 解 方法 1 因为f( )x 在点 $x_{0}$ 可导，对 $\forall\varepsilon > 0$ $\exists\delta > 0$ ，当 $0 < \left| x - x_{0} \right| < \delta$ ，有
- 方法 2 记 $\lambda = f'(x_{0})$ ，即 $\lim_{n \rightarrow \infty}\frac{f(x_{0} + \Delta x) - f(x_{0})}{\Delta x} = \lambda$ ，则有
- 方法3 因为 $\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} = \frac{b_{n} - x_{0}}{b_{n} - a_{n}} \cdot \frac{f(b_{n}) - f(x_{0})}{b_{n} - x_{0}} - \frac{a_{n} - x_{0}}{b_{n} - a_{n}} \cdot \frac{f(a_{n}) - f(x_{0})}{a_{n} - x_{0}

## 典型例题一句话思路索引 (书名 | 章节)
- 例 1 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 内有定义，对任意的 x 均有 $f(x + 1) = 2f(x)$ ，且当 $0 \leq x \leq 1$ 时，$f(x) = x(1 - x^{2})$ — 当 $- 1 \leq x < 0$ 时，有 $0 \leq x + 1 < 1$ ，所以 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例2 设f( )x 是连续可导函数，且 $f(x) = x + x\int_{0}^{1}f(t)dt + x^{2}\lim_{x0}\frac{f(x)}{x}$ ，求 $f(x)$ — 易知 $f(0) = 0$ ，则 $\lim_{x \rightarrow 0}\frac{f(x)}{x} = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = f'(0)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 3 设函数 f( )x 在 $x = a$ 处可导，试讨论 $\left| f(x) \right|$ 在x=a处不可导的充要条件 — 若 $f(a) \neq 0$ ，不妨设 $f(a) > 0$ ，由于 $f(x)$ 在 $x = a$ 处可导，从而必连续. 由连续函数的局部保号性知，存在 $x = a$ 的某邻域，在该邻域内有 $f(x) > 0$ ，从而 $\left| f(x) \right| = f(x)$ 在 $x = [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例4 已知f (x)是周期为5的连续函数，它在 $x = 0$ 的某邻域内满足关系式 — 由 $\lim_{x \rightarrow 0}\lbrack f(1 + \sin x) - 3f(1 - \sin x)\rbrack = \lim_{x \rightarrow 0}\lbrack 8x + \alpha(x)\rbrack$ ，得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 5 设f( )x 在( , )-δ δ 上有定义，对任何 $x,y, \in ( - \delta,\delta)$ 恒有 $f(x + y) = \frac{f(x) + f(y)}{1 - f(x)f(y)}$ 又 f( )x 在点 x = 0 处可导，且 $f'(0) = 1$ ，求证f( )x 在( , )-δ δ 内处处可导，并求函数的表达式 — f( )x 在( , )-δ δ 内处处可导，并求函数的表达式. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 7 设 $a_{1},a_{2},\cdots,a_{n}$ 为常数，且 \$\| \\sum \_ { k = 1 } — 明： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例8 设函数 f 具有一阶连续导数， $f^{''}(0)$ 存在，且 $f'(0) = 0,f(0) = 0,g(x) = \left\{ \frac{f(x)}{x},\quad x \neq 0, \right — 明 $g(x)$ 具有一阶连续导数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 9 设 $\varphi(x) = \left\{ \begin{matrix} — 2 arctan 0(0) lim 0x x -′ = = ， ( )x′ = 1 2 arctanx㊣\| r² 2 0, x ≠x0x→ x0, \|㊣ 0.x = [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]

---
*字符数: 11659 | 切片: puheping_vol1_ch003_p1*