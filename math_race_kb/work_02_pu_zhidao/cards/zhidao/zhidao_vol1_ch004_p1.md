# 卡片: zhidao_vol1_ch004_p1
来源书名: 《大学数学竞赛指导》
章节: 曲线积分与曲面积分 第3讲
卷/分册: vol1 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $∯_{\Sigma}^{}(x - y)dxdy + (y - z)xdydz,$
- $$
\begin{aligned}
\text{原式} & = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV \\
 & = \iiint_{\Omega}^{}\lbrack(y - z) + 0 + 0\rbrack dV = \iiint_{\Omega}^{}(y - z)dV.
\end{aligned}
$$
- $$
\begin{aligned}
\text{原式} & = 0 - \iiint_{\Omega}^{}zdV = - \int_{0}^{3}zdz\iint_{D_{z}:x^{2} + y^{2} \leq 1}^{}d\sigma \\
 & = - \pi\int_{0}^{3}zdz = - \frac{9}{2}\pi.
\end{aligned}
$$
- $\text{原式} = \int_{0}^{2\pi}d\theta\int_{0}^{1}rdr\int_{0}^{3}(r\sin\theta - z)dz = - \frac{9}{2}\pi.$
- $\iiint_{\Omega}^{}ydV = \iint_{D_{,x}}^{}d\sigma\int_{- \sqrt{1 - x^{2}}}^{\sqrt{1 - x^{2}}}ydy,$
- $\int_{- a}^{a}f(x)dx = \int_{0}^{a}\lbrack f(x) + f( - x)\rbrack dx.$
- $\iiint_{\Omega}^{}f(x,y,z)dxdydz = \iiint_{\Omega_{1}}^{}f(x,y,z)dxdydz,$
- $$
\begin{aligned}
\iiint_{\Omega}^{}z^{2}dV & = 2\iiint_{\Omega}^{}z^{2}dV = 2\int_{0}^{c}z^{2}dz\iint_{D_{z}:\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \leq 1 - \frac{z^{2}}{c^{2}}}^{}d\sigma \\
 & = 2\int_{0}^{c}z^{2} \cdot \pi ab\left( 1 - \frac{z^{2}}{c^{2}} \right)dz = \frac{4}{15}\pi abc^{3},
\end{aligned}
$$
- $\iiint_{\Omega}^{}x^{2}dV = \frac{4}{15}\pi a^{3}bc,\quad\iiint_{\Omega}^{}y^{2}dV = \frac{4\pi}{15}ab^{3}c,$
- $\iiint_{\Omega}^{}\frac{z^{2}}{c^{2}}dV = \iiint_{\Omega}^{}\frac{x^{2}}{a^{2}}dV = \iiint_{\Omega}^{}\frac{y^{2}}{b^{2}}dV,$
- $\iiint_{\Omega}^{}\frac{z^{2}}{c^{2}}dV = \frac{1}{3}\iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} \right)dV = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}d\varphi\int_{0}^{1}r^{2} \cdot abcr^{2}\sin\varphi dr = \frac{4\pi}{15}abc,$
- $$
\Gamma:\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = a^{2}, \\
x + y + z = 0,
\end{matrix} \right.\ \quad a > 0.
$$
- $\oint_{\Gamma}^{}x^{2}ds = \oint_{\Gamma}^{}y^{2}ds = \oint_{\Gamma}^{}z^{2}ds = \frac{1}{3}\oint_{\Gamma}^{}(x^{2} + y^{2} + z^{2})ds = \frac{a^{2}}{3}\oint_{\Gamma}^{}ds,$
- $I = \frac{4\pi}{3}a^{3} + 13 \times 2\pi a = \frac{4\pi}{3}a^{3} + 26\pi a.$
- $I_{2} = \oint_{\Gamma_{2}}^{}(x^{2} + y^{2} + 4x - 6y + 13)ds = \oint_{\Gamma_{2}}^{}(2x^{2} + 13)ds.$
- $ds = \sqrt{x^{'2}(\theta) + y^{'2}(\theta) + z^{'2}(\theta)}d\theta = ad\theta,$
- $∯_{\Sigma}^{}x^{2}dS = ∯_{\Sigma}^{}z^{2}dS,\quad ∯_{\Sigma}^{}(y - 1)dS = 0.$
- $I = 2∯_{\Sigma}^{}(x^{2} + y^{2} + z^{2})dS = 4∯_{\Sigma}^{}ydS = 4∯_{\Sigma}^{}\lbrack(y - 1) + 1\rbrack dS = 4∯_{\Sigma}^{}dS = 16\pi.$
- $$
\begin{aligned}
I_{1} & = \iint_{\Sigma}^{}\lbrack x,2(y + 1),3z\rbrack \cdot n^{0}dS = \iint_{\Sigma}^{}(x^{2} + 2y^{2} + 3z^{2} - 2)dS \\
 & = I - 2\iint_{\Sigma}^{}dS = I - 2 \times 4\pi = I - 8\pi.
\end{aligned}
$$
- $I_{1} = ∯_{\Sigma\text{外侧}}^{}xdydz + 2(y + 1)dzdx + 3zdxdy = \iiint_{\Omega}^{}(1 + 2 + 3)dV = 6 \times \frac{4}{3}\pi = 8\pi,$

## 二级结论与解题套路
- 下面给出上式左端三重积分计算的3种求解方法.
- 方法 1(利用对称性和三重积分的物理意义计算)
- 方法 2(利用对称性和截面法计算)
- 方法 3(在柱坐标下直接计算)
- 注 1) 由于重积分、线积分与面积分是转化为累次积分或定积分来求解的, 所以, 重积分、线积分与面积分的对称性本质上是定积分对称性的体现, 而且, 这些积分的对称性经常能从物理学角度得到很好的理解. 一般地, 二重积分、三重积分、对弧长的曲线积分与对面积的曲面积分的对称性依赖于被积函数与积分区域, 在物理上, 可以借助质量与质心来理解; 对坐标的曲线积分与对坐标的曲面积分的对称性不仅依赖于被积函数与积分区域, 还分别依赖于对应曲线与曲面
- 其中，依据定积分的性质知，上式右端内层积分为0.从物理角度，上式左端表示质量均匀分布（密度为1）的物体 $\Omega$ 关于 $xOz$ 平面的一阶静矩，或者 $\frac{1}{M}\iiint_{\Omega}^{}ydV = \bar{y} = 0.$
- 方法1 用截面法求 $\iiint_{\Omega}^{}z^{2}dV$ .
- 方法2 利用对称性求 $\iiint_{\Omega}^{}z^{2}dV$ . 由轮换对称性知
- 注 下面将本题作一些扩展.
- 解 方法1(利用对称性) 从曲面方程 $\Sigma:x^{2} + (y - 1)^{2} + z^{2} = 1$ 中看出， $x$ 与 $z$ 地位对等，且曲面 $\Sigma$ 关于平面 $y = 1$ 是对称的，故有
- 注 利用物理意义, 可得 $∯_{\Sigma}^{}y\, dS = \bar{y} \cdot ∯_{\Sigma}^{}dS$ , 其中 $(\bar{x},\bar{y},\bar{z}) = (0,1,0)$ 为
- 方法 2(Ⅰ型化Ⅱ型) 曲面 $\Sigma:x^{2} + (y - 1)^{2} + z^{2} = 1$ 的外法线单位向量为 $n^{0} = \lbrack x,y - 1,z\rbrack$ , 将第一型曲面积分化为第二型曲面积分, 得
- 方法 3(直接计算) 将曲面 $\Sigma$ 分成上下两个半球面, 上半球面的方程为
- 解 方法1(利用对称性并直接计算) 由球面 $\Sigma$ 的对称性, 知

## 典型例题一句话思路索引 (书名 | 章节)
- 例3.1 计算 — 记 $P = (y - z)x,Q = 0,R = x - y$ ，由高斯公式，得 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.2 计算 $\iiint_{\Omega}^{}(x + y + z)^{2}dV$ ，其中 $\Omega:\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} \leq 1$ — 令 $I = \iiint_{\Omega}^{}(x^{2} + y^{2} + z^{2} + 2xy + 2yz + 2xz)dV$ ，由对称性知 $\iiint_{\Omega}^{}xy\ dV = \iiint_{\Omega}^{}xz\ dV = \iiint_{\Omega}^{} [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.3 计算 $I = \oint_{\Gamma}^{}\lbrack(x + 2)^{2} + (y - 3)^{2}\rbrack ds$ ，其中 — (利用对称性) $I = \oint_{\Gamma}^{}(x^{2} + y^{2} + 4x - 6y + 13)ds$ . 曲线 $\Gamma$ 是平面 $x + y + z = 0$ 在球面 $x^{2} + y^{2} + z^{2} = a^{2}$ 上截下的大圆, 它是一个半径为 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.4 计算 $∯_{\Sigma}^{}(x^{2} + 2y^{2} + 3z^{2})dS$ ，其中 $\Sigma:x^{2} + y^{2} + z^{2} = 2y$ — 方法1(利用对称性) 从曲面方程 $\Sigma:x^{2} + (y - 1)^{2} + z^{2} = 1$ 中看出， $x$ 与 $z$ 地位对等，且曲面 $\Sigma$ 关于平面 $y = 1$ 是对称的，故有 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.5 计算 $I = \iint_{\Sigma}^{}\frac{2\ dy\ dz}{x\cos^{2}x} + \frac{dz\ dx}{\cos^{2}y} - \frac{dx\ dy}{z\cos^{2}z}$ , 其中 $\Sigma$ 为球面 $x^{2} + y^{2} + z^{2} = 1$ 的外侧 — 方法1(利用对称性并直接计算) 由球面 $\Sigma$ 的对称性, 知 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.6 一质点在变力 $F = \lbrack xy + e^{- x}\cos y,x^{2} + e^{- x}\sin y\rbrack$ 的作用下，从原点沿抛物线 $y = x^{2}$ 运动到点 $A(1,1)$ ，再沿直线运动到 $B(0,2)$ ，求在该过程中变力所做的功 — 变力所做的功为 $W = \int_{L}^{}(xy + e^{- x}\cos y)\, dx + (x^{2} + e^{- x}\sin y)\, dy$ . [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]

---
*字符数: 11527 | 切片: zhidao_vol1_ch004_p1*