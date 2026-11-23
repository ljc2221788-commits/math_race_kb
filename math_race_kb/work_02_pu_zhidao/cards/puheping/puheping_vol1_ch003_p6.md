# 卡片: puheping_vol1_ch003_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 2 章 一元函数微分学
卷/分册: vol1 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\left| f(x) \right| \leq \frac{1}{2}\left| f\left( \xi_{1} \right) \right| \leq \frac{1}{4}\left| f\left( \xi_{2} \right) \right| \leq \ldots \leq \frac{1}{2^{n}}\left| f\left( \xi_{n} \right) \right| \rightarrow 0(n \rightarrow \infty)$
- $\frac{f(u) - f(v)}{u - v} = \alpha f'(u) + \beta f'(v)$
- $\frac{f(v) - f(u)}{v - u} = \alpha f'(v) + \beta f'(u)$
- $\frac{f(u) - f(v)}{u - v} = \frac{(au + b) - (av + b)}{u - v} = a = \frac{1}{3}a + \frac{2}{3}a = \frac{1}{3}f'(u) + \frac{2}{3}f'(v)\left( \alpha = \frac{1}{3},\beta = \frac{2}{3} \right)$
- $$
\begin{aligned}
\frac{f(u) - f(v)}{u - v} & = \frac{f(x + h) - f(x - h)}{(x + h) - (x - h)} = \frac{1}{2}f'(x + h) + \frac{1}{2}f'(x - h) \\
 & \Rightarrow f(x + h) - f(x - h) = \lbrack f'(x + h) + f'(x - h)\rbrack h
\end{aligned}
$$
- $$
\begin{aligned}
\frac{f(u) - f(v)}{u - v} & = \frac{(au^{2} + bu + c) - (av^{2} + bv + c)}{u - v} = a(u + v) + b \\
 & = \left( av + \frac{b}{2} \right) + \left( av + \frac{b}{2} \right) = \frac{1}{2}(2au + b) + \frac{1}{2}(2au + b)
\end{aligned}
$$
- $f(x) - f(0) = x\left( \alpha f'(x) + \beta f'(0) \right),\text{即}f'(x) - \frac{1}{\alpha x}f(x) = \frac{1}{\alpha x}f(0) - \frac{\beta}{\alpha}f'(0)$
- $$
\begin{matrix}
\frac{f(u) - f(v)}{u - v} = \frac{f'(0)(u - v) + C\left( u^{\frac{1}{\alpha}} - u^{\frac{1}{\alpha}} \right)}{u - v} = f'(0) + \frac{C}{u - v}\left( u^{\frac{1}{\alpha}} - u^{\frac{1}{\alpha}} \right) \\
\alpha f'(u) + \beta f'(v) = f'(0) + C\left( u^{\frac{1}{\alpha} - 1} + \frac{\beta}{\alpha}v^{\frac{1}{\alpha} - 1} \right)
\end{matrix}
$$
- $g(x) = \ln 2 + (x + 1)\ln(x + 1) - x\ln x - \ln(2x + 1),(x \geq 1).$
- $g'(x) = \ln(x + 1) - \ln x - \frac{2}{2x + 1},$
- $g^{''}(x) = \frac{1}{x + 1} - \frac{1}{x} + \frac{4}{(2x + 1)^{2}} = - \frac{1}{x(x + 1)(2x + 1)^{2}} < 0$
- $\lim_{x \rightarrow + \infty}g'(x) = \lim_{x \rightarrow + \infty}\ln\left( \frac{x + 1}{x} \right) - \lim_{x \rightarrow + \infty}\frac{2}{2x + 1} = 0,$
- $f(x + 1) - f(x) = f'\lbrack x + (x + 1 - x)\theta(x)\rbrack(x + 1 - x)$
- $\sqrt{x + 1} - \sqrt{x} = \frac{1}{2\sqrt{x + \theta(x)}}\quad(0 < \theta(x) < 1),$
- $\theta(x) = \frac{1}{4} + \frac{1}{2}(\sqrt{x(x + 1)} - x)\quad(x \geq 0)$
- $\theta'(x) = \frac{1}{2}\left( \frac{2x + 1}{2\sqrt{x(x + 1)}} - 1 \right) = \frac{1}{2}\left( \frac{x + \frac{1}{2}}{\sqrt{\left( x + \frac{1}{2} \right)^{2} - \frac{1}{4}}} - 1 \right) > 0$
- $\lim_{x \rightarrow + \infty}\theta(x) = \lim_{x \rightarrow + \infty}\left\lbrack \frac{1}{4} + \frac{1}{2}(\sqrt{x(x + 1)} - x) \right\rbrack = \lim_{x \rightarrow + \infty}\left\lbrack \frac{1}{4} + \frac{1}{2}\left( \frac{x}{\sqrt{x(x + 1)} + x} \right) \right\rbrack = \frac{1}{2},$
- $0 < \frac{g(x_{1}) - g(x_{2})}{x_{1} - x_{2}} < \frac{m}{2},$
- $g'(x_{3}) = \frac{g(x_{1}) - g(x_{2})}{x_{1} - x_{2}} < \frac{m}{2},$
- $g^{''}(x_{4}) = \frac{g'(x_{1}) - g'(x_{3})}{x_{1} - x_{3}} > \frac{m - \frac{m}{2}}{x_{1} - x_{3}} > 0,\text{矛盾}.$

## 二级结论与解题套路
- 重复使用该方法，可得
- 方法 3 记 $g(x) = f^{2}(x),x \in ( - \infty, + \infty),k = 2p$ . 由 $2f(x)f'(x) = (f^{2}(x))'$ 及 $|f'(x)| \leq p|f(x)|$ ，可得$|g'(x)| \leq kg(x),\forall\lbrack\rbrack - kg(x) \leq g'(x) \leq kg(x),x \in ( - \infty, + \infty)$
- 方法4 用反证法.
- 令 $g(x) = \ln f(x)\ ,x \in (x,x_{0})$ ，则 $\left| g'(x) \right| = \left| \frac{f'(x)}{f(x)} \right| < p$ ，由拉格朗日中值定理知g( )x 在 $(x_{1},x_{0})$ 内有界. 但 $\lim_{x \rightarrow x_{1}^{+}}f(x) = f(x_{1}) = 0$ ，从而 $\lim_{x \rightarr
- 评注 从后面几种解法可看出，该题结论与正常数p的大小无关.
- 在方法1的证明中，记 $\max\left\{ \left| f(x) \right|:0 \leq x \leq \frac{1}{2p} \right\} = \left| f(x_{0}) \right|,0 \leq x_{0} \leq \frac{1}{2p}$
- 解 方法 1 因为
- 方法 2 取 $u = x,\nu = 0$ ，则有
- 证明 设 $f(t) = \sqrt{t}$ ，当 $x \geq 0$ 时，在区间 $\lbrack x,x + 1\rbrack$ 上函数满足拉格朗日中值定理的条件，因此有
- 分析 如果结论不成立，则 $f(x) \cdot f'(x) \cdot f^{''}(x) \cdot f^{'''}(x) < 0$ 对所有的 x 成立. 根据连续性，$f,f',f^{''},f^{''}$ 中的每一个都具有不变的符号. 必要时用 $f( - x), - f(x)$ 或者 $- f( - x)$ 代替 $f(x)$ ，我们可以假设 $f(x) > 0$ 和 $f'(x) > 0$ 对一切x成立. 这样适当选择 $g
- 证明 方法 1 若存在a 使得 $f(a),f'(a),f^{''}(a),f^{'''}(a)$ 之一为0，则结论成立. 若在任一点均不为0，不妨设 $f(x) > 0$ 和 $f'(x) > 0$ 对一切x成立.
- 根据中值定理，必存在一个介于 $x_{2}$ 与 $x_{1}$ 之间的 $x_{3}$ 使得
- 方法 2 若 $f(x),f'(x),f^{''}(x),f^{'''}(x)$ 在任一点均不为0，不妨设对一切x有 $f(x) > 0,f'(x) > 0$
- 证明 方法1 令 $f(x) = \sqrt{1 + x^{4}} - x^{2} - \cos\sqrt{2}x,x \in \left( 0,\frac{\sqrt{2}}{4}\pi \right)$ . 则

## 典型例题一句话思路索引 (书名 | 章节)
- 例21 若函数f x( )对于一切 $u \neq \nu$ 均有 $\frac{f(u) - f(\nu)}{u - \nu} = \alpha f'(u) + \beta f'(\nu)$ ，其中， $\alpha,\beta > 0,\alpha + \beta = 1$ 试求 f x( ) 的表达式 — 方法 1 因为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 22 对 每 一 个 正 整 数 n ， 令 $p_{n} = (1 + 1/n)^{n},q_{n} = (1 + 1/n)^{n + 1}$ $h_{n} = \frac{2p_{n}q_{n}}{p_{n} + q_{n}}$ — 明 ：$h_{1} < h_{2} < \cdots < h_{n} < \cdots$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 23 当 $x \geq 0$ 时， — 明： $\sqrt{x + 1} - \sqrt{x} = \frac{1}{2\sqrt{x + \theta(x)}}$ ，且有 $\frac{1}{4} \leq \theta(x) < \frac{1}{2}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 24 设 $f(x)$ 是 x 轴上具有连续三阶导数的一个实函数， — 明：存在一个点 a 使得$f(a) \cdot f'(a) \cdot f^{''}(a) \cdot f^{'''}(a) \geq 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例25  — 明： $\cos\sqrt{2}x < - x^{2} + \sqrt{1 + x^{4}},x \in \left( 0,\frac{\sqrt{2}}{4}\pi \right)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]

---
*字符数: 11579 | 切片: puheping_vol1_ch003_p6*