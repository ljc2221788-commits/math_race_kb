# 卡片: zhidao_vol1_ch004_p2
来源书名: 《大学数学竞赛指导》
章节: 曲线积分与曲面积分 第3讲
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\oint_{L + \overline{BO}}^{} = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)d\sigma = \iint_{D}^{}xd\sigma = \int_{0}^{1}dx\int_{x^{2}}^{2 - x}xdy = \int_{0}^{1}(2x - x^{2} - x^{3})dx = \frac{5}{12}.$
- $\int_{\overline{BO}}^{} = \int_{2}^{0}\sin ydy = \cos 2 - 1.$
- $f(tx,ty) = t^{2}f(x,y).$
- $\oint_{L}^{}f(x,y)ds = \iint_{D}^{}{div}(gradf(x,y))d\sigma.$
- $xf_{1}'(tx,ty) + yf_{2}'(tx,ty) = 2tf(x,y),$
- $x\left\lbrack xf_{11}^{''}(tx,ty) + yf_{12}^{''}(tx,ty) \right\rbrack + y\left\lbrack xf_{21}^{''}(tx,ty) + yf_{22}^{''}(tx,ty) \right\rbrack = 2f(x,y).$
- $$
\begin{aligned}
 & tx\left\lbrack txf_{11}^{''}(tx,ty) + tyf_{12}^{''}(tx,ty) \right\rbrack + ty\left\lbrack txf_{21}^{''}(tx,ty) + tyf_{22}^{''}(tx,ty) \right\rbrack \\
 & = 2t^{2}f(x,y) = 2f(tx,ty),
\end{aligned}
$$
- $x^{2}f_{xx}^{''}(x,y) + 2xyf_{xy}^{''}(x,y) + y^{2}f_{yy}^{''}(x,y) = 2f(x,y),$
- $txf_{1}'(tx,ty) + tyf_{2}'(tx,ty) = 2t^{2}f(x,y),$
- $xf_{x}'(x,y) + yf_{y}'(x,y) = 2f(x,y).$
- $$
\begin{aligned}
\oint_{L}^{}f(x,y)ds & = \frac{1}{2}\oint_{L}^{}\lbrack xf_{x}'(x,y) + yf_{y}'(x,y)\rbrack ds \\
 & = \oint_{L}^{}\lbrack f_{x}'(x,y),f_{y}'(x,y)\rbrack \cdot n^{0}ds \\
 & = \iint_{D}^{}\left( \frac{\partial f_{x}'}{\partial x} + \frac{\partial f_{y}'}{\partial y} \right)d\sigma = \iint_{D}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)d\sigma \\
 & = \iint_{D}^{}{div}(gradf(x,y))d\sigma.
\end{aligned}
$$
- $\oint_{L}^{}\mathbf{v} \cdot \mathbf{\tau}ds = \oint_{L}^{}Pdx + Qdy = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)d\sigma.$
- $\oint_{L}^{}\mathbf{v} \cdot \mathbf{n}ds = \oint_{L}^{} - Qdx + Pdy = \iint_{D}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} \right)d\sigma.$
- $dS = \sqrt{1 + \left( \frac{\partial z}{\partial x} \right)^{2} + \left( \frac{\partial z}{\partial x} \right)^{2}}d\sigma = \frac{\sqrt{2}}{\sqrt{2 - x^{2} - y^{2}}}d\sigma,$
- $$
\begin{aligned}
 & \iint_{\Sigma}^{}f(x,y,z)dS = \iint_{\Sigma_{1}}^{}(x^{2} + y^{2})dS = \iint_{D}^{}(x^{2} + y^{2})\frac{\sqrt{2}}{\sqrt{2 - x^{2} - y^{2}}}d\sigma \\
 & \quad\quad = \int_{0}^{2\pi}d\theta\int_{0}^{1}\frac{\sqrt{2}r^{2}}{\sqrt{2 - r^{2}}}rdr = 8\pi\int_{0}^{\frac{\pi}{4}}\sin^{3}tdt = \frac{2}{3}\pi(8 - 5\sqrt{2}).
\end{aligned}
$$
- $I = \iint_{\Sigma}^{}(y^{2} - 2y)dzdx + (z + 1)^{2}dxdy,$
- $$
\begin{matrix}
I_{0} = \iint_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{}(y^{2} - 2y)dzdx + (z + 1)^{2}dxdy \\
 = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV = \iiint_{\Omega}^{}(2y + 2z)dV.
\end{matrix}
$$
- $\iiint_{\Omega}^{}zdV = \int_{1}^{2}zdz\iint_{D_{z},x^{2} + y^{2} \leq z}^{}d\sigma = \pi\int_{1}^{2}z^{2}dz = \frac{7}{3}\pi,$
- $∯_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{} = \frac{14}{3}\pi.$
- $I_{1} = \iint_{\Sigma_{1}}^{}(y^{2} - 2y)dzdx + (z + 1)^{2}dxdy = \iint_{\Sigma_{1}}^{}4dxdy = - \iint_{D}^{}4dxdy = - 4\pi,$

## 二级结论与解题套路
- 注 设 $L$ 是光滑或分段光滑正向闭曲线, 其所围成的闭区域为 $D$ , 函数 $P(x,y),Q(x,y)$ 在闭区域 $D$ 上有一阶连续偏导数, $\mathbf{\tau}$ 是其沿 $L$ 正向的单位切线向量, $\mathbf{n}$ 为单位外法线向量, 记 $\mathbf{v} = \lbrack P,Q\rbrack$ , 则有如下两种形式的格林公式.
- 注（1）当封闭积分曲线 $L$ 包含奇点 $M$ 时，通常用含于 $L$ 内且包含 $M$ 的一条合适的封闭积分曲线 $L_{\epsilon}$ 来"挖奇点"，使得在 $L + L_{\epsilon}$ 所包含的闭区域 $D_{1}$ 上能应用格林公式。通常，要求二重积分 $\iint_{D_{1}}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partia
- 此时，右端对坐标的曲线积分满足格林公式的条件（但要注意格林公式要求正向封闭曲线），那么有
- 证 方法1 在极坐标下,有
- 将上式内层积分看作沿闭曲线 $L_{r}:x^{2} + y^{2} = r^{2}$ 逆时针方向的曲线积分 $\oint_{L_{r}}^{} - f_{y}'dx + f_{x}'dy$ （注意：因为 $x = r\cos\theta,y = r\sin\theta$ ，则对应有 $dx = - r\sin\theta d\theta,dy = r\cos\theta d\theta$ ），那么，由格林公式，得
- 方法 2 由格林公式, 可导出二重积分的分部积分公式:

## 典型例题一句话思路索引 (书名 | 章节)
- 例3.7 设 $f(x,y)$ 为具有二阶连续偏导数的二次齐次函数，即对任何 $x,y,t$ 成立 — 明： $\left( x\frac{\partial}{\partial x} + y\frac{\partial}{\partial y} \right)^{2}f(x,y) = 2f(x,y)$ ; [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.8 已知函数 $f(x,y,z) = \left\{ \begin{matrix} — 球面 $\Sigma:x^{2} + y^{2} + z^{2} = 2$ 与抛物面 $z = x^{2} + y^{2}$ 的交线为 $\left\{ \begin{matrix} [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.9 计算曲面积分 — 记 $P = 0,Q = y^{2} - 2y,R = (z + 1)^{2}$ ，则 $\frac{\partial P}{\partial x} = 0,\frac{\partial Q}{\partial y} = 2y - 2,\frac{\partial R}{\partial z} = [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.10 计算 $\oint_{L}^{}(y^{2} + z^{2})dx + (z^{2} + x^{2})dy + (x^{2} + y^{2})dz$ ，其中 $L$ 是上半球面 $x^{2} + y^{2} + z^{2} = 2bx(z \geq 0)$ 与柱面 $x^{2} + y^{2} = 2ax(0 < a < b)$ 的交线， $L$ 的方向规定为从 $z$ 轴正向看是逆时针 — 由斯托克斯公式知 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.11 计算 $\oint_{L}^{}\frac{(x - y)dx + (x + 4y)dy}{x^{2} + 4y^{2}}$ ，其中 $L$ 为不通过原点 $O(0,0)$ 的简单光滑闭曲线， $L$ 为逆时针方向 — 记 $P = \frac{x - y}{x^{2} + 4y^{2}},Q = \frac{x + 4y}{x^{2} + 4y^{2}}$ , 则 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y} = \frac{4y^{ [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.12 设函数 $f(x,y)$ 在闭区域 $D:x^{2} + y^{2} \leq 1$ 上有二阶连续偏导数，且 — 明： $\iint_{D}^{}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right)dxdy = \frac{\pi}{2e}.$ [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]

---
*字符数: 11480 | 切片: zhidao_vol1_ch004_p2*