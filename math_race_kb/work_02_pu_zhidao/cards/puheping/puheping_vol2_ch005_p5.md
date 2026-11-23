# 卡片: puheping_vol2_ch005_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId163.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $G(g) = G(0) + 2\int_{0}^{g}f'(x)H(x)dx \geq G(0) = 4$
- $f\left( x_{0} \right) = f( - 1.5) + f'(\xi)\left( x_{0} + 1.5 \right) \geq 2$
- $f'\left( \xi_{1} \right) = \frac{f\left( x_{1} \right) - f\left( x_{2} \right)}{x_{1} - x_{2}} > 0,\quad f'\left( \xi_{2} \right) = \frac{f\left( x_{3} \right) - f\left( x_{1} \right)}{x_{3} - x_{1}} < 0$
- $k^{s + 1} - (k - 1)^{s + 1} = (s + 1)\xi_{1}^{s} < (s + 1)k^{s},(\xi_{1} \in (k - 1,k))$
- $(k - 1)^{s + 1} - k^{s + 1} = (s + 1)\xi_{2}^{s} < (s + 1)k^{s},(\xi_{2} \in (k,k + 1))$
- $\frac{k^{s + 1} - (k - 1)^{s + 1}}{s + 1} < k^{s} < \frac{(k + 1)^{s + 1} - k^{s + 1}}{s + 1}\quad(k = 1,2,\ldots)$
- $\frac{n^{s + 1}}{s + 1} < 1^{s} + 2^{s} + \ldots + n^{s} < \frac{(n + 1)^{s + 1} - 1}{s + 1} < \frac{(n + 1)^{s + 1}}{s + 1}$
- $\lim_{x \rightarrow 0}u = \lim_{x \rightarrow 0}\left( x - \frac{f(x)}{f'(x)} \right) = - \lim_{x \rightarrow 0}\frac{\frac{f(x) - f(0)}{x}}{\frac{f'(x) - f'(0)}{x}} = \frac{f'(0)}{f^{''}(0)} = 0$
- $f(x) = f(0) + f'(0)x + \frac{f^{''}(0)}{2}x^{2} + o\left( x^{2} \right) = \frac{f^{''}(0)}{2}x^{2} + o\left( x^{2} \right)$
- $$
\begin{matrix}
\lim_{x \rightarrow 0}\frac{u}{x} = 1 - \lim_{x \rightarrow 0}\frac{f(x)}{xf'(x)} = 1 - \lim_{x \rightarrow 0}\frac{\frac{f^{''}(0)}{2}x^{2} + o(x^{2})}{xf'(x)} \\
 = 1 - \frac{1}{2}\lim_{x \rightarrow 0}\frac{f^{''}(0) + o(1)}{\underline{f'(x) - f'(0)}} = 1 - \frac{1}{2} \cdot \frac{f^{''}(0)}{f^{''}(0)} = \frac{1}{2}
\end{matrix}
$$
- $\lim_{x \rightarrow 0}\frac{xf(u)}{uf(x)} = \lim_{x \rightarrow 0}\frac{x\left( \frac{f^{''}(0)}{2}u^{2} + o\left( u^{2} \right) \right)}{u\left( \frac{f^{''}(0)}{2}x^{2} + o\left( x^{2} \right) \right)} = \lim_{x \rightarrow 0}\frac{\frac{f^{''}(0)}{2}u + o(u)}{\frac{f^{''}(0)}{2}x + o(x)} = \frac{1}{2}$
- $f(x) = f(0) + f'(0)x + \ldots + \frac{f^{(n)}(0)}{n!}x^{n} + \frac{f^{(n + 1)}(\theta'x)}{(n + 1)!}x^{n + 1},0 < \theta' < 1$
- $f(x) = f(0) + f'(0)x + \ldots + \frac{f^{(n - 1)}(0)}{(n - 1)!}x^{n} + \frac{f^{(n)}(\theta x)}{n!}x^{n},0 < \theta < 1$
- $\frac{f^{(n)}(\theta x)}{n!}x^{n} = \frac{f^{(n)}(0)}{n!}x^{n} + \frac{f^{(n + 1)}(\theta'x)}{(n + 1)!}x^{n + 1}$
- $f^{(n)}(\theta x) = f^{(n)}(0) + f^{(n + 1)}(\theta_{1}\theta x) \cdot \theta x,0 < \theta_{1} < 1$
- $\frac{f^{(n)}(0) + f^{(n + 1)}\left( \theta_{1}\theta x \right)\theta x}{n!} = \frac{f^{(n)}(0)}{n!} + \frac{f^{(n + 1)}\left( \theta'x \right)}{(n + 1)!}x$
- $\lim_{x \rightarrow 0}f^{(n + 1)}\left( \theta_{1}\theta x \right) \cdot \theta = \frac{1}{n + 1}\lim_{x \rightarrow 0}f^{(n + 1)}\left( \theta'x \right) \Rightarrow f^{(n + 1)}(0) \cdot \lim_{x \rightarrow 0}\theta = \frac{1}{n + 1}f^{(n + 1)}(0)$
- $f^{(n + 1)}(0) = \lim_{x \rightarrow 0}\frac{f^{(n)}(\theta x) - f^{(n)}(0)}{\theta x} = \lim_{x \rightarrow 0}\frac{n!\left\lbrack f(x) - f(0) - f'(0)x - \cdots - \frac{f^{(n - 1)}(0)}{(n - 1)!}x^{n - 1} \right\rbrack - f^{(n)}(0)x^{n}}{\theta x^{n + 1}}$
- $f^{(n + 1)}(0) = \lim_{x \rightarrow 0}\frac{f^{(n)}(x) - f^{(n)}(0)}{\theta(n + 1)x} = \lim_{x \rightarrow 0}\frac{f^{(n + 1)}(0)}{\theta(n + 1)}$
- $\frac{p}{q} = 1 - \frac{1}{3!} + \frac{1}{5!} - \frac{1}{7!} + \ldots + \frac{( - 1)^{n - 1}}{(2n - 1)!} + \frac{( - 1)^{n}}{(2n + 1)!}\cos\xi$

## 二级结论与解题套路
- 由于 $|f(g)| \leq 1$ ，这就推出 $f'(g) \geq \sqrt{3}$ ，则 $f'(x)$ 的连续性告诉我们，存在一个 $a > 0$ 使得对于 $0 \leq x < g + a,f'(x) \geq 1$ 。这与 $g$ 的定义相矛盾，因此 $S$ 是空集。现在对于所有 $x$ 有 $f'(x) \geq 1$ ，取 $x_{0} \in (1.5,2)$ ，由拉格朗日中值定理，有
- 11. 证明 （1）已知 $f(a + 1) = 0$ ，若在 $(a + 1, + \infty) \subset (a, + \infty)$ 内， $f(x) \equiv 0$ ，则 $f''(x) \equiv 0$ 每个 $x$ 点都可以取作 $\xi$ ，使 $f''(\xi) \equiv 0$ ，因此结论成立.
- 在 $x_{1}$ 的左侧，存在 $x_{2}$ ，当满足 $a + 1 < x_{2} < x_{1}$ 时，有 $f(x_{2}) < f(x_{1})$ 。在 $x_{1}$ 的右侧，存在 $x_{3}$ ，当满足 $x_{1} < x_{3} < + \infty$ 时，也有 $f(x_{3}) < f(x_{1})$ 。于是由拉格朗日微分中值定理得：存在 $\xi_{1} \in (x_{2},x_{1})$ ， $\xi_{
- 补充定义 $f(a) = 0$ ，又知 $f(a + 1) = 0$ ，所以 $f(x)$ 在 $\lbrack a,a + 1\rbrack$ 上满足罗尔定理条件.
- 于是存在 $\xi_{4} \in (a,a + 1)$ ，使 $f'(\xi_{4}) = 0$ 。因此，导函数 $f'(x)$ 在区间 $\lbrack\xi_{3},\xi_{4}\rbrack$ 上仍满足罗尔定理条件。故存在 $\xi \in \lbrack\xi_{4},\xi_{3}\rbrack \subset (a, + \infty)$ ，使 $\lbrack f'(x)\rbrack'|_{x = \xi} = 0$
- 12. 证明 $f(x) = x^{s + 1}$ 显然 $f(x)$ 在任意闭区间上满足拉格朗日定理的条件. 对 $f(x)$ 分别在区间 $\lbrack k - 1,k\rbrack$ , $\lbrack k,k + 1\rbrack$ 上应用拉格朗日定理, 有
- 14. 解 方法1 将 $f(x)$ 在 $x = 0$ 点作 $n$ 阶泰勒展开，得
- 方法2 由 $f(x) = f(0) + f'(0)x + \ldots + \frac{f^{(n - 1)}(0)}{(n - 1)!}x^{n - 1} + \frac{f^{(n)}(\theta x)}{n!}x^{n}$ ，得
- 21. 证明 方法1 固定 $c$ ，令 $g(x) = f(x) - f'(x)(x - c) + f''(x)(x - c)^{2}/2$ ，那么
- 由中值定理知，存在 $\theta \in (c - y,c + y)$ ，满足

## 典型例题一句话思路索引 (书名 | 章节)
- 例28 同类型的问题 — 设 $0 < a < b$ ， $f(x) = \left( \frac{x}{a} - 1 \right)^{2} + \ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录B 各章综合题解答]

---
*字符数: 11730 | 切片: puheping_vol2_ch005_p5*