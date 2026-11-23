# 卡片: puheping_vol1_ch004_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p6
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $I'(t) = \frac{\pi}{t} - \frac{2\left( 1 - t^{2} \right)}{t}\int_{0}^{+ \infty}\frac{du}{(1 - t)^{2} + (1 + t)^{2}u^{2}} = \frac{\pi}{t} - \frac{2}{t}\arctan\left( \frac{1 + t}{1 - t}u \right)|_{0}^{+ \infty} = \frac{\pi}{t} - \frac{2}{t} \cdot \frac{\pi}{2} = 0.$
- $\int_{0}^{\pi}\ln(1 - 2a\cos x + a^{2})dx = I(a) = 0.$
- $$
\begin{aligned}
\int_{0}^{\pi}\ln(1 - 2a\cos x + a^{2})dx & = \int_{0}^{\pi}\left\lbrack 2\ln|a| + \ln\left( \frac{1}{a^{2}} - 2\frac{1}{a}\cos x + 1 \right) \right\rbrack dx \\
 & = 2\pi\ln|a| + \int_{0}^{\pi}\ln\left( \frac{1}{a^{2}} - 2\frac{1}{a}\cos x + 1 \right)dx
\end{aligned}
$$
- $\int_{0}^{\pi}\ln\left( \frac{1}{a^{2}} - 2\frac{1}{a}\cos x + 1 \right)dx = 0,\text{所以}\int_{0}^{\pi}\ln\left( 1 - 2a\cos x + a^{2} \right)dx = 2\pi\ln|a|.$
- $(M - \varepsilon)^{n} \leq f^{n}(x) \leq M^{n},x \in \lbrack\alpha,\beta\rbrack$
- $(M - \varepsilon)^{n}(\beta - \alpha) \leq \int_{\alpha}^{\beta}f^{n}(x)dx \leq \int_{a}^{b}f^{n}(x)dx \leq M^{n}(b - a)$
- $(M - \varepsilon)\sqrt[n]{\beta - \alpha} \leq \sqrt[n]{\int_{a}^{b}f^{n}(x)dx} \leq M\sqrt[n]{b - a}$
- $\lim_{n \rightarrow \infty}\sqrt[n]{\int_{a}^{b}f^{n}(x)dx} = M = \max_{a \leq x \leq b}f(x)$
- $\int_{a}^{\xi}f(x)dx = \int_{\xi}^{b}f(x)dx = \frac{1}{2}\int_{a}^{b}f(x)dx.$
- $\int_{a}^{b}f(x)dx = \int_{a}^{\xi}f(x)dx + \int_{\xi}^{b}f(x)dx = 2\int_{a}^{\xi}f(x)dx = 2\int_{\xi}^{b}f(x)dx$
- $\int_{a}^{\xi}f(x)dx = \int_{\xi}^{b}f(x)dx = \frac{1}{2}\int_{a}^{b}f(x)dx.$
- $F(x) - F(0) = F'(\theta x)(x - 0),\theta \in (0,1),$
- $\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt = x\lbrack f(\theta x) - f( - \theta x)\rbrack.$
- $\int_{a}^{b}xf(x)dx = xF(x)|_{a}^{b} - \int_{a}^{b}F(x)dx = - F(c)(b - a) = 0$
- $F'(c_{1}) = f(c_{1}) = 0,F'(c_{2}) = f(c_{2}) = 0$
- $p(x) = (x - c_{1})(x - c_{2}),$
- $\int_{a}^{b}p(x)f(x)dx = \int_{a}^{b}\left( x^{2} + b_{1}x + b_{2} \right)f(x)dx = 0.$
- $0 = \int_{a}^{b}x^{2}f(x)dx = x^{2}F(x)|_{a}^{b} - 2\int_{a}^{b}xF(x)dx = - 2xG(x)|_{a}^{b} + 2\int_{a}^{b}G(x)dx$
- $= 2\int_{a}^{b}G(x)dx = 2(b - a)G(c)(a < c < b),(\text{积分中值定理})$
- $G(c) = \int_{a}^{c}F(t)dt = 0.$

## 二级结论与解题套路
- 利用（1）的结论，有
- 利用定积分的定义、性质、计算法以及积分变限函数等，可以得到各种形式的积分等式. 在题解中要针对等式的特点，选择适当的方法. 很多题目都有多种证明方法，学习中要勤于总结、归纳，找到解决问题的突破口.
- 当 $x_{0} \neq a,b$ 时，因为f(x)在\[a, b\]上连续，所以存在 $\delta > 0$ ，使得在 $\lbrack x_{0} - \delta,x_{0} + \delta\rbrack$ 上 $f(x) > 0$ . 令$m = \min_{x_{0} - \delta \leq x \leq x_{0} + \delta}f(x)$ . 按以下方法定义\[a, b\]上的函数 ${\mathit{Φ}}
- 评注 上面证明中 $EF_{1}.$ 数 ${\mathit{Φ}}(x)$ 的构造有多种不同的方法，取 $\phi(x) = f(x)$ 也是一种简洁有效的方法.例 30 设函数f( )x 是闭区间 $\lbrack a,b\rbrack$ 上的非负连续函数，M 是f( )x 在 $\lbrack a,b\rbrack$ 上的最大值，求证：$\lim_{n \rightarrow + \infty}\sqrt[n]{\int_{a}^
- 评注 可类似证明 $\lim_{n - \infty}\lceil\int_{a}^{b}f^{n}(x)dx\rceil^{\frac{1}{n}} = \min_{a \leq x \leq b}f(x)$
- 由连续函数的介值定理知 $\exists\xi \in (a,b)$ 使得 $F(\mathbf{\xi}) = 0.$ . 即有 $\int_{a}^{\xi}f(x)dx = \int_{\xi}^{b}f(x)dx$
- 评注 对积分等式中含有中值 $\xi$ 的命题，常用构造辅助函数的方法，在对应区间上应用介值定理或微分（积分）中值定理.
- 分析 （1）中所证等式的右边含有中值θ，可对左边函数用微分（或积分）中值定理；（2）中的极限可利用（1）中的等式来计算.
- 证明 令 $F(x) = \int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt,\ x \in (0,a)$ . 由微分中值定理得
- 评注 由于（1）中等式的右边 $\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt = \int_{0}^{x}\left\lbrack f(t) - f( - t) \right\rbrack dt$ ，所以也可由积分中值定理得到所证的等式.
- 分析 判断函数的零点，常用介值定理或罗尔定理. 由于该题难以确定f( )x 的符号变化，所以可考虑对其原函数使用罗尔定理.
- 解 方法1 如果f( )x 在\[ , \]a b 的某个区间上恒为零，则结论成立. 排除这种情况进行以下讨论.
- 因 f( )x 在\[ , \]a b 上连续，令 $F(x) = \int_{a}^{x}f(t)dt$ ，则 $F(a) = F(b) = 0$ ，且 $F'(x) = f(x)$ ，应用积分中值定理， $\exists c \in (a,b)$ ，使得
- 所以 $F(c) = 0$ 对 F( ) x 在 $\lbrack a,c\rbrack$ 与 $\lbrack c,b\rbrack$ 上分别应用罗尔定理， $\exists c_{1} \in (a,c),\exists c_{2} \in (c,b)$ , 使得

## 典型例题一句话思路索引 (书名 | 章节)
- 例29 若f (x)在\[a, b\]上连续， — 明：对于任意选定的连续函数 $\phi(x)$ ，均有 $\int_{a}^{b}f(x)\phi(x)dx = 0$ 则 $f(x) \equiv 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 30 设函数f( )x 是闭区间 $\lbrack a,b\rbrack$ 上的非负连续函数，M 是f( )x 在 $\lbrack a,b\rbrack$ 上的最大值，求证：$\lim_{n \rightarrow + \infty}\sqrt[n]{\int_{a}^{b}f^{n}(x)dx} = M$ — $\lim_{n \rightarrow + \infty}\sqrt[n]{\int_{a}^{b}f^{n}(x)dx} = M$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例31 设函数 $f(x)\# E\lbrack a,b\rbrack — 明： $\exists\zeta \in (a,b)$ 使得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 32 $f(x) \in C\lbrack - a,a\rbrack(a > 0)$ ，且 $f'(0) \neq 0$ — $\forall x \in (0,a),\theta \in (0,1)$ ，等式 $\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt = x\lbrack f(\theta\mathbf{x}) - f( - \theta\mathbf{x})\rbrack$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 33 设 f( )x 在\[ , \]a b 上连续，且 $\int_{a}^{b}f(x)dx = \int_{a}^{b}xf(x)dx = \int_{a}^{b}x^{2}f(x)dx = 0$ — f ( ) x 在 ( , ) a b内至少有三个零点. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 34 函数f(x)在\[a,b\]上连续，且f (x)关于 $x = \frac{a + b}{2}$ 对称 — $$\int_{a}^{b}f(x)dx = 2\int_{a}^{\frac{a + b}{2}}f(x)dx.$$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例35 设φ( )x 为可微函数 $y = f(x)$ 的反函数，且 $f(1) = 0$ ， — 明： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 36 设 $f'(x)$ 是连续函数， $F(x) = \int_{0}^{x}f(t)f'(2a - t)dt$ — 明： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例37 令P t( )是一个不为常数的实系数多项式 — 明：联立方程组 $0 = \int_{0}^{x}P(t)\sin tdt = \int_{0}^{x}P(t)\cos tdt$ 只有有限多个实数解. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 38 设 $f(x) \in C^{(2)}\lbrack a,b\rbrack$ ，试证： $\exists\xi \in (a,b)$ ，使 — $\exists\xi \in (a,b)$ ，使 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 39  — 明 $\int_{0}^{\sqrt{2\pi}}\sin x^{2}dx > 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11645 | 切片: puheping_vol1_ch004_p6*