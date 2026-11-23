# 卡片: puheping_vol3_ch002_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 D 全国大学生数学竞赛试题（非数学类）
卷/分册: vol3 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $I = \iint_{\Sigma}^{}(x^{3} - x)dydz + (2y^{3} - y)dzdx + (3z^{3} - z)dxdy.$
- $I_{t} = \iint_{\Sigma_{t}}^{}Pdydz + Qdzdx + Rdxdy$
- $$
\begin{matrix}
g'(0) = \lim_{x \rightarrow 0}\frac{\int_{0}^{x}f(u)du}{x^{2}} = \lim_{x \rightarrow 0}\frac{f(x)}{2x} = \frac{A}{2} \\
\lim_{x \rightarrow 0}g'(x) = \lim_{x \rightarrow 0}\frac{xf(x) - \int_{0}^{x}f(u)du}{x^{2}} = \lim_{x \rightarrow 0}\frac{f(x)}{x} - \lim_{x \rightarrow 0}\frac{\int_{0}^{x}f(u)du}{x^{2}} = \frac{A}{2} = g'(0)
\end{matrix}
$$
- $V = \pi\int_{0}^{1}(ax^{2} + bx)^{2}dx = \pi\left\lbrack \frac{1}{5}a^{2} + \frac{1}{2}ab + \frac{1}{3}b^{2} \right\rbrack = \pi\left\lbrack \frac{1}{5}a^{2} + \frac{1}{3}a(1 - a) + \frac{1}{3} \cdot \frac{4}{9}(1 - a)^{2} \right\rbrack$
- $\int_{0}^{+ \infty}x^{t^{2}}dt = \int_{0}^{+ \infty}e^{- t^{2}\ln\frac{1}{x}}dt = \frac{1}{\sqrt{\ln\frac{1}{x}}}\int_{0}^{+ \infty}e^{- t^{2}}dt = \frac{1}{2}\sqrt{\frac{\pi}{\ln\frac{1}{x}}} \sim \frac{1}{2}\sqrt{\frac{\pi}{1 - x}}$
- $I_{1} = \frac{1}{a}\iint_{\Sigma}^{}axdydz = - 2\iint_{D_{yz}}^{}\sqrt{a^{2} - (y^{2} + z^{2})}dydz$
- $I_{1} = - 2\int_{\pi}^{2\pi}d\theta\int_{0}^{a}\sqrt{a^{2} - r^{2}}rdr = - \frac{2}{3}\pi a^{3}$
- $I_{2} = \frac{1}{a}\iint_{\Sigma}^{}(z + a)^{2}dxdy = \frac{1}{a}\iint_{D_{xy}}^{}\left\lbrack a - \sqrt{a^{2} - \left( x^{2} + y^{2} \right)} \right\rbrack^{2}dxdy$
- $I_{2} = \frac{1}{a}\int_{a}^{2\pi}d\theta\int_{0}^{a}(2a^{2} - 2a\sqrt{a^{2} - r^{2}} - r^{2})rdr = \frac{\pi}{6}a^{3}$
- $I = I_{1} + I_{2} = - \frac{\pi}{2}a^{3}.$
- $F(r) = 2a\pi r^{2} + 2b\pi rh = 2a\pi r^{2} + \frac{2bV}{r}$
- $I = \sqrt{2}\int\frac{dx}{\cos\left( \frac{\pi}{4} - x \right)\left\lbrack 1 + 2\sin^{2}\left( \frac{\pi}{4} - x \right) \right\rbrack},$
- $$
\begin{matrix}
I = - \sqrt{2}\int\frac{du}{\cos u(1 + 2\sin^{2}u)} = - \sqrt{2}\int\frac{d\sin u}{\cos^{2}u(1 + 2\sin^{2}u)} \\
\underline{\underline{t = \sin u}} - \sqrt{2}\int\frac{dt}{(1 - t^{2})(1 + 2t^{2})} = - \frac{\sqrt{2}}{3}\left\lbrack \int\frac{du}{1 - t^{2}} + \int\frac{2dt}{1 + 2t^{2}} \right\rbrack \\
 = - \frac{\sqrt{2}}{3}\left\lbrack \frac{1}{2}\ln\left| \frac{1 + t}{1 - t} \right| + \sqrt{2}\arctan\sqrt{2}t \right\rbrack + C \\
 = - \frac{\sqrt{2}}{6}\ln\left| \frac{1 + \sin\left( \frac{\pi}{4} - x \right)}{1 - \sin\left( \frac{\pi}{4} - x \right)} \right| - \frac{2}{3}\arctan\left( \sqrt{2}\sin\left( \frac{\pi}{4} - x \right) \right) + C
\end{matrix}
$$
- $$
\begin{aligned}
(2)\lim_{n \rightarrow \infty} & \left( \frac{a^{\frac{1}{n}} + b^{\frac{1}{n}} + c^{\frac{1}{n}}}{3} \right)^{n} = - - - - = \lim_{x \rightarrow 0^{+}}\left( \frac{a^{x} + b^{x} + c^{x}}{3} \right)^{\frac{1}{x}} = \exp\left\lbrack \lim_{x \rightarrow 0}\frac{\ln(a^{x} + b^{x} + c^{x}) - \ln 3}{x} \right\rbrack \\
 & = \exp\left\lbrack \lim_{x \rightarrow 0^{+}}\frac{a^{x}\ln a + b^{x}\ln b + c^{x}\ln c}{a^{x} + b^{x} + c^{x}} \right\rbrack = \sqrt[3]{abc}.
\end{aligned}
$$

## 二级结论与解题套路
(待提炼: 本切片未检测到显式二级结论/解题套路)

## 典型例题一句话思路索引 (书名 | 章节)
- 例10 ） — 因抛物线过原点，故 c=1. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]
- 例26 ） — 因抛物线过原点，故 c=1. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]
- 例25 ） — 因为 $\int_{0}^{+ \infty}x^{t^{2}}dt \leq \sum_{n = 1}^{\infty}x^{n^{2}} \leq 1 + \int_{0}^{+ \infty}x^{t^{2}}dt$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]
- 例 27 ) — 设 $\int_{0}^{+ \infty}f(x)dx = l$ ，并令 $F(x) = \int_{0}^{x}f(t)dt$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]

---
*字符数: 11653 | 切片: puheping_vol3_ch002_p2*