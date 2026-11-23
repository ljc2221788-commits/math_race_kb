# 卡片: puheping_vol2_ch002_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p7
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\left| a_{n}^{2}r_{1}^{n} \right| = \left| \frac{a_{n}}{n}r^{n} \right|\left| a_{n} \right|n\left| \frac{r_{1}}{r} \right|^{n} \leq \left| \frac{a_{n}}{n}r^{n} \right|,$
- $S'(x) = \sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}x^{2n - 1}}{2n - 1},\quad S^{''}(x) = \sum_{n = 1}^{\infty}( - 1)^{n - 1}x^{2n - 2} = \frac{1}{1 + x^{2}},$
- $S'(x) = \int_{0}^{x}S^{''}(t)dt = \int_{0}^{x}\frac{1}{1 + t^{2}}dt = \arctan x,\quad S(x) = \int_{0}^{x}\arctan tdt = x\arctan x - \frac{1}{2}\ln\left( 1 + x^{2} \right)$
- $\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}x^{2n + 1}}{n(2n - 1)} = 2xS(x) = 2x\left\lbrack x\arctan x - \frac{1}{2}\ln\left( 1 + x^{2} \right) \right\rbrack$
- $y = \sum_{n = 1}^{\infty}\frac{nt^{n - 1}}{2^{n}} = \left( \sum_{n = 1}^{\infty}\left( \frac{t}{2} \right)^{n} \right)_{t}' = \left( \frac{t/2}{1 - t/2} \right)_{t}' = \frac{2}{(2 - t)^{2}}( - 2 < t < 2) \Rightarrow \dot{y} = \frac{4}{(2 - t)^{3}}$
- $|f(x)| = \frac{|\cos 2x|}{|F(x)|} = \frac{|\cos^{2}x - \sin^{2}x|}{|\cos x + \sin x|} = |\cos x - \sin x|$
- $\int_{0}^{\pi}|f(x)|dx = \int_{0}^{\frac{\pi}{4}}(\cos x - \sin x)dx + \int_{\frac{\pi}{4}}^{\pi}(\sin x - \cos x)dx = 2\sqrt{2}$
- $a_{n} = \int_{0}^{n\pi}|f(x)|dx = n\int_{0}^{\pi}|f(x)|dx = 2n\sqrt{2}$
- $S(x) = \sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n} = \sqrt{2}\sum_{n = 2}^{\infty}\left( \frac{1}{n - 1} + \frac{1}{n + 1} \right)x^{n} = \sqrt{2}\left( x\sum_{n = 1}^{\infty}\frac{x^{n}}{n} + \frac{1}{x}\sum_{n = 3}^{\infty}\frac{x^{n}}{n} \right)$
- $S(x) = \sqrt{2}\left\lbrack - x\ln(1 - x) + \frac{1}{x}\left( - \ln(1 - x) - x - \frac{x^{2}}{2} \right) \right\rbrack = - \sqrt{2}\left( \frac{1 + x^{2}}{x}\ln(1 - x) + 1 + \frac{x}{2} \right)$
- $$
S(x) = \left\{ \begin{matrix}
 - \sqrt{2}\left( \frac{1 + x^{2}}{x}\ln(1 - x) + 1 + \frac{x}{2} \right), & - 1 \leq x < 1 \\
0, & x = 0
\end{matrix}. \right.\
$$
- $S'(x) = \frac{1}{2^{3}}\sum_{n = 3}^{\infty}x^{n - 3} - \frac{1}{2}\sum_{n = 3}^{\infty}x^{n - 1} = \frac{1}{2^{3}} \cdot \frac{1}{1 - x} - \frac{1}{2} \cdot \frac{x^{2}}{1 - x} = \frac{3}{2^{3}} \cdot \frac{1}{1 - x} + \frac{1}{2}(1 + x),(|x| < 1)$
- $$
\begin{matrix}
S(x) = \frac{3}{2^{3}}\int_{0}^{x}\frac{dt}{1 - t} + \frac{1}{2}\int_{0}^{x}(1 + t)dt = - \frac{3}{2^{3}}\ln(1 - x) + \frac{1}{2}\left( x + \frac{1}{2}x^{2} \right) \\
\sum_{n = 3}^{\infty}\frac{1}{(n - 2)n2^{n}} = S\left( \frac{1}{2} \right) = \frac{5}{16} - \frac{3}{8}\ln 2
\end{matrix}
$$
- $$
\begin{aligned}
p\pi - q\pi^{3} & = \left( \pi + \frac{\pi^{5}}{5!} + \frac{\pi^{9}}{9!} + \frac{\pi^{13}}{13!} + \ldots \right) - \left( \frac{\pi^{3}}{3!} + \frac{\pi^{7}}{7!} + \frac{\pi^{11}}{11!} + \frac{\pi^{15}}{15!} + \ldots \right) \\
 & = \pi - \frac{\pi^{3}}{3!} + \frac{\pi^{5}}{5!} - \frac{\pi^{7}}{7!} + \frac{\pi^{9}}{9!} - \frac{\pi^{11}}{11!} + \frac{\pi^{13}}{13!} - \frac{\pi^{15}}{15!} + \ldots = \sin\pi = 0
\end{aligned}
$$
- $0 < a_{n} = 1 + \frac{1}{2} + \ldots + \frac{1}{n} < 1 + \int_{1}^{n}\frac{1}{x}dx = 1 + \ln n < \sqrt{n},$
- $$
\begin{matrix}
S^{''}(x) = \sum_{n = 1}^{\infty}a_{n}x^{n} = \sum_{n = 1}^{\infty}\left( \frac{x}{1} \cdot x^{n - 1} + \frac{x^{2}}{2} \cdot x^{n - 2} + \ldots + \frac{x^{n}}{n} \cdot 1 \right) = \left( \sum_{n = 1}^{\infty}\frac{x^{n}}{n} \right) \cdot \left( \sum_{n = 0}^{\infty}x^{n} \right) \\
 = \int_{0}^{x}\left( \sum_{n = 1}^{\infty}x^{n - 1} \right)dx \cdot \frac{1}{1 - x} = \frac{1}{1 - x}\int_{0}^{x}\frac{1}{1 - x}dx = - \frac{\ln(1 - x)}{1 - x},(|x| < 1)
\end{matrix}
$$
- $$
\begin{matrix}
S'(x) = - \int_{0}^{x}\frac{\ln(1 - t)}{1 - t}dt = \frac{1}{2}\lbrack\ln(1 - x)\rbrack^{2} \\
S(x) = \frac{1}{2}\int_{0}^{x}\lbrack\ln(1 - t)\rbrack^{2}dt = - \frac{1}{2}(1 - x)\lbrack\ln(1 - x)\rbrack^{2} + (1 - x)\ln(1 - x) + x \\
\text{原级数} = S(1 - 0) = 1
\end{matrix}
$$
- $$
\begin{matrix}
S_{n} = \sum_{k = 1}^{n}\frac{1 + \frac{1}{2} + \cdots + \frac{1}{k}}{(k + 1)(k + 2)} = \sum_{k = 1}^{n}\frac{a_{k}}{(k + 1)(k + 2)} = \sum_{k = 1}^{n}\left( \frac{a_{k}}{k + 1} - \frac{a_{k}}{k + 2} \right) \\
 = \left( \frac{a_{1}}{2} - \frac{a_{1}}{3} \right) + \left( \frac{a_{2}}{3} - \frac{a_{2}}{4} \right) + \ldots + \left( \frac{a_{n - 1}}{n} - \frac{a_{n - 1}}{n + 1} \right) + \left( \frac{a_{n}}{n + 1} - \frac{a_{n}}{n + 2} \right) \\
 = \frac{1}{2}a_{1} + \frac{1}{3}(a_{2} - a_{1}) + \frac{1}{4}(a_{3} - a_{2}) + \ldots + \frac{1}{n + 1}(a_{n} - a_{n - 1}) - \frac{1}{n + 2}a_{n} \\
 = \left( \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \ldots + \frac{1}{n \cdot (n - 1)} \right) - \frac{1}{n + 2}a_{n} = 1 - \frac{1}{n} - \frac{1}{n + 2}a_{n}
\end{matrix}
$$
- $\left( \sum_{n = 1}^{\infty}a_{n} \right)\left( \sum_{n = 1}^{\infty}b_{n} \right) = \sum_{n = 1}^{\infty}\left( a_{1}b_{n} + a_{2}b_{n - 1} + \ldots + a_{n}b_{1} \right)$
- $y'(x) = \frac{x^{2}}{2!} + \frac{x^{5}}{5!} + \frac{x^{8}}{8!} + \ldots + \frac{x^{3n - 1}}{(3n - 1)!} + \ldots,\quad y^{''}(x) = x + \frac{x^{4}}{4!} + \frac{x^{7}}{7!} + \ldots + \frac{x^{3n - 2}}{(3n - 2)!} + \ldots$

## 二级结论与解题套路
- 分析 这是幂级数缺项的情况（无偶次幂项），不能直接用收敛半径的计算公式，可用正项级数的比值判别法讨论其绝对收敛性，再确定收敛域；和函数可采用逐项求导与逐项积分的方法来计算.
- 评注 （1）若幂级数有缺项，最好用正项级数的比值法或根值法讨论其绝对收敛性来确定收敛区间.
- （2）用逐项求导或逐项积分的方法求幂级数的和函数时，可不必先确定其收敛区间，只要逐项求导或逐项积分后的幂级数（通常是几何级数）的收敛区间易求得，就可知道原级数的收敛区间（因为它们有相同的收敛区间）。例如该题中 $S''(x) = \sum_{n = 1}^{\infty}( - 1)^{n - 1}x^{2n - 2}$ 就是一个几何级数，其收敛区间为 $( - 1,1)$ ，只需确定在 $x = \pm 1$ 处原级数的敛散性，就可确
- 分析 比较常见的方法是构造适当的幂级数，将所求级数的值作为幂级数和函数的值来计算. 构造幂级数的方式可能不止一种，要以和函数容易计算为佳.
- 积分，并注意 $S(0) = 0$ 得
- 评注 几个常见函数的泰勒展开式可参见本节"2. 函数的幂级数展开".
- 方法1 记 $a_{n} = 1 + \frac{1}{2} + \ldots + \frac{1}{n},u_{n} = \frac{a_{n}}{(n + 1)(n + 2)}$ ，则
- 方法2 因为 $n$ 充分大时
- 方法1 令 $S(x) = \sum_{n = 1}^{\infty}\frac{a_{n}}{(n + 1)(n + 2)}x^{n + 2}$ ，显然级数在 $|x| \leq 1$ 时收敛。且有
- 方法2 对任意自然数 $n \geq 2$ ，级数的部分和
- 评注 上面的（\*）式应用了两绝对收敛级数乘积的柯西法则：
- 评注（1）对 $y(x)$ 求 3 阶导数可得微分方程 $y'''(x) = y(x)$ ，对应的初值条件为 $y(0) = 1,\quad y'(0) = 0,$ $y''(0) = 0$ ，读者可验证该初值问题的解与上面的求解结果是一致的；
- 分析 由 $a_{n}$ 所满足的递推式求出 $a_{n}$ 的表达式，再求级数的收敛半径与和函数；另一种方法是直接求极限 $\lim_{n \rightarrow \infty}\frac{a_{n + 1}}{a_{n}}$ 来得到收敛半径，由 $a_{n}$ 的递推式来建立和函数所满足的方程.

## 典型例题一句话思路索引 (书名 | 章节)
- 例8 求幂级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}x^{2n + 1}}{n(2n - 1)}$ 的收敛域与和函数 — 由于 $\lim_{n \rightarrow \infty}\left| \frac{u_{n + 1}(x)}{u_{n}(x)} \right| = \lim_{n \rightarrow \infty}\left| \frac{\frac{( - 1)^{n}x^{2n + 3}}{(n + [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 9 设 $y = f(x)$ 由方程组 $\left\{ \begin{aligned} — $\dot{x} = \sum_{n = 1}^{\infty}(t - 1)^{n - 1} = \frac{1}{1 - (t - 1)} = \frac{1}{2 - t}\quad(0 < t < 2)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 10 设函数 $F(x)$ 是函数 $f(x)$ 的一个原函数，且 $F(0) = 1,\quad F(x)f(x) = \cos 2x,\quad a_{n} = \int_{0}^{n\pi}|f(x)|$ $dx,(n = 1,2,\cdots)$ ，求幂级数 $\sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n}$ 的收敛域与和函数 — $F'(x) = f(x),F(x)F'(x) = \cos 2x,\int F(x)F'(x)dx = \int\cos 2xdx,F^{2}(x) = \sin 2x + C$ ，由 $F(0) = 1$ 知 $C = 1$ ， $F(x) = \sqrt{1 + \sin 2x} = |\co [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例11 求级数 $\sum_{n = 3}^{\infty}\frac{1}{(n - 2)n2^{n}}$ 的和 — $\sum_{n = 3}^{\infty}\frac{1}{(n - 2)n2^{n}} = \sum_{n = 3}^{\infty}\left( \frac{1}{n - 2} - \frac{1}{n} \right)\frac{1}{2^{n + 1}} = \frac{1}{2^{3}} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 12 求 $\frac{1 + \frac{\pi^{4}}{5!} + \frac{\pi^{8}}{9!} + \frac{\pi^{12}}{13!} + \cdots}{\frac{1}{3!} + \frac{\pi^{4}}{7!} + \frac{\pi^{8}}{11!} + \frac{\pi^{12}}{15!} + \cdots}$ 之值 — 易判定其分子、分母所对应的级数均收敛，设 p,q 分别是分子与分母的和，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 13 求证级数 $\sum_{n = 1}^{\infty}\frac{1 + \frac{1}{2} + \cdots + \frac{1}{n}}{(n + 1)(n + 2)}$ 收敛，并求其和 — 级数 $\sum_{n = 1}^{\infty}\frac{1 + \frac{1}{2} + \cdots + \frac{1}{n}}{(n + 1)(n + 2)}$ 收敛，并求其和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 24 知 $1 + \frac{1}{2} + \cdots + \frac{1}{n}$ 与 $\ln n$ 是同阶无穷大，所以级数的收敛性由比较审敛法容易判定；级数的和可借助于幂级数的和函数来计算，也可利用其通项分母的特点作分式的拆分，化简部分和求极限 — （1）证明级数收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例24 ） — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 14 求级数 $1 + \frac{x^{3}}{3!} + \frac{x^{6}}{6!} + \frac{x^{9}}{9!} + \cdots + \frac{x^{3n}}{(3n)!} + \cdots$ 的和函数 — 方程可得和函数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例15 设 $a_{1} = 1,a_{2} = 1,a_{n + 2} = 2a_{n + 1} + 3a_{n},n \geq 1$ ，求 $\sum_{n = 1}^{\infty}a_{n}x^{n}$ 的收敛半径及和函数 — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11765 | 切片: puheping_vol2_ch002_p7*