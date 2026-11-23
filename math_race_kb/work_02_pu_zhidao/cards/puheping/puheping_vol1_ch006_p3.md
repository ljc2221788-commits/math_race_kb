# 卡片: puheping_vol1_ch006_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第5章 多元数量值函数积分学
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId187.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\frac{1}{R + K} \leq \frac{1}{\sqrt{(x - a)^{2} + (y - b)^{2}}} \leq \frac{1}{r - K},(x,y) \in D$
- $\frac{1}{R + K}\iint_{D}^{}d\sigma \leq \iint_{D}^{}\frac{d\sigma}{\sqrt{(x - a)^{2} + (y - b)^{2}}} \leq \frac{1}{r - K}\iint_{D}^{}d\sigma$
- $$
\begin{aligned}
\left\lbrack \int_{a}^{b}f(x)dx \right\rbrack^{2} & = \int_{a}^{b}f(x)dx\int_{a}^{b}f(y)dy = \int_{a}^{b}dx\int_{a}^{b}f(x)f(y)dy \\
 & \leq \int_{a}^{b}dx\int_{a}^{b}\frac{1}{2}\left\lbrack f^{2}(x) + f^{2}(y) \right\rbrack dy \\
 & = \frac{1}{2}(b - a)\left\lbrack \int_{a}^{b}f^{2}(x)dx + \int_{a}^{b}f^{2}(y)dy \right\rbrack \\
 & = (b - a)\int_{a}^{b}f^{2}(x)dx
\end{aligned}
$$
- $$
\begin{aligned}
\left\lbrack \int_{a}^{b}f(x)dx \right\rbrack^{2} & = \int_{a}^{b}{\int_{a}^{b}f}(x)f(y)dxdy \leq \left( \int_{a}^{b}{\int_{a}^{b}f^{2}}(x)dxdy \right)^{\frac{1}{2}}\left( \int_{a}^{b}{\int_{a}^{b}f^{2}}(y)dxdy \right)^{\frac{1}{2}} \\
 & = \int_{a}^{b}{\int_{a}^{b}f^{2}}(x)dxdy = (b - a)\int_{a}^{b}f^{2}(x)dx
\end{aligned}
$$
- $$
\begin{aligned}
 & a = 1 + \lambda\int_{0}^{1}dx\int_{x}^{1}u(y)u(y - x)dy = 1 + \lambda\int_{0}^{1}u(y)dy\int_{0}^{y}u(y - x)dx(\text{积分换序}) \\
 & \overset{y - x = t}{=}1 + \lambda\int_{0}^{1}u(y)dy\int_{0}^{y}u(t)dt = 1 + \frac{\lambda}{2}\int_{0}^{1}u(y)dy\int_{0}^{1}u(t)dt(\text{对称性，见例4评注（2）}) \\
 & = 1 + \frac{\lambda}{2}a^{2}
\end{aligned}
$$
- $\iint_{D}^{}\frac{\partial^{4}f}{\partial x^{2}\partial y^{2}}g(x,y)dxdy = \iint_{D}^{}\frac{\partial^{2}f}{\partial y^{2}}\frac{\partial^{2}g}{\partial x^{2}}dxdy = \iint_{D}^{}\frac{\partial^{4}g}{\partial x^{2}\partial y^{2}}f(x,y)dxdy$
- $\iint_{D}^{}\frac{\partial^{4}f}{\partial x^{2}\partial y^{2}}g(x,y)dxdy = \int_{0}^{1}dy\int_{0}^{1}\frac{\partial^{4}f}{\partial x^{2}\partial y^{2}}g(x,y)dx = \int_{0}^{1}dy\int_{0}^{1}\frac{\partial^{2}f}{\partial y^{2}}\frac{\partial^{2}g}{\partial x^{2}}dx = \iint_{D}^{}\frac{\partial^{2}f}{\partial y^{2}}\frac{\partial^{2}g}{\partial x^{2}}dxdy$
- $\iint_{D}^{}\frac{\partial^{4}g}{\partial x^{2}\partial y^{2}}f(x,y)dxdy = \iint_{D}^{}\frac{\partial^{2}f}{\partial y^{2}}\frac{\partial^{2}g}{\partial x^{2}}dxdy$
- $$
\begin{aligned}
\left| \iint_{D}^{}f(x,y)dxdy \right| & = \frac{1}{4}\left| \iint_{D}^{}\frac{\partial^{4}g}{\partial x^{2}\partial y^{2}}f(x,y)dxdy \right| = \frac{1}{4}\left| \iint_{D}^{}\frac{\partial^{4}f}{\partial x^{2}\partial y^{2}}g(x,y)dxdy \right| \\
 & \leq \frac{1}{4}\iint_{D}^{}\left| \frac{\partial^{4}f}{\partial x^{2}\partial y^{2}} \right|g(x,y)dxdy \leq \frac{b}{4}\iint_{D}^{}g(x,y)dxdy
\end{aligned}
$$
- $f(\xi,x) = f(0,0) + f_{x}'(0,0)\xi + f_{y}'(0,0)x + o(\sqrt{\xi^{2} + x^{2}}) = f_{x}'(0,0)\xi + x + o(x)$
- $\text{原极限} = - \lim_{x \rightarrow 0^{+}}\frac{f_{x}'(0,0)\xi + x + o(x)}{x} = - 1$
- $\frac{\partial f}{\partial\rho} = \frac{\partial f}{\partial x} \cdot \frac{\partial x}{\partial\rho} + \frac{\partial f}{\partial y} \cdot \frac{\partial y}{\partial\rho} = \frac{\partial f}{\partial x}\cos\varphi + \frac{\partial f}{\partial y}\sin\varphi,\text{即}\rho\frac{\partial f}{\partial\rho} = x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}.$
- $$
\begin{aligned}
I & = \iint_{D}^{}\frac{xf_{x} + yf_{y}}{x^{2} + y^{2}}dxdy = \iint_{D}^{}\frac{\rho\frac{\partial f}{\partial\rho}}{\rho^{2}}\rho d\rho d\varphi = \int_{0}^{2\pi}d\varphi\int_{\varepsilon}^{1}\frac{\partial f}{\partial\rho}d\rho \\
 & = \int_{0}^{2\pi}f(\cos\varphi,\sin\varphi)d\varphi - \int_{0}^{2\pi}f(\varepsilon\cos\varphi,\varepsilon\sin\varphi)d\varphi \\
 & = 0 - 2\pi f(\varepsilon\cos\varphi^{*},\varepsilon\sin\varphi^{*})(\text{积分中值定理，}\varphi^{*} \in \lbrack 0,2\pi\rbrack) \\
 & \lim_{\varepsilon \rightarrow 0^{+}}I = - 2\pi f(0,0).
\end{aligned}
$$
- $$
\begin{aligned}
\iint_{D}^{}\frac{x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}}{x^{2} + y^{2}}dxdy & = \oint_{L_{1}}^{}Pdx + Qdy + \oint_{L_{2}}^{}Pdx + Qdy \\
 & = \oint_{L_{1}}^{}\frac{- yf(x,y)dx + xf(x,y)dy}{x^{2} + y^{2}} + \oint_{L_{2}}^{}\frac{- yf(x,y)dx + xf(x,y)dy}{x^{2} + y^{2}} \\
 & = \oint_{L_{1}}^{} - yf(x,y)dx + xf(x,y)dy + \frac{1}{\varepsilon^{2}}\oint_{L_{2}}^{} - yf(x,y)dx + xf(x,y)dy \\
 & = 0 + \frac{1}{\varepsilon^{2}}\int_{2\pi}^{0}\lbrack( - \varepsilon\sin\theta)( - \varepsilon\sin\theta) + \varepsilon\cos\theta \cdot \varepsilon\cos\theta\rbrack f(\varepsilon\cos\theta,\varepsilon\sin\theta)d\theta \\
 & = - \int_{0}^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)d\theta \\
 & = - 2\pi f(\varepsilon\cos\theta^{*},\varepsilon\sin\theta^{*})(\text{积分中值定理，}\theta^{*} \in \lbrack 0,2\pi\rbrack) \\
 & \lim_{\varepsilon \rightarrow 0^{+}}I = - 2\pi f(0,0).
\end{aligned}
$$
- $I = \int_{0}^{1}\rho d\rho\int_{0}^{2\pi}\left( \rho\cos\varphi \cdot \frac{\partial f}{\partial x} + \rho\sin\varphi \cdot \frac{\partial f}{\partial y} \right)d\varphi = \int_{0}^{1}\rho d\rho\int_{x^{2} + y^{2} = \rho^{2}}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right)$
- $\rho\cos\varphi d\varphi = dy,\rho\sin\varphi d\varphi = - dx$
- $I = \int_{0}^{1}\rho d\rho\int_{L\rho}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right)$
- $$
\begin{aligned}
\int_{L\rho}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right) & = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)dxdy \\
 & = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}e^{- (x^{2} + y^{2})}dxdy = \int_{0}^{2\pi}d\theta\int_{0}^{\rho}e^{- r^{2}}rdr = \pi(1 - e^{- \rho^{2}})
\end{aligned}
$$
- $I = \int_{0}^{1}\pi\rho(1 - e^{- \rho^{2}})d\rho = \frac{\pi}{2e}$
- $\iint_{D}^{}u\frac{\partial v}{\partial x}dxdy = \oint_{\partial D}^{}uvdy - \iint_{D}^{}v\frac{\partial u}{\partial x}dxdy\text{及}\iint_{D}^{}u\frac{\partial v}{\partial y}dxdy = - \oint_{\partial D}^{}uvdx - \iint_{D}^{}v\frac{\partial u}{\partial y}dxdy$

## 二级结论与解题套路
- 分析 只需找出被积函数在积分区域中的最大与最小值，利用积分估值定理就可得到所证不等式证明 易知 $\sqrt{(x - a)^{2} + (y - b)^{2}}$ 是两点间的距离函数，如图 5.13 所示，由几何直观可见，环形域$D:\ r^{2} \leq x^{2} + y^{2} \leq R^{2}\ u_{\cdot}$ 中的点到点( , )a b 的最小距离为r K- ，最大距离为 $R + K$ ，所以有
- 由积分估值定理可得
- 评注 利用被积函数在积分区域上的最值来估计积分值的大小是比较常用的方法，但这种估计比较粗略，只有当函数的最大与最小值相差不大时这种估计才较好.
- 评注 该题还有其他方法证明，如
- & \overset{y - x = t}{=}1 + \lambda\int_{0}^{1}u(y)dy\int_{0}^{y}u(t)dt = 1 + \frac{\lambda}{2}\int_{0}^{1}u(y)dy\int_{0}^{1}u(t)dt(\text{对称性，见例4评注（2）}) \\
- 评注 该题的关键是利用被积函数在区域边界为零的特点，通过分部积分将其转化为（简单的）已知函数的相关问题来处理，这是一种值得学习的方法.
- 分析 只需算出右边的积分. D为圆环域，选极坐标为好. 关键是将被积函数的分子化为极坐标形式. 由于被积函数中有抽象函数符号，积分有困难时可考虑用积分中值定理
- 证明 方法 1 令 $x = \rho\cos\varphi,y = \rho\sin\varphi$ ，则
- & = 0 - 2\pi f(\varepsilon\cos\varphi^{*},\varepsilon\sin\varphi^{*})(\text{积分中值定理，}\varphi^{*} \in \lbrack 0,2\pi\rbrack) \\
- 方法2 记 $P = - \frac{yf(x,y)}{x^{2} + y^{2}},Q = \frac{xf(x,y)}{x^{2} + y^{2}}$ ， 则 $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = \frac{x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}}{x^
- 记 $L_{1}:\ x^{2} + y^{2} = 1$ （逆时针方向）， $L_{2}:\ x^{2} + y^{2} = \varepsilon^{2}$ （顺时针方向）. 注意到 $f(x,y)$ 在 $L_{1}$ 上恒为零，由格林公式，有
- & = - 2\pi f(\varepsilon\cos\theta^{*},\varepsilon\sin\theta^{*})(\text{积分中值定理，}\theta^{*} \in \lbrack 0,2\pi\rbrack) \\
- 评注 格林公式及其应用将在第6章中讨论.
- 分析 积分区域是圆形域采用极坐标. 关键利用所给等式化简被积函数，为此可在半径为$\rho(0 \leq \rho \leq 1)$ 的圆周 $L_{\rho}$ 上运用格林公式；另一个方法是利用二重积分的分部积分公式.

## 典型例题一句话思路索引 (书名 | 章节)
- 例15  — 明： $\frac{\pi(R^{2} - r^{2})}{R + K} \leq \iint\frac{d\sigma}{D\sqrt{(x - a)^{2} + (y - b)^{2}}} \leq \frac{\pi(R^{2} - r^{2})}{r - K}$ , 其中， $0 < K = [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例 16 设 $f(x) \notin \lbrack a,b\rbrack$ 上连续， — 明： $\lbrack\int_{a}^{b}f(x)dx\rbrack^{2} \leq (b - a)\int_{a}^{b}f^{2}(x)dx$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例 17 设 $u(x) \in C\lbrack 0,1\rbrack$ 且 $u(x) = 1 + \lambda\int_{x}^{1}u(y)u(y - x)dy,$ ，试证： $\lambda \leq \frac{1}{2}$ — $\lambda \leq \frac{1}{2}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例4 评注（2）}) \\ — 明：$\left| \int_{D}^{}f(x,y)dxdy \right| \leq \frac{b}{144}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例 18 设四次可微函数 $f(x,\ y)$ 在平面区域 $D:0 \leq x,y \leq 1$ 的边界为零，且 $\left| \frac{\partial^{4}f}{\partial x^{2}\partial y^{2}} \right| \leq b,$ — 明：$\left| \int_{D}^{}f(x,y)dxdy \right| \leq \frac{b}{144}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例19 设函数 $f(x,y)$ 在 $0 \leq x,y \leq 1$ 内连续， $\begin{matrix} — 明：\$ \_ { x \^ { + } } { { 1 - \^ { - { { 4 } } } } } = - 1 \$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例 20 设 $f(x,y)$ 在单位圆上有连续的偏导数，且在边界上取值为零，求证 — $\lim_{\varepsilon \rightarrow 0^{+}}\iint\frac{x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}}{x^{2} + y^{2}}dxdy = - 2\pi f(0,0)$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例 21 设函数 f( , )x y 在区域 $D:\ x^{2} + y^{2} \leq 1$ 上有二阶连续偏导数，且 $\frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} = e^{- (x^{2} + y^{2})}$ ， — 明：\$\\iint \_ { \\cal D } \\left( \\frac { \\partial f } { \\partial x } + y \\frac { \\partial f } { \\partial y } \\right) \\mathrm { d } x \\mathrm [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例22  — 明：积分方程 $f(x,y) = 1 + \int_{0}^{x}{\int_{0}^{y}f}(u,\nu)dud\nu$ 在 $0 \leq x \leq 1,0 \leq y \leq 1$ 中至多有一个连续解. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]

---
*字符数: 11693 | 切片: puheping_vol1_ch006_p3*