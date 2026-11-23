# 卡片: puheping_vol2_ch005_p10
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p10
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId176.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId179.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $ax_{0} = m_{1}y_{1} + ax_{1} = (m_{1}k + a)x_{1}$
- $x_{1} = \frac{ax_{0}}{m_{1}k + a}$
- $x_{2} = \frac{ax_{1}}{m_{2}k + a}$
- $x_{3} = \frac{ax_{2}}{m_{3}k + a}$
- $x_{3} = \frac{a^{3}x_{0}}{(m_{1}k + a)(m_{2}k + a)(m_{3}k + a)}$
- $u = u(m_{1},m_{2},m_{3}) = (m_{1}k + a)(m_{2}k + a)(m_{3}k + a)(m_{1},m_{2},m_{3} > 0)$
- $$
\begin{aligned}
 & \text{令}L(m_{1},m_{2},m_{3},\lambda) = (m_{1}k + a)(m_{2}k + a)(m_{3}k + a) + \lambda(m_{1} + m_{2} + m_{3} - m) \\
 & \text{由}\left\{ \begin{matrix}
L_{m_{1}} = k(m_{2}k + a)(m_{3}k + a) + \lambda = 0 \\
L_{m_{2}} = k(m_{1}k + a)(m_{3}k + a) + \lambda = 0 \\
L_{m_{3}} = k(m_{1}k + a)(m_{2}k + a) + \lambda = 0 \\
L_{\lambda} = m_{1} + m_{2} + m_{3} - m = 0
\end{matrix}, \right.\ \text{解得}m_{1} = m_{2} = m_{3} = \frac{m}{3}.
\end{aligned}
$$
- $\iint_{D}^{}\frac{a\sqrt{f(x)} + b\sqrt{f(y)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma = \iint_{D}^{}\frac{a\sqrt{f(y)} + b\sqrt{f(x)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma$
- $$
\begin{aligned}
\iint_{D}^{}\frac{a\sqrt{f(x)} + b\sqrt{f(y)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma & = \frac{1}{2}\left\lbrack \iint_{D}^{}\frac{a\sqrt{f(x)} + b\sqrt{f(y)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma + \iint_{D}^{}\frac{a\sqrt{f(y)} + b\sqrt{f(x)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma \right\rbrack \\
 & = \frac{1}{2}\iint_{D}^{}(a + b)d\sigma = \frac{a + b}{2}\pi
\end{aligned}
$$
- $$
\begin{matrix}
I = 2\left\lbrack \int_{0}^{\sqrt{2}}dx\int_{x^{2} + 1}^{x^{2} + 2}dy + \int_{\sqrt{2}}^{\sqrt{3}}dx\int_{x^{2} + 1}^{4}dy \right\rbrack \\
\quad + 2\sqrt{2}\left\lbrack \int_{0}^{1}dx\int_{x^{2} + 2}^{x^{2} + 3}dy + \int_{1}^{\sqrt{2}}dx\int_{x^{2} + 2}^{4}dy \right\rbrack + 2\sqrt{3}\int_{0}^{1}dx\int_{x^{2} + 3}^{4}dy \\
 = \frac{4}{3}(4 + 4\sqrt{3} - 3\sqrt{2})
\end{matrix}
$$
- $I = \int_{0}^{1}d\rho\int_{0}^{2\pi}\left( \cos\varphi \cdot \frac{\partial f}{\partial x} + \sin\varphi \cdot \frac{\partial f}{\partial y} \right)\rho d\varphi = \int_{0}^{1}d\rho\int_{x^{2} + y^{2} = \rho^{2}}^{}\left( \frac{\partial f}{\partial x} \cdot dy - \frac{\partial f}{\partial y}dx \right)$
- $\int_{x^{2} + y^{2} = \rho^{2}}^{}\frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)dxdy = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}(x^{2}y^{2})dxdy = \frac{\pi}{24}\rho^{6}$
- $I = \int_{0}^{1}\frac{\pi}{24}\rho^{6}d\rho = \frac{\pi}{168}$
- $\lim_{x \rightarrow + \infty}x\ln\left( \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right)^{x} = \lim_{x \rightarrow + \infty}\frac{\ln\left\lbrack 1 - \left( 1 - \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right) \right\rbrack}{\frac{1}{x}}$
- $= \lim_{x \rightarrow + \infty}\frac{- \left( 1 - \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right)}{\frac{1}{x}} = - \frac{2}{\pi}\lim_{x \rightarrow + \infty}\frac{\frac{1}{1 + \left( \frac{x}{t^{2}} \right)^{2}}\frac{1}{t^{2}}}{\frac{1}{x^{2}}} = - \frac{2}{\pi}t^{2}$
- $\int_{0}^{\sqrt{t}}dx\int_{x^{2}}^{t}\sin y^{2}dy\underline{\text{交换积分次序}}\int_{0}^{t}dy\int_{0}^{\sqrt{y}}\sin y^{2}dy = \int_{0}^{t}\sqrt{y}\sin y^{2}dy,$
- $\left( e^{- \frac{2}{\pi}t^{2}} - 1 \right)\arctan t^{\frac{3}{3}} \sim - \frac{2}{\pi}t^{2} \cdot t^{\frac{3}{2}} = - \frac{2}{\pi}t^{\frac{7}{2}}$
- $\lim_{t \rightarrow 0^{+}}\lim_{x \rightarrow + \infty}f(x,t) = \lim_{t \rightarrow 0^{+}}\frac{\int_{0}^{t}\sqrt{y}\sin y^{2}dy}{- \frac{2}{\pi}t^{\frac{7}{2}}} = \lim_{t \rightarrow 0^{+}}\frac{\sqrt{t}\sin t^{2}}{- \frac{7}{\pi}t^{\frac{5}{2}}} = - \frac{\pi}{7}$
- $$
\begin{aligned}
 & \int_{a}^{b}|\varphi(x)|dx \leq \int_{a}^{b}\left\lbrack \frac{1}{2h}\int_{x - h}^{x + h}|f(t)|dt \right\rbrack dx = \frac{1}{2h}\int_{a}^{b}dx\int_{- h}^{h}|f(u + x)|du \\
 & \quad\quad = \frac{1}{2h}\int_{- h}^{h}du\int_{a}^{b}|f(u + x)|dx = \frac{1}{2h}\int_{- h}^{h}du\int_{a + u}^{b + u}|f(v)|dv \\
 & \quad\quad \leq \frac{1}{2h}\int_{- h}^{h}du\int_{a}^{b}|f(v)|dv = \int_{a}^{b}|f(x)|dx,(f(x)\text{在}\lbrack a,b\rbrack\text{之外等于}0)
\end{aligned}
$$
- $$
\begin{matrix}
I = \int_{a}^{b}p(x)dx\int_{a}^{b}p(x)f(x)g(x)dx - \int_{a}^{b}p(x)f(x)dx\int_{a}^{b}p(x)g(x)dx \\
I = \int_{a}^{b}p(y)dy\int_{a}^{b}p(x)f(x)g(x)dx - \int_{a}^{b}p(x)f(x)dx\int_{a}^{b}p(y)g(y)dy \\
 = \int_{a}^{b}{\int_{a}^{b}p}(x)p(y)f(x)\lbrack g(x) - g(y)\rbrack dxdy
\end{matrix}
$$

## 二级结论与解题套路
(待提炼: 本切片未检测到显式二级结论/解题套路)

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11684 | 切片: puheping_vol2_ch005_p10*