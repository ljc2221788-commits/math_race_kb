# 卡片: puheping_vol2_ch001_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId50.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId53.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId56.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
4. D:\math_race_kb\work_02_pu_zhidao\media/media/rId59.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\text{左边} = \left( \int_{\overline{OA}}^{} + \int_{\overline{AB}}^{} + \int_{\overline{BC}}^{} + \int_{\overline{CO}}^{} \right)xe^{\sin y}dy - ye^{- \sin x}dx$
- $$
\begin{aligned}
 & = 0 + \int_{0}^{\pi}\pi e^{\sin y}dy - \int_{\pi}^{0}\pi e^{- \sin x}dx + 0 = \pi\int_{0}^{\pi}(e^{\sin x} + e^{- \sin x})dx \\
 & \text{右边} = \left( \int_{\overline{OA}}^{} + \int_{\overline{AB}}^{} + \int_{\overline{BC}}^{} + \int_{\overline{CO}}^{} \right)xe^{- \sin y}dy - ye^{\sin x}dx \\
 & = 0 + \int_{0}^{\pi}\pi e^{- \sin y}dy - \int_{\pi}^{0}\pi e^{\sin x}dx + 0 = \pi\int_{0}^{\pi}(e^{\sin x} + e^{- \sin x})dx \\
 & \quad\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx = \oint_{L}^{}xe^{- \sin y}dy - ye^{\sin x}dx
\end{aligned}
$$
- $$
\begin{aligned}
\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx & = \iint_{D}^{}(e^{\sin y} + e^{- \sin x})dxdy = \iint_{D}^{}(e^{\sin x} + e^{- \sin x})dxdy \\
 & \geq \iint_{D}^{}(2 + \sin^{2}x)dxdy = \frac{5}{2}\pi^{2}
\end{aligned}
$$
- $\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx = \pi\int_{0}^{\pi}\left( e^{\sin x} + e^{- \sin x} \right)dx \geq \pi\int_{0}^{\pi}(2 + \sin^{2}x)dx = \frac{5}{2}\pi^{2}$
- $\oint_{L}^{}f(x,y)ds = \iint_{D}^{}{div}(gradf(x,y))d\sigma.$
- $xf_{x}(x,y) + yf_{y}(x,y) = 2f(x,y)$
- $\mathbf{e}_{\tau} = \frac{1}{\sqrt{{\dot{x}}^{2} + {\dot{y}}^{2}}}(\dot{x},\dot{y}) = ( - \sin\theta,\cos\theta) = \frac{1}{2}( - y,x)$
- $$
\begin{aligned}
\oint_{L}^{}f(x,y)ds & = \frac{1}{2}\oint_{L}^{}\left\lbrack xf_{x}(x,y) + yf_{y}(x,y) \right\rbrack ds = \oint_{L}^{}f_{x}(x,y)dy - f_{y}(x,y)dx \\
 & = \iint_{D}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)dxdy = \iint_{D}^{}{div}(gradf(x,y))d\sigma
\end{aligned}
$$
- $\int_{L}^{}\mathbf{F} \cdot \mathbf{ds} = \int_{L}^{}\mathbf{F} \cdot \mathbf{e}_{\tau}ds\quad\text{或}\quad\int_{L}^{}Pdx + Qdy = \int_{L}^{}(P\cos\theta + Q\sin\theta)ds$
- $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D.$
- $$
\begin{matrix}
I = \int_{\partial D}^{}u\frac{\partial u}{\partial\mathbf{n}}ds = A\int_{\partial D}^{}\left( \frac{\partial u}{\partial x}\cos\alpha + \frac{\partial u}{\partial y}\cos\beta \right)ds \\
 = A\int_{\partial D}^{}\frac{\partial u}{\partial x}dy - \frac{\partial u}{\partial y}dx = A\iint_{D}^{}\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} \right)dxdy
\end{matrix}
$$
- $$
\begin{matrix}
I = \oint_{\partial D}^{}u\frac{\partial u}{\partial\mathbf{n}}ds = \oint_{\partial D}^{}u\frac{\partial u}{\partial x}dy - u\frac{\partial u}{\partial y}dx = \iint_{D}^{}\left\lbrack u\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} \right) + \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma \\
 = \iint_{D}^{}\left\lbrack \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma\quad\left( \because\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D \right)
\end{matrix}
$$
- $\int_{L}^{}P(x,y)dx + Q(x,y)dy = 0$
- $$
\begin{aligned}
 & \int_{AB}^{}P(x,y)dx + Q(x,y)dy = \oint_{AB + L}^{}P(x,y)dx + Q(x,y)dy \\
 & \underline{\underline{\text{格林公式}}}\iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy\underline{\underline{\text{积分中值定理}}}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)|_{M_{1}}\iint_{D}^{}dxdy \\
 & = \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)|_{M_{1}} \cdot \frac{\pi r^{2}}{2}\quad(\text{其中}M_{1} \in D\text{为某一点})
\end{aligned}
$$
- $$
\begin{aligned}
 & \int_{AB}^{}P(x,y)dx + Q(x,y)dy = \int_{x_{0} - r}^{x_{0} + r}P(x,y_{0})dx \\
 & \underline{\text{积分中值定理}}P(\xi,y_{0}) \cdot 2r(x_{0} - r < \xi < x_{0} + r)
\end{aligned}
$$
- $\left. \ \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) \right|_{M_{1}} \cdot \frac{\pi r^{2}}{2} = P(\xi,y_{0}) \cdot 2r,\text{即}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)|_{M_{1}} \cdot \frac{\pi r}{2} = 2P(\xi,y_{0})$
- $\lim_{r \rightarrow 0}\frac{\partial Q(x,y)}{\partial x}|_{M_{1}} = 0,\text{即}\frac{\partial Q(x,y)}{\partial x}|_{(x_{0},y_{0})} = 0$
- $\mathbf{F} = \frac{GmM}{x^{2} + y^{2}}\left( \frac{- x}{\sqrt{x^{2} + y^{2}}},\frac{- y}{\sqrt{x^{2} + y^{2}}} \right) = - \frac{GmM}{(x^{2} + y^{2})^{\frac{3}{2}}}(x,y),$
- $dW = \mathbf{F} \cdot \mathbf{ds} = - GmM\frac{xdx + ydy}{\left( x^{2} + y^{2} \right)^{\frac{3}{2}}}$
- $W = - GmM\oint_{L}^{}\frac{xdx + ydy}{\left( x^{2} + y^{2} \right)^{\frac{3}{2}}}$

## 二级结论与解题套路
- 方法 2 $L = \overline{OA} + \overline{AB} + \overline{BC} + \overline{CD}$ ，（如图 6.5 所示）直接积分可得：
- 评注 由于本例中的积分曲线为四条直线段，不能用一个解析式表示其方程，否则也可将第二型曲线积分转化为第一型，再用积分不等式作估计.
- 评注 两类曲线积分的关系：设 $F = (P(x,y),Q(x,y))$ ， $\mathbf{e}_{\tau} = (\cos\theta,\sin\theta)$ 是有向曲线 $L$ 的单位切向量，则
- 分析 由于（1）中积分涉及 $u(x,y)$ 的方向导数，且知道 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D$ ，所以需用格林公式将曲线积分转化为 $D$ 上的二重积分；要证明（2）中的结论，只需证明在 $D$ 上有 $\frac{\partial u}{\partial x} = 0,\frac
- 分析 只要对平面任意点 $(x_{0},y_{0})$ 证 $P(x_{0},y_{0}) = 0$ 及 $\frac{\partial Q}{\partial x}|_{(x_{0},y_{0})} = 0$ 。为此可考虑用格林公式和积分中值定理.
- & \underline{\underline{\text{格林公式}}}\iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy\underline{\underline{\text{积分中值定理}}}\left( \frac{\partial Q}{\partial x} - \frac{\partial 
- & \underline{\text{积分中值定理}}P(\xi,y_{0}) \cdot 2r(x_{0} - r < \xi < x_{0} + r)
- 评注 由于 $f(x,y) - f(x_{0},y_{0}) = \int_{(x_{0},y_{0})}^{(x,y)}\frac{\partial f}{\partial x}\, dx + \frac{\partial f}{\partial y}\, dy$ ，借助于对偏导数的某些估计可得到对函数值一定程度的估计.

## 典型例题一句话思路索引 (书名 | 章节)
- 例11 设 $f(x,y)$ 为具有二阶连续偏导数的二次齐次函数，即对任何 $x,y,t$ 成立 $f(tx,ty) = t^{2}f(x,y)$ ，设 $D$ 是由 $L:x^{2} + y^{2} = 4$ 所围成的闭区域，求证 — $$\oint_{L}^{}f(x,y)ds = \iint_{D}^{}{div}(gradf(x,y))d\sigma.$$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例12 设函数 $u(x,y)$ 在有界闭区域 $D$ 上有二阶连续偏导数，且满足 — 明: $u(x,y) = A,(x,y) \in D$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例13 如图6 — 明： $P(x,y) = 0,\frac{\partial Q(x,y)}{\partial x} \equiv 0.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例14 一质量为 $m$ 的彗星，在地球引力的作用下，绕以地球球心为焦点的椭圆轨道运动 — 明：地球引力所做的功为零 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 15 设函数 $f(x,y)$ 在全平面具有一阶连续的偏导数，且 $f(0,0) = 0,\quad\left| \frac{\partial f}{\partial x} \right| \leq 2|x - y|$ $\left| \frac{\partial f}{\partial y} \right| \leq 2|x - y|$ ，求证： $|f(5,4)| \leq 1 — $|f(5,4)| \leq 1.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例16 计算 $\oint_{\Gamma}^{}x^{2}yzdx + (x^{2} + y^{2})dy + (x + y + 1)dz$ ，其中 $\Gamma$ 为曲面 $x^{2} + y^{2} + z^{2} = 5$ 和 $z = x^{2} + y^{2} + 1$ 的交线，取 $\Gamma$ 的方向为面对 $z$ 轴正向看去是顺时针方向 — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11517 | 切片: puheping_vol2_ch001_p3*