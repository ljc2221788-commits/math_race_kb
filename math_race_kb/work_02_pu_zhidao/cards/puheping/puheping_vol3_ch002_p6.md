# 卡片: puheping_vol3_ch002_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 D 全国大学生数学竞赛试题（非数学类）
卷/分册: vol3 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\int_{0}^{\pi}d\varphi\int_{0}^{1}a^{2}t^{2}\cos^{2}\varphi abtdt = \frac{a^{3}b}{8}\int_{0}^{\pi}(1 + \cos 2\varphi)d\varphi = a^{3}b\frac{\pi}{8},$
- $\int_{0}^{\pi}d\varphi\int_{0}^{1}b^{2}t^{2}\sin^{2}\varphi abtdt = \frac{ab^{3}}{8}\int_{0}^{\pi}(1 - \cos 2\varphi)d\varphi = ab^{3}\frac{\pi}{8}.$
- $S'(a) = \pi\lbrack b(a) + ab'(a)\rbrack = \pi\left( b + \frac{3b^{3} - 15a^{2}b}{5a^{2} - 9b^{2}} \right) = - 2\pi b\left( \frac{5a^{2} + 3b^{2}}{5a^{2} - 9b^{2}} \right)$
- $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 2(xz + y)\frac{\partial z}{\partial x} + 2(x + yz)\frac{\partial z}{\partial y} + 2z^{2}$
- $I = 2\iint_{x^{2} + y^{2} \leq 1}^{}\left( (xz + y)\frac{\partial z}{\partial x} + (x + yz)\frac{\partial z}{\partial y} + z^{2} \right)dxdy$
- $x\frac{\partial z}{\partial x} + y\frac{\partial z}{\partial y} = \frac{z\left( - xF_{u} + yF_{v} \right) + \left( yF_{u} - xF_{v} \right)}{xF_{u} - yF_{v}} = \frac{yF_{u} - xF_{v}}{xF_{u} - yF_{v}} - z$
- $y\frac{\partial z}{\partial x} + x\frac{\partial z}{\partial y} = \frac{z\left( - yF_{u} + xF_{v} \right) + \left( xF_{u} - yF_{v} \right)}{xF_{u} - yF_{v}} = 1 - \frac{z\left( yF_{u} - xF_{v} \right)}{xF_{u} - yF_{v}}$
- $(xz + y)\frac{\partial z}{\partial x} + (x + yz)\frac{\partial z}{\partial y} = 1 - z^{2}$
- $I = \oint_{L}^{}(xz^{2} + 2yz)dy - (2xz + yz^{2})dx = 2\iint_{x^{2} + y^{2} \leq 1}^{}dxdy = 2\pi$
- $$
\begin{matrix}
y = e^{\int xdx}\left( \int xe^{x^{2}}e^{- \int xdx}dx + C \right) = e^{\frac{1}{2}x^{2}}\left( \int xe^{x^{2}}e^{- \frac{1}{2}x^{2}}dx + C \right) \\
 = e^{\frac{1}{2}x^{2}}\left( \int xe^{\frac{1}{2}x^{2}}dx + C \right) = e^{\frac{1}{2}x^{2}}\left( e^{\frac{1}{2}x^{2}} + C \right) = e^{x^{2}} + Ce^{\frac{1}{2}x^{2}}
\end{matrix}
$$
- $\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}f(x)dx = \int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}e^{x^{2}}dx = \int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx + \int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}dx.$
- $\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx = \int_{0}^{\delta}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx + \int_{\delta}^{1}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx$
- $\leq \frac{\varepsilon}{\pi}\int_{0}^{\delta}\frac{n}{n^{2}x^{2} + 1}dx + (e - 1)\int_{\delta}^{1}\frac{n}{n^{2}x^{2} + 1}dx$
- $\leq \frac{1}{2}\varepsilon + (e - 1)\frac{n}{n^{2}\delta^{2} + 1}(1 - \delta) \leq \frac{1}{2}\varepsilon(e - 1)\frac{n}{n^{2}\delta^{2} + 1}$
- $\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}(e^{x^{2}} - 1)dx < \frac{1}{2}\varepsilon + \frac{1}{2}\varepsilon = \varepsilon,\text{即}\lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}(e^{x^{2}} - 1)dx = 0$
- $\lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}f(x)dx = \lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx + \lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}dx = \frac{\pi}{2}$
- $\frac{1}{n^{2}}\ln(n!) \leq \frac{1}{n}\left( \frac{\ln 1}{1} + \frac{\ln 2}{2} + \ldots + \frac{\ln n}{n} \right),\text{且}\lim_{n \rightarrow \infty}\frac{\ln n}{n} = 0$
- $\lambda(2x + y - 3z + 2) + \mu(5x + 5y - 4z + 3) = 0$
- $(2\lambda + 5\mu)x + (\lambda + 5\mu)y - (3\lambda + 4\mu)z + (2\lambda + 3\mu) = 0$
- $3x + 4y - z + 1 = 0$

## 二级结论与解题套路
- （2）注意到 $\lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}dx = \lim_{n \rightarrow \infty}\arctan n = \frac{\pi}{2}$ ，及
- 二、结论： $\int_{0}^{+ \infty}e^{- 2x}|\sin x|dx = \frac{1}{5} \cdot \frac{e^{2\pi} + 1}{e^{2\pi} - 1}$ （见3.2节例56）.
- 四、答案：2.（见第2章综合题13，注意 $\sin u \sim u$ ）
- 六、解 方法1 记 $g = g(t) = \frac{\sqrt{1 + 4t^{2}} - 1}{2}$ ，则 $\Omega$ 在 $xOy$ 面上的投影为 $x^{2} + y^{2} \leq g$ .
- 方法2 令 $\left\{ \begin{matrix}
- 注意到 $\sqrt{t^{2} - a^{2}} = a^{2}$ ，第一个积分为0，我们得到

## 典型例题一句话思路索引 (书名 | 章节)
- 例56 ） — 由于 $\int_{0}^{1}|f(\sqrt{x})|dx = \int_{0}^{1}|f(t)|2tdt \leq 2\int_{0}^{1}|f(t)|dt = 2,$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]
- 例31 ） — 由于 $\int_{0}^{1}|f(\sqrt{x})|dx = \int_{0}^{1}|f(t)|2tdt \leq 2\int_{0}^{1}|f(t)|dt = 2,$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]

---
*字符数: 11791 | 切片: puheping_vol3_ch002_p6*