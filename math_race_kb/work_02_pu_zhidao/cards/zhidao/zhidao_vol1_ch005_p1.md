# 卡片: zhidao_vol1_ch005_p1
来源书名: 《大学数学竞赛指导》
章节: 常微分方程
卷/分册: vol1 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId56.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId59.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId62.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $x = r(\theta)\cos\theta,\quad y = r(\theta)\sin\theta,\quad z = h - \frac{h}{R}r(\theta),\quad 0 \leq \theta \leq 2\pi.$
- $x'(\theta) = r'(\theta)\cos\theta - r(\theta)\sin\theta,\quad y'(\theta) = r'(\theta)\sin\theta + r(\theta)\cos\theta,$
- $z'(\theta) = - \frac{h}{R}r'(\theta),$
- $\cos\frac{\pi}{4} = \frac{\mathbf{\tau} \cdot \mathbf{k}}{|\mathbf{\tau}| \cdot |\mathbf{k}|} = \frac{z'(\theta)}{\sqrt{x^{'2}(\theta) + y^{'2}(\theta) + z^{'2}(\theta)}},$
- $\frac{dr}{d\theta} = - \frac{Rr}{\sqrt{h^{2} - R^{2}}}.$
- $x = r(\theta)\cos\theta,\quad y = r(\theta)\sin\theta,\quad z = h - \frac{h}{R}r(\theta),\quad 0 \leq \theta \leq 2\pi,$
- $\lim_{n \rightarrow \infty}\left\lbrack \frac{f(0,y + \frac{1}{n})}{f(0,y)} \right\rbrack^{n} = e^{\cot y},$
- $$
\begin{aligned}
\lim_{n \rightarrow \infty}\left\lbrack \frac{f(0,y + \frac{1}{n})}{f(0,y)} \right\rbrack^{n} & = \lim_{n \rightarrow \infty}\left\lbrack 1 + \frac{f(0,y + \frac{1}{n}) - f(0,y)}{f(0,y)} \right\rbrack^{n} \\
 & = e^{\lim_{n \rightarrow \infty}\frac{f(0,y + \frac{1}{n}) - f(0,y)}{\frac{1}{n}f(0,y)}} = e^{\frac{f_{y}(0,y)}{f(0,y)}},
\end{aligned}
$$
- $f(0,y) = \text{ s i n }y.$
- $\ln f(x,y) = - x + \ln\varphi(y),\quad\text{即}\quad f(x,y) = \varphi(y)e^{- x}.$
- $e^{\cot y} = \lim_{n \rightarrow \infty}\left\lbrack \frac{\varphi(y + \frac{1}{n})}{\varphi(y)} \right\rbrack^{n} = \lim_{n \rightarrow \infty}\left\lbrack 1 + \frac{\varphi(y + \frac{1}{n}) - \varphi(y)}{\varphi(y)} \right\rbrack^{n} = e^{\frac{\varphi'(y)}{\varphi(y)}}$
- $\int_{L}^{}(1 + y)f(x)dx + (f(x) + x)dy$
- $f'(x) - f(x) = - 1.$
- $f(t) = e^{\pi t^{2}} + \iint_{D}^{}f(\sqrt{x^{2} + y^{2}})d\sigma,$
- $\iint_{D}^{}f(\sqrt{x^{2} + y^{2}})d\sigma = \int_{0}^{2\pi}d\theta\int_{0}^{t}f(\rho)\rho d\rho = 2\pi\int_{0}^{t}f(\rho)\rho d\rho,$
- $f'(t) = 2\pi te^{\pi t^{2}} + 2\pi tf(t),\quad\text{即}\quad f'(t) - 2\pi tf(t) = 2\pi te^{\pi t^{2}},$
- $f(t) = e^{\int 2\pi tdt}\left( \int 2\pi te^{\pi t^{2}}e^{\int - 2\pi tdt}dt + C \right) = (C + \pi t^{2})e^{\pi t^{2}}.$
- $$
\begin{matrix}
\oint_{L(t)}^{}f(x^{2} + y^{2})\sqrt{x^{2} + y^{2}}ds + ∯_{S(t)}^{}(x^{2} + y^{2} + z^{2})dS \\
 = \iint_{D(t)}^{}f(x^{2} + y^{2})d\sigma + \iiint_{\Omega(t)}^{}\sqrt{x^{2} + y^{2} + z^{2}}dV,
\end{matrix}
$$
- $\oint_{L(t)}^{}f\left( x^{2} + y^{2} \right)\sqrt{x^{2} + y^{2}}ds = tf\left( t^{2} \right)\oint_{L(t)}^{}ds = 2\pi t^{2}f\left( t^{2} \right),$
- $∯_{S(t)}^{}(x^{2} + y^{2} + z^{2})dS = t^{2}\iint_{S\text{上半球面}}^{}dS + \iint_{S\text{底面}}^{}(x^{2} + y^{2})dS = 2\pi t^{4} + \frac{\pi}{2}t^{4} = \frac{5\pi}{2}t^{4},$

## 二级结论与解题套路
- 解 方法1 先计算极限：
- 方法2 视 $y$ 为常数，求解分离变量方程 $\frac{df(x,y)}{f(x,y)} = - dx$ ，得
- 例5.11 以 $yOz$ 坐标面上的平面曲线段 $y = f(z)(0 \leq z \leq h)$ 绕 $z$ 轴旋转所构成的旋转曲面和 $xOy$ 坐标面围成一个无盖容器，已知它的底面积为 $16\pi{cm}^{3}$ ，如果以 $3{cm}^{3}/s$ 的速度把水注入容器内，水表面的面积以 $\pi{cm}^{2}/s$ 增

## 典型例题一句话思路索引 (书名 | 章节)
- 例 5.1 求二阶常系数线性微分方程 $y'' + \lambda y' = 2x + 1$ 的通 — , 其中 $\lambda$ 为常数. [《大学数学竞赛指导》 | 常微分方程]
- 例 5.2 有一圆锥形的塔(如图 5 — 在曲线上任取一点为 $P(x,y,z)$ ，由 $\frac{h - z}{h} = \frac{r}{R}$ 知， $z = h - \frac{h}{R}r$ ，其中 $r = \sqrt{x^{2} + y^{2}}$ ，则曲线参数 [《大学数学竞赛指导》 | 常微分方程]
- 例5.3 设函数 $f(x,y)$ 可微， $f_{x}'(x,y) = - f(x,y),f\left( 0,\frac{\pi}{2} \right) = 1$ ，且满足 — 方法1 先计算极限： [《大学数学竞赛指导》 | 常微分方程]
- 例5.4 设 $f(0) = 3$ ，试确定可微函数 $f(x)$ 使曲线积分 — 设 $P = (1 + y)f(x),Q = f(x) + x$ ，因为曲线积分与路径无关，则由 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ 得 [《大学数学竞赛指导》 | 常微分方程]
- 例5.5 设函数 $f(t)$ 在 $\lbrack 0, + \infty)$ 上可导，且满足 — $$\iint_{D}^{}f(\sqrt{x^{2} + y^{2}})d\sigma = \int_{0}^{2\pi}d\theta\int_{0}^{t}f(\rho)\rho d\rho = 2\pi\int_{0}^{t}f(\rho)\rho d\rho,$$ [《大学数学竞赛指导》 | 常微分方程]
- 例5.6 设函数 $f(t)$ 在 $\lbrack 0, + \infty)$ 上连续， $\Omega(t) = \{(x — 因为 [《大学数学竞赛指导》 | 常微分方程]
- 例5.7 设 $f(u)$ 为可微函数， $z = xf\left( \frac{y}{x} \right) + y$ 满足关系式 $x\frac{\partial z}{\partial x} - y\frac{\partial z}{\partial y} =$ — 令 $u = \frac{y}{x}$ , 则 $z = xf(u) + y$ , 从而 [《大学数学竞赛指导》 | 常微分方程]
- 例5.8 设函数 $f(u)$ 具有二阶连续导数，函数 $z = f(e^{x}\sin y)$ 满足方程 $\frac{\partial^{2}z}{\partial x^{2}} + \frac{\partial^{2}z}{\partial y^{2}} = (z + 1)e^{2x}$ ，若 $f(0) = 0,f'(0) = 0$ ，求函数 $f(u)$ 的表达式 — $$\frac{\partial z}{\partial x} = f'(u)e^{x}\sin y,\quad\frac{\partial z}{\partial y} = f'(u)e^{x}\cos y,$$ [《大学数学竞赛指导》 | 常微分方程]
- 例5.9 设曲线 $y = y(x)$ 上任一点 $P(x,y)$ 处的切线在 $y$ 轴上的截距等于在同点处法线在 $x$ 轴上的截距，求此曲线方程 — 如图 5.2 所示, 曲线在点 $P(x,y)$ 处的切线方程和法线方程分别为 [《大学数学竞赛指导》 | 常微分方程]
- 例5.10 设 $h(t)$ 为三阶可导函数， $u = h(xyz),h(1) = f_{xy}''(0,0)$ ， $h'(1) = f_{yx}''(0,0)$ ，且满足 $\frac{\partial^{3}u}{\partial x\partial y\partial z} = x^{2}y^{2}z^{2}h'''(xyz)$ ，求 $u$ 的表达式，其中 — $u_{x}' = yzh'(xyz),u_{xy}'' = zh'(xyz) + xyz^{2}h''(xyz)$ ， [《大学数学竞赛指导》 | 常微分方程]
- 例5.11 以 $yOz$ 坐标面上的平面曲线段 $y = f(z)(0 \leq z \leq h)$ 绕 $z$ 轴旋转所构成的旋转曲面和 $xOy$ 坐标面围成一个无盖容器，已知它的底面积为 $16\pi{cm}^{3}$ ，如果以 $3{cm}^{3}/s$ 的速度把水注入容器内，水表面的面积以 $\pi{cm}^{2}/s$ 增 — 设在 t 时刻,无盖容器水深为 $z(t)$ ,则浸没的水的体积和水表面的面积分别为 [《大学数学竞赛指导》 | 常微分方程]
- 例 5.12 有一水平放置的直径为 30cm 的圆盘, 正在按每分钟四周的匀角速度旋转, 离圆盘较远但在同一水平面上有一点光源在发光, 一只昆虫 — 如图 5.3 所示, 选择直角坐标系与极坐标系, 取圆盘中点为原点. 昆虫开始在 $(15,0)$ , 光源在 $( - \infty,0)$ , 圆盘按逆时钟方向旋转. 假设在时刻 t 昆虫位于 $(x,y)$ 点即 $(r,\theta)$ , 其水平速度和垂直速度分别为 [《大学数学竞赛指导》 | 常微分方程]

---
*字符数: 11617 | 切片: zhidao_vol1_ch005_p1*