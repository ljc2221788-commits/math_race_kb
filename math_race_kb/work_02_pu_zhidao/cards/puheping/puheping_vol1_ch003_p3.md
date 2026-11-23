# 卡片: puheping_vol1_ch003_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 2 章 一元函数微分学
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId45.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
P(1) & = u(1)v^{(n)}(1) + nu'(1)v^{(n - 1)}(1) + \ldots + u^{(n)}(1)v(1) \\
 & = 0 + 0 + \ldots + 0 + ( - 1)^{n}n!m^{n} = ( - 1)^{n}n!m^{n}
\end{aligned}
$$
- $\sum_{k = 0}^{n}C_{n}^{k}\left( 1 + x^{2} \right)^{(k)}\left( y' \right)^{(n - k)} = \left( 1 + x^{2} \right) \cdot y^{(n + 1)} + 2nxy^{(n)} + n(n - 1)y^{(n - 1)} = 0$
- $y^{(n + 1)}(0) = - n(n - 1)y^{(n - 1)}(0).$
- $$
y^{(n)}(0)\left\{ \begin{matrix}
0, & n\text{为偶数} \\
( - 1)^{\frac{n - 1}{2}}(n - 1)!, & n\text{为奇数}
\end{matrix} \right.\
$$
- $y = \sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2n + 1}x^{2n + 1},(|x| < 1).$
- $y(x) = \sum_{n = 0}^{\infty}\frac{y^{(n)}(0)}{n!}x^{n}$
- $$
y^{(n)}(0) = \left\{ \begin{matrix}
0, & n\text{为偶数} \\
( - 1)^{\frac{n - 1}{2}}(n - 1)!, & n\text{为奇数}
\end{matrix}. \right.\
$$
- $$
\begin{aligned}
y^{''} & = - 2\cos y\sin y \cdot y' = - \sin(2y)\cos^{2}y = \cos^{2}y\sin 2\left( y + \frac{\pi}{2} \right) \\
y^{'''} & = \left\lbrack - 2\cos y\sin y\sin 2\left( y + \frac{\pi}{2} \right) + 2\cos^{2}y\cos 2\left( y + \frac{\pi}{2} \right) \right\rbrack \cdot y' \\
 & = 2\cos^{3}y\cos\left\lbrack y + 2\left( y + \frac{\pi}{2} \right) \right\rbrack = 2\cos^{3}y\sin 3\left( y + \frac{\pi}{2} \right) \\
y^{(4)} & = 6\cos^{4}y\cos\left\lbrack y + 3\left( y + \frac{\pi}{2} \right) \right\rbrack = 3!\cos^{4}y\sin 4\left( y + \frac{\pi}{2} \right) \\
y^{(n)} & = (n - 1)!\cos^{n}y\sin n\left( y + \frac{\pi}{2} \right)
\end{aligned}
$$
- $$
\begin{aligned}
y^{(k + 1)} & = (y^{(k)})' = (k - 1)!\left\lbrack - k\cos^{k - 1}y\sin y\sin k\left( y + \frac{\pi}{2} \right) + k\cos^{k}y\cos k\left( y + \frac{\pi}{2} \right) \right\rbrack y' \\
 & = k!\cos^{k + 1}y\cos\left\lbrack y + k\left( y + \frac{\pi}{2} \right) \right\rbrack = k!\cos^{k + 1}y\sin\left\lbrack (k + 1)\left( y + \frac{\pi}{2} \right) \right\rbrack
\end{aligned}
$$
- $\frac{p(x)}{x^{3} - x} = q(x) + \frac{r(x)}{x^{3} - x}$
- $\frac{d^{2014}}{dx^{2014}}\left( \frac{p(x)}{x^{3} - x} \right) = \frac{d^{2014}}{dx^{2014}}\left( \frac{r(x)}{x^{3} - x} \right),$
- $\frac{r(x)}{x^{3} - x} = \frac{A}{x - 1} + \frac{B}{x} + \frac{C}{x + 1}$
- $$
\begin{aligned}
\frac{d^{2014}}{dx^{2014}}\left( \frac{r(x)}{x^{3} - x} \right) & = 2014!\left( \frac{A}{(x - 1)^{2015}} + \frac{B}{x^{2015}} + \frac{C}{(x + 1)^{2015}} \right) \\
 & = 2014!\frac{Ax^{2015}(x + 1)^{2015} + B(x - 1)^{2015}(x + 1)^{2015} + C(x - 1)^{2015}x^{2015}}{(x^{3} - x)^{2015}}
\end{aligned}
$$
- $(A + B + C)x^{4030} + 2015(A - C)x^{4029} + 2015(1007A - B + 1007C)x^{4028} + \ldots$
- $A + B + C = 0,A - C = 0,1007A - B + 1007C = 0$
- $$
f(x) = \left\{ \begin{matrix}
\frac{1}{x}(1 - \cos ax),x < 0 \\
0,x = 0 \\
\frac{1}{x}\ln(b + x^{2}),x > 0
\end{matrix} \right.\
$$
- $$
f(x) = \left\{ \begin{matrix}
\varphi(x), & x \leq 0 \\
a(x - x_{0})^{2} + b(x - x_{0}) + c, & x = 0
\end{matrix} \right.\ .
$$
- $f(x) = f\left( x_{0} \right) + f'\left( x_{0} \right)\left( x - x_{0} \right) + \frac{f^{''}\left( x_{0} \right)}{2!}\left( x - x_{0} \right)^{2} + \ldots + \frac{f^{(n)}\left( x_{0} \right)}{n!}\left( x - x_{0} \right)^{n} + R_{n}(x)$
- $(b - \xi)^{a}f'(\xi) - a(b - \xi)^{a - 1}f(\xi) = 0,f(\xi) = \frac{b - \xi}{a}f'(\xi).$
- $f(x) = P'(x)Q(x) + P(x)Q'(x),\text{则}F(x) = P(x)Q(x);$

## 二级结论与解题套路
- 评注 求两个函数乘积的n阶导数时，若其中一个函数的各阶导数中仅有少数几项不为零，而其余各项均为零（如次数不高的多项式），则选用莱布尼茨公式计算较为简便.
- 分析 逐次求导难以找到n阶导数的规律. 由于 $y' = \frac{1}{1 + x^{2}}$ ，即 $(1 + x^{2})y' = 1$ ，故想到用莱布尼茨公式.解 方法1 因为 $y' = \frac{1}{1 + x^{2}}$ ，所以 $(1 + x^{2})y' = 1$
- 方法2 因为 $y' = \frac{1}{1 + x^{2}} = \sum_{n = 0}^{\infty}( - 1)^{n}x^{2n},\ (|x| < 1)$
- 方法 3 $y' = \frac{1}{1 + x^{2}} = \frac{1}{1 + \tan^{2}y} = \cos^{2}y$
- 下面用归纳法证明以上结论：
- 当 $n = 1$ 时结论成立；
- 如果 $n = k$ 时结论成立，
- 评注 当一个函数在指定点的泰勒展开式比较容易得到时，选用其泰勒级数计算n阶导数是最为简便的. 上面的方法3虽然比较麻烦，但它为我们提供了更为一般的结论和方法.
- 评注 （1）题解中用到了n阶导数公式： $\left( \frac{1}{x - a} \right)^{(n)} = \frac{( - 1)^{n}n!}{(x - a)^{n + 1}}$
- （2）求有理函数高阶导数的一般方法为：如果有理函数是假分式，则用多项式除法将分式化为多项式与真分式的和，再将真分式拆分为分母为一次形式的部分分式（可能是复系数），并用（1）中的公式求高阶导数.
- ## 2.2 微分中值定理与导数的应用
- ## 1.微分中值定理
- 微分中值定理包括罗尔（Rolle）定理、拉格朗日（Lagrange）中值定理、柯西（Cauchy）中值定理和泰勒（Taylor）中值定理. 它们的共性是：函数满足一定条件时，在给定的开区间内至少存在一点（中值），使得函数在该点的导数具有某种性质
- 微分中值定理揭示了函数与其导函数之间的关系，是利用导数的局部性去研究函数在区间上整体性的主要工具. 一般来说，用导数来研究函数都常常需要借助中值定理，因此我们常说微分中值定理是导数应用的桥梁.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 18 设 \$y = x \$ ，求 $y^{(n)}(0)$ — 方法1 因为 $y' = \frac{1}{1 + x^{2}}$ ，所以 $(1 + x^{2})y' = 1$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 19 令 p x( ) 是一个次数小于 2014 的非零多项式，它与 $x^{3} - x$ 没有非常数的公共因子 — （一次因式），再将分式拆分为部分分式 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 1 设函数 $f(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ，其中 $a\ > \ 0$ ，且 $f(a) = 0$ — 明： $\exists\xi \in (a,b)$ ，使得$f(\xi) = \frac{b - \xi}{a}f'(\xi)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 2 设 $f(x)\overleftarrow{tE}\lbrack 0,1\rbrack$ 上二阶可导， $f(0) = f(1),f'(1) = 1$ ，求证： $\exists\xi \in (0,1)$ 使 $f^{''}(\xi) = 2$ — $\exists\xi \in (0,1)$ 使 $f^{''}(\xi) = 2$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 3 设 $f(x) \in C\lbrack 0,1\rbrack \cap D(0,1)$ ，且 $f(1) = k\int_{0}^{\frac{1}{k}}xe^{1 - x}f(x)dx(k > 1)$ ， — 明： $\exists\xi \in (0,1)$ ，使 $f'(\xi) =$ $\left( 1 - \frac{1}{\xi} \right)f(\xi)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]

---
*字符数: 11780 | 切片: puheping_vol1_ch003_p3*