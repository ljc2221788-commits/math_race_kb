# 卡片: puheping_vol2_ch002_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\frac{1}{2^{p}} - \frac{1}{3^{p}} + \frac{1}{4^{p}} - \frac{1}{5^{p}} + \ldots + \frac{1}{(2n)^{p}} - \frac{1}{(2n + 1)^{p}} + \ldots$
- $S_{2n} > \left( \frac{1}{\sqrt{4}} - \frac{1}{\sqrt{2}} \right) + \left( \frac{1}{\sqrt{6}} - \frac{1}{\sqrt{4}} \right) + \ldots + \left( \frac{1}{\sqrt{2n + 2}} - \frac{1}{\sqrt{2n}} \right) = - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2n + 2}} > - \frac{1}{\sqrt{2}},$
- $$
\begin{aligned}
u_{n} & = \frac{( - 1)^{n}}{\sqrt{n + ( - 1)^{n}}} = \frac{( - 1)^{n}}{\sqrt{n}}\left( 1 + \frac{( - 1)^{n}}{n} \right)^{- \frac{1}{2}} = \frac{( - 1)^{n}}{\sqrt{n}}\left( 1 - \frac{( - 1)^{n}}{2n} + o\left( \frac{1}{n} \right) \right) \\
 & = \frac{( - 1)^{n}}{\sqrt{n}} - \frac{1}{2n\sqrt{n}} + o\left( \frac{1}{n\sqrt{n}} \right)
\end{aligned}
$$
- $$
\begin{aligned}
u_{k} - u_{k + 1} & = \sum_{j = 0}^{2k}\frac{1}{k^{2} + j} - \sum_{j = 0}^{2k + 2}\frac{1}{(k + 1)^{2} + j} \\
 & = \sum_{j = 0}^{2k}\left( \frac{1}{k^{2} + j} - \frac{1}{(k + 1)^{2} + j} \right) - \frac{1}{(k + 1)^{2} + 2k + 1} - \frac{1}{(k + 1)^{2} + 2k + 2} \\
 & = \sum_{j = 0}^{2k}\frac{2k + 1}{(k^{2} + j)(k^{2} + 2k + j + 1)} - \frac{1}{(k^{2} + 4k + 2)(k^{2} + 4k + 3)} \\
 & \geq \frac{(2k + 1)^{2}}{(k^{2} + 2k)(k^{2} + 4k + 1)} - \frac{1}{(k^{2} + 4k + 2)(k^{2} + 4k + 3)} > 0
\end{aligned}
$$
- $\sum_{n = 1}^{\infty}( - 1)^{n}f\left( \frac{1}{n} \right) = \sum_{n = 1}^{\infty}( - 1)^{n}\left\lbrack \frac{1}{4}\left( e^{1/n} - e^{- 1/n} \right) + \frac{1}{2}\sin\frac{1}{n} \right\rbrack$
- $\lim_{n \rightarrow \infty}\left\lbrack \left( \frac{1}{4}\left( e^{1/n} - e^{- 1/n} \right) + \frac{1}{2}\sin\frac{1}{n} \right)/\frac{1}{n} \right\rbrack = \lim_{n \rightarrow \infty}\frac{1}{4}e^{- 1/n}\left( e^{2/n} - 1 \right)n + \frac{1}{2} = \frac{1}{2} + \frac{1}{2} = 1$
- $\lim_{n \rightarrow \infty}\frac{\left| u_{n} \right|}{\frac{1}{n}} = = \lim_{n \rightarrow \infty}\frac{\left| f\left( \frac{1}{n} \right) - f(0) \right|}{\frac{1}{n}} = |f'(0)| = 1,$
- $y = e^{- \int - dx}\left( C + \int xe^{\int - dx}dx \right) = Ce^{x} - x - 1$
- $$
\begin{aligned}
y( - x) - 1 + x & = (2e^{- x} + x - 1) - 1 + x = 2(e^{- x} - 1 + x) \\
 & = 2\left\lbrack \left( 1 - x + \frac{e^{- \xi}}{2!}x^{2} \right) - 1 + x \right\rbrack = e^{- \xi}x^{2} > 0\quad(\text{其中}\xi \in (0,x))
\end{aligned}
$$
- $y\left( - \frac{1}{n} \right) > 1 - \frac{1}{n}(n = 1,2,\ldots).$
- $y(x) = 1 + x + 2x^{2} + o\left( x^{2} \right)$
- $a_{n} = ny\left( - \frac{1}{n} \right) - n + 1 = n\left( 1 - \frac{1}{n} + \frac{2}{n^{2}} + o\left( \frac{1}{n^{2}} \right) \right) - n + 1 = \frac{2}{n} + o\left( \frac{1}{n} \right) \sim \frac{2}{n}$
- $f'(x) = - \frac{y( - x) + xy'( - x) - 1}{x^{2}}$
- $\lim_{x \rightarrow 0}f'(x) = - \lim_{x \rightarrow 0}\frac{y( - x) + xy'( - x) - 1}{x^{2}} = \lim_{x \rightarrow 0}\frac{xy^{''}( - x)}{2x} = \frac{1}{2}y^{''}(0) = 1 > 0$
- $\frac{1}{p_{0}} - \frac{1}{p_{0}p_{1}} < \frac{\alpha}{\beta} < \frac{1}{p_{0}}$
- $\frac{1}{p_{0}} - \frac{1}{p_{0}p_{1}} - \frac{1}{p_{0} + 1} = \frac{p_{1} - p_{0} - 1}{p_{0}p_{1}(p_{0} + 1)} \geq 0$
- $\frac{1}{p_{0} + 1} < \frac{\alpha}{\beta} < \frac{1}{p_{0}}$
- $2\left| u_{n} \right| = \left| \int_{n\pi}^{(n + 1)\pi}\frac{\sin t}{\sqrt{t}}dt \right| > \left| \int_{n\pi}^{(n + 1)\pi}\frac{\sin t}{\sqrt{t + \pi}}dt \right| = \left| \int_{(n + 1)\pi}^{(n + 2)\pi}\frac{\sin t}{\sqrt{t}}dt \right| = 2\left| u_{n + 1} \right|$

## 二级结论与解题套路
- 评注 "方法 3" 用到了收敛级数的性质：收敛级数交换相邻两项的位置后的级数仍收敛，且和不变.
- 分析 这是交错级数. 通项趋于 0，但不单调，可考虑上例中的方法，也可以考虑其部分和的极限.
- 用与上例完全类似的三种方法都可证明该级数收敛（请读者自行完成）。下面再介绍两种解法：
- 方法 1 $S_{2n} = \left( \frac{1}{\sqrt{3}} - \frac{1}{\sqrt{2}} \right) + \left( \frac{1}{\sqrt{5}} - \frac{1}{\sqrt{4}} \right) + \cdots + \left( \frac{1}{\sqrt{2n + 1}} - \frac{1}{\sqrt{2n}} \right)$ ，括号中各项均小于 0，所以 $\{ S
- 方法2 由泰勒公式 $(1 + x)^{- \frac{1}{2}} = 1 - \frac{1}{2}x + o(x)$ ，得
- 评注 方法2中的级数为两个绝对收敛级数与一个条件收敛级数之和，因而是条件收敛的.
- 由于原级数的通项趋于0，由例29"评注（2）"可知，原级数 $\sum_{n = 1}^{\infty}( - 1)^{\lbrack\sqrt{n}\rbrack} \cdot \frac{1}{n}$ 收敛.
- 方法1 对上面（\*）式再求导得微分方程 $f''(x) - f(x) = - \sin x$ .
- 由莱布尼茨准则易判定级数 $\sum_{n = 1}^{\infty}( - 1)^{n}\left( e^{1/n} - e^{- 1/n} \right)$ 与 $\sum_{n = 1}^{\infty}( - 1)^{n}\sin\frac{1}{n}$ 都是收敛的，所以原级数条件收敛. 方法2 记 $u_{n} = ( - 1)^{n}f\left( \frac{1}{n} \right)$ ，则
- 评注 由 $f(0) = 0,f'(0) = 1$ ，利用泰勒公式就可写出 $f\left( \frac{1}{n} \right)$ 的局部表达式： $f\left( \frac{1}{n} \right) = \frac{1}{n} + o\left( \frac{1}{n} \right)$ . 级数 $\sum_{n = 1}^{\infty}( - 1)^{n}f\left( \frac{1}{n} \right)$ 的敛散性
- （2）方法1由（1）可知 $\sum_{n = 1}^{\infty}( - 1)^{n - 1}\left\lbrack ny\left( - \frac{1}{n} \right) - n + 1 \right\rbrack = \sum_{n = 1}^{\infty}( - 1)^{n - 1}n\left\lbrack y\left( - \frac{1}{n} \right) - 1 + \frac{1}{n} \right
- 方法 2 级数的敛散性也可由 $y(x)$ 的局部表达式而得到.
- 评注 借助于函数导数的符号来判断数列的单调性是很常用也很有效的方法.
- 因而 $\beta - \alpha p_{0} < \alpha$ 。注意到 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{p_{1}p_{2}\cdots p_{n}} = 1 - \frac{\alpha p_{0}}{\beta}$ ，而 $1 - \frac{\alpha p_{0}}{\beta} = \frac{\beta - \alpha p_{0}}{\beta} < \fra

## 典型例题一句话思路索引 (书名 | 章节)
- 例31 判断级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{\sqrt{n + ( - 1)^{n}}}$ 的敛散性，确定是绝对收敛还是条件收敛 — 先判断绝对收敛性: [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例32 判别级数 $\sum_{n = 1}^{\infty}( - 1)^{\lbrack\sqrt{n}\rbrack} \cdot \frac{1}{n}$ 的收敛性，其中 $\lbrack \cdot \rbrack$ 是取整函数 — 当取 $n = k^{2},k^{2} + 1,\cdots,k^{2} + 2k$ 时， $\lbrack\sqrt{n}\rbrack = k$ ，加括号得交错级数 $\sum_{k = 1}^{\infty}( - 1)^{k}\sum_{j = 0}^{2k}\frac{1}{k^{2} + [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例29 "评注（2）"可知，原级数 $\sum_{n = 1}^{\infty}( - 1)^{\lbrack\sqrt{n}\rbrack} \cdot \frac{1}{n}$ 收敛 — 出 $f(x)$ 的表达式，再判定级数的敛散性 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例33 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 上连续，且满足 $f(x) = \sin x + \int_{0}^{x}tf(x - t)\, dt$ — 出 $f(x)$ 的表达式，再判定级数的敛散性 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 34 已知函数 $y = y(x)$ 满足 $y' = x + y$ 及 $y(0) = 1$ — $y\left( - \frac{1}{n} \right) > 1 - \frac{1}{n}(n = 1,2,\cdots)$ ; [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 35  — 明：若 $\left\{ p_{n} \right\}$ 是一严格递增的自然数列，则 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{p_{0}p_{1}\cdots p_{n}}$ 是无理数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例36  — 明积分 $\int_{0}^{\infty}\sin(x^{2})dx$ 收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 37 令 $a_{n} = 1 - \frac{1}{2} + \frac{1}{3} - \cdots + \frac{( - 1)^{n - 1}}{n} - \ln 2$ ， — 明级数 $\sum_{n = 1}^{\infty}a_{n}$ 是收敛的，并求出它的和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11566 | 切片: puheping_vol2_ch002_p5*