# 卡片: puheping_vol2_ch002_p10
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p10
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $- \sum_{n = 0}^{\infty}2x^{n}\cos(n + 1)\alpha = \frac{- 2\cos\alpha + 2x}{1 - 2x\cos\alpha + x^{2}} = f'(x),(|x| < 1)$
- $f(x) = - \sum_{n = 1}^{\infty}\frac{2\cos n\alpha}{n}x^{n},(|x| < 1)$
- $$
\begin{matrix}
f'(x) = \frac{- 2\cos\alpha + 2x}{1 - 2x\cos\alpha + x^{2}} = \frac{2x - \left( e^{i\alpha} + e^{- i\alpha} \right)}{1 - \left( e^{i\alpha} + e^{- i\alpha} \right)x + x^{2}} = \frac{(x - e^{i\alpha}) + (x - e^{- i\alpha})}{(x - e^{i\alpha})(x - e^{- i\alpha})} \\
 = \frac{1}{x - e^{i\alpha}} + \frac{1}{x - e^{- i\alpha}} = - e^{- i\alpha}\frac{1}{1 - xe^{- i\alpha}} - e^{i\alpha}\frac{1}{1 - xe^{i\alpha}} \\
 = - e^{- i\alpha}\sum_{n = 0}^{\infty}e^{- in\alpha}x^{n} - e^{i\alpha}\sum_{n = 0}^{\infty}e^{in\alpha}x^{n}(|x| < 1) \\
 = - \sum_{n = 0}^{\infty}\lbrack e^{- i(n + 1)\alpha} + e^{i(n + 1)\alpha}\rbrack x^{n} = - \sum_{n = 0}^{\infty}2x^{n}\cos(n + 1)\alpha
\end{matrix}
$$
- $c_{0}a_{k} + c_{1}a_{k - 1} + \ldots + c_{n}a_{k - n} = 0$
- $\sum_{k = 0}^{\infty}a_{k}x^{k} = \frac{b_{0} + b_{1}x + \cdots + b_{m}x^{m}}{c_{0} + c_{1}x + \cdots + c_{n}x^{n}} \Leftrightarrow \left( c_{0} + c_{1}x + \ldots + c_{n}x^{n} \right)\sum_{k = 0}^{\infty}a_{k}x^{k} = b_{0} + b_{1}x + \ldots + b_{m}x^{m}$
- $(a_{0} + a_{1}x + a_{2}x^{2} + \ldots + a_{k}x^{k} + \ldots)(c_{0} + c_{1}x + \ldots + c_{n}x^{n}) = b_{0} + b_{1}x + \ldots + b_{m}x^{m}$
- $b_{k} = 0 = c_{0}a_{k} + c_{1}a_{k - 1} + \ldots + c_{n}a_{k - n}$
- $g(x) = \left( c_{0} + c_{1}x + \ldots + c_{n}x^{n} \right)\left( \sum_{k = 0}^{\infty}a_{k}x^{k} \right) = \sum_{k = 0}^{\infty}b_{k}x^{k}$
- $b_{k} = c_{0}a_{k} + c_{1}a_{k - 1} + \ldots + c_{n}a_{k - n} + c_{n + 1}a_{k - n - 1} + \ldots + c_{k}a_{0} = c_{0}a_{k} + c_{1}a_{k - 1} + \ldots + c_{n}a_{k - n} = 0$
- $e^{\sin x} = 1 + \sin x + \frac{1}{2!}\sin^{2}x + \ldots + \frac{1}{n!}\sin^{n}x + \ldots$
- $\int_{0}^{2\pi}\sin^{2n}xdx = 4\int_{0}^{\frac{\pi}{2}}\sin^{2n}xdx = \frac{4(2n - 1)!!}{(2n)!!} \cdot \frac{\pi}{2},(n = 1,2,\ldots)$
- $$
\begin{matrix}
\int_{0}^{2\pi}e^{\sin x}dx = 2\pi + \sum_{n = 1}^{\infty}\frac{1}{(2n)!}\int_{0}^{2\pi}\sin^{2n}xdx = 2\pi\left\lbrack 1 + \sum_{n = 1}^{\infty}\frac{(2n - 1)!!}{(2n)!(2n)!!} \right\rbrack \\
 = 2\pi\left\lbrack 1 + \sum_{n = 1}^{\infty}\frac{\frac{1}{4^{n}}}{(n!)^{2}} \right\rbrack
\end{matrix}
$$
- $\frac{5\pi}{2} = 2\pi\left( 1 + \frac{1}{4} \right) < \int_{0}^{2\pi}e^{\sin x}dx < 2\pi\left\lbrack 1 + \sum_{n = 1}^{\infty}\frac{1}{n!} \right\rbrack = 2\pi e^{\frac{1}{4}}$
- $e^{t} = 1 + t + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} + \frac{e^{\theta t}}{(n + 1)!}t^{n + 1}$
- $\int_{0}^{2\pi}e^{\sin x}dx > \int_{0}^{2\pi}\left( 1 + \sin x + \frac{1}{2!}\sin^{2}x + \frac{1}{3!}\sin^{3}x \right)dx = \frac{5\pi}{2}$
- $e^{\sin x} \leq 1 + \sin x + \frac{1}{2!}\sin^{2}x + \ldots + \frac{1}{(2m)!}\sin^{2m}x + \frac{e}{(2m + 1)!}$
- $$
\begin{aligned}
\int_{0}^{2\pi}e^{\sin x}dx & \leq 2\pi + \sum_{k = 1}^{m}\frac{1}{(2k)!}\int_{0}^{2\pi}\sin^{2k}xdx + \frac{e}{(2m + 1)!} \cdot 2\pi \\
 & = 2\pi + \sum_{k = 1}^{m}\frac{(2k - 1)!!}{(2k)!(2k)!!} \cdot 2\pi + \frac{e}{(2m + 1)!} \cdot 2\pi \\
 & \int_{0}^{2\pi}e^{\sin x}dx \leq 2\pi\left\lbrack 1 + \sum_{k = 1}^{\infty}\frac{(2k - 1)!!}{(2k)!(2k)!!} \right\rbrack < 2\pi e^{\frac{1}{4}} \\
 & \frac{5\pi}{2} < \int_{0}^{2\pi}e^{\sin x}dx < 2\pi e^{\frac{1}{4}}
\end{aligned}
$$
- $S\left( - \frac{1}{2} \right) = S\left( \frac{1}{2} \right) = \frac{1}{2}\left\lbrack f\left( \frac{1}{2} - 0 \right) + f\left( \frac{1}{2} + 0 \right) \right\rbrack = \frac{1}{2}\left( \frac{1}{2} + 1 \right) = \frac{3}{4}$
- $$
S(x) = S( - x) = \left\{ \begin{matrix}
 - x, & 0 \leq - x < \frac{1}{2} \\
\frac{3}{4}, & - x = \frac{1}{2} \\
2 - 2( - x), & \frac{1}{2} < - x \leq 1
\end{matrix} = \left\{ \begin{matrix}
2 + 2x, & - 1 \leq x < - \frac{1}{2} \\
\frac{3}{4}, & x = - \frac{1}{2} \\
 - x, & - \frac{1}{2} < x \leq 0.
\end{matrix} \right.\  \right.\
$$
- $$
\begin{matrix}
S(x) = S(x + 2) = 2 + 2(x + 2) = 6 + 2x,\quad\left( x \neq - \frac{5}{2} \right) \\
S\left( - \frac{5}{2} \right) = S\left( - \frac{1}{2} \right) = \frac{3}{4}
\end{matrix}
$$

## 二级结论与解题套路
- 方法2 利用欧拉公式 $\cos\alpha = \frac{1}{2}(e^{i\alpha} + e^{- i\alpha})$ ，有
- 评注（1）在方法 1 中，刚开始时，并不知道 $f'(x)$ 是否可展开为幂级数，我们先形式上设出级数，并用待定系数法求得 $a_{n}$ ，只有证明了 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 收敛，并求得收敛区间之后，上述运算才是合理的，并证明了该幂级数就是 $f'(x)$ 的展开式.
- 证明 方法1 由泰勒展开式
- 注意当 $n$ 为奇数时， $\int_{0}^{2\pi}\sin^{n}xdx = 0,$ 而
- 方法 2 （避免用一致收敛性和逐项积分）
- 对两边积分，并注意 $\int_{0}^{2\pi}\sin^{k}xdx = 0$ （ $k$ 为奇数）得
- 狄利克雷收敛定理是傅氏级数部分的基本定理，它揭示了怎样的函数能展开为傅氏级数，以及傅氏级数和函数收敛情况。学习这部分内容，应掌握任意周期（特别以 $2\pi$ 为周期）函数的傅氏展开，以及定义在有限区间上函数的傅氏展开与正、余弦级数展开。
- 分析 只需根据狄利克雷收敛定理写出和函数 $S(x)$ 的表达式.
- 解 $f(x)$ 在 $\lbrack - 1,1\rbrack$ 上分段单调，除 $x = \pm \frac{1}{2}$ 外均连续，且 $f( - 1) = f(1)$ 。由狄利克雷收敛定理，当 $x \in \lbrack - 1,1\rbrack$ 且 $x \neq \pm \frac{1}{2}$ 时， $S(x) = f(x)$ ，且 $S(x)$ 是偶函数。
- 评注 求和函数在不同区间的表达式时，要充分利用函数的奇偶性与周期性.
- 可按（1），（2）中的方法直接展开，也可利用（1），（2）的结果由如下方法写出展开式：记作奇延拓后的函数为 $f_{1}(x)$ ，作偶延拓后的函数为 $f_{2}(x)$ ，则作零延拓后的函数

## 典型例题一句话思路索引 (书名 | 章节)
- 例16 8 — 明：当且仅当存在常数 $c_{0},c_{1},\cdots,c_{n}$ ，使对于所有大于某个 N 的 k，都有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例24 ，8 — 明：当且仅当存在常数 $c_{0},c_{1},\cdots,c_{n}$ ，使对于所有大于某个 N 的 k，都有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例37 ） — 明：当且仅当存在常数 $c_{0},c_{1},\cdots,c_{n}$ ，使对于所有大于某个 N 的 k，都有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 31  — 明：当且仅当存在常数 $c_{0},c_{1},\cdots,c_{n}$ ，使对于所有大于某个 N 的 k，都有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例32 求证： $\frac{5\pi}{2} < \int_{0}^{2\pi}e^{\sin x}dx < 2\pi e^{\frac{1}{4}} — $\frac{5\pi}{2} < \int_{0}^{2\pi}e^{\sin x}dx < 2\pi e^{\frac{1}{4}}.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例33 设 $f(x) = \left\{ \begin{matrix} — $f(x)$ 在 $\lbrack - 1,1\rbrack$ 上分段单调，除 $x = \pm \frac{1}{2}$ 外均连续，且 $f( - 1) = f(1)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 34 将 $f(x) = \left\{ \begin{aligned} — $f(x)$ 经题设条件下的三种延拓后均为连续函数，其傅氏级数均处处收敛于 $f(x)$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例35  — 明：当 $0 \leq x \leq \pi$ 时， $\sum_{n = 1}^{\infty}\frac{\cos nx}{n^{2}} = \frac{x^{2}}{4} - \frac{\pi x}{2} + \frac{\pi^{2}}{6}$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例36 设 $f(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上可积， $f(x) \sim \frac{a_{0}}{2} + \sum_{n = 1}^{\infty}a_{n}\cos nx + b_{n}\sin nx$ ，求证 — （1）若 $f(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上有连续导数，则 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}b_{n} = 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11745 | 切片: puheping_vol2_ch002_p10*