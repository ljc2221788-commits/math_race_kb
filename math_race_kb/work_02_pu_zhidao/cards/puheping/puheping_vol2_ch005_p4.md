# 卡片: puheping_vol2_ch005_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId157.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId160.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $x_{1} = f\lbrack f(x_{1})\rbrack = f\lbrack f(x_{2})\rbrack = x_{2}$
- $\lim_{x \rightarrow x_{0}}f(x) = \lim_{x \rightarrow x_{0}}\left\lbrack f\left( x - x_{0} \right) + f\left( x_{0} \right) \right\rbrack = f(0) + f\left( x_{0} \right) = f\left( x_{0} \right)$
- $f(p) = pf(1),\quad f\left( \frac{1}{q} \right) = \frac{1}{q}f(1)$
- $f(x) = \lim_{n \rightarrow \infty}f\left( r_{n} \right) = \lim_{n \rightarrow \infty}r_{n}f(1) = xf(1)$
- $\mid f(x) \mid = \mid f(\lbrack x\rbrack + x_{i}) - f(x) - f(\lbrack x\rbrack + x_{i}) \mid \leq \mid f(x) - f(\lbrack x\rbrack + x_{i}) \mid + \mid f(\lbrack x\rbrack + x_{i}) \mid$
- $$
\begin{matrix}
f(0) = \lim_{n \rightarrow \infty}\frac{1}{n}\ln\left( \frac{\pi}{2} - \arctan n \right) = \lim_{x \rightarrow + \infty}\frac{1}{x}\ln\left( \frac{\pi}{2} - \arctan x \right) \\
 = - \lim_{x \rightarrow + \infty}\frac{1/(1 + x^{2})}{\pi/2 - \arctan x} = \lim_{x \rightarrow + \infty}\frac{2x/(1 + x^{2})^{2}}{1/(1 + x^{2})} = \lim_{x \rightarrow + \infty}\frac{2x}{1 + x^{2}} = 0
\end{matrix}
$$
- $$
f(x) = \left\{ \begin{matrix}
\frac{|x| - 1}{\ln|x|}, & x \neq 0,x \neq \pm 1 \\
1, & x = \pm 1 \\
0, & x = 0
\end{matrix} \right.\ .
$$
- $$
f(x) = \frac{|x| - 1}{\ln|x|} = \left\{ \begin{matrix}
\frac{x - 1}{\ln x}, & x > 0,x \neq 1 \\
\frac{- x - 1}{\ln( - x)}, & x < 0,x \neq - 1
\end{matrix}. \right.\
$$
- $$
f'(x) = \left\{ \begin{matrix}
\frac{x\ln x - x + 1}{x(\ln x)^{2}},\quad x > 0,x \neq 1 \\
\frac{- x\ln( - x) + x + 1}{x(\ln( - x))^{2}},\quad x < 0,x \neq - 1
\end{matrix}. \right.\
$$
- $f'(1) = \lim_{x \rightarrow 1}f'(x) = \lim_{x \rightarrow 1}\frac{x\ln x - x + 1}{x(\ln x)^{2}} = \lim_{x \rightarrow 1}\frac{x\ln x - x + 1}{(x - 1)^{2}} = \lim_{x \rightarrow 1}\frac{\ln x}{2(x - 1)} = \frac{1}{2}$
- $\tan\alpha = \frac{dy}{dx} = \frac{\dot{y}}{\dot{x}} = \frac{f'(\theta)\sin\theta + f(\theta)\cos\theta}{f'(\theta)\cos\theta - f(\theta)\sin\theta} = \frac{f'(\theta)\tan\theta + f(\theta)}{f'(\theta) - f(\theta)\tan\theta}$
- $\tan\varphi = \tan(\alpha - \theta) = \frac{\tan\alpha - \tan\theta}{1 + \tan\alpha\tan\theta} = \frac{f(\theta)}{f'(\theta)}.$
- $\ln 2^{n} + \ln\left| \cos\frac{x}{2^{n}} \right| + \ln\left| \cos\frac{x}{2^{n - 1}} \right| + \ldots + \ln\left| \cos\frac{x}{2} \right| = \ln|\sin x| - \ln\left| \sin\frac{x}{2^{n}} \right|$
- $\frac{1}{2^{n}} \cdot \frac{- \sin\frac{x}{2^{n}}}{\cos\frac{x}{2^{n}}} + \frac{1}{2^{n - 1}} \cdot \frac{- \sin\frac{x}{2^{n - 1}}}{\cos\frac{x}{2^{n - 1}}} + \ldots + \frac{1}{2} \cdot \frac{- \sin\frac{x}{2}}{\cos\frac{x}{2}} = \frac{\cos x}{\sin x} - \frac{1}{2^{n}} \cdot \frac{\cos\frac{x}{2^{n}}}{\sin\frac{x}{2^{n}}},$
- $\frac{1}{2}\tan\frac{x}{2} + \frac{1}{4}\tan\frac{x}{4} + \ldots + \frac{1}{2^{n}}\tan\frac{x}{2^{n}} = \frac{1}{2^{n}}\cot\frac{x}{2^{n}} - \cot x$
- $R - vt = R\tan\left( \frac{\pi}{4} - \theta \right)$
- $S = 2R\theta$
- $$
\left\{ \begin{matrix}
v = R\sec^{2}\left( \frac{\pi}{4} - \theta \right)\frac{d\theta}{dt} \\
\frac{ds}{dt} = 2R\frac{d\theta}{dt} \\
\frac{ds}{dt} = 2v\cos^{2}\left( \frac{\pi}{4} - \theta \right)
\end{matrix} \right.\
$$
- $(1 - x^{2})y^{''} - xy' = - \beta^{2}y$
- $y^{(n + 1)}(0) = \lbrack(n - 1)^{2} - \beta^{2})\rbrack y^{(n - 1)}(0)$

## 二级结论与解题套路
- 任取一数 $c$ ，使 $\max\{ f(x_{1}),f(x_{3})\} < c < f(x_{2})$ ，由介值定理知： $\exists\xi_{1} \in (x_{1},x_{2})$ 和 $\xi_{2} \in (x_{2},x_{3})$ ，使得 $f(\xi_{1}) = c = f(\xi_{2})$ 。这与 $f$ 是一一对应的相矛盾，故 $f$ 是严格单调的。
- 则 $g(a) = g(b) = g(x) = 0$ ，由罗尔定理知必然存在 $a < \alpha < x < \beta < b$ 使得 $g'(\alpha) = g'(\beta) = 0$ 。再用一次罗尔定理，推得必存在 $\alpha < \xi < \beta$ 使得 $g''(\xi) = 0$ 。按照第一行展开即得所求。
- 取辅助函数 $F(x) = f(a) - f(x) + \frac{1}{2}(x - a)(f'(a) + f'(x)) - \frac{(x - a)^{3}}{12}k$ ，由（\*）式得 $F(b) = 0$ ，又 $F(x)$ 在(0,1)内可导， $F(a) = 0$ ，在\[a,b\]上应用罗尔定理，推知必 $\exists\eta \in (a,b)$ ，使得 $F'(\eta) = 0$ 。由于
- 所以 $F'(a) = 0$ 。由于 $F'(x)$ 在 $(0,1)$ 上可导， $F'(a) = F'(\eta) = 0$ ，对函数 $F'(x)$ 在 $\lbrack a,\eta\rbrack$ 上应用罗尔定理，推知必 $\exists\xi \in (a,\eta) \subset (a,b)$ ，使得 $(F'(x))'|_{\xi} = F''(\xi) = 0$ 。因为
- 假定 $P(x)$ 恰有 n 个大于 1 的零点 $a_{i}$ ，且 $a_{1} < a_{2} < \cdots < a_{n}$ ，则由罗尔定理可见 $F(x)$ 有 n-1 个零点 $b_{i}$ ， $G(x)$ 有 n 个零点 $c_{i}$ ，它们满足
- 10. 证明 方法1 由拉格朗日公式得
- 方法2 设 $G(x) = (f(x))^{2} + (f'(x))^{2}$ 和 $H(x) = f(x) + f''(x),( - 2 \leq x \leq 2)$ . 显然 $G'(x) = 2f'(x)H(x)$ . 因为 $H$ 是连续的，只要证明 $H$ 改变符号就够了.

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11745 | 切片: puheping_vol2_ch005_p4*