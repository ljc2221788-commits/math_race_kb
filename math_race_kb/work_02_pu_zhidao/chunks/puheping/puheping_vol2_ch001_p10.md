chars=11695 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=10/11
例 35 设 $f(x)$ 二阶可导且 $f'(x) = f(1 - x)$ ，求 $f(x)$ .

分析 对所给方程求导，得到关于 $f(x)$ 的二阶微分方程.

解 在题设方程的两端求导可得 $f''(x) = - f'(1 - x) = - f(x)$ ，得到微分方程

$$f^{''}(x) + f(x) = 0,$$

方程的通解为 $f(x) = C_{1}\cos x + C_{2}\sin x$ .

又因 $f'(1) = f(0)$ ，则 $- C_{1}\sin x + C_{2}\cos x = C_{1}$ 。于是 $C_{2} = \frac{C_{1}(1 + \sin 1)}{\cos 1}$ ，所以

$$f(x) = C_{1}\left( \cos x + \frac{1 + \sin 1}{\cos 1}\sin x \right)$$

例 36 设二阶常系数线性非齐次方程为 $y'' + py' + qy = f(x)$ ，其中 p, q 为常数。其对应的齐次方程的特征根分别为 $r_{1},r_{2}$ 。证明：该方程的通解为

$$y = e^{r_{1}x}\left( \int e^{- r_{1}x}\left( e^{r_{2}x}\int e^{- r_{2}x}f(x)dx + C_{1} \right)dx + C_{2} \right)$$

分析 由特征根可确定方程中的系数 $p$ 与 $q$ . 为得到积分形式的解，需要作变量代换将二阶微分方程降阶为一阶方程，再积分求解.

证明 因 $r_{1} + r_{2} = - p,\quad r_{1} \cdot r_{2} = q$ ，所以原方程可化为

$$(y' - r_{1}y)' - r_{2}(y' - r_{1}y) = f(x)$$

令 $u = y' - r_{1}y$ ，则方程变为一阶线性方程

$$u' - r_{2}u = f(x)$$

通解为

$$u = e^{r_{2}x}\left( \int e^{- r_{2}x}f(x)dx + C_{1} \right)$$

即

$$y' - r_{1}y = e^{r_{2}x}\left( \int e^{- r_{2}x}f(x)dx + C_{1} \right)$$

再解此一阶线性方程得

$$y = e^{r_{1}x}\left( \int e^{- r_{1}x}\left( e^{r_{2}x}\int e^{- r_{2}x}f(x)dx + C_{1} \right)dx + C_{2} \right)$$

## 习题7.1

1.  若函数 $y = y(x)$ 连续，且满足 $x\int_{1}^{x}y(t)dt = (x + 1)\int_{1}^{x}ty(t)dt - x + 1$ ，求函数 $y(x)$ .

2.  设函数 $f(x)$ 可导，且对任何实数 $x,h$ 满足 $f(x) \neq 0$ ， $f(x + h) = \int_{x}^{x + h}\frac{t(t^{2} + 1)}{f(t)}dt + f(x)$ ，此外， $f(1) = \sqrt{2}$ ，求 $f(x)$ 的表达式.

3.  设 $f \in C( - \infty,\infty)$ , $f'(0)$ 存在，且对任意 x, y 有 $f(x + y) = f(x)f(y)$ ，求 $f(x)$ .

4.  求微分方程 $\frac{dy}{dx} = \frac{1}{x\sin^{2}(xy)} - \frac{y}{x}$ 的通解.

5.  求方程 $\frac{dy}{dx} = \frac{x + y + 3}{x - y + 1}$ 的通解.

6.  设 $\int_{0}^{1}f(tx)dt = \frac{1}{2}f(x) + 1,$ 其中 $f(x)$ 为连续函数，求 $f(x)$ .

7.  设 $\varphi(x)$ 是以 $2\pi$ 为周期的连续函数，且 $\Phi'(x) = \varphi(x)$ ， $\Phi'(0) = 0,\Phi'(2\pi) \neq 0.$

（1）求解 $y' + y\sin x = \varphi(x)e^{\cos x}$ ; （2）以上解中是否存在以 $2\pi$ 为周期的解，若有求之.

8.  设有微分方程 $y' - 2y = \varphi(x)$ ，其中 $\varphi(x) = \left\{ \begin{matrix}
    2, & \text{若 }x < 1 \\
    0, & \text{若 }x > 1
    \end{matrix} \right.\$ . 试求在 $( - \infty, + \infty)$ 内的连续函数 $y = y(x)$ ，使之在 $( - \infty,1)$ 和 $(1, + \infty)$ 内都满足所给方程，且满足条件 $y(0) = 0$ .

9.  求解方程 $y' + x\sin 2y = xe^{- x^{2}}\cos^{2}y,y(0) = \frac{\pi}{4}$ .

10. 求微分方程 $\frac{dy}{dx} = \frac{y}{x^{6}y^{3} - x}$ 的通解.

11. 设函数 $f(x)$ 在区间 $I$ 上处处可导，对 $\forall a \in I$ ，有 $\lim_{x \rightarrow a}\frac{xf(a) - af(x)}{x - a} = a^{2}e^{a}$ ，求 $f(x)$ .

12. 求方程 $(\ln y + 2x - 1)\frac{dy}{dx} = 2y$ 的通解.

13. 微分学中的一个错误结论是: $(fg)' = f'g'$ . 如果 $f(x) = e^{x^{2}}$ , 是否存在一个开区间 $(a,b)$ 和定义在 $(a,b)$ 上的非零函数 $g$ 使得这个错误的乘积对于 $(a,b)$ 中的 $x$ 是对的.

14. 求方程 $y'' + 2x(y')^{2} = 0$ 满足 $y(0) = 1,y'(0) = - \frac{1}{2}$ 的特解.

15. 求方程 $yy'' + 1 = y'^{2}$ 满足 $y(0) = 1,\quad y'(0) = - \sqrt{2}$ 的特解.

16. 求解微分方程 $(y^{''})^{2} - y^{''}y^{(4)} = 0.$

17. 试证曲率为非零常数的平面曲线为圆.

18. 若 $u = f(xyz),f(0) = 0,f'(1) = 1$ ，且 $\frac{\partial^{3}u}{\partial x\partial y\partial z} = x^{2}y^{2}z^{2}f'''(xyz)$ ，求 $u$ .

19. 求方程 $xyy'' - xy'^{2} = yy'$ 的通解.

20. 求满足 $x = \int_{0}^{x}f(t)\, dt + \int_{0}^{x}tf(t - x)\, dt$ 的可微函数 $f(x)$ .

21. 求代数多项式 $F(x)$ 和 $G(x)$ ，使得

$$\int\left\lbrack (2x^{4} - 1)\cos x + (8x^{3} - x^{2} - 1)\sin x \right\rbrack dx = F(x)\cos x + G(x)\sin x + C.$$

22. 求方程 $y'' + ay = \frac{1}{2}(x + \cos 2x)(a > 0)$ 的通解.

23. 设 $f(x)$ 具有二阶连续导数， $f(0) = 0$ ， $f'(0) = 1$ ，且

$$\lbrack xy(x + y) - f(x)y\rbrack dx + \lbrack f'(x) + x^{2}y\rbrack dy = 0$$

为一全微分方程，求 $f(x)$ 及此全微分方程的通解.

24. 解微分方程 $x^{3}y''' - x^{2}y'' + 2xy' - 2y = x\sin(\ln x)$ .

25. 设函数 $u = f(r)$ , $r = \sqrt{x^{2} + y^{2} + z^{2}}$ 在 $r > 0$ 内满足拉普拉斯方程 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} + \frac{\partial^{2}u}{\partial z^{2}} = 0$ ，其中 $f(r)$ 二阶可导，且 $f(1) = f'(1) = 1$ ，求 $f(r)$ .

26. 设 $f(x)$ 在 $\lbrack 1, + \infty)$ 上有连续的二阶导数，且 $f(1) = 0,f'(1) = 1$ ，二元函数 $z = (x^{2} + y^{2})f(x^{2} + y^{2})$ 满足 $\frac{\partial^{2}z}{\partial x^{2}} + \frac{\partial^{2}z}{\partial y^{2}} = 0$ 。求 $\lim_{t \rightarrow 0^{+}}\iint_{D}^{}z\, dx\, dy$ ，其中 $D:0 < t \leq \sqrt{x^{2} + y^{2}} \leq 1$ .

27. 设 $xy = c_{1}e^{x} + c_{2}e^{- x}$ 是某微分方程的通解，求对应的微分方程.

## 7.2 微分方程的应用

微分方程在各个领域中都有大量的应用,这里主要涉及几何与物理学中的应用.求解过程通常可分为三个步骤:建立方程,解方程,对结果作必要的讨论(简单问题无须此步).建立方程是解决问题的核心.

## (1) 建立方程的主要步骤

$1^{0}$ 根据实际问题确定要研究的量（自变量，未知函数、必要的参数等），建立适当的坐标系.

$2^{0}$ 找出这些量所满足的基本规律（几何的、物理的、化学的等）.

$3^{0}$ 运用这些规律列出微分方程和定解条件.

## (2) 列方程常用的方法

## $1^{0}$ 由已知规律直接列出方程

在数学、物理、化学等领域，许多自然现象所满足的规律已为人们所熟知，并直接由方程所描述。如牛顿第二定律、基尔霍夫定律等。

## $2^{0}$ 微元分析法

自然界中许多现象所满足的规律可通过变量的微元之间的关系来描述. 对这类问题我们不能直接找到变量之间或变量与导数的关系式，但我们可以通过对变量的局部线性近似(均匀化)，并利用已知的规律建立这些微元之间的关系，然后通过取极限或在任意区间上作积分的方法来建立微分方程.

## （3）列方程中常见的几何量与物理定律

几何量：切线，法线，曲率，弧长，面积，体积等.

物理定律：力学中的牛顿第二定律、万有引力定律；弹性问题中的胡克定律；电学中的基尔霍夫定律；浓度问题.

例 1 在 13 时到 14 时的什么时间，一个时钟的分针恰好与时针重合.

分析 若 t 时刻分针与时针分别位于 $x(t)$ 和 $y(t)$ 处，则由 $x(t) = y(t)$ 就可求得两针重合的时间，所以

问题的关键是求得 $x(t)$ 与 $y(t)$ 的表达式. 由于分针与时针都是做匀速运动, 其位置函数是容易求得的.

解 将圆周角 60 等分，设每份为一个单位，又设 t (min) 时刻分针与时针分别位于 x(t) 和 y(t) 处，由于初始时间为 13 时，分针与时针的速度分别为 1（单位/min）与 5/60（单位/min），故有

$$\left\{ \begin{matrix}
\frac{dx}{dt} = 1 \\
x(0) = 0
\end{matrix},\quad\left\{ \begin{matrix}
\frac{dy}{dt} = \frac{1}{12}, \\
y(0) = 5
\end{matrix} \right.\  \right.\ $$

解得 $x = t,y = \frac{1}{12}t + 5$ 。由 $x = y$ ，得 $t = \frac{60}{11}(\min) \approx 5\min 27s$ 。即两针在 13 时 5 分 27 秒重合。

例 2 设 $f(x)$ 是区间 $\lbrack 0, + \infty)$ 上具有连续导数的单调增加函数，且 $f(0) = 1$ ，对任意的 $t \in \lbrack 0, + \infty)$ ，直线 x=0, x=t，曲线 $y = f(x)$ 以及 x 轴所围成的曲边梯形绕 x 轴旋转一周生成一旋转体，若该旋转体的侧面积在数值上等于其体积的 2 倍，求 $f(x)$ 的表达式.

分析 只需由 $f(x)$ 分别表示其旋转体的体积与侧面积就可写出方程.

解 旋转体的体积 $V = \pi\int_{0}^{t}f^{2}(x)\, dx$ ，侧面积 $S = 2\pi\int_{0}^{t}f(x)\sqrt{1 + \lbrack f'(x)\rbrack^{2}}\, dx$ .

$$\int_{0}^{t}f^{2}(x)dx = \int_{0}^{t}f(x)\sqrt{1 + \left\lbrack f'(x) \right\rbrack^{2}}dx$$

上式两边对 $t$ 求导得 $f^{2}(t) = f(t)\sqrt{1 + \lbrack f'(t)\rbrack^{2}}$ ，即 $y' = \sqrt{y^{2} - 1}$ ，分离变量积分可得通解 $y + \sqrt{y^{2} - 1} = Ce^{t}$

由 $y(0) = 1$ 得 C=1，故 $y = f(x) = \frac{1}{2}(e^{x} + e^{- x})$ .

例3 求一曲线,使其上每一点的向径与切线的夹角等于切线斜角的 $\frac{1}{3}$ .

分析 要刻画曲线上点的向径与角度, 用极坐标表示更为方便. 利用已知条件及导数的几何意义就可建立微分方程.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId100.jpg){width="3.7916666666666665in" height="3.2916666666666665in"}

解 设曲线的极坐标方程为 $\rho = \rho(\theta)$ ， $\varphi$ 表示曲线上点 $(\rho,\theta)$ 处极径与曲线切线的夹角，切线的斜角为 $\alpha$ （如图 7.1 所示），则

图7.1

$$\alpha = \theta + \varphi \Rightarrow \tan\alpha = \tan(\theta + \varphi) = \frac{\tan\theta + \tan\varphi}{1 - \tan\theta \cdot \tan\varphi}$$

由于 $\tan\alpha = \frac{dy}{dx} = \frac{\sin\theta d\rho + \rho\cos\theta d\theta}{\cos\theta d\rho - \rho\sin\theta d\theta}$ ，代入上式化简得 $\tan\varphi = \rho\frac{d\theta}{d\rho}$

(\*)

由题意 $\varphi = \frac{\alpha}{3} = \frac{\varphi + \theta}{3} \Rightarrow \varphi = \frac{\theta}{2}$ ，代入（\*）式得微分方程 $\tan\frac{\theta}{2} = \rho\frac{d\theta}{d\rho}$

分离变量积分得曲线方程 $\rho = C\sin^{2}\frac{\theta}{2} = \frac{1}{2}C(1 - \cos\theta)$

例 4 在上半平面求一条向上凹的曲线，其上任一点 $P(x,y)$ 处的曲率等于此曲线在该点的法线段 PQ 长度的倒数（Q 是法线与 x 轴的交点），且曲线在点 $(1,1)$ 处的切线与 x 轴平行.

分析 要表示法线段 PQ 法线，需知道点 Q 的坐标，从而需先写出曲线在点 P 的法线方程.

解 设曲线方程为 $y = f(x)$ ，则它在点 P 处的法线方程为 $Y - y = - \frac{1}{y'}(X - x)$ .

令Y=0，得它与x轴的交点 $Q(x + yy',0)$ ，则 $PQ = \sqrt{(yy')^{2} + y^{2}}$ ，由题设 $y > 0,y'' > 0$ ，且

$$\frac{\left| y^{''} \right|}{\sqrt{\left( 1 + y^{2} \right)^{3}}} = \frac{1}{\sqrt{\left( yy' \right)^{2} + y^{2}}}$$

$$\left\{ \begin{matrix}
yy^{''} = 1 + (y')^{2} \\
y(1) = 1,\quad y'(1) = 0
\end{matrix} \right.\ $$

解得 $y + \sqrt{y^{2} - 1} = e^{\pm (x + 1)}$ .

评注 曲线 $y = f(x)$ 的曲率公式为 $\kappa = \frac{|y''|}{\sqrt{(1 + y'^{2})^{3}}}$ .

例 5 一小船 A 从原点出发，以匀速 $v_{0}$ 沿 y 轴正向行驶。另一小船 B 从 x 轴上的点 $(x_{0},0)(x_{0} < 0)$ 出发，朝 A 追去，其速度方向始终指向 A，速度大小为常数 $v_{1}$ 。

(1) 求般 B 的运动方程;

（2）如果 $v_{1} > v_{0}$ ，问船 $B$ 需要多少时间才能追上船 $A$ .

分析 这是追击问题. 它所隐含的等量关系有两个: 一是船 B 的运动方向（切线方向）始终为 BA 方向; 二是两船在相同时间段所走过的路程比等于其速度比. 若船 B 的运动轨迹为 $y = y(x)$ ，则船 B 能追上船 A 的标志是 $y(x)$ 在 x = 0 有意义或 $\lim_{x \rightarrow 0^{-}}y(x)$ 存在.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId103.jpg){width="4.638888888888889in" height="5.180555555555555in"}

解 （1）设小船 B 的轨迹线为 $y = y(x)$ 。经过时间 t，两船的位置分别为 $A(0,v_{0}t)$ 与 $B(x,y)$ 。因为小船 B 的速度的方向指向船 A（如图 7.2 所示），故

图 7.2

\$\$ \\frac {\\mathrm{d} y}{\\mathrm{d} x} = \\frac {v \_ {0} t - y}{0 - x}, \\text {即} - x \\frac {\\mathrm{d} y}{\\mathrm{d} x} = v \_ {0} t - y\\tag{①} \$\$

船 A 所走过的路程为 $v_{0}t$ ，船 B 所走过的路程为 $\int_{0}^{x}\sqrt{1 + y'^{2}}dx$ ，它们的路程比等于其速度比，有

$$\int_{0}^{x}\sqrt{1 + y^{'2}}dx/v_{0}t = v_{1}/v_{0}$$

\$\$ v \_ {0} t = \\frac {v \_ {0}}{v \_ {1}} \\int\_ {0} \^ {x} \\sqrt {1 + y \^ {\\prime 2}} d x\\tag{②} \$\$

将②式代入①式得

$$- x\frac{dy}{dx} = \frac{v_{0}}{v_{1}}\int_{0}^{x}\sqrt{1 + y^{'2}}dx - y$$

两边对 $x$ 求导，得方程

$$xy^{''} + \frac{v_{0}}{v_{1}}\sqrt{1 + \left( y' \right)^{2}} = 0$$

以及初值条件 $y|_{x = x_{0}} = 0,\quad y'|_{x = x_{0}} = 0.$

这是可降阶方程，令 $p = \frac{dy}{dx},k = \frac{v_{0}}{v_{1}} > 0$ ，得到 $\left\{ \begin{matrix}
x\frac{dp}{dx} + k\sqrt{1 + p^{2}} = 0 \\
p(x_{0}) = 0
\end{matrix} \right.\$ .

解此初值问题，得 $p = \frac{1}{2}\left\lbrack \left( \frac{x_{0}}{x} \right)^{k} - \left( \frac{x}{x_{0}} \right)^{k} \right\rbrack$ 再积分，以及利用 $y(x_{0}) = 0$ ，于是小船的运动轨迹为

当 $k \neq 1$ 时， $y(x) = - \frac{x_{0}}{2}\left\lbrack \frac{1}{k - 1}\left( \frac{x_{0}}{x} \right)^{k - 1} + \frac{1}{k + 1}\left( \frac{x}{x_{0}} \right)^{k + 1} - \frac{2k}{k^{2} - 1} \right\rbrack$ ;

当 $k = 1$ 时， $y(x) = - \frac{x_{0}}{2}\left\lbrack \ln\frac{x_{0}}{x} + \frac{1}{2}\left( \frac{x}{x_{0}} \right) - \frac{1}{2} \right\rbrack$ .

（2）只有当 $k = \frac{v_{0}}{v_{1}} < 1$ 时，船 $B$ 才能追上船 $A$ ；而当船 $B$ 追上船 $A$ 时，其 $x$ 坐标为 0，由于

$$\lim_{x \rightarrow 0^{-}}y(x) = \lim_{x \rightarrow 0^{-}} - \frac{x_{0}}{2}\left\lbrack \frac{1}{k - 1}\left( \frac{x_{0}}{x} \right)^{k - 1} + \frac{1}{k + 1}\left( \frac{x}{x_{0}} \right)^{k + 1} - \frac{2k}{k^{2} - 1} \right\rbrack = \frac{x_{0}k}{k^{2} - 1}$$

则船 B 追上船 A 需费时 $T = \frac{x_{0}k}{(k^{2} - 1)v_{0}} = \frac{x_{0}v_{1}}{v_{0}^{2} - v_{1}^{2}}$ .

例 6 如图 7.3 所示，设河宽为 a，一条船从岸边一点 O 出发驶向对岸，船头总是指向对岸与点 O 相对的一点 B。假设船在静水中船速为常数 $v_{1}$ ，河流中水的流速为常数 $v_{2}$ ，试求船过河所走的路线（曲线方程）；并讨论在什么条件下船能到达对岸；以及船能到达点 B。

分析 船的实际速度是其航行速度（大小为静水速度，方向指向点 B）及水流速度的合成，由此可建立其航迹的微分方程。若船的航迹方程为 $x = g(y)$ ，则船能到达对岸的标志是 $g(y)$ 在 y = a 有意义或 $\lim_{y \rightarrow a^{-}}g(y)$ 存在；船能到达点 B 的标志是 $g(a) = 0$ 或 $\lim_{y \rightarrow a^{-}}g(y) = 0$ 。

解 如图建立坐标系，则 B 点的坐标为 $(0,a)$ ，设在时刻 t 船的位置为 $P(x,y)$ ，船实际速度 v 是

由船的航行速度 $\mathbf{v}_{1} = \left( - \frac{v_{1}x}{\sqrt{x^{2} + (a - y)^{2}}},\frac{v_{1}(a - y)}{\sqrt{x^{2} + (a - y)^{2}}} \right)$ 与水流速度 $\mathbf{v}_{2} = (v_{2},0)$ 的合成 $v = v_{1} + v_{2}$ ，所以有

$$\frac{dx}{dt} = v_{2} - \frac{v_{1}x}{\sqrt{x^{2} + (a - y)^{2}}},\frac{dy}{dt} = \frac{v_{1}(a - y)}{\sqrt{x^{2} + (a - y)^{2}}}.$$

两式作商，消去 $t$ 得

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId106.jpg){width="4.527777777777778in" height="4.333333333333333in"}

$\frac{dy}{dx} = \frac{a - y}{k\sqrt{x^{2} + (a - y)^{2}} - x}\left( k = \frac{v_{2}}{v_{1}} \right)$ ，初始条件 $y(0) = 0$

这是齐次方程，解此初值问题，得 $(a - y)^{k} = \frac{a(a - y)}{x + \sqrt{x^{2} + (y - a)^{2}}}$ ，变形为

图7.3

$$x = \frac{a}{2}\left\lbrack \left( \frac{a - y}{a} \right)^{1 - k} - \left( \frac{a - y}{a} \right)^{1 + k} \right\rbrack$$

讨论：（1）当 $k < 1$ ，即 $\nu_{2} < \nu_{1}$ 时，则 $\lim_{y \rightarrow a^{-}}x = 0$ ，即船可到点 $B(0,a)$

（2）当 k=1，即 $v_{2} = v_{1}$ 时，则 $\lim_{y \rightarrow a^{-}}x = \frac{a}{2}$ ，即船可达对岸点 $\left( \frac{a}{2},a \right)$ ;

（3）当 $k > 1$ ，即 $v_{2} > v_{1}$ 时， $\lim_{y \rightarrow a^{-}}x$ 不存在，即船不能对达对岸.

例 7 有一个直径 3 寸水平放置的圆盘，正在按每分钟四周旋转。离圆盘较远但在同一平面上有

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId109.jpg){width="4.305555555555555in" height="4.138888888888889in"}

一个点在发光。将一个昆虫放在圆盘的边上离光源最远处，头对光源。这时它立即惊起按每秒1寸爬行，而且总是头对着光源。试建立运动的微分方程，并求出昆虫再次达到圆盘的边上的点。