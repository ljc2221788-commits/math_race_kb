# 卡片: puheping_vol2_ch005_p11
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p11
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId183.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\iint_{D'}^{}f(x,y)dxdy > 0$
- $$
\left\{ \begin{matrix}
x^{2} + y^{2} = x_{0}^{2} + y_{0}^{2} \\
z = z_{0}
\end{matrix} \right.\
$$
- $$
\left\{ \begin{matrix}
x_{0}^{2} + z_{0}^{2} = x_{0} \\
y_{0} = \sqrt{x_{0}^{2} + z_{0}^{2}}
\end{matrix} \right.\
$$
- $x_{0}^{2} + y_{0}^{2} = 1 \pm \sqrt{1 - 4z_{0}^{2}} - z_{0}^{2}$
- $(x^{2} + y^{2} + z^{2} - 1)^{2} = 1 - 4z^{2}$
- $$
\begin{matrix}
\Omega:0 \leq r \leq \sqrt{2 - 4\cos^{2}\theta},\frac{\pi}{4} \leq \theta \leq \frac{3\pi}{4},0 \leq \varphi \leq 2\pi \\
I = \iiint_{\Omega}^{}\sqrt{x^{2} + y^{2} + z^{2}}dxdydz = \int_{0}^{2\pi}d\varphi\int_{\frac{\pi}{4}}^{\frac{3\pi}{4}}d\theta\int_{0}^{\sqrt{2 - 4\cos^{2}\theta}}r^{3}\sin\theta dr \\
 = \frac{\pi}{2}\int_{\frac{\pi}{4}}^{\frac{3\pi}{4}}\sin\theta \cdot (2 - 4\cos^{2}\theta)^{2}d\theta = \frac{16}{15}\sqrt{2}\pi
\end{matrix}
$$
- $$
\begin{aligned}
F(t) & = \int_{0}^{2\pi}d\varphi\int_{0}^{\pi}d\theta\int_{0}^{t}f(r)r^{2}\sin\theta dr = 4\pi\int_{0}^{t}f(r)r^{2}dr \\
G(T) & = \int_{0}^{2\pi}d\varphi\int_{0}^{t}f(r)rdr = 2\pi\int_{0}^{t}f(r)rdr
\end{aligned}
$$
- $\lim_{t \rightarrow + \infty}\frac{F(t)}{tG(t)} = \lim_{t \rightarrow + \infty}\frac{2\int_{0}^{t}f(r)r^{2}dr}{t\int_{0}^{t}f(r)rdr} = \lim_{t \rightarrow + \infty}\frac{2t^{2}f(t)}{t^{2}f(t) + \int_{0}^{t}f(r)rdr}$
- $\lim_{t \rightarrow + \infty}\frac{F(t)}{tG(t)} = \lim_{t \rightarrow + \infty}\frac{4tf(t) + 2t^{2}f'(t)}{3tf(t) + t^{2}f'(t)} = \lim_{t \rightarrow + \infty}\frac{4 + \frac{2tf'(t)}{f(t)}}{3 + \frac{tf'(t)}{f(t)}} = \frac{4 + 2c}{3 + c}$
- $d = \sqrt{x^{2} + y^{2} + z^{2} - \lbrack(x,y,z) \cdot (l,m,n)\rbrack^{2}} = \sqrt{x^{2} + y^{2} + z^{2} - (lx + my + nz)^{2}}$
- $$
\begin{matrix}
I = \iiint_{\Omega}^{}d^{2}dV = \iiint_{\Omega}^{}\lbrack x^{2} + y^{2} + z^{2} - (lx + my + nz)^{2}\rbrack dV \\
 = \iiint_{\Omega}^{}\lbrack(1 - l^{2})x^{2} + (1 - m^{2})y^{2} + (1 - n^{2})z^{2} - 2lmxy - 2mnyz - 2nlzx\rbrack dV
\end{matrix}
$$
- $\iiint_{\Omega}^{}xydV = \iiint_{\Omega}^{}yzdV = \iiint_{\Omega}^{}zxdV = 0$
- $I = \iiint_{\Omega}^{}\lbrack(1 - l^{2})x^{2} + (1 - m^{2})y^{2} + (1 - n^{2})z^{2}\rbrack dxdydz$
- $\iiint_{\Omega}^{}x^{2}dxdydz = \int_{- a}^{a}x^{2}dx\iint_{D_{x}}^{}dydz = \int_{- a}^{a}x^{2}\pi bc\left( 1 - \frac{x^{2}}{a^{2}} \right)dx = \frac{4}{15}\pi a^{3}bc$
- $$
\begin{matrix}
A = \int_{L_{1}}^{}2\pi rds = 2\pi\int_{L_{1}}^{}\frac{|3y - 4x|}{5}ds \\
 = 2\pi\int_{L_{1}}^{1}\frac{\left| x^{3} + 6x - 4x \right|}{5}\sqrt{1 + \left( \frac{1}{3}x^{3} + 2x \right)^{'2}}dx \\
 = \frac{2\pi}{5}\int_{0}^{1}(x^{3} + 2x)\sqrt{x^{4} + 4x^{2} + 5}dx = \frac{\pi}{15}(x^{4} + 4x^{2} + 5)^{3/2}|_{0}^{1} = \frac{\sqrt{5}(2\sqrt{2} - 1)}{3}\pi
\end{matrix}
$$
- $I = \int_{C}^{}xds = \int_{0}^{\pi}x\sqrt{1 + \cos^{2}x}dx = \frac{\pi}{2}\int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx$
- $\frac{\sqrt{2}}{2}\left( 1 + \cos^{2}x \right) \leq \sqrt{1 + \cos^{2}x} \leq \sqrt{2}$
- $\frac{3\sqrt{2}}{4}\pi = \int_{0}^{\pi}\frac{\sqrt{2}}{2}(1 + \cos^{2}x)dx \leq \int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx \leq \int_{0}^{\pi}\sqrt{2}dx = \sqrt{2}\pi$
- $\frac{3\sqrt{2}}{8}\pi^{2} \leq \int_{C}^{}xds \leq \frac{\sqrt{2}}{2}\pi^{2}$
- $\sqrt{1 + \cos^{2}x} \geq 1 + \frac{1}{2}\cos^{2}x + \frac{\frac{1}{2}\left( \frac{1}{2} - 1 \right)}{2!}\cos^{4}x = 1 + \frac{1}{2}\cos^{2}x - \frac{1}{8}\cos^{4}x$

## 二级结论与解题套路
- 方法1 因为 $\sqrt{1 + \cos^{2}x} \leq \sqrt{2}$ ， $1 + \cos^{2}x \leq \sqrt{2}\sqrt{1 + \cos^{2}x}$ ，则
- 方法 2 由泰勒公式，易得

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11673 | 切片: puheping_vol2_ch005_p11*