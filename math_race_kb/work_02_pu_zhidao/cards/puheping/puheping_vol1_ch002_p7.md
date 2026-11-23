# 卡片: puheping_vol1_ch002_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第1章 函数、极限、连续
卷/分册: vol1 | 片段: _p7
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
f(x) = (Ax + B)(x - 2a)(x - 4a) \\
\lim_{x \rightarrow 2a}\frac{f(x)}{x - 2a} = \lim_{x \rightarrow 2a}(Ax + B)(x - 4a) = (2aA + B)( - 2a) = 1 \\
\lim_{x \rightarrow 4a}\frac{f(x)}{x - 4a} = \lim_{x \rightarrow 4a}(Ax + B)(x - 2a) = (4aA + B)(2a) = 1
\end{matrix}
$$
- $\lim_{x \rightarrow 3a}\frac{f(x)}{x - 3a} = \lim_{x \rightarrow 3a}\frac{\frac{1}{2a^{2}}(x - 3a)(x - 2a)(x - 4a)}{x - 3a} = - \frac{1}{2}$
- $e^{x}f\left( x_{0} \right) \leq e^{x}f(x) \Rightarrow e^{x_{0} - x}f\left( x_{0} \right) \leq f(x)$
- $$
\begin{matrix}
e^{- f(x_{0})} \leq e^{- f(x)} \Rightarrow \frac{1}{e^{f(x_{0})}} \leq \frac{1}{e^{f(x)}} \Rightarrow f(x_{0}) \geq f(x) \\
e^{x_{0} - x}f(x_{0}) \leq f(x) \leq f(x_{0})
\end{matrix}
$$
- $$
f(x) = \left\{ \begin{matrix}
\frac{x(2x + \pi)}{2\cos x},x \leq 0 \\
\sin\frac{1}{x^{2} - 1},x > 0
\end{matrix}. \right.\
$$
- $f\left( \frac{x + y}{2} \right) \leq \frac{1}{2}\lbrack f(x) + f(y)\rbrack,$
- $$
\left\{ \begin{matrix}
A^{-} \leq \frac{1}{2}f(x_{0}) + \frac{1}{2}A^{-} \\
A^{+} \leq \frac{1}{2}f(x_{0}) + \frac{1}{2}A^{+}
\end{matrix} \Rightarrow \left\{ \begin{matrix}
A^{-} \leq f(x_{0}) \\
A^{+} \leq f(x_{0})
\end{matrix} \right.\  \right.\
$$
- $f\left( x_{0} \right) \leq \frac{1}{2}\left( A^{-} + A^{+} \right)$
- $m \leq f(x) \leq M$
- $$
\begin{matrix}
pm \leq pf(c) \leq pM,\quad qm \leq qf(d) \leq qM \\
 \Rightarrow (p + q)m \leq pf(c) + qf(d) \leq (p + q)M \\
 \Rightarrow m \leq \frac{pf(c) + qf(d)}{p + q} \leq M
\end{matrix}
$$
- $f(\xi) = \frac{pf(c) + qf(d)}{p + q}\quad\text{即}\quad pf(c) + qf(d) = (p + q)f(\xi).$
- $$
\begin{matrix}
F(c) = (p + q)f(c) - pf(c) - qf(d) = q\lbrack f(c) - f(d)\rbrack \\
F(d) = (p + q)f(d) - pf(c) - qf(d) = p\lbrack f(d) - f(c)\rbrack
\end{matrix}
$$
- $F(c)F(d) = - pq\lbrack f(c) - f(d)\rbrack^{2} < 0,$
- $F(\xi) = 0\text{即}pf(c) + qf(d) = (p + q)f(\xi).$
- $m \leq \varphi\left( \frac{i}{n} \right) \leq M,(i = 0,1,\ldots,n - 1)$
- $$
\begin{aligned}
\varphi(x_{n}) & = \frac{1}{n}\sum_{i = 0}^{n - 1}\varphi\left( \frac{i}{n} \right) = \varphi(0) + \varphi\left( \frac{1}{n} \right) + \ldots + \varphi\left( \frac{n - 1}{n} \right) \\
 & = f(0) - f\left( \frac{1}{n} \right) + f\left( \frac{1}{n} \right) - f\left( \frac{2}{n} \right) + \ldots + f\left( \frac{n - 1}{n} \right) - f(1) \\
 & = f(0) - f(1) = 0 \\
 & f(x_{n}) = f\left( x_{n} + \frac{1}{n} \right).
\end{aligned}
$$
- $f(0) > f\left( \frac{1}{n} \right) > f\left( \frac{2}{n} \right) > \ldots > f(1),$
- $f\left( y_{0} \right) = \frac{1}{2}\left| f\left( x_{0} \right) \right| = \frac{1}{2}f\left( x_{0} \right) < f\left( x_{0} \right)$
- $\lim_{x \rightarrow + \infty}f(x) = \lim_{x \rightarrow + \infty}x^{n}\left( 1 + \frac{\varphi(x)}{x^{n}} \right) = + \infty,\quad\lim_{x \rightarrow - \infty}f(x) = \lim_{x \rightarrow - \infty}x^{n}\left( 1 + \frac{\varphi(x)}{x^{n}} \right) = - \infty$
- $\lim_{x \rightarrow \infty}f(x) = \lim_{x \rightarrow \infty}x^{n}\left( 1 + \frac{\varphi(x)}{x^{n}} \right) = + \infty$

## 二级结论与解题套路
- 评注 题设的不等式是函数在区间 $(a,b)$ 内凸的条件. 由此可得：设 $f(x)$ 是区间I上的凸（凹）函数，若 $f(x)$ 在该区间内任一点都存在左、右极限，则函数在区间I上必连续.
- 评注 一般情况，若 $f(x) \in C(a,b)$ ，且 $\lim_{xa^{+}}f(x)\ ,\lim_{xb^{-}}f(x)$ 均存在，则f (x)在区间 $(a,b)$ 内一定有界，其中( , )a b 可以为无穷区间 $( - \infty, + \infty)$
- 证明 方法1 因为f x a b( ) \[ , \] , 在 上连续 则 ( ) \[ , \]f x a b M m在 上有最大值 、最小值 ，即有
- 由介值定理知：在 内至少存在一个 \[ , \] a b ξ ，使得
- 方法 2 令 $\cdot F(x) = (p + q)f(x) - pf(c) - qf(d)$
- 由零点定理知：至少存在一个 $\xi \in (c,d) \subset (a,b)$ ，使得
- 评注 类似可证明，若 $f(x) \in C(a,b)$ ，对 $\forall x_{i} \in (a,b)$ ，以及 $\forall\lambda_{i} \in (0,1)(i = 1,\cdots,n)$ ，且 $\cdot \sum_{i = 1}^{n}\lambda_{i} = 1$ 则至少存在一点 $\xi \in (a,b)$ ，使 $f(\xi) = \sum_{i = 1}^{n}\lambda_{i}f(x_
- 证明 方法 1 令 $\varphi(x) = f(x) - f\left( x + \frac{1}{n} \right)$ ，由 $f(x) \in C\lbrack 0,1\rbrack.$ ，知 $\varphi(x) \in C\left\lbrack 0,1 - \frac{1}{n} \right\rbrack$ ， 所以φ( ) x 存在最大值（设为M）与最小值（设为m）. 则有
- 方法2（反证法） 若对 $\forall x \in (0,1)$ ，均有 $f(x) > f\left( x + \frac{1}{n} \right)$ •
- 证明 方法1 因为 $f(x) \in C\lbrack a,b\rbrack$ ，所以 $\exists x_{0} \in \lbrack a,b\rbrack$ , 使 $f(x_{0}) = \min_{a \leq x \leq b}\{ f(x)\}$
- 这是矛盾的. 由于 $f(x_{0}) < 0,f(y_{0}) = \frac{1}{2}|f(x_{0})| > 0.$ , 由介值定理，在 $\therefore x_{0}{\mathit{Ξ}}y_{0}$ 之间 使 ∃ξ $f(\xi) = 0$
- 方法 2 由 $f(y) = \frac{1}{2}|f(x)|$ ， 对 $\mathbb{F}a,\exists x_{1} \in \lbrack a,b\rbrack.$ ，使 $f(x_{1}) = \frac{\left| f(a) \right|}{2}$
- 分析 由所给条件知：当 $\cos nx = - 1$ 时，方程左边的函数值为负（当 $\cos nx = 1$ 时，则为正），而$\cos nx$ 是以 $\frac{2\pi}{n}$ 为周期的函数，区间(0,2π)包含了cosnx的n个周期区间，故结论成立.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 3 ( ) (0,1) ,f x设 在 有定义 且 $\mathit{e}^{x}\mathbf{f}(x)$ 与 $e^{- f(x)}$ (0,1)在 上都是单调增函数， — 明 $\mathbb{J}f(x) \notin (0,1)$ 上连续.分析 只要考虑f( )x 在(0,1)中的任意点 $x_{0}$ 处连续，为此只要考虑f( )x 在任意点 $x_{0} \in (0,1)$ 同时具有左连续和右连续即可. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例4 讨论下面函数的连续性，若有间断点指出，则其类型 — 函数在x = 1 以及 $- k\pi - \frac{\pi}{2}\left( k \in \mathbf{N} \right)(k = 1,2,\ \cdots)$ 处都没定义，所以这些点都是间断点. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例5 设f a b在( , )内每一点处的左右极限都存在，又 $\forall x,y \in (a,b)$ ，有 — 明： $f \notin (a,b)$ 内连续. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 6 设 $f \in C\lbrack a, + \infty)$ ，并且 $\lim_{x \rightarrow + \infty}f(x)$ 存在， — 明 f 在 $\lbrack a, + \infty)$ 上有界. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 7 设函数 在 上连续，且 ( ) \[ , \]f x a b $a < c < d < b$ ， — 明：在 内至少存在一个a b( , ) $\xi,$ ，使得 $pf(c) +$ $qf(d) = (p + q)f(\xi)$ . 其中 $\lbrack p,q\rbrack$ .为任意正常数 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 8 ( ) \[0,1\]设 在 上连续，f x $f(0) = f(1)$ — 明：对于任意正整数 ，必存在n $x_{n} \in (0,1)$ )使 $f(x_{n}) =$ $f\left( x_{n} + \frac{1}{n} \right)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 9 设 $f \in C\lbrack a,b\rbrack$ , 且 $\forall x \in \lbrack a,b\rbrack,\exists y \in \lbrack a,b\rbrack,$ ，使 $f(y) = \frac{1}{2}|f(x)|$ ， — 明： $\exists\xi \in \lbrack a,b\rbrack$ , 使 $f(\xi) = 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 10 设 $\varphi \in C( - \infty, + \infty)$ ，并且 $\lim_{x \rightarrow \infty}\frac{\varphi(x)}{x^{n}} = 0,$ ， — 明： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例11  — 明：若 $a_{n} > \left| a_{n - 1} \right| + \left| a_{n - 2} \right| + \cdots + \left| a_{1} \right| + \left| a_{0} \right|$ ，则方程： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例12 设函数 $f(x) \in C\lbrack a,b\rbrack,g(x)$ 在 $\lbrack a,b\rbrack$ \]可积且不变号 — 明至少存在一点, $\xi \in \lbrack a,b\rbrack$ 使 , [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]

---
*字符数: 11747 | 切片: puheping_vol1_ch002_p7*