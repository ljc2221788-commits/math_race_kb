# 卡片: puheping_vol2_ch002_p9
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p9
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\frac{x}{x^{2} - 5x + 4} & = \frac{x}{(x - 4)(x - 1)} = \frac{x}{3}\left( \frac{1}{x - 4} - \frac{1}{x - 1} \right) \\
 & = \frac{(x - 5) + 5}{3}\left\lbrack \frac{1}{1 + (x - 5)} - \frac{1}{4 + (x - 5)} \right\rbrack \\
 & = \frac{5 + (x - 5)}{3}\left\lbrack \sum_{n = 0}^{\infty}( - 1)^{n}(x - 5)^{n} - \frac{1}{4}\sum_{n = 0}^{\infty}( - 1)^{n}\left( \frac{x - 5}{4} \right)^{n} \right\rbrack \\
 & = \frac{5 + (x - 5)}{3}\sum_{n = 0}^{\infty}( - 1)^{n}\left( 1 - \frac{1}{4^{n + 1}} \right)(x - 5)^{n} \\
 & = \frac{5}{4} + \frac{1}{3}\sum_{n = 1}^{\infty}( - 1)^{n}\left( 4 - \frac{1}{4^{n + 1}} \right)(x - 5)^{n}
\end{aligned}
$$
- $f(x) = \frac{5}{4} + \frac{1}{3}\sum_{n = 1}^{\infty}( - 1)^{n}\left( 4 - \frac{1}{4^{n + 1}} \right)(x - 5)^{n},\quad(4 < x < 6)$
- $f(x + h) = e^{(x + h)^{2}} = e^{x^{2}}e^{2xh}e^{h^{2}} = e^{x^{2}}\sum_{k = 0}^{\infty}\frac{(2xh)^{k}}{k!}\sum_{m = 0}^{\infty}\frac{h^{2m}}{m!} = e^{x^{2}}\sum_{n = 0}^{\infty}\left( \sum_{2m + k = n}^{}\frac{(2x)^{k}}{k!m!} \right)h^{n}$
- $f^{(n)}(x) = n!e^{x^{2}}\sum_{2m + k = n}^{}\frac{(2x)^{k}}{k!m!},(n = 1,2,\ldots)$
- $$
\begin{matrix}
\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{2^{n - 1}} \cdot \frac{x^{2n - 1}}{(2n - 1)!} = \sqrt{2}\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{(2n - 1)!}\left( \frac{x}{\sqrt{2}} \right)^{2n - 1} = \sqrt{2}\sin\frac{x}{\sqrt{2}} = \sqrt{2}\sin\frac{x - 1 + 1}{\sqrt{2}} \\
 = \sqrt{2}\sin\frac{1}{\sqrt{2}}\cos\frac{x - 1}{\sqrt{2}} + \sqrt{2}\cos\frac{1}{\sqrt{2}}\sin\frac{x - 1}{\sqrt{2}} \\
 = \sqrt{2}\sin\frac{1}{\sqrt{2}}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{(2n)!}\left( \frac{x - 1}{\sqrt{2}} \right)^{2n} + \sqrt{2}\cos\frac{1}{\sqrt{2}}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{(2n + 1)!}\left( \frac{x - 1}{\sqrt{2}} \right)^{2n + 1} \\
 = \sqrt{2}\sin\frac{1}{\sqrt{2}}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2^{n} \cdot (2n)!}(x - 1)^{2n} + \cos\frac{1}{\sqrt{2}}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2^{n}(2n + 1)!}(x - 1)^{2n + 1},x \in ( - \infty, + \infty)
\end{matrix}
$$
- $f_{n}(x) = e^{\int dx}\left( C_{n} + \int x^{n - 1}e^{x}e^{- \int dx}dx \right) = C_{n}e^{x} + \frac{1}{n}x^{n}e^{n}$
- $f(x) = \sum_{n = 1}^{\infty}f_{n}(x) = \sum_{n = 1}^{\infty}\frac{1}{n}x^{n}e^{x} = e^{x}\sum_{n = 1}^{\infty}\frac{1}{n}x^{n} = - e^{x}\ln(1 - x),(x \in \lbrack - 1,1))$
- $f(x) = e^{x}\sum_{n = 1}^{\infty}\frac{1}{n}x^{n} = \left( \sum_{n = 0}^{\infty}\frac{1}{n!}x^{n} \right)\left( \sum_{n = 1}^{\infty}\frac{1}{n}x^{n} \right) = \sum_{n = 1}^{\infty}\left\lbrack \sum_{k = 0}^{n - 1}\frac{1}{k!(n - k)} \right\rbrack x^{n}$
- $f'(x) - f(x) = \frac{e^{x}}{1 - x}\left( \text{这需要}\sum_{n = 1}^{\infty}f_{n}'(x)\text{一致收敛} \right)$
- $f(x) = e^{\int dx}\left( C + \int\frac{e^{x}}{1 - x}e^{- \int dx}dx \right) = e^{x}\lbrack C - \ln(1 - x)\rbrack$
- $$
\begin{matrix}
f(x) = \sum_{k = 0}^{\infty}a_{k}x^{k},\text{其中}a_{k} = \frac{1}{k!}f^{(k)}(0). \\
1 = (1 - x - x^{2})\left( a_{0} + a_{1}x + \sum_{k = 2}^{\infty}a_{k}x^{k} \right) \\
 = a_{0} + (a_{1} - a_{0})x + \left( - a_{0}x^{2} - a_{1}x^{2} - a_{1}x^{3} + \sum_{k = 2}^{\infty}a_{k}x^{k} - \sum_{k = 2}^{\infty}a_{k}x^{k + 1} - \sum_{k = 2}^{\infty}a_{k}x^{k + 2} \right) \\
1 = a_{0} + (a_{1} - a_{0})x + \sum_{m = 0}^{\infty}(a_{m + 2} - a_{m + 1} - a_{m})x^{m + 2}
\end{matrix}
$$
- $a_{0} = a_{1} = 1,a_{m + 2} - a_{m + 1} - a_{m} = 0 \Rightarrow a_{m + 1} = a_{m + 2} - a_{m}$
- $$
\begin{matrix}
S_{n} = \sum_{k = 0}^{n}\frac{a_{k + 1}}{a_{k}a_{k + 2}} = \sum_{k = 0}^{n}\frac{a_{k + 2} - a_{k}}{a_{k}a_{k + 2}} = \sum_{k = 0}^{n}\left( \frac{1}{a_{k}} - \frac{1}{a_{k + 2}} \right) \\
 = \sum_{k = 0}^{n}\left( \frac{1}{a_{k}} - \frac{1}{a_{k + 1}} \right) + \sum_{k = 0}^{n}\left( \frac{1}{a_{k + 1}} - \frac{1}{a_{k + 2}} \right) \\
 = \frac{1}{a_{0}} - \frac{1}{a_{n + 1}} + \frac{1}{a_{1}} - \frac{1}{a_{n + 2}}
\end{matrix}
$$
- $f'(x) = \frac{1}{1 - x^{2}} + \frac{x\arcsin x}{(1 - x^{2})\sqrt{1 - x^{2}}} = \frac{1}{1 - x^{2}} + \frac{x}{(1 - x^{2})}f(x)$
- $\left\lbrack (1 - x^{2})f^{(n + 1)}(x) - 2nxf^{(n)}(x) - n(n - 1)f^{(n - 1)}(x) \right\rbrack - \left\lbrack xf^{(n)}(x) + nf^{(n - 1)}(x) \right\rbrack = 0$
- $f^{(2n + 1)}(0) = (2n)^{2}f^{(2n - 1)}(0) = \ldots = \lbrack(2n)!!\rbrack^{2}f'(0) = 4^{n}(n!)^{2}$
- $f(x) = \sum_{n = 0}^{\infty}\frac{4^{n}(n!)^{2}}{(2n + 1)!}x^{2n + 1},x \in ( - 1,1)$
- $$
\begin{matrix}
f(x) = \left\lbrack \frac{x}{(1 - x)^{2}} \right\rbrack' - x\int_{0}^{x}\frac{dt}{\sqrt{t^{2} + 1}} \\
 = \left\lbrack x\left( \frac{1}{1 - x} \right)' \right\rbrack' - x\int_{0}^{x}\left\lbrack 1 + \sum_{n = 1}^{\infty}\frac{( - 1/2)( - 1/2 - 1)\cdots( - 1/2 - n + 1)}{n!}t^{2n} \right\rbrack dt \\
 = \left( x\sum_{n = 1}^{\infty}nx^{n - 1} \right)' - x\int_{0}^{x}\left\lbrack 1 + \sum_{n = 1}^{\infty}( - 1)^{n}\frac{(2n - 1)!!}{(2n)!!}t^{2n} \right\rbrack dt \\
 = \sum_{n = 0}^{\infty}(n + 1)^{2}x^{n} - x^{2} + \sum_{n = 2}^{\infty}( - 1)^{n}\frac{(2n - 3)!!}{(2n - 2)!!}\frac{x^{2n}}{2n - 1},(|x| < 1)
\end{matrix}
$$
- $$
\begin{aligned}
F'(x) & = f'(x) - f'(1 - x) - \frac{\ln x}{1 - x} + \frac{\ln(1 - x)}{x} \\
 & = \frac{1}{x}\sum_{n = 1}^{\infty}\frac{x^{n}}{n} - \frac{1}{1 - x}\sum_{n = 1}^{\infty}\frac{(1 - x)^{n}}{n} - \frac{\ln x}{1 - x} + \frac{\ln(1 - x)}{x} \\
 & = - \frac{\ln(1 - x)}{x} + \frac{\ln x}{1 - x} - \frac{\ln x}{1 - x} + \frac{\ln(1 - x)}{x} = 0,
\end{aligned}
$$
- $\text{又}f(0) = 0,f(1) = \sum_{n = 1}^{\infty}\frac{1}{n^{2}} = \frac{\pi^{2}}{6},\lim_{x \rightarrow 0^{+}}\ln x\ln(1 - x) = \lim_{x \rightarrow 0^{+}}( - x)\ln x = 0,$

## 二级结论与解题套路
- 评注 本题（2）若用以下方法求解，则不能完全确定函数 $f(x)$ .
- 评注 在最后写出 $f(x)$ 的展开式时，利用了" $f(x)$ 能够表示为两个幂级数的乘积，因此它可以表示为幂级数"这样一个间接的手段。否则，需要证明 $f(x)$ 的泰勒公式的余项在区间 $( - 1,1)$ 上趋于0，这是很困难的。
- 分析 由于 $f(x)$ 中的两项没法通过统一的求导或积分运算来化简, 所以可分别用先积分再求导与先求导再积分等恒等变形的方法来化简, 分别展开.
- (2) 方法1 由于
- 评注 问题（2）中的两种解法没有本质上的差异，只是第二种方法更容易理解.
- 解 方法1 $f'(x) = \frac{- 2\cos\alpha + 2x}{1 - 2x\cos\alpha + x^{2}}$ ，设 $f'(x) = \sum_{n = 0}^{\infty}a_{n}x^{n}$ ，则

## 典型例题一句话思路索引 (书名 | 章节)
- 例23 设 $f(x) = e^{x^{2}}$ ，求 $f^{(n)}(x)$ — 由于 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 24 将级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{2^{n - 1}} \cdot \frac{x^{2n - 1}}{(2n - 1)!}$ 的和函数展开成 $(x - 1)$ 的幂级数 — 由于 $\sin x = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{x^{2n - 1}}{(2n - 1)!}$ , $x \in ( - \infty, + \infty)$ . 则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 25 已知 $f_{n}(x)$ 满足 $f_{n}'(x) = f_{n}(x) + x^{n - 1}e^{x}$ ，且 $f_{n}(1) = \frac{e}{n}(n = 1,2,\cdots)$ — 微分方程，求得 $f_{n}(x)$ ，再求和函数及其展开式. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例26 设 $f(x) = \frac{1}{1 - x - x^{2}},a_{n} = \frac{1}{n!}f^{(n)}(0)$ ，求证：级数 $\sum_{n = 0}^{\infty}\frac{a_{n + 1}}{a_{n}a_{n + 2}}$ 收敛，并求其和 — 级数 $\sum_{n = 0}^{\infty}\frac{a_{n + 1}}{a_{n}a_{n + 2}}$ 收敛，并求其和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 27 将 $f(x) = \frac{\arcsin x}{\sqrt{1 - x^{2}}}$ 展开为麦克劳林级数 — 用直接法. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例28 将 $f(x) = \frac{1 - x^{2}}{(1 - x)^{4}} + x\ln(\sqrt{x^{2} + 1} - x)$ 展开为 $x$ 的幂级数 — $$\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例29 已知 $\sum_{n = 1}^{\infty}\frac{1}{n^{2}} = \frac{\pi^{2}}{6}$ — 明 $f(x) + f(1 - x) + \ln x\ln(1 - x) = \frac{\pi^{2}}{6}(x \in (0,1))$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 30 将 $f(x) = \ln(1 - 2x\cos\alpha + x^{2})$ 展开为 x 的幂级数 — 方法1 $f'(x) = \frac{- 2\cos\alpha + 2x}{1 - 2x\cos\alpha + x^{2}}$ ，设 $f'(x) = \sum_{n = 0}^{\infty}a_{n}x^{n}$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11719 | 切片: puheping_vol2_ch002_p9*