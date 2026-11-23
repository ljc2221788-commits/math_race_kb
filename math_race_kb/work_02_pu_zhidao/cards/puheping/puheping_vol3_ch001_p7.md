# 卡片: puheping_vol3_ch001_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p7
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId51.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId54.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $(2x_{1} + x_{2} - 3)\mathbf{\alpha}_{2} + (x_{3} - x_{1})\mathbf{\alpha}_{3} + (x_{4} - 1)\mathbf{\alpha}_{4} = 0$
- $$
\mathbf{x} = \begin{pmatrix}
0 \\
3 \\
0 \\
1
\end{pmatrix} + k\begin{pmatrix}
1 \\
 - 2 \\
1 \\
0
\end{pmatrix},(k\text{为任意实数})
$$
- $$
\begin{aligned}
\lim_{h \rightarrow 0}\left\lbrack \frac{f(x + h\cos^{2}x)}{f(x)} \right\rbrack^{\frac{1}{h}} & = e^{\lim_{h \rightarrow 0}\frac{\ln f(x + h\cos^{2}x) - \ln f(x)}{h}} = e^{\lim_{h \rightarrow 0}\left\lbrack \frac{\ln f(x + h\cos^{2}x) - \ln f(x)}{h\cos^{2}x} \right\rbrack\cos^{2}x} \\
 & = e^{\left\lbrack \ln f(x) \right\rbrack'\cos^{2}x} = e^{\frac{f'(x)}{f(x)}\cos^{2}x}
\end{aligned}
$$
- $\frac{f'(x)}{f(x)}\cos^{2}x = x\cos^{2}x + \tan x,\text{即}\frac{f'(x)}{f(x)} = x + \tan x\sec^{2}x$
- $\ln|f(x)| = \frac{1}{2}x^{2} + \frac{1}{2}\tan^{2}x + \ln|C|$
- $f(x) = Ce^{\frac{1}{2}x^{2} + \frac{1}{2}\tan^{2}x}$
- $f'(x) = \left( x + \tan x\sec^{2}x \right)e^{\frac{1}{2}x^{2} + \frac{1}{2}\tan^{2}x}$
- $y_{1}'(\xi) = \frac{y_{1}(x) - y_{1}(0)}{x - 0} > 0,\quad(0 < \xi < x)$
- $y_{1}'(\xi) = 2m\xi - 1 + \frac{1}{1 + \xi} > 0$
- $m > \frac{1}{2} \cdot \frac{1}{1 + \xi}$
- $m \geq \frac{1}{2}$
- $y_{2}'(\eta) = \frac{y_{2}(x) - y_{2}(0)}{x - 0} > 0,\quad(0 < \eta < x)$
- $y_{2}'(\eta) = 1 - \frac{1}{1 + \eta} - \frac{2m\eta(1 + \eta) - m\eta^{2}}{(1 + \eta)^{2}} > 0$
- $m < \frac{1 + \eta}{2 + \eta}$
- $m \leq \frac{1}{2}$
- $S_{\bigtriangleup ABC} = \frac{R^{2}}{2}\lbrack\sin\theta_{1} + \sin\theta_{2} - \sin(\theta_{1} + \theta_{2})\rbrack$
- $$
\left\{ \begin{matrix}
\frac{\partial S}{\partial\theta_{1}} = \frac{R^{2}}{2}\lbrack\cos\theta_{1} - \cos(\theta_{1} + \theta_{2})\rbrack = 0 \\
\frac{\partial S}{\partial\theta_{2}} = \frac{R^{2}}{2}\lbrack\cos\theta_{2} - \cos(\theta_{1} + \theta_{2})\rbrack = 0
\end{matrix} \right.\
$$
- $\cos\theta_{1} = 1\quad\text{或}\quad\cos\theta_{1} = - \frac{1}{2}$
- $$
\begin{matrix}
I = \oint_{L}^{}y^{2}dx + z^{2}dy + x^{2}dz = \iint_{S}^{}\left| \begin{matrix}
dydz & dzdx & dxdy \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
y^{2} & z^{2} & x^{2}
\end{matrix} \right| \\
 = \iint_{S}^{} - 2zdydz - 2xdzdx - 2ydxdy
\end{matrix}
$$
- $$
\begin{aligned}
\mathbf{n}(x,y) & = ( - z_{x}, - z_{y},1) = \left( \frac{x}{\sqrt{4 - x^{2} - y^{2}}},\frac{y}{\sqrt{4 - x^{2} - y^{2}}},1 \right) \\
D_{xy} & = \left\{ (x,y) \mid (x - 1)^{2} + y^{2} \leq 1 \right\} \\
I & = \iint_{D_{xy}}^{}( - 2\sqrt{4 - x^{2} - y^{2}}, - 2x, - 2y) \cdot \left( \frac{x}{\sqrt{4 - x^{2} - y^{2}}},\frac{y}{\sqrt{4 - x^{2} - y^{2}}},1 \right)dxdy \\
 & = \iint_{D_{xy}}^{}\left( - 2x - \frac{2xy}{\sqrt{4 - x^{2} - y^{2}}} - 2y \right)dxdy = - 2\iint_{D_{xy}}^{}xdxdy \\
 & = - 2\int_{- \frac{\pi}{2}}^{\frac{\pi}{2}}d\theta\int_{0}^{2\cos\theta}r\cos\theta \cdot rdr = - \frac{32}{3}\int_{0}^{\frac{\pi}{2}}\cos^{2}\theta d\theta = - 2\pi
\end{aligned}
$$

## 二级结论与解题套路
- 三、证明 作 $y_{1}(x) = mx^{2} - x + \ln(1 + x)$ . 显然 $y_{1}(x)$ 在 $\lbrack 0,x\rbrack$ 上满足拉格朗日定理的条件，且 $y_{1}(0) = 0,y_{1}(x) > 0$ . 对任意 $x > 0$ ，在 $\lbrack 0,x\rbrack$ 上应用拉格朗日中值定理，有
- 又作 $y_{2}(x) = x - \ln(1 + x) - \frac{mx^{2}}{1 + x}$ ，同理在 $\lbrack 0,x\rbrack$ 上应用拉格朗日中值定理，有
- 二、解 由于 $f(x)$ 可导，所以由拉格朗日中值定理知存在 $\xi \in (x,x + 1)$ ，使得
- 若 $\exists\alpha \in (c, + \infty)$ ，使 $F'(a) > 0$ ，在 $\lbrack\alpha,x\rbrack$ 上应用拉格朗日中值定理，必 $\exists\xi \in (\alpha,x)$ ，使得

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11726 | 切片: puheping_vol3_ch001_p7*