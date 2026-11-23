chars=11552 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 常微分方程 | part=1/2
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 常微分方程 -->
# 常微分方程

例 5.1 求二阶常系数线性微分方程 $y'' + \lambda y' = 2x + 1$ 的通解, 其中 $\lambda$ 为常数.

解 对应齐次方程 $y'' + \lambda y' = 0$ 的特征方程 $r^{2} + \lambda r = 0$ 的特征根为 $r = 0$ 或 $r = - \lambda$ .

(1) 当 $\lambda \neq 0$ 时, $y'' + \lambda y' = 0$ 的通解为 $y = C_{1} + C_{2}e^{- \lambda x}$ , 其中 $C_{1},C_{2}$ 为任意常数. 设原方程的特解形式为 $y^{*} = x(Ax + B)$ , 代入原方程, 比较同次幂项的系数, 解得 $A = \frac{1}{\lambda},B = \frac{\lambda - 2}{\lambda^{2}}$ , 故原方程的通解为 $y = C_{1} + C_{2}e^{- \lambda x} + x\left( \frac{1}{\lambda}x + \frac{\lambda - 2}{\lambda^{2}} \right)$ .

(2) 当 $\lambda = 0$ 时, $y'' = 2x + 1$ , 积分两次得方程的通解为 $y = \frac{1}{3}x^{3} + \frac{1}{2}x^{2} + C_{1}x + C_{2}$ .

例 5.2 有一圆锥形的塔(如图 5.1 所示), 底半径为 R, 高为 $h(h > R)$ , 现沿塔身建一登上塔顶的楼梯, 要求楼梯曲线

在每一点的切线与过该点垂直于 $xOy$ 平面的直线的夹角为 $\frac{\pi}{4}$ , 楼梯入口在点 $(R,0,0)$ , 试求楼梯曲线的方程.

解 在曲线上任取一点为 $P(x,y,z)$ ，由 $\frac{h - z}{h} = \frac{r}{R}$ 知， $z = h - \frac{h}{R}r$ ，其中 $r = \sqrt{x^{2} + y^{2}}$ ，则曲线参数

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId56.jpg){width="6.0in" height="6.069902668416448in"}

图5.1

大学数学竞赛指导

方程为

$$x = r(\theta)\cos\theta,\quad y = r(\theta)\sin\theta,\quad z = h - \frac{h}{R}r(\theta),\quad 0 \leq \theta \leq 2\pi.$$

曲线在点 $P(x,y,z)$ 处的切向量为 $\mathbf{\tau} = \lbrack x'(\theta),y'(\theta),z'(\theta)\rbrack$ ，其中

$$x'(\theta) = r'(\theta)\cos\theta - r(\theta)\sin\theta,\quad y'(\theta) = r'(\theta)\sin\theta + r(\theta)\cos\theta,$$

$$z'(\theta) = - \frac{h}{R}r'(\theta),$$

垂线方向向量为 $k = \lbrack 0,0,1\rbrack$ ，依题意，知

$$\cos\frac{\pi}{4} = \frac{\mathbf{\tau} \cdot \mathbf{k}}{|\mathbf{\tau}| \cdot |\mathbf{k}|} = \frac{z'(\theta)}{\sqrt{x^{'2}(\theta) + y^{'2}(\theta) + z^{'2}(\theta)}},$$

即 $\frac{1}{\sqrt{2}} = \frac{- \frac{h}{R}r'(\theta)}{\sqrt{r'^{2}(\theta) + r^{2}(\theta) + \frac{h^{2}}{R^{2}}r'^{2}(\theta)}}$ ，化简得 $\frac{dr}{d\theta} = \pm \frac{Rr}{\sqrt{h^{2} - R^{2}}}$ ，由实际问题的意义，应有 $\frac{dr}{d\theta} < 0$ ，故得微分方程

$$\frac{dr}{d\theta} = - \frac{Rr}{\sqrt{h^{2} - R^{2}}}.$$

解得 $r = C_{1}e^{- \frac{R}{\sqrt{h^{2} - R^{2}}}\theta}$ ，由 $\theta = 0,r = R$ 得 $C_{1} = R$ ，故 $r = Re^{- \frac{R}{\sqrt{h^{2} - R^{2}}\theta}}$ ，将其代入式①即得楼梯曲线(它是圆锥螺线)方程：

$$x = r(\theta)\cos\theta,\quad y = r(\theta)\sin\theta,\quad z = h - \frac{h}{R}r(\theta),\quad 0 \leq \theta \leq 2\pi,$$

其中 $r = Re^{- \frac{R}{\sqrt{h^{2} - R^{2}}}}\theta$

例5.3 设函数 $f(x,y)$ 可微， $f_{x}'(x,y) = - f(x,y),f\left( 0,\frac{\pi}{2} \right) = 1$ ，且满足

$$\lim_{n \rightarrow \infty}\left\lbrack \frac{f(0,y + \frac{1}{n})}{f(0,y)} \right\rbrack^{n} = e^{\cot y},$$

求 $f(x,y)$

解 方法1 先计算极限：

$$\begin{aligned}
\lim_{n \rightarrow \infty}\left\lbrack \frac{f(0,y + \frac{1}{n})}{f(0,y)} \right\rbrack^{n} & = \lim_{n \rightarrow \infty}\left\lbrack 1 + \frac{f(0,y + \frac{1}{n}) - f(0,y)}{f(0,y)} \right\rbrack^{n} \\
 & = e^{\lim_{n \rightarrow \infty}\frac{f(0,y + \frac{1}{n}) - f(0,y)}{\frac{1}{n}f(0,y)}} = e^{\frac{f_{y}(0,y)}{f(0,y)}},
\end{aligned}$$

依题意，得 $\frac{f_{y}'(0,y)}{f(0,y)} = \frac{d\ln f(0,y)}{dy} = \cot y$ ，对 $y$ 积分得 $\ln f(0,y) = \ln\sin y +$

$\ln C$ ，故 $f(0,y) = C\sin y.$ 代入 $f\left( 0,\frac{\pi}{2} \right) = 1$ 得 $C = 1$ ，即

$$f(0,y) = \text{ s i n }y.$$

又由 $\frac{\partial f}{\partial x} = - f$ 积分得 $f(x,y) = \varphi(y)e^{- x}$ ，由 $f(0,y) = \sin y$ 知， $\varphi(y) =$ $\sin y$ ，所以 $f(x,y) = e^{- x}\sin y.$

方法2 视 $y$ 为常数，求解分离变量方程 $\frac{df(x,y)}{f(x,y)} = - dx$ ，得

$$\ln f(x,y) = - x + \ln\varphi(y),\quad\text{即}\quad f(x,y) = \varphi(y)e^{- x}.$$

依题意，得

$$e^{\cot y} = \lim_{n \rightarrow \infty}\left\lbrack \frac{\varphi(y + \frac{1}{n})}{\varphi(y)} \right\rbrack^{n} = \lim_{n \rightarrow \infty}\left\lbrack 1 + \frac{\varphi(y + \frac{1}{n}) - \varphi(y)}{\varphi(y)} \right\rbrack^{n} = e^{\frac{\varphi'(y)}{\varphi(y)}}$$

及 $\varphi\left( \frac{\pi}{2} \right) = 1.$

于是，有 $\frac{\varphi'(y)}{\varphi(y)} = \cot y$ ，两边积分并整理得 $\varphi(y) = C\sin y$ ，代入初始条件得 $C = 1$ ，所以， $f(x,y) = e^{- x}\sin y.$

例5.4 设 $f(0) = 3$ ，试确定可微函数 $f(x)$ 使曲线积分

$$\int_{L}^{}(1 + y)f(x)dx + (f(x) + x)dy$$

与路径无关.

解 设 $P = (1 + y)f(x),Q = f(x) + x$ ，因为曲线积分与路径无关，则由 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ 得

$$f'(x) - f(x) = - 1.$$

解此微分方程得 $f(x) = Ce^{x} + 1$ ，代入初始条件得 $C = 2$ ，故 $f(x) = 2e^{x} + 1$ .

例5.5 设函数 $f(t)$ 在 $\lbrack 0, + \infty)$ 上可导，且满足

$$f(t) = e^{\pi t^{2}} + \iint_{D}^{}f(\sqrt{x^{2} + y^{2}})d\sigma,$$

其中， $D:x^{2} + y^{2} \leq t^{2}$ .求 $f(t)$

解

$$\iint_{D}^{}f(\sqrt{x^{2} + y^{2}})d\sigma = \int_{0}^{2\pi}d\theta\int_{0}^{t}f(\rho)\rho d\rho = 2\pi\int_{0}^{t}f(\rho)\rho d\rho,$$

依题意，得 $f(t) = e^{\pi t^{2}} + 2\pi\int_{0}^{t}f(\rho)\rho d\rho.$ 方程两边求导数得

$$f'(t) = 2\pi te^{\pi t^{2}} + 2\pi tf(t),\quad\text{即}\quad f'(t) - 2\pi tf(t) = 2\pi te^{\pi t^{2}},$$

则

$$f(t) = e^{\int 2\pi tdt}\left( \int 2\pi te^{\pi t^{2}}e^{\int - 2\pi tdt}dt + C \right) = (C + \pi t^{2})e^{\pi t^{2}}.$$

由 $f(0) = 1$ 得 $C = 1$ ，所以， $f(t) = (1 + \pi t^{2})e^{\pi t^{2}}$ .

例5.6 设函数 $f(t)$ 在 $\lbrack 0, + \infty)$ 上连续， $\Omega(t) = \{(x,y,z) \in \mathbb{R}^{3} \mid x^{2} + y^{2} + z^{2} \leq t^{2},z \geq 0\}$ ， $S(t)$ 是 $\Omega(t)$ 的表面， $D(t)$ 是 $\Omega(t)$ 在 $xOy$ 平面的投影区域， $L(t)$ 是 $D(t)$ 的边界曲线，已知当 $t \in (0, + \infty)$ 时，恒有

$$\begin{matrix}
\oint_{L(t)}^{}f(x^{2} + y^{2})\sqrt{x^{2} + y^{2}}ds + ∯_{S(t)}^{}(x^{2} + y^{2} + z^{2})dS \\
 = \iint_{D(t)}^{}f(x^{2} + y^{2})d\sigma + \iiint_{\Omega(t)}^{}\sqrt{x^{2} + y^{2} + z^{2}}dV,
\end{matrix}$$

求 $f(t)$ 的表达式.

解 因为

$$\oint_{L(t)}^{}f\left( x^{2} + y^{2} \right)\sqrt{x^{2} + y^{2}}ds = tf\left( t^{2} \right)\oint_{L(t)}^{}ds = 2\pi t^{2}f\left( t^{2} \right),$$

$$∯_{S(t)}^{}(x^{2} + y^{2} + z^{2})dS = t^{2}\iint_{S\text{上半球面}}^{}dS + \iint_{S\text{底面}}^{}(x^{2} + y^{2})dS = 2\pi t^{4} + \frac{\pi}{2}t^{4} = \frac{5\pi}{2}t^{4},$$

$$\iint_{D(t)}^{}f(x^{2} + y^{2})d\sigma = \int_{0}^{2\pi}d\theta\int_{0}^{t}f(r^{2})rdr = 2\pi\int_{0}^{t}f(r^{2})rdr,$$

$$\iiint_{\Omega(t)}^{}\sqrt{x^{2} + y^{2} + z^{2}}dV = \int_{0}^{2\pi}d\theta\int_{0}^{\frac{\pi}{2}}d\varphi\int_{0}^{t}rr^{2}\sin\varphi dr = \frac{1}{2}\pi t^{4},$$

所以，

$$2\pi t^{2}f(t^{2}) + \frac{5\pi}{2}t^{4} = 2\pi\int_{0}^{t}f(r^{2})rdr + \frac{1}{2}\pi t^{4},$$

即

$$t^{2}f(t^{2}) + t^{4} = \int_{0}^{t}f(r^{2})rdr,$$

两边求导，得

$$2t^{3}f'(t^{2}) + 2tf(t^{2}) + 4t^{3} = tf(t^{2}),$$

令 $u = t^{2}$ ，得

$$f'(u) + \frac{1}{2u}f(u) = - 2,$$

解得

$f(u) = - \frac{4}{3}u + \frac{C}{\sqrt{u}}$ ，其中 $C$ 为任意常数.

例5.7 设 $f(u)$ 为可微函数， $z = xf\left( \frac{y}{x} \right) + y$ 满足关系式 $x\frac{\partial z}{\partial x} - y\frac{\partial z}{\partial y} =$

2z, 且 $f(1) = 1$ , 求 $f(u)$ 的表达式.

解 令 $u = \frac{y}{x}$ , 则 $z = xf(u) + y$ , 从而

$$\frac{\partial z}{\partial x} = f(u) - \frac{y}{x}f'(u),\frac{\partial z}{\partial y} = f'(u) + 1,$$

代入方程 $x\frac{\partial z}{\partial x} - y\frac{\partial z}{\partial y} = 2z$ 得

$$f'(u) + \frac{1}{2u}f(u) = - \frac{3}{2},$$

解得 $f(u) = - u + \frac{C}{\sqrt{u}}$ ，代入初始条件得 $C = 2$ ，所以， $f(u) = - u + \frac{2}{\sqrt{u}}$

例5.8 设函数 $f(u)$ 具有二阶连续导数，函数 $z = f(e^{x}\sin y)$ 满足方程 $\frac{\partial^{2}z}{\partial x^{2}} + \frac{\partial^{2}z}{\partial y^{2}} = (z + 1)e^{2x}$ ，若 $f(0) = 0,f'(0) = 0$ ，求函数 $f(u)$ 的表达式.

解

$$\frac{\partial z}{\partial x} = f'(u)e^{x}\sin y,\quad\frac{\partial z}{\partial y} = f'(u)e^{x}\cos y,$$

$$\frac{\partial^{2}z}{\partial x^{2}} = f'(u)e^{x}\sin y + f^{''}(u)e^{2x}\sin^{2}y,\quad\frac{\partial^{2}z}{\partial y^{2}} = - f'(u)e^{x}\sin y + f^{''}(u)e^{2x}\cos^{2}y,$$

代入 $\frac{\partial^{2}z}{\partial x^{2}} + \frac{\partial^{2}z}{\partial y^{2}} = (z + 1)e^{2x}$ ，得 $f''(u) - f(u) = 1.$

此方程对应的齐次方程 $f''(u) - f(u) = 0$ 的通解为 $f(u) = C_{1}e^{u} + C_{2}e^{- u}$ ，方程 $f''(u) - f(u) = 1$ 的一个特解为 $f^{*}(u) = - 1$ ，所以原方程的通解为 $f(u) = C_{1}e^{u} + C_{2}e^{- u} - 1$ ，其中 $C_{1},C_{2}$ 是任意常数。

由 $f(0) = 0,f'(0) = 0$ 得 $C_{1} = C_{2} = \frac{1}{2}$ , 从而函数 $f(u)$ 的表达式为

$$f(u) = \frac{1}{2}(e^{u} + e^{- u}) - 1.$$

例5.9 设曲线 $y = y(x)$ 上任一点 $P(x,y)$ 处的切线在 $y$ 轴上的截距等于在同点处法线在 $x$ 轴上的截距，求此曲线方程.

解 如图 5.2 所示, 曲线在点 $P(x,y)$ 处的切线方程和法线方程分别为

$$Y - y = y'(X - x)\quad\text{和}\quad Y - y = - \frac{1}{y'}(X - x),$$

切线在 $y$ 轴上的截距为 $y - xy'$ ，法线在 $x$ 轴上的截距为 $x + yy'$ ，依题意有

$$y - xy' = x + yy',\quad\text{即}\quad y' = \frac{y - x}{y + x}.$$

解此齐次方程，令 $y = ux$ ，得 $\frac{1 + u}{1 + u^{2}}du = - \frac{dx}{x}$ 积分得

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId59.jpg){width="6.0in" height="5.013558617672791in"}

图5.2

$$\arctan u + \ln\sqrt{1 + u^{2}} = - \ln|x| + C,$$

即

$$\arctan\frac{y}{x} + \ln\sqrt{x^{2} + y^{2}} = C.$$

例5.10 设 $h(t)$ 为三阶可导函数， $u = h(xyz),h(1) = f_{xy}''(0,0)$ ， $h'(1) = f_{yx}''(0,0)$ ，且满足 $\frac{\partial^{3}u}{\partial x\partial y\partial z} = x^{2}y^{2}z^{2}h'''(xyz)$ ，求 $u$ 的表达式，其中

$$f(x,y) = \left\{ \begin{matrix}
xy\frac{x^{2} - y^{2}}{x^{2} + y^{2}}, & (x,y) \neq (0,0), \\
0, & (x,y) = (0,0).
\end{matrix} \right.\ $$

解 $u_{x}' = yzh'(xyz),u_{xy}'' = zh'(xyz) + xyz^{2}h''(xyz)$ ，

$$u_{xyz}^{'''} = h'(xyz) + xyzh^{''}(xyz) + 2xyzh^{''}(xyz) + x^{2}y^{2}z^{2}h^{'''}(xyz),$$

故 $3xyzh''(xyz) + h'(xyz) = 0$ ，令 $xyz = t$ 得

$$3th^{''}(t) + h'(t) = 0,$$

设 $v = h'(t)$ ，得 $3tv' + v = 0$ ，分离变量，得 $v = \frac{C}{\sqrt[3]{t}}$ ，从而 $h(t) = C_{1}t^{\frac{2}{3}} + C_{2}$ 。

又 $f(x,0) = 0$ ，则易知 $f_{x}'(0,0) = 0.$ 当 $(x,y) \neq (0,0)$ 时，

$$f_{x}'(x,y) = y\frac{x^{2} - y^{2}}{x^{2} + y^{2}} + \frac{4x^{2}y^{3}}{(x^{2} + y^{2})^{2}}.$$

于是 $f_{x}'(0,y) = - y$ ，所以 $f_{xy}''(0,0) = - 1$ 。由对称性知 $f_{yx}''(0,0) = 1$ 。所以 $h(1) = - 1,h'(1) = 1$ ，于是 $C_{1} = \frac{3}{2},C_{2} = - \frac{5}{2}$ ，这样 $h(t) = \frac{3}{2}t^{\frac{2}{3}} - \frac{5}{2}$ ，从而 $u = \frac{3}{2}(xyz)^{\frac{2}{3}} - \frac{5}{2}$ 。

例5.11 以 $yOz$ 坐标面上的平面曲线段 $y = f(z)(0 \leq z \leq h)$ 绕 $z$ 轴旋转所构成的旋转曲面和 $xOy$ 坐标面围成一个无盖容器，已知它的底面积为 $16\pi{cm}^{3}$ ，如果以 $3{cm}^{3}/s$ 的速度把水注入容器内，水表面的面积以 $\pi{cm}^{2}/s$ 增

大，试求曲线 $y = f(z)$ 的方程.

解 设在 t 时刻,无盖容器水深为 $z(t)$ ,则浸没的水的体积和水表面的面积分别为

$$V(t) = \int_{0}^{z}\pi f^{2}(r)dr,\quad S(t) = \pi f^{2}(z),$$

则由已知条件有

$$\frac{dV(t)}{dt} = \pi f^{2}(z)\frac{dz}{dt} = 3,$$

$$\frac{dS(t)}{dt} = 2\pi f(z)\frac{df(z)}{dz}\frac{dz}{dt} = \pi,$$

综合两式，得

$$2\pi f(z)\frac{df(z)}{dz}\frac{3}{\pi f^{2}(z)} = \pi,\quad\text{即}\quad\frac{df(z)}{f(z)} = \frac{\pi}{6}dz,$$

两边同时对 z 积分得 $f(z) = Ce^{\frac{\pi}{6}z}$ .

又已知无盖容器的底面积为 $16\pi{cm}^{3}$ ，因此当 $z = 0$ 时， $f(z) = 4$ ，从而 $C = 4$ ，故

$$f(z) = 4e^{\frac{\pi}{6}z}.$$

例 5.12 有一水平放置的直径为 30cm 的圆盘, 正在按每分钟四周的匀角速度旋转, 离圆盘较远但在同一水平面上有一点光源在发光, 一只昆虫

在距离光源最远处的圆盘边,头对光源,这时它立即惊起按 1cm/s 的速度爬行,爬行中头总是对着光源.试建立昆虫运动的微分方程,并问昆虫在圆盘边的哪点处离开圆盘?

解 如图 5.3 所示, 选择直角坐标系与极坐标系, 取圆盘中点为原点. 昆虫开始在 $(15,0)$ , 光源在 $( - \infty,0)$ , 圆盘按逆时钟方向旋转. 假设在时刻 t 昆虫位于 $(x,y)$ 点即 $(r,\theta)$ , 其水平速度和垂直速度分别为

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId62.jpg){width="6.0in" height="5.302083333333333in"}

图5.3

$$v_{x} = \frac{dx}{dt} = - 1 - \left( \frac{2\pi r}{15} \right)\sin\theta = - 1 - \frac{2\pi}{15}y,$$

$$v_{y} = \frac{dy}{dt} = \left( \frac{2\pi r}{15} \right)\cos\theta = \frac{2\pi}{15}x,$$

于是 $\frac{d^{2}x}{dt^{2}} = - \frac{2\pi dy}{15dt} = - \left( \frac{2\pi}{15} \right)^{2}x$ ，由此得到关于 $x$ 的微分方程

$$\frac{d^{2}x}{dt^{2}} + \left( \frac{2\pi}{15} \right)^{2}x = 0.$$

它的解为 $x = A\cos\left\lbrack \left( \frac{2\pi}{15} \right)t - \varphi \right\rbrack,y = A\sin\left\lbrack \left( \frac{2\pi}{15} \right)t - \varphi \right\rbrack - \frac{15}{2\pi}.$

因此，昆虫的运动是沿着圆周 $x^{2} + \left( y + \frac{15}{2\pi} \right)^{2} = A^{2}$ 作等速圆周运动. 圆心在点 $\left( 0, - \frac{15}{2\pi} \right)$ ，半径为 $A$ ，其中 $A$ 由初始条件 $t = 0,x = 15,y = 0$ 求得 $A^{2} = (15)^{2} + \left( \frac{15}{2\pi} \right)^{2}$ ，这个圆周与圆盘的边界交于点 $( - 15,0)$ ，所以昆虫从这一点离开圆盘.