# 卡片: puheping_vol2_ch002_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
a_{n} & = \int_{0}^{1}\lbrack 1 - x + x^{2} - \ldots + ( - 1)^{n - 1}x^{n - 1}\rbrack dx - \int_{0}^{1}\frac{dx}{1 + x} \\
 & = \int_{0}^{1}\frac{1 + ( - 1)^{n - 1}x^{n}}{1 + x}dx - \int_{0}^{1}\frac{dx}{1 + x} = \int_{0}^{1}\frac{( - 1)^{n - 1}x^{n}}{1 + x}dx
\end{aligned}
$$
- $$
\begin{matrix}
S_{n} = \sum_{k = 1}^{n}a_{k} = \sum_{k = 1}^{n}{\int_{0}^{1}\frac{( - 1)^{k - 1}x^{k}}{1 + x}}dx = \int_{0}^{1}\frac{1}{1 + x}\sum_{k = 1}^{n}( - 1)^{k - 1}x^{k}dx \\
 = \int_{0}^{1}\frac{x + ( - 1)^{n + 1}x^{n + 1}}{(1 + x)^{2}}dx = \left( \ln 2 - \frac{1}{2} \right) + \int_{0}^{1}\frac{( - 1)^{n + 1}x^{n + 1}}{(1 + x)^{2}}dx, \\
\left| S_{n} - \left( \ln 2 - \frac{1}{2} \right) \right| \leq \int_{0}^{1}\frac{x^{n + 1}}{(1 + x)^{2}}dx \leq \int_{0}^{1}x^{n + 1}dx = \frac{1}{n + 2},
\end{matrix}
$$
- $y\csc y - 1 = \frac{y}{y - \frac{y^{3}}{3!} + o(y^{3})} - 1 = \left( 1 - \frac{y^{2}}{6} + o(y^{2}) \right)^{- 1} - 1 \sim \frac{y^{2}}{6} + o(y^{2}),(y \rightarrow 0)$
- $\frac{1}{n}\csc\frac{1}{n} - 1 \sim \frac{1}{6n^{2}} + o\left( \frac{1}{n^{2}} \right),(n \rightarrow \infty)$
- $\lim_{n \rightarrow \infty}\frac{\left( \frac{1}{n}\csc\frac{1}{n} - 1 \right)^{x}}{\left( \frac{1}{n^{2}} \right)^{x}} = \lim_{n \rightarrow \infty}\left( \frac{1}{6} + o(1) \right)^{x} = \frac{1}{6^{x}} \neq 0$
- $$
\begin{matrix}
S_{n}(x) = \sum_{k = 1}^{n}\ln\left\lbrack \frac{\lbrack 1 + (k - 1)x\rbrack}{\lbrack 1 + 2(k - 1)x\rbrack}/\frac{(1 + kx)}{(1 + 2kx)} \right\rbrack = \sum_{k = 1}^{n}\left( \ln\frac{1 + (k - 1)x}{1 + 2(k - 1)x} - \ln\frac{1 + kx}{1 + 2kx} \right) \\
 = - \ln\frac{1 + nx}{1 + 2nx}
\end{matrix}
$$
- $\frac{1}{n\ln\left( n^{3} + n \right)} \geq \frac{1}{n\ln\left( 2n^{3} \right)} = \frac{1}{n(\ln 2 + 3\ln n)}$
- $\sum_{n = 1}^{\infty}\frac{3 + 2( - 1)^{n}}{3^{n}}(x + 1)^{n} = \sum_{n = 1}^{\infty}\frac{3}{3^{n}}(x + 1)^{n} + \sum_{n = 1}^{\infty}\frac{2( - 1)^{n}}{3^{n}}(x + 1)^{n}$
- $\rho = \lim_{n \rightarrow \infty}\sqrt[n]{\frac{3 + 2( - 1)^{n}}{3^{n}}} = \frac{1}{3},R = 3.$
- $R = \lim_{n \rightarrow \infty}\left( \frac{A_{n}}{A_{n + 1}} \right) = \lim_{n \rightarrow \infty}\left( \frac{A_{n + 1} - a_{n}}{A_{n + 1}} \right) = 1 - \lim_{n \rightarrow \infty}\frac{a_{n}}{A_{n + 1}} = 1$

## 二级结论与解题套路
- 25. 给定级数 $\sum_{n = 2}^{\infty}\ln\left( 1 + \frac{( - 1)^{n}}{n^{p}} \right),p > 0$ 。证明下列结论：
- 函数项级数的收敛域、和函数以及函数的幂级数（三角级数）展开是函数项级数的几个基本问题。而函数项级数的一致收敛性与分析性质（连续性、可积性、可导性）则是研究这些问题的重要手段，也是有别于数项级数的重要性态。学习中要充分利用这些性质来解决对应的问题。由于高等数学仅把这些性质作为一种工具而少有单独研究，所以本书也沿用这种做法。
- 函数项级数的敛散性与数项级数的敛散性没有本质的区别，数项级数的审敛法也完全适用于函数项级数。阿贝尔定理是幂级数收敛性的基本定理，由此我们知道了幂级数具有收敛半径与收敛区间。求函数项级数的和函数，除了常用的数项级数求和方法，更多的是利用函数项级数的分析性质（逐项积分、逐项求导）来解决。
- 评注 求一般的函数项级数（非幂级数）的收敛域时，通常是将函数的自变量相对固定，从而将它作为数项级数来讨论.
- 评注（1）对幂级数 $\sum_{n = 1}^{\infty}a_{n}x^{n}$ ，若 $a_{n}$ 是仅由 $n$ 的对数函数、幂函数构成的分式，则级数的收敛半径通常为 1.
- 评注 （1）幂级数作线性运算，其代数和的收敛域是各项收敛域的交集.
- (2) 该幂级数的收敛半径虽然不能由比值法确定, 却可以由根值法确定, 方法如下:

## 典型例题一句话思路索引 (书名 | 章节)
- 例 1 求函数项级数 $1 - \frac{1}{2^{x}} + \frac{1}{3} - \frac{1}{4^{x}} + \cdots + \frac{1}{2n - 1} - \frac{1}{(2n)^{x}} + \cdots$ 的收敛域 — 当 x=1 时，级数为 $1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots + \frac{1}{2n - 1} - \frac{1}{2n} + \cdots$ ，可知其收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 2 求函数项级数 $\sum_{n = 1}^{\infty}\left( \frac{1}{n}\csc\frac{1}{n} - 1 \right)^{x}$ 的收敛域 — 由于 $\csc y = \frac{1}{\sin y} = \frac{1}{y - \frac{y^{3}}{3!} + o(y^{3})}$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例3 求级数 $\sum_{n = 1}^{\infty}\ln\frac{\lbrack 1 + (n - 1)x\rbrack(1 + 2nx)}{(1 + nx)\lbrack 1 + 2(n - 1)x\rbrack}$ 的收敛域与和函数 — 记级数的部分和为 $S_{n}(x)$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例4 求级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{n\ln(n^{3} + n)}x^{n}$ 的收敛域 — 易知收敛半径为 1. 当 $x = 1$ 时，级数为 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{n\ln(n^{3} + n)}$ ，是收敛的交错级数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例5 求级数 $\sum_{n = 1}^{\infty}\frac{3 + 2( - 1)^{n}}{3^{n}}(x + 1)^{n}$ 的收敛区间 — 由于 $\left| \frac{a_{n}}{a_{n + 1}} \right| = \frac{3 + 2( - 1)^{n}}{3^{n}} \cdot \frac{3^{n + 1}}{3 + 2( - 1)^{n + 1}} = \frac{3\lbrack 3 + 2( - 1)^{n [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 6 设正项级数 $\sum_{n = 0}^{\infty}a_{n}$ 发散， $A_{n} = a_{0} + a_{1} + \cdots + a_{n}$ ，若 $\frac{a_{n}}{A_{n}} \rightarrow 0(n \rightarrow \infty)$ ，试求 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 的收敛半径 — 设 $r$ 与 $R$ 分别是级数 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 与 $\sum_{n = 0}^{\infty}A_{n}x^{n}$ 的收敛半径. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例7 设幂级数 $\sum_{n = 1}^{\infty}a_{n}^{2}x^{n}$ 的收敛域为 $\lbrack - 1,1\rbrack$ ，求证：（1）幂级数 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x^{n}$ 的收敛域也为 $\lbrack - 1,1\rbrack$ — （1）幂级数 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x^{n}$ 的收敛域也为 $\lbrack - 1,1\rbrack$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11789 | 切片: puheping_vol2_ch002_p6*