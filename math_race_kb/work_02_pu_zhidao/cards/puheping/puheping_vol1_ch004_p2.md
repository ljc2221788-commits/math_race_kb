# 卡片: puheping_vol1_ch004_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p2
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $= \int\left\lbrack e^{x}d\left( \tan\frac{x}{2} \right) + \tan\frac{x}{2}de^{x} \right\rbrack = \int d\left( e^{x}\tan\frac{x}{2} \right) = e^{x}\tan\frac{x}{2} + C$
- $$
\begin{matrix}
 = I_{n - 2} - \frac{\cos x}{(n - 1)\sin^{n - 1}x} - \frac{1}{n - 1}I_{n - 2} = - \frac{\cos x}{(n - 1)\sin^{n - 1}x} + \frac{n - 2}{n - 1}I_{n - 2} \\
I_{5} = \int\frac{dx}{\sin^{5}x} = - \frac{\cos x}{4\sin^{4}x} + \frac{3}{4}I_{3} = - \frac{\cos x}{4\sin^{4}x} + \frac{3}{4} \cdot \left( - \frac{\cos x}{2\sin^{2}x} + \frac{1}{2}I_{1} \right) \\
 = - \frac{\cos x}{4\sin^{4}x} - \frac{3\cos x}{8\sin^{2}x} + \frac{3}{8}\ln\left| \tan\frac{x}{2} \right| + C
\end{matrix}
$$
- $$
\begin{aligned}
I_{n} & = - \int\frac{d\cot x}{\sin^{n - 2}x} = - \frac{\cot x}{\sin^{n - 2}x} - (n - 2)\int\frac{\cot x\cos x}{\sin^{n - 1}x}dx \\
 & = - \frac{\cos x}{\sin^{n - 1}x} - (n - 2)\int\frac{1 - \sin^{2}x}{\sin^{n}x}dx = - \frac{\cos x}{\sin^{n - 1}x} - (n - 2)(I_{n} - I_{n - 2})
\end{aligned}
$$
- $J_{n} = J_{n - 2} - \frac{1}{n - 1}(\sin^{n - 1}x\cos x + J_{n})$
- $\int f^{- 1}(x)dx = xf^{- 1}(x) - F\lbrack f^{- 1}(x)\rbrack + C.$
- $$
\begin{aligned}
\int f^{- 1}(x)dx & = \int ydf(y) = yf(y) - \int f(y)dy \\
 & = yf(y) - F(y) + C = xf^{- 1}(x) - F\lbrack f^{- 1}(x)\rbrack + C.
\end{aligned}
$$
- $\frac{1}{x^{3} + 1} = \frac{A}{x + 1} + \frac{Bx + C}{x^{2} - x + 1},$
- $$
\begin{aligned}
\text{原式} & = \int xdx + \int\frac{dx}{x^{3} + 1} = \frac{1}{2}x^{2} + \frac{1}{3}\int\left\lbrack \frac{1}{x + 1} - \frac{x - 2}{x^{2} - x + 1} \right\rbrack dx \\
 & = \frac{1}{2}x^{2} + \frac{1}{3}\int\frac{1}{x + 1}dx - \frac{1}{6}\int\frac{2x - 1}{x^{2} - x + 1}dx + \frac{1}{2}\int\frac{d\left( x - \frac{1}{2} \right)}{\left( x - \frac{1}{2} \right)^{2} + \frac{3}{4}} \\
 & = \frac{1}{2}x^{2} + \frac{1}{6}\ln\frac{(x + 1)^{2}}{x^{2} - x + 1} + \frac{1}{\sqrt{3}}\arctan\frac{2x - 1}{\sqrt{3}} + C
\end{aligned}
$$
- $x^{8} + x^{4} + 1 = (x^{4} + 1)^{2} - x^{4} = (x^{4} + x^{2} + 1)(x^{4} - x^{2} + 1)$
- $x^{4} + x^{2} + 1 = (x^{2} + 1)^{2} - x^{2} = (x^{2} + x + 1)(x^{2} - x + 1)$
- $x^{4} - x^{2} + 1 = (x^{2} + 1)^{2} - 3x^{2} = (x^{2} + \sqrt{3}x + 1)(x^{2} - \sqrt{3}x + 1)$
- $\frac{1}{x^{8} + x^{4} + 1} = \frac{1}{2}\left( \frac{x^{2} + 1}{x^{4} + x^{2} + 1} - \frac{x^{2} - 1}{x^{4} - x^{2} + 1} \right)$
- $= \frac{1}{4}\left( \frac{1}{x^{2} + x + 1} + \frac{1}{x^{2} - x + 1} \right) - \frac{1}{2}\left( \frac{- \frac{1}{\sqrt{3}}x - \frac{1}{2}}{x^{2} + \sqrt{3}x + 1} + \frac{\frac{1}{\sqrt{3}}x - \frac{1}{2}}{x^{2} - \sqrt{3}x + 1} \right)$
- $$
\begin{matrix}
\int\frac{dx}{x^{8} + x^{4} + 1} = \frac{1}{4}\int\frac{dx}{x^{2} + x + 1} + \frac{1}{4}\int\frac{dx}{x^{2} - x + 1} + \frac{1}{4\sqrt{3}}\int\frac{2x + \sqrt{3}}{x^{2} + \sqrt{3}x + 1}dx - \frac{1}{4\sqrt{3}}\int\frac{2x - \sqrt{3}}{x^{2} - \sqrt{3}x + 1}dx \\
 = \frac{1}{2\sqrt{3}}\left\lbrack \arctan\left( \frac{2x + 1}{\sqrt{3}} \right) + \arctan\left( \frac{2x - 1}{\sqrt{3}} \right) \right\rbrack + \frac{1}{4\sqrt{3}}\left\lbrack \ln(x^{2} + \sqrt{3}x + 1) - \ln(x^{2} - \sqrt{3}x + 1) \right\rbrack + C \\
 = \frac{1}{2\sqrt{3}}\arctan\left( \frac{\sqrt{3}x}{1 - x^{2}} \right) + \frac{1}{4\sqrt{3}}\ln\frac{x^{2} + \sqrt{3}x + 1}{x^{2} - \sqrt{3}x + 1} + C.
\end{matrix}
$$
- $a\sin x + b\cos x = A(c\sin x + d\cos x) + B(c\sin x + d\cos x)'$
- $\text{原式} = \int\frac{1 + \frac{2u}{1 + u^{2}}}{1 + \frac{2u}{1 + u^{2}} + \frac{1 - u^{2}}{1 + u^{2}}}\frac{2}{1 + u^{2}}du = \int\frac{u + 1}{1 + u^{2}}du$
- $= \arctan u + \frac{1}{2}\ln(1 + u^{2}) + C = \frac{x}{2} + \ln\left| \sec\frac{x}{2} \right| + C.$
- $$
\begin{aligned}
\text{原式} & = \int\frac{\left( \sin\frac{x}{2} + \cos\frac{x}{2} \right)^{2}}{2\sin\frac{x}{2}\cos\frac{x}{2} + 2\cos^{2}\frac{x}{2}}dx = \frac{1}{2}\int\frac{\left( 1 + \tan\frac{x}{2} \right)^{2}}{1 + \tan\frac{x}{2}}dx \\
 & = \frac{1}{2}\int\left( 1 + \tan\frac{x}{2} \right)dx = \frac{x}{2} + \ln\left| \sec\frac{x}{2} \right| + C.
\end{aligned}
$$
- $\int R(\sin x,\cos x)dx = \int R\left( \frac{2u}{1 + u^{2}},\frac{1 - u^{2}}{1 + u^{2}} \right)\frac{2}{1 + u^{2}}du.$
- $$
\begin{aligned}
 & \sin 10x = (\sin 10x - \sin 8x) + (\sin 8x - \sin 6x) + (\sin 6x - \sin 4x) + (\sin 4x - \sin 2x) + \sin 2x \\
 & \quad\quad = 2\sin x(\cos 9x + \cos 7x + \cos 5x + \cos 3x + \cos x) \\
\text{所以} & \quad\quad\text{原式} = 2\int(\cos 9x + \cos 7x + \cos 5x + \cos 3x + \cos x)dx \\
 & \quad\quad\quad\quad = 2\left( \frac{1}{9}\sin 9x + \frac{1}{7}\sin 7x + \frac{1}{5}\sin 5x + \frac{1}{3}\sin 3x + \sin x \right) + C. \\
\text{注} & \text{一般有:}\frac{\sin 2nx}{\sin x} = 2\sum_{k = 1}^{n}\cos(2k - 1)x,\frac{\sin(2n + 1)x}{\sin x} = 1 + \sum_{k = 1}^{n}\cos 2kx.
\end{aligned}
$$

## 二级结论与解题套路
- 方法3 原 $\begin{aligned}
- 解 方法1 原 $\begin{matrix}
- \end{matrix}$ 方法2 原 $\overrightarrow{\mathbb{x}} = \int\frac{e^{x}\left( 1 + 2\sin\frac{x}{2}\cos\frac{x}{2} \right)}{2\cos^{2}\frac{x}{2}}dx = \int\left( e^{x}\frac{1}{2\cos^{2}\frac{x}{2}} + e^{x}\tan\frac{x}{2} \right
- 评注 （1）凑微分的方式不同，分部积分的形式会有所差异. 若需多次使用分部积分法，每次应将同类函数凑到微分符号后.
- 评注 （1）类似可求得 $I_{n} = \int\frac{dx}{\left( a\sin x + b\cos x \right)^{n}}(n > 2)$ 的递推公式. 因为
- 评注 分部积分计算中应注意的几个问题：
- （2）在接连几次应用分部积分公式时，应注意前后几次所选的u 应为同类型函数；
- （3）注意利用在接连几次应用分部积分后所产生的循环（如例7）；
- （4）注意换元积分与分部积分的综合应用.
- 分析 若有理函数的积分不能通过凑微分或换元法来化简的，一般的求解方法是：
- 评注 若被积函数为 $\frac{hx + e}{ax^{2} + bx + c}$ 型，则将其分拆为 $\frac{2ax + b}{ax^{2} + bx + c}\frac{1}{ax^{2} + bx + c}$ 的线性组合. 前一式用凑微分法，后一式将分母配方再积分.
- 评注 若被积函数形为 $\frac{a\sin x + b\cos x}{c\sin x + d\cos x}$ ，可令
- 分析 可类似于上例的方法，将分子作拆分，再分项积分；也可作万能代换化为有理函数的积分；最简单的方法是作凑微分.
- 解 方法1 原 $\begin{aligned}

## 典型例题一句话思路索引 (书名 | 章节)
- 例 13 求 $\int\frac{e^{x}(1 + \sin x)}{1 + \cos x}dx — 方法1 原 $\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例14 求积分 $I_{n} = \int\frac{dx}{\sin^{n}x}(n > 2)$ 的递推公式，并计算 $I_{5} = \int\frac{dx}{\sin^{5}x}$ — 方法 1 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 15 设 $\int f(x)dx = F(x) + C,\ f(x)$ f x( )可微，且 的反函数 $f^{- 1}(x)$ 存在，求证 — $$\int f^{- 1}(x)dx = xf^{- 1}(x) - F\lbrack f^{- 1}(x)\rbrack + C.$$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例7 ） — 方法是： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例16 计算积分 $\int\frac{x^{4} + x + 1}{x^{3} + 1}dx$ — 方法是： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例17 计算积分 $\int\frac{dx}{x^{8} + x^{4} + 1}$ — ，拆分为部分分式积分. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例18 计算积分 $\int\frac{7\sin x + \cos x}{3\sin x + 4\cos x}dx$ — 因为 $7\sin x + \cos x = (3\sin x + 4\cos x) - (3\sin x + 4\cos x)'$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 19 $\int\frac{1 + \sin x}{1 + \sin x + \cos x}dx$ — 方法1 原 $\begin{aligned} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例20 计算积分 $\int\frac{\sin 10x}{\sin x}dx$ — 将分子增项，再利用和差化积公式，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 21 设 $f(x) = \lim_{n \rightarrow \infty}\sqrt[n]{1 + x^{n} + \left( \frac{x^{2}}{2} \right)^{n}}\ (x > 0) — 由极限运算的夹逼法则易得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11760 | 切片: puheping_vol1_ch004_p2*