# 卡片: puheping_vol2_ch001_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId73.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & I = \frac{1}{a}\iint_{S}^{}\mathbf{F} \cdot \mathbf{d}\mathbf{S} = \frac{1}{a}\iint_{D_{xy}}^{}\mathbf{F}\lbrack x,y,z(x,y)\rbrack \cdot \mathbf{n}dxdy \\
 & \quad = \frac{1}{a}\iint_{D_{xy}}^{}\left( \frac{- ax^{2}}{\sqrt{a^{2} - x^{2} - y^{2}}} + (a - \sqrt{a^{2} - x^{2} - y^{2}})^{2} \right)dxdy \\
 & \quad\underline{\underline{\text{极坐标}}}\frac{1}{a}\int_{0}^{2\pi}d\varphi\int_{0}^{a}\left( \frac{- a\rho^{2}\cos^{2}\varphi}{\sqrt{a^{2} - \rho^{2}}} + (a - \sqrt{a^{2} - \rho^{2}})^{2} \right)\rho d\rho \\
 & \quad = \frac{1}{a}\left( - \frac{2}{3}a^{4}\pi + \frac{1}{6}a^{4}\pi \right) = - \frac{1}{2}a^{3}\pi
\end{aligned}
$$
- $$
\begin{matrix}
\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot \mathbf{d}\mathbf{S} = \iint_{\Sigma_{1}}^{}{rot}\mathbf{F} \cdot \mathbf{d}\mathbf{S} = \iint_{\Sigma_{1}}^{}\left| \begin{matrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
x - z & x^{3} + yz & - 3xy^{2}
\end{matrix} \right| \cdot \mathbf{d}\mathbf{S} \\
 = \iint_{\Sigma_{1}}^{}( - 6xy - y)dydz + (3y^{2} - 1)dzdx + 3x^{2}dxdy \\
 = 3\iint_{x^{2} + y^{2} \leq 4}^{}x^{2}dxdy = 12\pi
\end{matrix}
$$
- $\iint_{\Sigma + \Sigma_{2}}^{}{rot}\mathbf{F} \cdot \mathbf{dS} = - \iiint_{\Omega}^{}{div}(rot\mathbf{F})dV = - \iiint_{\Omega}^{}0dV = 0$
- $\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot \mathbf{dS} = \iint_{\Sigma_{2}}^{}{rot}\mathbf{F} \cdot \mathbf{dS} = 12\pi(\text{具体计算同方法}1)$
- $$
\begin{aligned}
\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot \mathbf{d}\mathbf{S} & = \oint_{L}^{}\mathbf{F} \cdot \mathbf{d}\mathbf{S} = \oint_{L}^{}(x - z,x^{3} + yz, - 3xy^{2}) \cdot (dx,dy,dz) \\
 & = \oint_{L}^{}(x - z)dx + (x^{3} + yz)dy - 3xy^{2}dz
\end{aligned}
$$
- $\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot d\mathbf{S} = \oint_{L}^{}xdx + x^{3}dy\overset{\text{格林公式}}{=}3\iint_{x^{2} + y^{2} \leq 4}^{}x^{2}dxdy = 12\pi$
- $$
\begin{aligned}
 & \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} = \frac{- 2x^{2} + y^{2} + 4z^{2}}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{5}{2}}} + \frac{x^{2} - 2y^{2} + 4z^{2}}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} + \frac{x^{2} + y^{2} - 8z^{2}}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} = 0, \\
 & \text{寻}\quad\iint_{S + S_{0}}^{}\frac{xdydz + ydzdx + zdxdy}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} = 0
\end{aligned}
$$
- $$
\begin{matrix}
\iint_{S_{0}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = - \iint_{D_{xy}}^{}\frac{dxdy}{(x^{2} + y^{2} + 4)^{\frac{3}{2}}} \\
 = - \int_{0}^{2\pi}d\varphi\int_{0}^{1}\frac{\rho}{(\rho^{2} + 4)^{\frac{3}{2}}}d\rho = - 2\pi\left( \frac{1}{2} - \frac{1}{\sqrt{5}} \right)
\end{matrix}\quad(D_{xy}:x^{2} + y^{2} \leq 1)
$$
- $I = \left( \iint_{S + S_{0}}^{} - \iint_{S_{0}}^{} \right)\frac{xdydz + ydzdx + zdxdy}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} = 2\pi\left( \frac{1}{2} - \frac{1}{\sqrt{5}} \right)$
- $I = \iiint_{Q}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV = 0.$
- $∯_{S + S_{\varepsilon}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = 0$
- $$
\begin{aligned}
 & \iint_{S_{\varepsilon}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = - \frac{1}{\varepsilon^{3}}\iint_{S_{\varepsilon}}^{}xdydz + ydzdx + zdxdy \\
 & \quad = - \frac{1}{\varepsilon^{3}}\iiint_{\Omega}^{}3dV = - \frac{3}{\varepsilon^{3}} \cdot \frac{4}{3}\pi \cdot \varepsilon \cdot \varepsilon \cdot \frac{1}{2}\varepsilon = - 2\pi(\Omega_{1}\text{是}S_{\varepsilon}\text{所围成的立体区域}). \\
 & \quad I = \left( \iint_{S + S_{1}}^{} - \iint_{S_{1}}^{} \right)\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = 0 - ( - 2\pi) = 2\pi
\end{aligned}
$$
- $$
\begin{aligned}
 & \iint_{S + S_{0} + S_{\delta}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = \iiint_{\Omega_{2}}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial P}{\partial y} + \frac{\partial P}{\partial z} \right)dV = 0 \\
 & \iint_{S_{0}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = - \iint_{D_{xy}}^{}\frac{- 2dxdy}{(x^{2} + y^{2} + 16)^{\frac{3}{2}}} \\
 & = 2\int_{0}^{2\pi}d\varphi\int_{0}^{2}\frac{\rho d\rho}{(\rho^{2} + 16)^{\frac{3}{2}}} = \left( 1 - \frac{2}{\sqrt{5}} \right)\pi \\
 & \iint_{S_{\delta}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = \frac{1}{\delta^{3}}\iint_{S_{\delta}}^{}xdxdy + ydydz + zdzdx \\
 & = - \frac{1}{\delta^{3}}\iiint_{\Omega_{3}}^{}3dV = - \frac{3}{\delta^{3}} \cdot \frac{4}{3}\pi \cdot \delta \cdot \delta \cdot \frac{\delta}{2} = - 2\pi(\Omega_{3}\text{是}S_{\delta}\text{所围成}
\end{aligned}
$$
- $I = \left( \iint_{S + S_{0} + S_{\delta}}^{} - \iint_{S_{0}}^{} - \iint_{S_{\delta}}^{} \right)\frac{xdydz + ydzdx + zdxdy}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} = 0 - \left( 1 - \frac{2}{\sqrt{5}} \right)\pi - ( - 2\pi) = \left( 1 + \frac{2}{\sqrt{5}} \right)\pi.$
- $I = \iint_{\Sigma}^{}(x^{3} - x)dydz + (2y^{3} - y)dzdx + (3z^{3} - z)dxdy.$
- $I = \iiint_{\Omega}^{}(3x^{2} + 6y^{2} + 9z^{2} - 3)dV = 3\iiint_{\Omega}^{}(x^{2} + 2y^{2} + 3z^{2} - 1)dxdydz$
- $\Omega = \left\{ (x,y,z) \mid x^{2} + 2y^{2} + 3z^{2} \leq 1 \right\}$
- $I = \frac{3}{\sqrt{6}}\iiint_{u^{2} + v^{2} + w^{2} \leq 1}^{}(u^{2} + v^{2} + w^{2} - 1)dudvdw$
- $I = \frac{3}{\sqrt{6}}\int_{0}^{2\pi}d\varphi\int_{0}^{\pi}d\theta\int_{0}^{1}(r^{2} - 1)r^{2}\sin\theta dr = - \frac{4\sqrt{6}}{15}\pi$
- $I = ∯_{\Sigma}^{}\left( \frac{2}{z\cos^{2}z} + \frac{1}{\cos^{2}z} - \frac{1}{z\cos^{2}z} \right)dxdy = ∯_{\Sigma}^{}\left( \frac{1}{z\cos^{2}z} + \frac{1}{\cos^{2}z} \right)dxdy$

## 二级结论与解题套路
- 评注（1）利用曲面方程化简积分表达式是计算中常用的方法. 本例的方法 1 中若不先将分母化简就不能用高斯公式，因为积分在平面 $S_{1}$ 上有奇点 $(0,0)$ .
- （2）曲面积分要根据积分式的特点合理选择计算方法。一般说来，若积分式为多项（至少两项），而曲面又不是平面或柱面，就不适宜选分面投影法计算。
- 解 方法1 改变积分曲面，把沿锥面的积分化为沿平面的积分.
- 方法 2 利用高斯公式.
- $$\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot \mathbf{dS} = \iint_{\Sigma_{2}}^{}{rot}\mathbf{F} \cdot \mathbf{dS} = 12\pi(\text{具体计算同方法}1)$$
- 方法 3 利用斯托克斯公式把曲面积分化为曲线积分.
- 评注 方法 1 与方法 2 本质上是同一种方法.
- 评注 本题曲面积分的被积式相同，但曲面不同，用高斯公式处理的方法也不同，一要注意利用曲面方程化简被积函数；二要注意积分区域是否为闭区域；三要注意积分闭区域内部是否有奇点.
- 解 方法1 由球面 $\Sigma$ 的对称性，知
- 方法 2 化为第一型曲面积分计算
- 评注 第二型曲面积分的对称性:

## 典型例题一句话思路索引 (书名 | 章节)
- 例 2 计算 $\iint_{\Sigma}^{}{rot}F \cdot dS,$ 其中 $F = (x - z,x^{3} + yz, - 3xy^{2}),\Sigma$ 是锥面 $z = 2 - \sqrt{x^{2} + y^{2}}$ 在 xOy 平面上方的部分，取上侧 — 方法1 改变积分曲面，把沿锥面的积分化为沿平面的积分. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例3 计算曲面积分 $I = \iint_{S}^{}\frac{x\, dy\, dz + y\, dz\, dx + z\, dx\, dy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}}$ — （1）补平面 $S_{0}:z = 1(x^{2} + y^{2} \leq 1)$ ，取下侧，在 $S$ 与 $S_{0}$ 围成的区域中 $(x,y,z) \neq (0,0,0)$ ，且 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例4 设 $\Sigma$ 是一个光滑封闭曲面，方向朝外 — 记 $\Sigma$ 围成的空间区域为 $\Omega$ ，由高斯公式得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例5 计算 $I = \iint_{\Sigma}^{}\frac{2\ dy\ dz}{x\cos^{2}x} + \frac{dz\ dx}{\cos^{2}y} - \frac{dx\ dy}{z\cos^{2}z}$ ，其中 $\Sigma$ 为球面 $x^{2} + y^{2} + z^{2} = 1$ 的外侧 — 方法1 由球面 $\Sigma$ 的对称性，知 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例6 记第二型的曲面积分 $I_{t} = \iint_{\Sigma_{t}}^{}P\, dy\, dz + Q\, dz\, dx + R\, dx\, dy$ ，其中 $P = Q = R = f((x^{2} + y^{2})z)$ ，有向曲面 $\Sigma_{t}$ 是圆柱体 $x^{2} + y^{2} \leq t^{2},0 \leq z \leq 1$ 的表面外侧 — （1）记 $\sum_{t}^{}$ 所围成的区域为 $\Omega$ ，由高斯公式 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11781 | 切片: puheping_vol2_ch001_p5*