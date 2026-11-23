# 卡片: zhidao_vol1_ch003_p3
来源书名: 《大学数学竞赛指导》
章节: 定积分与重积分
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId37.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId40.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId43.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
x = e^{u},y = e^{v},D':|u| + |v| \leq 1,J = \left| \begin{matrix}
x_{u} & x_{v} \\
y_{u} & y_{v}
\end{matrix} \right| = \left| \begin{matrix}
e^{u} & 0 \\
0 & e^{v}
\end{matrix} \right| = e^{u} \cdot e^{v}.
$$
- $$
\begin{aligned}
\iint_{D}^{}dxdy & = \iint_{D'}^{}|J|dudv = \iint_{D'}^{}e^{u} \cdot e^{v}dudv = \int_{- 1}^{0}e^{u}du\int_{u - 1}^{u + 1}e^{v}dv + \int_{0}^{1}e^{u}du\int_{u - 1}^{1 - u}e^{v}dv \\
 & = e - \frac{1}{e}.
\end{aligned}
$$
- $$
\begin{matrix}
I = \int_{- 1}^{1}dz\iint_{D(z)}^{}(x^{2} + y^{2})dxdy = \int_{- 1}^{1}dz\int_{0}^{2\pi}d\theta\int_{0}^{\sqrt{1 + z^{2}}}\rho^{2} \cdot \rho d\rho \\
 = \frac{\pi}{2}\int_{- 1}^{1}(1 + z^{2})^{2}dz = \pi\int_{0}^{1}(1 + 2z^{2} + z^{4})dz = \frac{28}{15}\pi.
\end{matrix}
$$
- $x_{0}(x - x_{0}) + y_{0}(y - y_{0}) + (z_{0} + 1)(z - z_{0}) = 0.$
- $\frac{x}{x_{0}} = \frac{y}{y_{0}} = \frac{z}{z_{0} + 1} \Rightarrow x_{0} = tx,\quad y_{0} = ty,\quad z_{0} + 1 = tz$
- $x^{2} + y^{2} + z^{2} = \frac{4}{t^{2}},\quad x^{2} + y^{2} + z^{2} + z = t(x^{2} + y^{2} + z^{2}),$
- $V = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}\sin\varphi d\varphi\int_{0}^{2}\cos\varphi\rho^{2}d\rho = \frac{2\pi}{3}\int_{0}^{\pi}(2 - \cos\varphi)^{3}d(2 - \cos\varphi) = \frac{40\pi}{3}.$
- $V = 8\iiint_{\Omega_{1}}^{}dV.$
- $r = a\sqrt{- \cos 2\varphi}.$
- $0 \leq \theta \leq \frac{\pi}{2},\quad\frac{\pi}{4} \leq \varphi \leq \frac{\pi}{2},\quad 0 \leq r \leq \sqrt{- \cos 2\varphi}.$
- $$
\begin{aligned}
V & = \iint_{D}^{}(4y + 2)d\sigma = \int_{- \frac{1}{2}}^{1}dy\int_{- \sqrt{1 - y^{2}}}^{\sqrt{1 - y^{2}}}(4y + 2)dx \\
 & = \frac{3\sqrt{3}}{2} + \frac{4}{3}\pi.
\end{aligned}
$$
- $$
\begin{aligned}
F_{z} & = \iiint_{\Omega}^{}G\mu\frac{z - a}{\lbrack x^{2} + y^{2} + (z - a)^{2}\rbrack^{\frac{3}{2}}}dV \\
 & = G\mu\int_{0}^{2\pi}d\theta\int_{0}^{R}\rho d\rho\int_{0}^{H}\frac{z - a}{\lbrack\rho^{2} + (z - a)^{2}\rbrack^{\frac{3}{2}}}dz \\
 & = 2\pi G\mu\int_{0}^{R}\rho d\rho\int_{0}^{H}\frac{z - a}{\lbrack\rho^{2} + (z - a)^{2}\rbrack^{\frac{3}{2}}}dz \\
 & = 2\pi G\mu\int_{0}^{H}(z - a)dz\int_{0}^{R}\frac{\rho}{\lbrack\rho^{2} + (z - a)^{2}\rbrack^{\frac{3}{2}}}d\rho \\
 & = 2\pi G\mu\int_{0}^{H}\left( \frac{1}{|z - a|} - \frac{1}{\sqrt{R^{2} + (z - a)^{2}}} \right)(z - a)dz.
\end{aligned}
$$
- $$
\begin{aligned}
F_{z} & = 2\pi G\mu\int_{0}^{H}\left( - 1 - \frac{z - a}{\sqrt{R^{2} + (z - a)^{2}}} \right)dz \\
 & = 2\pi G\mu\left( - H - \sqrt{R^{2} + (H - a)^{2}} + \sqrt{R^{2} + a^{2}} \right).
\end{aligned}
$$
- $$
\begin{matrix}
F_{z} = 2\pi G\mu\int_{0}^{a}\left( - 1 - \frac{z - a}{\sqrt{R^{2} + (z - a)^{2}}} \right)dz + 2\pi G\mu\int_{a}^{H}\left( 1 - \frac{z - a}{\sqrt{R^{2} + (z - a)^{2}}} \right)dz \\
 = 2\pi G\mu(H - 2a - \sqrt{R^{2} + (H - a)^{2}} + \sqrt{R^{2} + a^{2}}).
\end{matrix}
$$
- $\lim_{a \rightarrow + \infty}F_{z} = \lim_{a \rightarrow + \infty}2\pi G\mu( - H - \sqrt{R^{2} + (H - a)^{2}} + \sqrt{R^{2} + a^{2}}) = 0.$
- $V = 16\iint_{D}^{}\sqrt{a^{2} - x^{2}}d\sigma,$
- $V = 16\int_{0}^{\frac{\pi}{4}}d\theta\int_{0}^{a}\sqrt{a^{2} - \rho^{2}\cos^{2}\theta}\rho d\rho = \frac{16}{3}a^{3}\int_{0}^{\frac{\pi}{4}}\frac{1 - \sin^{3}\theta}{\cos^{2}\theta}d\theta = 8(2 - \sqrt{2})a^{3}.$
- $S = 48\int_{L}^{}zdS,$
- $S = 48\int_{0}^{\frac{\pi}{4}}\sqrt{a^{2} - a^{2}\cos^{2}\theta}ad\theta = 48a^{2}\int_{0}^{\frac{\pi}{4}}\sin\theta d\theta = 24(2 - \sqrt{2})a^{2}.$
- $$
\begin{aligned}
\left( \int_{0}^{1}e^{- x^{2}}dx \right)^{2} & = \iint_{\substack{0 \leq x \leq 1 \\ 0 \leq y \leq 1}}^{}e^{- (x^{2} + y^{2})}dxdy \geq \iint_{\substack{x^{2} + y^{2} \leq 1 \\ x,y \geq 0}}^{}e^{- (x^{2} + y^{2})}dxdy \\
 & = \int_{0}^{\frac{\pi}{2}}d\theta\int_{0}^{1}e^{- \rho^{2}}\rho d\rho = \frac{\pi}{4}\left( 1 - \frac{1}{e} \right).
\end{aligned}
$$

## 二级结论与解题套路
- 解 方法1 设点 $Q$ 为 $(x_{0},y_{0},z_{0})$ ，则球面的切平面方程为
- 方法2 直接从直观角度建立曲面 $S$ 的球坐标方程 $\rho = 2 - \cos\varphi$ .
- 注 曲面 $\Sigma$ 是由 $yOz$ 平面内的双扭线 $C:(y^{2} + z^{2})^{2} = a^{2}(y^{2} - z^{2})$ 绕 $z$ 轴旋转一周所确定的曲面.
- 注 特别, 当 $a \rightarrow + \infty$ 时,
- 证 转化为二重积分方法证明.
- 故由二重积分的保号性质知 $I \geq 0$ . 又
- 证 方法 1 转化为二重积分方法证明.
- 这样，欲证结论等价于证明
- 又函数 $f(x)$ 为区间 $\lbrack 0,1\rbrack$ 上的正值函数，则由二重积分的保号性质知 $I \geq 0$ 。又
- 方法2 考虑辅助函数

## 典型例题一句话思路索引 (书名 | 章节)
- 例2.37 计算三重积分 $\iiint_{\Omega}^{}(x^{2} + y^{2})dV$ ，其中 $\Omega$ 为曲线 $\left\{ \begin{matrix} — 曲线 $\left\{ \begin{matrix} [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.38 设一球面的方程为 $x^{2} + y^{2} + (z + 1)^{2} = 4$ ，从原点向球面上任一点 $Q$ 处的切平面作垂线，垂足为点 $P$ ，当点 $Q$ 在球面上变动时，点 $P$ 的轨迹形成一封闭曲面 $S$ ，求此封闭曲面 $S$ 所围成的立体 $\Omega$ 的体积 — 方法1 设点 $Q$ 为 $(x_{0},y_{0},z_{0})$ ，则球面的切平面方程为 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.39 求由方程 $(x^{2} + y^{2} + z^{2})^{2} = a^{2}(x^{2} + y^{2} - z^{2})$ 所确定的曲面 $\Sigma$ 所围空间立体 $\Omega$ 的体积 — 由于在曲面 $\Sigma$ 的方程中，将 $x$ 换成 $- x$ ，或者将 $y$ 换成 $- y$ ，或者将 $z$ 换成 $- z$ ，其方程的形式不变，所以， $\Omega$ 关于各坐标面以及各坐标轴对称，这样， $\Omega$ 在八个卦限内占有相同体积 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.40 一个底半径为1、高为6的开口圆柱形水桶，在距底为2处有两个小孔，两小孔的连线与水桶轴线相交，试问该桶最多能盛多少水？ — 由题意, 水桶平放时最多盛水量为 $\pi \cdot 1^{2} \cdot 2 = 2\pi$ . 欲使盛水量增加, 则水桶必须倾斜, 使水平面通过两孔连线. 当水平面与底面倾角达到最大时, 盛水量就最大. 此时, 通过两孔连线的水面与桶口边缘只有一个交点. 如图 2.2 所示, 水面应为过点 [《大学数学竞赛指导》 | 定积分与重积分]
- 例 2.41 在高为 H、底半径为 R，且密度均匀（密度 $\mu$ 为常数）的圆柱体中心轴上有一单位质点，它距圆柱体底面高度为 a，求圆柱体对质点的引力 — 建立如图 2.3 所示的坐标系, 则圆柱体为 $\Omega:x^{2} + y^{2} \leq R^{2},0 \leq z \leq H$ . 由于圆柱体的密度均匀, 由对称性知 $F_{x} = F_{y} = 0$ , [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.42 设空间 $\Omega$ 由 $x^{2} + y^{2} \leq a^{2}$ $y^{2} + z^{2} \leq a^{2},z^{2} + x^{2} \leq a^{2}$ 所确定，求 $\Omega$ 的体积 $V$ 和表面积 $A$ — （1）先求体积.由对称性， $\Omega$ 由3个坐标面等分为8份，而第一卦限内的部分又被平面 $y = x$ 所平分.由图2.4知， $\Omega$ 的十六分之一部分是由平面 $z = 0,y = 0,y = x$ 以及圆柱面 $x^{2} + y^{2} = a^{2},z^{2} + x^ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.43  — 明： $\frac{\pi}{4}\left( 1 - \frac{1}{e} \right) < \left( \int_{0}^{1}e^{- x^{2}}dx \right)^{2} < \frac{16}{25}.$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.44 设 $D:x^{2} + y^{2} \leq 1$ ， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.45 设函数 $f(x),g(x)$ 在区间 $\lbrack a,b\rbrack$ 上都连续，且都单调增加， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.46 设函数 $f(x)$ 为区间\[0,1\]上的正值连续函数，且单调减少， — 明： [《大学数学竞赛指导》 | 定积分与重积分]

---
*字符数: 11678 | 切片: zhidao_vol1_ch003_p3*