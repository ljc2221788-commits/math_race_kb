# 卡片: puheping_vol2_ch005_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p7
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
\lim_{x \rightarrow 0^{+}}\frac{\int_{0}^{u(x)}f(t)dt}{\int_{0}^{x}f(t)dt} = \lim_{x \rightarrow 0^{+}}\frac{f\lbrack u(x)\rbrack \cdot u'(x)}{f(x)} = \lim_{x \rightarrow 0^{+}}\left( \frac{\left\lbrack \frac{1}{2}f^{''}(0)u^{2}(x) + o(x^{2}) \right\rbrack}{f(x)} \cdot \frac{f(x)f^{''}(x)}{\left\lbrack f'(x) \right\rbrack^{2}} \right) \\
 = \lim_{x \rightarrow 0^{+}}\frac{\left\lbrack \frac{1}{2}f^{''}(0)u^{2}(x) + o(x^{2}) \right\rbrack f^{''}(x)}{\left\lbrack f^{''}(0)x + o(x) \right\rbrack^{2}} = \lim_{x \rightarrow 0^{+}}\frac{\left\lbrack \frac{1}{2}f^{''}(0)\left( \frac{x}{2} \right)^{2} + o(x^{2}) \right\rbrack f^{''}(x)}{\left\lbrack f^{''}(0)x + o(x) \right\rbrack^{2}} = \frac{1}{8}
\end{matrix}
$$
- $h'(x) - 2xh(x) = 1.$
- $h(x) = \frac{p(x)}{q(x)}$
- $h'(x) = \frac{p'(x)q(x) - p(x)q'(x)}{q(x)^{2}}$
- $$
\begin{aligned}
 & \lim_{n \rightarrow \infty}\left\lbrack \int_{a}^{b}f(x)dx - \frac{b - a}{n}\sum_{k = 1}^{n}f\left( a + \frac{k(b - a)}{n} \right) \right\rbrack = \lim_{n \rightarrow \infty}\left\lbrack \sum_{k = 1}^{n}{\int_{x_{k - 1}}^{x_{k}}f}(x)dx - \sum_{k = 1}^{n}hf(x_{k}) \right\rbrack \\
 & \quad = \lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}{\int_{x_{k - 1}}^{x_{k}}\lbrack}f(x) - f(x_{k})\rbrack dx = \lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}{\int_{x_{k - 1}}^{x_{k}}\frac{f(x) - f(x_{k})}{x - x_{k}}} \cdot (x - x_{k})dx \\
 & \quad\frac{\text{积分第一中值定理}}{\xi_{k} \in (x_{k - 1},x_{k})}\lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}\frac{f(\xi_{k}) - f(x_{k})}{\xi_{k} - x_{k}}\int_{x_{k - 1}}^{x_{k}}(x - x_{k})dx \\
 & \quad\frac{\text{拉格朗日中值定理}}{\eta_{k}\text{在}\xi_{k}\text{与}x_{k}\text{之}}\lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}f'(\eta_{k})\left( - \frac{1}{2} \right)(x_{k} - x_{k - 1})^{2} \\
 & \quad = - \frac{1}{2}\lim_{n \rightarrow \infty}(b - a)\sum_{k = 1}^{n}f'(\eta_{k})h = - \frac{b - a}{2}\int_{a}^{b}f'(x)dx = \frac{b - a}{2}\lbrack f(a) - f(b)\rbrack
\end{aligned}
$$
- $F(x) = \int_{1}^{x}acdt \cdot \int_{1}^{x}bddt - \int_{1}^{x}addt \cdot \int_{1}^{x}bcdt$
- $F'(x) = ac\int_{1}^{x}bddt + bd\int_{1}^{x}acdt - ad\int_{1}^{x}bcdt - bc\int_{1}^{x}addt$
- $F^{''}(x) = (ac)'\int_{1}^{x}bddt + (bd)'\int_{1}^{x}acdt - (ad)'\int_{1}^{x}bcdt - (bc)'\int_{1}^{x}addt$
- $$
\begin{aligned}
F^{'''}(x) & = (ac)^{''}\int_{1}^{x}bddt + (bd)^{''}\int_{1}^{x}acdt - (ad)^{''}\int_{1}^{x}bcdt - (bc)^{''}\int_{1}^{x}addt + \\
 & (ac)'bd + (bd)'ac - (ad)'bc - (bc)'ad
\end{aligned}
$$
- $\int_{0}^{1}g(x)dx\overset{x = nt}{=}n\int_{0}^{\frac{1}{n}}g(nt)dt = n\int_{\frac{m}{n}}^{\frac{m + 1}{n}}g(nx)dx\quad(g(x)\text{以}1\text{为周期})$
- $\sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\frac{1}{n}\int_{0}^{1}g(x)dx = \sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\int_{\frac{m}{n}}^{\frac{m + 1}{n}}g(nx)dx$
- $\left| \int_{0}^{1}f(x)g(nx)dx - \sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\frac{1}{n}\int_{0}^{1}g(x)dx \right| = \left| \sum_{m = 0}^{n - 1}{\int_{\frac{m}{n}}^{\frac{m + 1}{n}}f}(x)g(nx)dx - \sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\int_{\frac{m}{n}}^{\frac{m + 1}{n}}g(nx)dx \right|$
- $\leq \sum_{m = 0}^{n - 1}{\int_{\frac{m}{n}}^{\frac{m + 1}{n}}\left| f(x) - f\left( \frac{m}{n} \right) \right|}|g(nx)|dx.$
- $\sum_{m = 0}^{n - 1}{\int_{\frac{m}{n}}^{\frac{m + 1}{n}}\left| f(x) - f\left( \frac{m}{n} \right) \right|}|g(nx)|dx < \sum_{m = 0}^{n - 1}{\int_{\frac{m}{n}}^{\frac{m + 1}{n}}\varepsilon}|g(nx)|dx = \varepsilon\int_{0}^{1}|g(x)|dx$
- $\lim_{n \rightarrow \infty}\int_{0}^{1}f(x)g(nx)dx = \left( \int_{0}^{1}f(x)dx \right)\left( \int_{0}^{1}g(x)dx \right)$
- $\int_{0}^{1}\frac{L(x,y)f(y)}{f(x)}dy = 1$
- $\int_{0}^{1}\left( \frac{L(x,y)f(y)}{f(x)} \right)\frac{g(y)}{f(y)}dy = \frac{g(x)}{f(x)}$
- $\int_{0}^{1}\left( \frac{L(x,y)f(y)}{f(x)} \right)\left( \frac{g(y)}{f(y)} - \frac{g(x)}{f(x)} \right)dy = 0$
- $\int_{0}^{1}\left( \frac{L(x,y)f(y)}{f(x)} \right)\left( \frac{g(y)}{f(y)} - \frac{g(x)}{f(x)} \right)dy = \left( \frac{g\left( y_{0} \right)}{f\left( y_{0} \right)} - \frac{g(x)}{f(x)} \right)\int_{0}^{1}\left( \frac{L(x,y)f(y)}{f(x)} \right)dy = 0$
- $g(x) = Cf(x) = C\int_{0}^{1}g(y)K(x,y)dy = C^{2}\int_{0}^{1}f(y)K(x,y)dy = C^{2}g(x)$

## 二级结论与解题套路
- 9.  证明 假设 $\int e^{- x^{2}}dx$ 是初等函数，则由刘维尔定理知，存在有理函数 $h(x)$ 使得 $\int e^{- x^{2}}dx = h(x)e^{- x^{2}}$ ，因此 $\frac{d}{dx}(h(x)e^{- x^{2}}) = e^{- x^{2}}$ ，即
- & \quad\frac{\text{积分第一中值定理}}{\xi_{k} \in (x_{k - 1},x_{k})}\lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}\frac{f(\xi_{k}) - f(x_{k})}{\xi_{k} - x_{k}}\int_{x_{k - 1}}^{x_{k}}(x - x_{k})dx \\
- & \quad\frac{\text{拉格朗日中值定理}}{\eta_{k}\text{在}\xi_{k}\text{与}x_{k}\text{之}}\lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}f'(\eta_{k})\left( - \frac{1}{2} \right)(x_{k} - x_{k - 1})^{2} \\
- 由于 $\frac{L(x,y)f(y)}{f(x)} > 0$ ，由积分第一中值定理知， $\exists y_{0} \in (0,1)$ ，使
- 方法 1 用反证法. 假设 $f(\theta)$ 在 $(0,\pi)$ 内只有一个零点 $\theta_{0}$ ，则 $f(\theta)$ 在 $(0,\theta_{0})$ 和 $(\theta_{0},\pi)$ 上取不同的符号（且不等于零），否则与 $\int_{0}^{\pi}f(\theta)\sin\theta\, d\theta = 0$ 矛盾. 这样，函数 $\sin(\theta - \theta_{0})f
- 方法2 令 $F(x) = \int_{0}^{x}f(\theta)\sin\theta d\theta$ ，则 $F(0) = F(\pi) = 0$ ．由已知条件，有
- 由积分中值定理知， $\exists\xi \in (0,\pi)$ ，使 $F(\xi)\csc^{2}\xi = 0 \Rightarrow F(\xi) = 0$ 。对 $F(x)$ 在区间 $\lbrack 0,\xi\rbrack$ 与 $\lbrack\xi,\pi\rbrack$ 上应用罗尔定理，则可得 $f(\theta)$ 在 $(0,\pi)$ 至少有两个零点。
- 注意到 $\cos(\theta + \pi) = - \cos\theta,\quad\sin(\theta + \pi) = - \sin\theta$ ，由①式可得
- 应用(1)证得的结论即知 $f(\theta) = g^{3}(\theta) - g^{3}(\theta + \pi)$ 在 $(0,\pi)$ 内至少有两个零点，即方程 $g(\theta) = g(\theta + \pi)$ 在 $(0,\pi)$ 内至少有两个根.
- 若 $\int_{a}^{b}f(x)dx > 0$ ，因为 $f'(x)$ 在 $\lbrack a,b\rbrack$ 上连续，可设 $M = \max_{a \leq x \leq b}|f'(x)|$ .由拉格朗日中值定理知：
- 17. 证明 取 N \> 10000 (b - a)，则有 $\int_{a}^{b}\left\lbrack f_{1}^{2}(x) + f_{2}^{2}(x) + \cdots + f_{N}^{2}(x) \right\rbrack dx = N$ 。由积分中值定理知， $\exists x_{0} \in (a,b)$ 使 $f_{1}^{2}(x_{0}) + f_{2}^{2}(x_{0}) + \cdots + f_

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11742 | 切片: puheping_vol2_ch005_p7*