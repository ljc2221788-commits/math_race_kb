# 卡片: zhidao_vol1_ch007_p6
来源书名: 《大学数学竞赛指导》
章节: 数学分析
卷/分册: vol1 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId93.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $B(p + 1,q + 1) = \frac{q}{p + q + 1}B(p + 1,q).$
- $\Gamma(p) = 2\int_{0}^{\infty}u^{2p - 1}e^{- u^{2}}du,$
- $$
\begin{aligned}
\Gamma(p)\Gamma(q) & = 4\int_{0}^{\infty}u^{2p - 1}e^{- u^{2}}du\int_{0}^{\infty}v^{2q - 1}e^{- u^{2}}dv \\
 & = 4\int_{0}^{\infty}{\int_{0}^{\infty}u^{2p - 1}}v^{2q - 1}e^{- u^{2} - v^{2}}dudv \\
 & = 4\int_{0}^{\frac{\pi}{2}}d\varphi\int_{0}^{\infty}\rho^{2(p + q - 1)}\cos^{2p - 1}\varphi\sin^{2q - 1}\varphi e^{- \rho^{2}}d\rho,
\end{aligned}
$$
- $B(p,q) = \int_{0}^{1}x^{p - 1}(1 - x)^{q - 1}dx = 2\int_{0}^{\frac{\pi}{2}}(\cos\varphi)^{2p - 1}(\sin\varphi)^{2q - 1}d\varphi,$
- $\Gamma(p)\Gamma(q) = 2B(p,q)\int_{0}^{\infty}\rho^{2(p + q) - 1}e^{- \rho^{2}}d\rho,$
- $\Gamma(p + q) = \int_{0}^{\infty}x^{p + q - 1}e^{- x}dx = 2\int_{0}^{\infty}\rho^{2(p + q) - 1}e^{- \rho^{2}}d\rho,$
- $B(p,q) = \frac{\Gamma(p)\Gamma(q)}{\Gamma(p + q)}.$
- $$
\begin{aligned}
F(x) & = \int_{x}^{x + 1}f(t)dt = \sum_{i = 0}^{n - 1}{\int_{x + \frac{i}{n}}^{x + \frac{i + 1}{n}}f}(t)dt = \frac{1}{n}\sum_{i = 0}^{n - 1}f\left( x + \frac{i}{n} + \frac{\theta_{i}}{n} \right) \\
 & = \frac{1}{n}\sum_{i = 0}^{n - 1}f\left( x + \frac{i}{n} \right) + \frac{1}{n}\sum_{i = 0}^{n - 1}\left( f\left( x + \frac{i}{n} + \frac{\theta_{i}}{n} \right) - f\left( x + \frac{i}{n} \right) \right),
\end{aligned}
$$
- $\int_{a}^{b}e^{|t - x|}f(x)dx \leq 1,$
- $\int_{a}^{b}dt\int_{a}^{b}e^{- |t - x|}f(x)dx \leq b - a.$
- $\int_{a}^{b}dt\int_{a}^{b}e^{- |t - x|}f(x)dx = \int_{a}^{b}f(x)\int_{a}^{b}e^{- |t - x|}dtdx,$
- $\int_{a}^{b}e^{- |t - x|}dt = \int_{a}^{x}e^{t - x}dt + \int_{x}^{b}e^{x - t}dt = 2 - e^{a - x} - e^{x - b},$
- $\int_{a}^{b}f(x)(2 - e^{a - x} - e^{x - b})dx \leq b - a,$
- $\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + \frac{1}{2}\left\lbrack \int_{a}^{b}e^{a - x}f(x)dx + \int_{a}^{b}e^{x - b}f(x)dx \right\rbrack.$
- $\int_{a}^{b}e^{a - x}f(x)dx = \int_{a}^{b}e^{- |x - a|}f(x)dx \leq \int_{- \infty}^{+ \infty}e^{- |x - a|}f(x)dx \leq 1,$
- $\int_{a}^{b}e^{x - b}f(x)dx \leq 1.$
- $\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + 1.$
- $f(a + h) = f(a) + f'(a)h + \ldots + \frac{1}{n!}f^{(n)}(a + \theta h)h^{n},$
- $f(a + h) = f(a) + f'(a)h + \ldots + \frac{1}{n!}f^{(n)}(a)h^{n} + \frac{1}{(n + 1)!}f^{(n + 1)}(a + \theta_{1}h)h^{n + 1},$
- $\frac{h^{n}}{n!}f^{(n)}(a + \theta h) = \frac{h^{n}}{n!}f^{(n)}(a) + \frac{h^{n + 1}}{(n + 1)!}f^{(n + 1)}(a + \theta_{1}h),$

## 二级结论与解题套路
- 对 $f^{(n)}(x)$ 在以 $a$ 和 $a + \theta h$ 为端点的闭区间上应用拉格朗日中值定理，有

## 典型例题一句话思路索引 (书名 | 章节)
- 例 8.16 $f_{n}(x) = \sum_{i = 1}^{n}\frac{1}{n}f\left( x + \frac{i}{n} \right)$ ，其中 $f(x) = \int_{0}^{\infty}\frac{t^{2}}{1 + t^{x}}dt$ ， — 明： 函数列 $f_{n}(x)(n = 1,2,\cdots)$ 在 $\lbrack 4,A\rbrack(A \geq 4)$ 上一致收敛. [《大学数学竞赛指导》 | 数学分析]
- 例8.17 函数 $f(x)$ 在整个数轴上连续并且 $f(x) > 0$ ，已知对所有的 $t$ $\int_{- \infty}^{+ \infty}e^{- |t - x|}f(x)dx \leq 1 — 明： $\forall a,b(a < b),\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + 1$ 成立. [《大学数学竞赛指导》 | 数学分析]
- 例8.18 设 $f^{(n + 1)}(x)$ 在点 $\mathbf{a}$ 的某邻域内连续， — 明： $\lim_{h \rightarrow 0}\theta = \frac{1}{n + 1}$ [《大学数学竞赛指导》 | 数学分析]

---
*字符数: 4748 | 切片: zhidao_vol1_ch007_p6*