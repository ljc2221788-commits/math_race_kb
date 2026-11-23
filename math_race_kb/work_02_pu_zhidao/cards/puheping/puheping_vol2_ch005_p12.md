# 卡片: puheping_vol2_ch005_p12
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p12
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId186.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $b = \min_{0 \leq x \leq \pi}f(x) = \min\left\{ f\left( \frac{\pi}{4} \right),f\left( \frac{3\pi}{4} \right),f(0),f(\pi) \right\} = 2 - \sqrt{2}$
- $I = \int_{L}^{}(3 + by + e^{x}\sin y)dx + (ax + e^{x}\cos y)dy = \oint_{L + \overline{OA}}^{} - \int_{\overline{OA}}^{}$
- $$
\begin{aligned}
 & \oint_{L + \overline{OA}}^{}(3 + by + e^{x}\sin y)dx + (ax + e^{x}\cos y)dy\underline{\underline{\text{格林公式}}}(a - b)\iint_{D}^{}dxdy = 2\sqrt{2} - 2 \\
 & \quad\quad\oint_{\overline{OA}}^{}(3 + by + e^{x}\sin y)dx + (ax + e^{x}\cos y)dy = \int_{0}^{1}3dt = 3
\end{aligned}
$$
- $I = (2\sqrt{2} - 2) - 3 = 2\sqrt{2} - 5$
- $\oint_{l_{1} + l_{3}}^{}Pdx + Qdy = A(l_{1} + l_{3}\text{构成闭路包围原点})$
- $\oint_{- l_{2} + l_{3}}^{}Pdx + Qdy = A\left( - l_{2}\text{是}l_{2}\text{的负向与}l_{3}\text{构成闭路包围原点} \right)$
- $\oint_{l_{1} + l_{3}}^{} - \oint_{- l_{2} + l_{3}}^{} = \oint_{l_{1}}^{} + \oint_{l_{3}}^{} - \oint_{- l_{2}}^{} + \oint_{l_{3}}^{} = \oint_{l_{1}}^{} - \oint_{- l_{2}}^{} = \oint_{l_{1}}^{} + \oint_{l_{2}}^{} = \oint_{l_{1} + l_{3}}^{} = 0$
- $A = \int_{x^{2} + y^{2} = 1}^{}\frac{xdy - ydx}{x^{2} + y^{2}} = \int_{0}^{2\pi}\frac{\cos\theta d\sin\theta - \sin\theta d\cos\theta}{1} = 2\pi$
- $\frac{\partial P}{\partial x} = f(xy) + xyf'(xy) - 2,\quad\frac{\partial Q}{\partial y} = 2y - f(xy) - xyf'(xy),\quad\frac{\partial R}{\partial z} = 2(z + 1)$
- $I_{0} = ∯_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{}Pdydz + Qdzdx + Rdxdy = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV = \iiint_{\Omega}^{}(2y + 2z)dV$
- $\iiint_{\Omega}^{}zdV = \int_{0}^{1}zdz\iint_{x^{2} + y^{2} \leq 1 + z^{2}}^{}d\sigma = \pi\int_{0}^{1}(z + z^{3})dz = \frac{3}{4}\pi$
- $I_{0} = \iint_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{} = \frac{3}{2}\pi.$
- $I_{1} = \iint_{\Sigma_{1}}^{}Pdydz + Qdzdx + Rdxdy = \iint_{\Sigma_{1}}^{}dxdy = - \iint_{x^{2} + y^{2} \leq 1}^{}dxdy = - \pi$
- $I_{2} = \iint_{\Sigma_{2}}^{}Pdydz + Qdzdx + Rdxdy = \iint_{\Sigma_{2}}^{}4dxdy = \iint_{x^{2} + y^{2} \leq 2}^{}4dxdy = 8\pi$
- $I = I_{0} - I_{1} - I_{2} = \frac{3}{2}\pi - ( - \pi) - 8\pi = - \frac{11}{2}\pi$
- $I = \iiint_{\Omega}^{}(y + z + 6)dxdydz$
- $I = \iiint_{\Omega}^{}\left( \frac{1}{2}u + \frac{1}{2}v + w + 6 \right)\frac{1}{4}dudvdw$
- $I = 0 + \frac{3}{2}\iiint_{\widetilde{\Omega}}^{}dudvdw = \frac{3}{2} \cdot 8 \cdot \frac{1}{3} \cdot \frac{1}{2} \cdot 1 = 2$
- $I = \iint_{S}^{}\frac{\cos(\mathbf{r},\mathbf{n})}{r^{2}}dS = \iint_{S}^{}\frac{1}{r^{3}}\mathbf{r} \cdot \mathbf{e}_{n}d\mathbf{S} = \iint_{S}^{}\frac{1}{r^{3}}\mathbf{r} \cdot d\mathbf{S}$
- $I = \iiint_{\Omega}^{}\nabla \cdot \frac{1}{r^{3}}rdV = \iiint_{\Omega}^{}\left\lbrack \frac{\partial}{\partial x}\left( \frac{x}{r^{3}} \right) + \frac{\partial}{\partial y}\left( \frac{y}{r^{3}} \right) + \frac{\partial}{\partial z}\left( \frac{z}{r^{3}} \right) \right\rbrack dV = \iiint_{\Omega}^{}0dV = 0$

## 二级结论与解题套路
- 用反证法. 假若在区间 $(\alpha,\beta)$ 上没有 $y_{2}(x)$ 的零点. 令 $F(x) = \frac{y_{1}(x)}{y_{2}(x)}$ ，则 $F(x)$ 在区间 $\lbrack\alpha,\beta\rbrack$ 连续、可导，且 $F(\alpha) = F(\beta) = 0$ 。由罗尔定理可知存在 $\xi \in (\alpha,\beta)$ 使得 $F'(\xi) = 0$ ，即 

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11753 | 切片: puheping_vol2_ch005_p12*