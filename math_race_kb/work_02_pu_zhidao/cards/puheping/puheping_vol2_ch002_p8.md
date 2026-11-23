# 卡片: puheping_vol2_ch002_p8
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p8
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $a_{n + 2} + \frac{1}{2}( - 1)^{n + 2} = 3\left\lbrack a_{n + 1} + \frac{1}{2}( - 1)^{n + 1} \right\rbrack$
- $a_{n} = - \frac{1}{2}( - 1)^{n} + \frac{1}{2} \times 3^{n - 1}$
- $\sum_{n = 1}^{\infty}a_{n}x^{n} = - \frac{1}{2}\sum_{n = 1}^{\infty}( - x)^{n} + \frac{1}{6}\sum_{n = 1}^{\infty}(3x)^{n} = - \frac{1}{2} \cdot \frac{- x}{1 + x} + \frac{1}{6} \cdot \frac{3x}{1 - 3x} = \frac{x(1 - x)}{(1 + x)(1 - 3x)}$
- $\left| b_{n + 1} - 3 \right| = \frac{\left| b_{n} - 3 \right|}{b_{n}} \leq \frac{1}{2}\left| b_{n} - 3 \right| \leq \ldots \leq \left( \frac{1}{2} \right)^{n - 1}\left| b_{2} - 3 \right|$
- $$
\begin{matrix}
S(x) = \sum_{n = 1}^{\infty}a_{n}x^{n} = x + x^{2} + 2\sum_{n = 3}^{\infty}a_{n - 1}x^{n} + 3\sum_{n = 3}^{\infty}a_{n - 2}x^{n} = x + x^{2} + 2x\sum_{n = 2}^{\infty}a_{n}x^{n} + 3x^{2}\sum_{n = 1}^{\infty}a_{n}x^{n} \\
 = x + x^{2} + 2x(S(x) - x) + 3x^{2}S(x)
\end{matrix}
$$
- $S_{n} = S_{n - 1} + (n - 1)S_{n - 2}$
- $\lim_{n \rightarrow \infty}\frac{S_{n}}{(n + 1)S_{n - 1}} = \lim_{n \rightarrow \infty}\left( \frac{1}{n + 1} + \frac{(n - 1)S_{n - 2}}{(n + 1)S_{n - 1}} \right) = 0$
- $\lim_{n \rightarrow \infty}\frac{a_{n + 1}}{a_{n}} = \lim_{n \rightarrow \infty}\frac{S_{n + 1}}{(n + 1)!} \cdot \frac{n!}{S_{n}} = \lim_{n \rightarrow \infty}\frac{S_{n + 1}}{(n + 1)S_{n}} = 0$
- $$
\begin{matrix}
F'(x) = \sum_{n = 1}^{\infty}S_{n}\frac{x^{n - 1}}{(n - 1)!} = \sum_{n = 1}^{\infty}\left( S_{n - 1}\frac{x^{n - 1}}{(n - 1)!} + (n - 1)S_{n - 2}\frac{x^{n - 1}}{(n - 1)!} \right) \\
 = \sum_{n = 0}^{\infty}S_{n}\frac{x^{n}}{n!} + \sum_{n = 2}^{\infty}S_{n - 2}\frac{x^{n - 1}}{(n - 2)!} = F(x) + xF(x)
\end{matrix}
$$
- $z(2) = e^{- 1}\sum_{n = 0}^{\infty}\frac{n^{2}x^{n}}{n!}|_{x = 1} = e^{- 1}x\left( x\left( e^{x} \right)' \right)'|_{x = 1} = e^{- 1}x(x + 1)e^{x}|_{x = 1} = 2.$
- $$
\begin{matrix}
z(k) = \sum_{n = 0}^{\infty}\frac{n^{k}}{n!}e^{- 1} = \sum_{n = 1}^{\infty}\frac{(n - 1)^{k}}{(n - 1)!}e^{- 1} = \sum_{n = 1}^{\infty}\frac{\sum_{i = 0}^{k}C_{k}^{i}n^{i}( - 1)^{k - i}}{(n - 1)!}e^{- 1} \\
 = \sum_{i = 0}^{k}( - 1)^{k - i}C_{k}^{i}\sum_{n = 1}^{\infty}\frac{n^{i}}{(n - 1)!}e^{- 1} = \sum_{i = 0}^{k}( - 1)^{k - i}C_{k}^{i}\sum_{n = 1}^{\infty}\frac{n^{i + 1}}{n!}e^{- 1} \\
 = \sum_{i = 0}^{k}( - 1)^{k - i}C_{k}^{i}z(i + 1) = \sum_{i = 0}^{k - 1}( - 1)^{k - i}C_{k}^{i}z(i + 1) + z(k + 1) \\
 \Rightarrow z(k + 1) = (1 + k)z(k) - \sum_{i = 0}^{k - 2}( - 1)^{k - i}C_{k}^{i}z(i + 1),\quad(k = 0,1,2,\ldots)
\end{matrix}
$$
- $S(y) = \sum_{n = 1}^{\infty}{\int_{0}^{y}t^{2n - 2}}dt = \int_{0}^{y}\left( \sum_{n = 1}^{\infty}t^{2n - 2} \right)dt = \int_{0}^{y}\frac{1}{1 - t^{2}}dt = \frac{1}{2}\ln\frac{1 + y}{1 - y},(|y| < 1).$
- $\frac{\sqrt{2}}{2} - \frac{1}{15} < F\left( \frac{\pi}{2} \right) < \frac{\sqrt{2}}{2}$
- $F(x) = \int_{0}^{x}f(t)dt = \sum_{n = 1}^{\infty}\frac{\sin nx}{n\sqrt{n^{3} + n}},F\left( \frac{\pi}{2} \right) = \sum_{k = 1}^{\infty}\frac{( - 1)^{k - 1}}{(2k - 1)\sqrt{(2k - 1)^{3} + (2k - 1)}}$
- $\frac{1}{\sqrt{2}} > F\left( \frac{\pi}{2} \right) > \frac{1}{\sqrt{2}} - \frac{1}{3\sqrt{30}} > \frac{\sqrt{2}}{2} - \frac{1}{15}$
- $e^{x} > \frac{1}{n!}x^{n} \Rightarrow x^{n}e^{- x} < n! \Rightarrow a_{n}x^{n}e^{- x} < a_{n}n!$
- $\int_{0}^{A}{\sum_{n = 0}^{\infty}a_{n}}x^{n}e^{- x}dx = \sum_{n = 0}^{\infty}{\int_{0}^{A}a_{n}}x^{n}e^{- x}dx$
- $\int_{0}^{+ \infty}{\sum_{n = 0}^{\infty}a_{n}}x^{n}e^{- x}dx = \sum_{n = 0}^{\infty}a_{n}\int_{0}^{+ \infty}x^{n}e^{- x}dx$
- $$
\begin{matrix}
e^{x} = 1 + x + \frac{x^{2}}{2!} + \ldots + \frac{x^{n}}{n!} + \ldots = \sum_{n = 0}^{\infty}\frac{x^{n}}{n!},x \in ( - \infty, + \infty) \\
\sin x = x - \frac{x^{2}}{3!} + \ldots + ( - 1)^{n}\frac{x^{2n + 1}}{(2n + 1)!} + \ldots = \sum_{n = 0}^{\infty}( - 1)^{n}\frac{x^{2n + 1}}{(2n + 1)!},x \in ( - \infty, + \infty) \\
\cos x = 1 - \frac{x^{2}}{2!} + \frac{x^{4}}{4!} - \ldots + ( - 1)^{n}\frac{x^{2n}}{(2n)!} + \ldots = \sum_{n = 0}^{\infty}( - 1)^{n}\frac{x^{2n}}{(2n)!},x \in ( - \infty, + \infty) \\
\ln(1 + x) = x - \frac{x^{2}}{2} + \frac{x^{3}}{3} - \ldots + ( - 1)^{n}\frac{x^{n + 1}}{n + 1} + \ldots = \sum_{n = 0}^{\infty}( - 1)^{n}\frac{x^{n + 1}}{n + 1},x \in ( - 1,1\rbrack \\
(1 + x)^{a} = 1 + ax + \frac{a(a - 1)}{2!}x^{2} + \ldots + \frac{a(a - 1)\cdots(a - n + 1)}{n!}x^{n} + \ldots,x \in ( - 1,1\rbrack.
\end{matrix}
$$
- $\frac{1}{1 - x} = \sum_{n = 0}^{\infty}x^{n},\quad\frac{1}{(1 - x)^{3}} = \frac{1}{2}\left( \frac{1}{1 - x} \right)^{''} = \sum_{n = 0}^{\infty}\frac{(n + 1)(n + 2)}{2}x^{n},$

## 二级结论与解题套路
- 解 方法 1 把 $a_{n + 2} = 2a_{n + 1} + 3a_{n}$ 化为 $a_{n + 2} - 3a_{n + 1} = - 1(a_{n + 1} - 3a_{n})$ ，则 $(a_{n + 2} - 3a_{n + 1})$ 是以-2为首项，-1为公比的等比数列，所以 $a_{n + 2} - 3a_{n + 1} = - 2( - 1)^{n}$ 。此时又可化为
- 方法2 记 $b_{n} = \frac{a_{n + 1}}{a_{n}}$ ，由于 $a_{n + 2} = 2a_{n + 1} + 3a_{n}$ ，则 $b_{n + 1} = 2 + \frac{3}{b_{n}}$ ，且 $b_{n} \geq 2(n \geq 2)$ ，则
- 分析 若能求得 $S_{n}$ 的表达式或递推公式，级数的和函数才便于找到方法计算.
- 解 由于对称矩阵 $(a_{ij})_{n \times n}$ 的元素为非负整数，且有 $\sum_{i = 1}^{n}a_{ij} = 1(j = 1,2,\cdots,n)$ ，所以矩阵每行每列只有一个元素为1，其余元素全为0。我们称该类矩阵为"对称置换矩阵"。下面讨论 $S_{n}$ 的递推关系式：设 $(a_{ij})_{n \times n}$ 中的 $a_{1k} = 1$ 。若k=1，则有 $S_{n - 1}$ 个方
- 评注 由上面两例可看出，若幂级数 $f(x) = \sum_{n = 0}^{\infty}a_{n}x^{n}$ 的系数 $a_{n}$ 满足某个递推关系式（又叫差分方程），则 $f(x)$ 必满足某个代数方程或微分方程。通常可利用这个方程来计算 $f(x)$ 的表达式。
- (2) 方法 1 找规律
- 分析 要求得 $F(x)$ 的表达式需对 $f(x)$ 积分，这需要验证 $f(x)$ 对应级数的一致收敛性. $F\left( \frac{\pi}{2} \right)$ 的表达式是一个交错级数，可用莱布尼茨收敛定理做估计.
- 由交错级数的莱布尼茨收敛定理知
- 评注 （1）函数项级数一致收敛的 M 判别法（Weierstrass 准则）:
- (2) 一致收敛级数的分析性质:
- （3）由于幂级数在其收敛域内的任一闭子区间上均一致收敛（称为内闭一致收敛），所以（2）中的三条性质对幂级数都成立.
- 评注 这里用了 $\Gamma$ 函数: $\Gamma(\alpha) = \int_{0}^{+ \infty}x^{\alpha - 1}e^{- x}\, dx(\alpha > 0)$ .
- 函数展开为幂级数的常用方法有 "直接法" 与 "间接法"。由于 "直接法" 需计算函数的任意阶导数，并判断其泰勒公式余项在对应区间内是否趋于零，所以作直接展开是较困难的。更多的情况是作间接展开，以下是几个常用的麦克劳林展开式：

## 典型例题一句话思路索引 (书名 | 章节)
- 例 16 定义 $S_{0}$ 为 1 — 由于对称矩阵 $(a_{ij})_{n \times n}$ 的元素为非负整数，且有 $\sum_{i = 1}^{n}a_{ij} = 1(j = 1,2,\cdots,n)$ ，所以矩阵每行每列只有一个元素为1，其余元素全为0 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例17 设函数 $z(k) = \sum_{n = 0}^{\infty}\frac{n^{k}}{n!}e^{- 1}$ — 当 $k$ 取正整数时， $z(k)$ 也为正整数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例18 设 $x > 2$ ， — 明 $\ln(x + 2) = 2\ln(1 + x) - 2\ln(x - 1) + 2\ln(x - 2) + 2\sum_{n = 1}^{\infty}\frac{1}{2n - 1}\left( \frac{2}{x^{3} - 3x} \right)^{2n - 1}$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例19 设 $f(x) = \sum_{n = 1}^{\infty}\frac{\cos nx}{\sqrt{n^{3} + n}}$ ， $F(x)$ 是 $f(x)$ 的一个原函数， $F(0) = 0$ ， — 明： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例20 设 $f(x) = \sum_{n = 0}^{\infty}a_{n}x^{n}(|x| < \infty,a_{n} > 0)$ ， $\sum_{n = 0}^{\infty}a_{n}n!$ 收敛 — 明 $\int_{0}^{+ \infty}e^{- x}f(x)\, dx = \sum_{n = 0}^{\infty}a_{n}n!$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例21 求级数 $\left( \sum_{n = 1}^{\infty}x^{n} \right)^{3}$ 中 $x^{20}$ 的系数 — $\left( \sum_{n = 1}^{\infty}x^{n} \right)^{3} = \left( \frac{x}{1 - x} \right)^{3} = \left( \frac{1}{1 - x} \right)^{3}x^{3},\quad|x| < 1.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例22 求函数 $f(x) = \frac{x}{x^{2} - 5x + 4}$ 在 $x = 5$ 处的幂级数 — ，即分式拆分为部分分式再展开. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11239 | 切片: puheping_vol2_ch002_p8*