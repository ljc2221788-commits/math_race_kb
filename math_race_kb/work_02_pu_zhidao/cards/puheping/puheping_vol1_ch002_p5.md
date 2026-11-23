# 卡片: puheping_vol1_ch002_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第1章 函数、极限、连续
卷/分册: vol1 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
e^{x} = 1 + x + \frac{x^{2}}{2!} + \ldots + \frac{x^{n}}{n!} + o(x^{n}) \\
\sin x = x - \frac{x^{3}}{3!} + \frac{x^{5}}{5!} - \ldots + ( - 1)^{n - 1}\frac{x^{2n - 1}}{(2n - 1)!} + o(x^{2n}) \\
\cos x = 1 - \frac{1}{2!}x^{2} + \frac{1}{4!}x^{4} - \ldots + ( - 1)^{n}\frac{x^{2n}}{(2n)!} + o(x^{2n + 1}) \\
\ln(1 + x) = x - \frac{x^{2}}{2} + \frac{x^{3}}{3} - \ldots + ( - 1)^{n - 1}\frac{x^{n}}{n} + o(x^{n}) \\
(1 + x)^{\alpha} = 1 + \alpha x + \frac{\alpha(\alpha - 1)}{2!}x^{2} + \ldots + \frac{\alpha(\alpha - 1)\cdots(\alpha - n + 1)}{n!}x^{n} + o(x^{n})
\end{matrix}
$$
- $e^{x^{2}} = 1 + x^{2} + o\left( x^{2} \right),\quad\cos x = 1 - \frac{x^{2}}{2!} + o\left( x^{2} \right)$
- $\text{原式} = \lim_{x \rightarrow 0}\frac{\frac{x^{2}}{2} + 1 - \left\lbrack 1 + \frac{1}{2}x^{2} - \frac{1}{8}x^{4} + o(x^{4}) \right\rbrack}{\left\lbrack \left( 1 - \frac{x^{2}}{2!} + o(x^{2}) \right) - \left( 1 + x^{2} + o(x^{2}) \right) \right\rbrack x^{2}} = \lim_{x \rightarrow 0}\frac{\frac{1}{8}x^{4} + o(x^{4})}{- \frac{3}{2}x^{4} + o(x^{4})} = - \frac{1}{12}.$
- $$
\begin{aligned}
\lim_{n \rightarrow \infty}n\sin(2\pi en!) & = \lim_{n \rightarrow \infty}n\sin\left( \frac{2\pi}{n + 1} + o\left( \frac{1}{n + 1} \right) \right) \\
 & = \lim_{n \rightarrow \infty}n \cdot \left( \frac{2\pi}{n + 1} + o\left( \frac{1}{n + 1} \right) \right) = 2\pi.
\end{aligned}
$$
- $$
\begin{aligned}
\text{解} & \sum_{k = 1}^{n}\left( 1 - \frac{k}{n} \right)\ln\left( 1 + \frac{k}{n^{2}} \right) = \sum_{k = 1}^{n}\left( 1 - \frac{k}{n} \right)\left( \frac{k}{n^{2}} + o\left( \frac{1}{n^{2}} \right) \right) = \frac{1}{n^{2}}\sum_{k = 1}^{n}k - \frac{1}{n^{3}}\sum_{k = 1}^{n}k^{2} + o\left( \frac{1}{n} \right) \\
 & = \frac{1}{n^{2}} \cdot \frac{1}{2}n(n + 1) - \frac{1}{n^{3}} \cdot \frac{1}{6}n(n + 1)(2n + 1) + o\left( \frac{1}{n} \right) \rightarrow \frac{1}{2} - \frac{1}{3} = \frac{1}{6}
\end{aligned}
$$
- $$
\begin{aligned}
\text{原式} & = \lim_{n \rightarrow \infty}\frac{\pi}{n}\sum_{k = 1}^{n}\frac{1}{2 + \cos\frac{k\pi}{n}} = \pi\int_{0}^{1}\frac{dx}{2 + \cos\pi x} \\
 & = \pi\int_{0}^{1}\frac{dx}{1 + 2\sin^{2}\frac{\pi x}{2}} = - 2\int_{0}^{1}\frac{d\cot\frac{\pi x}{2}}{3 + \cot^{2}\frac{\pi x}{2}} = \frac{2}{\sqrt{3}} \cdot \left. \ \frac{\pi x}{2} \right|_{0}^{1} = \frac{\pi}{\sqrt{3}}.
\end{aligned}
$$
- $$
\begin{aligned}
 & \left( \frac{1}{n} - \sin\frac{1}{n} \right)^{\frac{1}{3}} \sim \frac{1}{\sqrt[3]{6}n}(n \rightarrow \infty). \\
 & \text{原式} = \lim_{n \rightarrow \infty}\frac{\sqrt[n]{n!}}{\sqrt[3]{6}n} = \frac{1}{\sqrt[3]{6}}\lim_{n \rightarrow \infty}\sqrt[n]{\frac{n!}{n^{n}}} = \frac{1}{\sqrt[3]{6}}e^{\lim_{n \rightarrow \infty}\frac{1}{n}\ln\frac{n!}{n^{n}}} = \frac{1}{\sqrt[3]{6}}e^{\lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}\ln\frac{k}{n}} \\
 & \quad = \frac{1}{\sqrt[3]{6}}e^{\int_{0}^{1}\ln xdx} = \frac{1}{\sqrt[3]{6}}e^{\lbrack x\ln x - x\rbrack_{0}^{1}} = \frac{1}{\sqrt[3]{6}}e.
\end{aligned}
$$
- $$
\begin{aligned}
x_{1}x_{2}\ldots x_{n} & = \left( 1 + \frac{1}{1} \right)^{- 1}\left( 1 + \frac{1}{2} \right)^{- 2}\ldots\left( 1 + \frac{1}{n} \right)^{- n} \\
 & = \left( \frac{1}{2} \right)^{1}\left( \frac{2}{3} \right)^{2}\left( \frac{3}{4} \right)^{3}\ldots\left( \frac{n}{n + 1} \right)^{n} = \frac{n!}{(n + 1)^{n}}
\end{aligned}
$$
- $\text{原式} = \lim_{n \rightarrow \infty}\frac{\sqrt[n]{n!}}{\sqrt[3]{6}n} = \frac{1}{\sqrt[3]{6}}\lim_{n \rightarrow \infty}\frac{n + 1}{n}\frac{\sqrt[n]{n!}}{n + 1} = \frac{1}{\sqrt[3]{6}e}.$
- $$
\begin{aligned}
\lim_{n \rightarrow \infty}\frac{\ln n! - n\ln n}{n} & = \lim_{n \rightarrow \infty}\frac{(\ln n! - n\ln n) - \lbrack\ln(n - 1)! - (n - 1)\ln(n - 1)\rbrack}{n - (n - 1)} \\
 & = \lim_{n \rightarrow \infty}(1 - n)\ln\frac{n}{n - 1} = - 1 \\
 & \text{原式} = \frac{1}{\sqrt[3]{6}e}.
\end{aligned}
$$
- $\lim_{n \rightarrow \infty}\sqrt[n]{x_{1}x_{2}\cdots x_{n}} = e^{\lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}\ln x_{k}} = e^{\lim_{n \rightarrow \infty}\ln x_{n}} = \lim_{n \rightarrow \infty}x_{n}.$
- $$
\begin{matrix}
(y_{N + 1} - y_{N})(a - \varepsilon) < x_{N + 1} - x_{N} < (y_{N + 1} - y_{N})(a + \varepsilon) \\
(y_{N + 2} - y_{N + 1})(a - \varepsilon) < x_{N + 2} - x_{N + 1} < (y_{N + 2} - y_{N + 1})(a + \varepsilon) \\
 \vdots \\
(y_{n} - y_{n - 1})(a - \varepsilon) < x_{n} - x_{n - 1} < (y_{n} - y_{n - 1})(a + \varepsilon)
\end{matrix}
$$
- $$
\begin{matrix}
(y_{n} - y_{N})(a - \varepsilon) < x_{n} - x_{N} < (y_{n} - y_{N})(a + \varepsilon) \\
\left( 1 - \frac{y_{N}}{y_{n}} \right)(a - \varepsilon) < \frac{x_{n}}{y_{n}} - \frac{x_{N}}{y_{n}} < \left( 1 - \frac{y_{N}}{y_{n}} \right)(a + \varepsilon)
\end{matrix}
$$
- $\lim_{n \rightarrow \infty}\frac{x_{n}}{y_{n}} = a = \lim_{n \rightarrow \infty}\frac{x_{n + 1} - x_{n}}{y_{n + 1} - y_{n}}.$
- $\frac{x_{n} - x_{N}}{y_{n} - y_{N}} > M \Rightarrow x_{n} - x_{N} > M\left( y_{n} - y_{N} \right) \Rightarrow \frac{x_{n}}{y_{n}} > M\left( 1 - \frac{y_{N}}{y_{n}} \right) + \frac{x_{N}}{y_{n}}$
- $\lim_{n \rightarrow \infty}\frac{x_{n}}{y_{n}} = + \infty = \lim_{n \rightarrow \infty}\frac{x_{n + 1} - x_{n}}{y_{n + 1} - y_{n}}.$
- $\frac{\sin\frac{k\pi}{n}}{n + 1} \leq \frac{\sin\frac{k\pi}{n}}{n + \frac{1}{k}} \leq \frac{\sin\frac{k\pi}{n}}{n},\quad k = 1,2,\ldots,n$
- $$
\begin{matrix}
\frac{n}{n + 1}\sum_{k = 1}^{n}\sin\frac{k\pi}{n} \cdot \frac{1}{n} \leq I_{n} \leq \sum_{k = 1}^{n}\sin\frac{k\pi}{n} \cdot \frac{1}{n}. \\
\int_{0}^{1}\sin\pi xdx \leq \lim_{n \rightarrow \infty}I_{n} \leq \int_{0}^{1}\sin\pi xdx.
\end{matrix}
$$
- $\lim_{n \rightarrow \infty}\left( \frac{1}{a} + \frac{2}{a^{2}} + \ldots + \frac{n}{a^{n}} \right) = S\left( \frac{1}{a} \right) = \frac{a}{(1 - a)^{2}}.$

## 二级结论与解题套路
- 评注 （1）用泰勒公式求极限时，函数展开的阶数应由极限式中分子（分母）无穷小的阶数来确定.例如，想要看出本例分子无穷小的阶， $\sqrt{1 + x^{2}}$ 展开的阶数就要大于2，题中取的4阶（大于2的最小阶数）. 分子的阶确定后，分母就应展开到相应的阶数.
- 评注 注意，不能在求和符号里面作等价无穷小替换 $\ln\left( 1 + \frac{k}{n^{2}} \right) \sim \frac{k}{n^{2}}$ ！因为代数和中等价无穷小替换一般不成立.
- 分析 易知 $\left( \frac{1}{n} - \sin\frac{1}{n} \right)^{\frac{1}{3}}$ 是 $\frac{1}{n}$ 的同阶无穷小，所以原式可转化为 $\frac{\sqrt[n]{n!}}{n}$ 的极限，为此可采用取对数或者换底的方法，将极限化为和式，再用定积分求极限.
- 解 方法1 因为 $\lim_{x \rightarrow 0}\frac{x - \sin x}{x^{3}} = \lim_{x \rightarrow 0}\frac{1 - \cos x}{3x^{2}} = \frac{1}{6}$
- 方法 2 记 $x_{n} = \left( 1 + \frac{1}{n} \right)^{- n}$ ，则 $\lim_{n \rightarrow \infty}x_{n} = \lim_{n \rightarrow \infty}\left( 1 + \frac{1}{n} \right)^{- n} = \mathbf{e}^{- 1}$ . 又
- $\lim_{n \rightarrow \infty}x_{n} = \lim_{n \rightarrow \infty}\sqrt{x_{1}x_{2}\cdots x_{n}} = \lim_{n \rightarrow \infty}\frac{\sqrt[n]{n!}}{n + 1} = \mathbf{e}^{- 1}$ （见评注）
- 方法3 原式 $= \lim_{n \rightarrow \infty}\frac{\sqrt[n]{n!}}{\sqrt[3]{6}n} = \frac{1}{\sqrt[3]{6}}\lim_{n \rightarrow \infty}e^{\frac{\ln n! - n\ln n}{n}}$
- 由施笃兹（Stolz）定理
- 评注 （1）若 $\lim_{n \rightarrow \infty}x_{n}$ 或为 $\infty$ ，则有极限式： $\lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}x_{k} = \lim_{n \rightarrow \infty}x_{n}$
- （2）施笃兹（Stolz）定理：
- 设数列 $\left\{ y_{n} \right\}$ 单调增加且 $\lim_{n \rightarrow \infty}y_{n} = + \infty$ ，如果 $\lim_{n \rightarrow \infty}\frac{x_{n + 1} - x_{n}}{y_{n + 1} - y_{n}}$ 存在或为 $\infty$ ，则 $\lim_{n \rightarrow \infty}\frac{x_{n}}{y_{n
- 附：施笃兹（Stolz）定理的证明
- $2^{0}$ 设 $\lim_{n \rightarrow \infty}\frac{x_{n + 1} - x_{n}}{y_{n + 1} - y_{n}} = + \infty$ ，则 $\forall M > 0$ $\exists N > 0$ ，当 $n > N$ 时，有 $\frac{x_{n} - x_{n - 1}}{y_{n} - y_{n - 1}} > M$ ，用与（1）类似的方法得一组不等式，经相同的步骤后可
- 评注 如果一个和式的各项均为分式，且分母中极限变量n的最高次幂的系数相同，则可以任意改变分母中除最高次幂项以外的其他项的系数而不会改变和的极限. 这对我们用夹逼原理求极限很有帮助.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 36 求 $\lim_{x \rightarrow 0}\frac{\frac{x^{2}}{2} + 1 - \sqrt{1 + x^{2}}}{(\cos x - e^{x^{2}})\sin x^{2}}$ — 由于 $\sqrt{1 + x^{2}} = 1 + \frac{1}{2}x^{2} + \frac{1}{2!} \cdot \frac{1}{2}\left( \frac{1}{2} - 1 \right)x^{4} + o(x^{4}) = 1 + \frac{1}{2}x^{2} - \f [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 37 求 $\lim_{n \rightarrow \infty}n\sin(2\pi\mathsf{e}n!)$ — 由 $\mp \mathsf{e} = 1 + \frac{1}{2!} + \frac{1}{3!} + \cdots + \frac{1}{n!} + \frac{1}{(n + 1)!} + o\left( \frac{1}{(n + 1)!} \right)$ ，所以 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例38 求极限 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\left( 1 - \frac{k}{n} \right)\ln\left( 1 + \frac{k}{n^{2}} \right)$ — } & \sum_{k = 1}^{n}\left( 1 - \frac{k}{n} \right)\ln\left( 1 + \frac{k}{n^{2}} \right) = \sum_{k = 1}^{n}\left( 1 - \frac{k}{n} \right)\left( \frac{k [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 39 求 $\lim_{n \rightarrow \infty}\sin\frac{\pi}{n}\sum_{k = 1}^{n}\frac{1}{2 + \cos\frac{k\pi}{n}} — $$\begin{aligned} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 40 求 $\lim_{n \rightarrow \infty}\left( \frac{1}{n} - \sin\frac{1}{n} \right)^{\frac{1}{3}}\sqrt[n]{n!}$ — 方法1 因为 $\lim_{x \rightarrow 0}\frac{x - \sin x}{x^{3}} = \lim_{x \rightarrow 0}\frac{1 - \cos x}{3x^{2}} = \frac{1}{6}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 41 求 $\lim_{n \rightarrow \infty}\left( \frac{\sin\frac{\pi}{n}}{n + 1} + \frac{\sin\frac{2\pi}{n}}{n + \frac{1}{2}} + \cdots + \frac{\sin\pi}{n + \frac{1}{n}} \right) — 设 $I_{n} = \sum_{k = 1}^{n}\frac{\sin\frac{k\pi}{n}}{n + \frac{1}{k}}$ . 对 $I_{n}$ 估计如下： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 42 求 $\lim_{n \rightarrow \infty}\frac{5^{n}n!}{(2n)^{n}}$ — 记 $a_{n} = \frac{5^{n}n!}{(2n)^{n}}$ ，考察级数 $\sum_{n = 1}^{\infty}a_{n}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 43 求 $\lim_{n \rightarrow \infty}\left( \frac{1}{a} + \frac{2}{a^{2}} + \cdots + \frac{n}{a^{n}} \right)(a > 1)$ — 记 $S(x) = \sum_{n = 1}^{\infty}nx^{n} = x\left( \sum_{n = 1}^{\infty}x^{n} \right)' = x\left( \frac{1}{1 - x} \right)' = \frac{x}{(1 - x)^{2}}\quad( \ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 44 设 $x_{1} = 1,x_{2} = 4,x_{n} = \frac{x_{n - 1} + x_{n - 2}}{2}(n \geq 3)$ ，求 $\lim_{n \rightarrow \infty}x_{n}$ — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]

---
*字符数: 11760 | 切片: puheping_vol1_ch002_p5*