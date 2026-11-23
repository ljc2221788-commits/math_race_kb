# 卡片: puheping_vol2_ch001_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId62.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId70.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $I = \int_{2\pi}^{0}\lbrack - 2\cos^{2}t\sin^{2}t + \cos t\rbrack dt = \frac{\pi}{2}$
- $$
\begin{matrix}
I = \oint_{\Gamma}^{}x^{2}yzdx + (x^{2} + y^{2})dy + (x + y + 1)dz = \iint_{S}^{}\left| \begin{matrix}
dydz & dzdx & dxdy \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
x^{2}yz & x^{2} + y^{2} & x + y + 1
\end{matrix} \right| \\
 = \iint_{S}^{}dydz + (x^{2}y - 1)dzdx + (2x - x^{2}z)dxdy = \iint_{D_{xy}}^{}(1,x^{2}y - 1,2x - 2x^{2}) \cdot (0,0, - 1)dxdy \\
 = \iint_{D_{xy}}^{}( - 2x + 2x^{2})dxdy = \frac{\pi}{2}
\end{matrix}
$$
- $$
\begin{matrix}
I = \iint_{\Sigma}^{}\left| \begin{matrix}
\frac{x - b}{b} & \frac{y}{b} & \frac{z}{b} \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
y^{2} + z^{2} & z^{2} + x^{2} & x^{2} + y^{2}
\end{matrix} \right|dS \\
 = 2\iint_{\Sigma}^{}\left\lbrack \frac{x - b}{b} \cdot (y - z) + \frac{y}{b}(z - x) + \frac{z}{b}(x - y) \right\rbrack dS = 2\iint_{\Sigma}^{}(z - y)dS
\end{matrix}
$$
- $I = 2\iint_{\Sigma}^{}(z - y)dS = 2\iint_{\Sigma}^{}zdS = 2\iint_{D}^{}\frac{z}{\frac{z}{b}}dxdy = 2b(\pi a^{2}) = 2\pi a^{2}b$
- $W = \int_{\overline{OM}}^{}yzdx + zxdy + xydz = \int_{0}^{1}3\xi\eta\zeta t^{2}dt = \xi\eta\zeta,$
- $$
\begin{matrix}
\mathbf{F}(\xi,\eta,\zeta,\lambda) = \xi\eta\zeta + \lambda\left( \frac{\xi^{2}}{a^{2}} + \frac{\eta^{2}}{b^{2}} + \frac{\zeta^{2}}{c^{2}} - 1 \right), \\
\left\{ \begin{matrix}
F_{\xi} = \eta\zeta + \lambda\frac{2\xi}{a^{2}} = 0 \\
F_{\eta} = \xi\zeta + \lambda\frac{2\eta}{b^{2}} = 0 \\
F_{\zeta} = \xi\eta + \lambda\frac{2\zeta}{c^{2}} = 0 \\
F_{\lambda} = \frac{\xi}{a^{2}} + \frac{\eta^{2}}{b^{2}} + \frac{\zeta^{2}}{c^{2}} - 1 = 0
\end{matrix} \right.\ 
\end{matrix}
$$
- $\oint_{C}^{}xf(y)dy - \frac{y}{f(x)}dx \geq 2\pi.$
- $\iint_{S}^{}R(x,y,z)dxdy = \pm \iint_{D_{xy}}^{}R\lbrack x,y,z(x,y)\rbrack dxdy$
- $\iint_{S}^{}Pdydz + Qdzdx + Rdxdy = \iint_{S}^{}\mathbf{F} \cdot \mathbf{dS} = \iint_{D_{x}}^{}\mathbf{F}\lbrack x,y,z(x,y)\rbrack \cdot \mathbf{n}(x,y)dxdy$
- $∯_{S}^{}Pdydz + Qdzdx + Rdxdy = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dxdydz,\text{即}∯_{S}^{}\mathbf{F} \cdot \mathbf{dS} = \iiint_{\Omega}^{}{div}\mathbf{F}dV$
- $\iint_{S}^{}Pdydz + Qdzdx + Rdxdy = \iint_{S}^{}\lbrack P\cos\alpha + Q\cos\beta + R\cos\gamma\rbrack dS,\text{即}\iint_{S}^{}\mathbf{F} \cdot \mathbf{dS} = \iint_{S}^{}\mathbf{F} \cdot \mathbf{e}_{n}dS.$
- $I = \iint_{S}^{}\frac{axdydz + (z + a)^{2}dxdy}{\left( x^{2} + y^{2} + z^{2} \right)^{\frac{1}{2}}} = \frac{1}{a}\iint_{S}^{}axdydz + (z + a)^{2}dxdy$
- $$
\begin{matrix}
∯_{S + S_{1}}^{}axdydz + (z + a)^{2}dxdy = - \iiint_{\Omega}^{}(3a + 2z)dV \\
 = - 3a\iiint_{\Omega}^{}dV - 2\iiint_{\Omega}^{}zdV = - 3a\left( \frac{2}{3}\pi a^{3} \right) - 2\int_{- a}^{0}zdz\iint_{D(z)}^{}d\sigma \\
 = - 2\pi a^{4} - 2\pi\int_{- a}^{0}z(a^{2} - z^{2})dz\quad(D(z):x^{2} + y^{2} = a^{2} - z^{2}) \\
 = - 2\pi a^{4} - 2\pi \cdot \left( - \frac{1}{4}a^{4} \right) = - \frac{3}{2}\pi a^{4}
\end{matrix}
$$
- $$
\begin{matrix}
\iint_{S_{1}}^{}axdydz + (z + a)^{2}dxdy = 0 + \iint_{S_{1}}^{}(z + a)^{2}dxdy = - a^{2}\iint_{D_{xy}}^{}dxdy = - \pi a^{4} \\
I = \frac{1}{a}\left( ∯_{S \cup S_{1}}^{} - \iint_{S_{1}}^{} \right)axdydz + (z + a)^{2}dxdy = \frac{1}{a}\left\lbrack - \frac{3}{2}\pi a^{4} - ( - \pi a^{4}) \right\rbrack = - \frac{1}{2}\pi a^{3}
\end{matrix}
$$
- $$
\begin{aligned}
 & \frac{1}{a}\iint_{S}^{}axdydz = \iint_{S}^{}xdydz = \iint_{S_{\text{前}}}^{}xdydz + \iint_{S_{\text{后}}}^{}xdydz \\
 & \quad\quad = \iint_{D_{yz}}^{}\sqrt{a^{2} - y^{2} - z^{2}}( - dydz) + \iint_{D_{yz}}^{}( - \sqrt{a^{2} - y^{2} - z^{2}})dydz \\
 & \quad\quad = - 2\iint_{D_{yz}}^{}\sqrt{a^{2} - y^{2} - z^{2}}dydz\quad\quad(D_{yz}:y^{2} + z^{2} \leq a^{2},z \leq 0) \\
 & \quad\quad = - 2\int_{- \pi}^{0}d\varphi\int_{0}^{a}\sqrt{a^{2} - \rho^{2}}\rho d\rho = - \frac{2}{3}\pi a^{2}
\end{aligned}
$$
- $$
\begin{aligned}
\frac{1}{a}\iint_{S}^{}(z + a)^{2}dxdy & = \frac{1}{a}\iint_{D_{xy}}^{}(a - \sqrt{a^{2} - x^{2} - y^{2}})^{2}dxdy \\
 & = \frac{1}{a}\int_{0}^{2\pi}d\varphi\int_{0}^{a}(a - \sqrt{a^{2} - \rho^{2}})^{2}\rho d\rho = \frac{\pi}{6}a^{3}
\end{aligned}
$$
- $\mathbf{n} = \left( - \frac{\partial z}{\partial x}, - \frac{\partial z}{\partial y},1 \right) = \left( \frac{- x}{\sqrt{a^{2} - x^{2} - y^{2}}},\frac{- y}{\sqrt{a^{2} - x^{2} - y^{2}}},1 \right)$

## 二级结论与解题套路
- 解 方法 1 由 $\left\{ \begin{aligned}
- 方法 2 利用斯托克斯公式化为曲面积分计算.
- 评注 注意有向曲面 S 的选取不是唯一的，S 的侧与其边界曲线 $\Gamma$ 的正向要符合右手法则.
- 评注 曲线 $L$ 的参数方程为 $\left\{ \begin{matrix}
- 计算第二型曲面积分的常见方法有:
- 下面用三种方法计算:
- 方法1 补一有向圆片 $S_{1}$ : $z = 0(x^{2} + y^{2} \leq a^{2})$ ，取下侧，设 $S$ 与 $S_{1}$ 所围立体为 $\Omega$ ，如图6.10所示，由高斯公式得
- 方法2 用分面投影法计算 $I = \frac{1}{a}\iint_{S}^{}axdydz + (z + a)^{2}dxdy.$
- 方法3 合一投影法

## 典型例题一句话思路索引 (书名 | 章节)
- 例 17 求 $I = \oint_{L}^{}(y^{2} + z^{2})\, dx + (z^{2} + x^{2})\, dy + (x^{2} + y^{2})\, dz$ ，其中 L 是球面 $x^{2} + y^{2} + z^{2} = 2bx$ 与柱面 — 记 $\Sigma$ 为曲线 L 所围球面部分的外侧（如图 6.9 所示）． $\Sigma$ 所在侧的单位法向量为 $e_{n} = \left( \frac{x - b}{b},\frac{y}{b},\frac{z}{b} \right)$ ．由斯托克斯公式，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 18 在变力 F = yz i + zx j + xy k 的作用下，质点由原点沿直线运动到椭球面 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$ 上第一卦限的点 $M(\xi,\eta,\zeta)$ ，问 $\xi,\eta,\zeta$ 取何值时，力 F 所作的功 W 最大？并求出 W 的最大值 — 直线 $\overline{OM}$ 方程为 $x = \xi t,y = \eta t,z = \zeta t,t$ 从0到1，质点由原点沿直线运动点 $M(\xi,\eta,\zeta)$ 力 $F$ 所作的功 $W$ 为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例1 计算曲面积分 $\iint_{S}^{}\frac{ax\, dy\, dz + (z + a)^{2}\, dx\, dy}{(x^{2} + y^{2} + z^{2})^{\frac{1}{2}}}$ ，其中 $S$ 为下半球面 $z = - \sqrt{a^{2} - x^{2} - y^{2}}$ 的上侧， — 将曲面方程 $x^{2} + y^{2} + z^{2} = a^{2}$ 代入积分式的分母，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11371 | 切片: puheping_vol2_ch001_p4*