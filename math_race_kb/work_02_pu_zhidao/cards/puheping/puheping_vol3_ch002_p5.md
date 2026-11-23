# 卡片: puheping_vol3_ch002_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 D 全国大学生数学竞赛试题（非数学类）
卷/分册: vol3 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
 = \cos\frac{\theta}{2} \cdot \cos\frac{\theta}{2^{2}}\ldots\cos\frac{\theta}{2^{n - 1}} \cdot \frac{1}{2}\sin\frac{\theta}{2^{n - 1}} \cdot \frac{1}{\sin\frac{\theta}{2^{n}}} \\
 = \cos\frac{\theta}{2} \cdot \cos\frac{\theta}{2^{2}}\ldots\cos\frac{\theta}{2^{n - 2}} \cdot \frac{1}{2^{2}}\sin\frac{\theta}{2^{n - 2}} \cdot \frac{1}{\sin\frac{\theta}{2^{n}}} = \frac{\sin\theta}{2^{n}\sin\frac{\theta}{2^{n}}}
\end{matrix}
$$
- $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}\frac{\sin\theta}{2^{n}\sin\frac{\theta}{2^{n}}} = \frac{\sin\theta}{\theta}.$
- $D_{1} = \left\{ (x,y) \mid 0 \leq x \leq \frac{1}{2},0 \leq y \leq 2 \right\},D_{2} = \left\{ (x,y) \mid \frac{1}{2} \leq x \leq 2,0 \leq y \leq \frac{1}{x} \right\},$
- $D_{3} = \left\{ (x,y) \mid \frac{1}{2} \leq x \leq 2,\frac{1}{x} \leq y \leq 2 \right\}$
- $\iint_{D_{1} \cup D_{2}}^{}dxdy = 1 + \int_{\frac{1}{2}}^{2}\frac{dx}{x} = 1 + 2\ln 2,\quad\iint_{D_{3}}^{}dxdy = 3 - 2\ln 2,$
- $\iint_{D}^{}{sgn}(xy - 1)dxdy = \iint_{D_{3}}^{}dxdy - \iint_{D_{2}\bigcup D_{3}}^{}dxdy = 2 - 4\ln 2.$
- $\int_{0}^{x}S(t)dt = \sum_{n = 1}^{\infty}{\int_{0}^{x}\frac{2n - 1}{2^{n}}}t^{2n - 2}dt = \sum_{n = 1}^{\infty}\frac{x^{2n - 1}}{2^{n}} = \frac{x}{2}\sum_{n = 1}^{\infty}\left( \frac{x^{2}}{2} \right)^{n - 1} = \frac{x}{2 - x^{2}}$
- $S(x) = \left( \frac{x}{2 - x^{2}} \right)' = \frac{2 + x^{2}}{\left( 2 - x^{2} \right)^{2}},x \in ( - \sqrt{2},\sqrt{2})$
- $\sum_{n = 1}^{\infty}\frac{2n - 1}{2^{2n - 1}} = \sum_{n = 1}^{\infty}\frac{2n - 1}{2^{n}}\left( \frac{1}{\sqrt{2}} \right)^{2n - 2} = S\left( \frac{1}{\sqrt{2}} \right) = \frac{10}{9}$
- $\left| \frac{a_{1} + \cdots + a_{n}}{n} - a \right| \leq \frac{N_{1}(M + |a|)}{n} \cdot \frac{\varepsilon}{2} + \frac{(n - N_{1})}{n} \cdot \frac{\varepsilon}{2} < \varepsilon$
- $\lim_{n \rightarrow \infty}\frac{a_{1} + a_{2} + \cdots + a_{n}}{n} = a$
- $\lim_{n \rightarrow \infty}\frac{\mathbf{A}_{1}^{(i)} + \mathbf{A}_{2}^{(i)} + \cdots + \mathbf{A}_{n}^{(i)}}{n} = \lambda$
- $\lim_{n \rightarrow \infty}\frac{a_{(n + 1)p + i}}{(n + 1)p + i} = \lim_{n \rightarrow \infty}\frac{n}{(n + 1)p + i} \cdot \frac{a_{(n + 1)p + i}}{n} = \frac{\lambda}{p}$
- $f(x) = f(0) + \frac{1}{2}f^{''}(0)x^{2} + \frac{1}{6}f^{'''}(\eta)x^{3},x \in \lbrack - 1,1\rbrack,\eta\text{介于}0\text{与}x\text{之间}$
- $0 = f(0) + \frac{1}{2}f^{''}(0) - \frac{1}{6}f^{'''}(\eta_{1}),( - 1 < \eta_{1} < 0)$
- $1 = f(0) + \frac{1}{2}f^{''}(0) + \frac{1}{6}f^{'''}(\eta_{2}),\quad(0 < \eta_{2} < 1)$
- $f^{'''}(\eta_{1}) + f^{'''}(\eta_{2}) = 6$
- $m \leq \frac{1}{2}\lbrack f^{'''}(\eta_{1}) + f^{'''}(\eta_{2})\rbrack \leq M$
- $f^{'''}(x_{0}) = \frac{1}{2}\lbrack f^{'''}(\eta_{1}) + f^{'''}(\eta_{2})\rbrack = 3$
- $F_{x} = \int_{a}^{+ \infty}\frac{Gm\rho xdx}{\left( h^{2} + x^{2} \right)^{3/2}} = \frac{Gm\rho}{2}\int_{a}^{+ \infty}\frac{d\left( x^{2} \right)}{\left( h^{2} + x^{2} \right)^{3/2}} = - Gm\rho\left( h^{2} + x^{2} \right)^{- 1/2}|_{a}^{+ \infty} = \frac{Gm\rho}{\sqrt{h^{2} + a^{2}}}$

## 二级结论与解题套路
- 由连续函数的介值定理知，至少存在一点 $x_{0} \in \lbrack\eta_{1},\eta_{2}\rbrack \subset ( - 1,1)$ ，使得
- 由罗尔定理知，对于自然数 $n$ ，在 $\left\lbrack \frac{1}{2^{n + 1}},\frac{1}{2^{n}} \right\rbrack$ 上，存在 $\xi_{n}^{(1)} \in \left( \frac{1}{2^{n + 1}},\frac{1}{2^{n}} \right)$ ，使得
- 在 $\left\lbrack \xi_{n + 1}^{(1)},\xi_{n}^{(1)} \right\rbrack(n = 1,2,\cdots)$ 上，对 $f'(x)$ 应用罗尔定理，则存在 $\xi_{n}^{(2)} \in (\xi_{n + 1}^{(1)},\xi_{n}^{(1)})$ ，使得 $f''(\xi_{n}^{(2)}) = 0$ ，且 $\xi_{n}^{(2)} \rightarrow 0(n \

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11662 | 切片: puheping_vol3_ch002_p5*