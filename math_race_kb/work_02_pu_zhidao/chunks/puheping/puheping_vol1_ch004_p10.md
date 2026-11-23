chars=11566 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=10/12
方法 3 令 $\ln x = u,\ln y = \nu$ ，则 $x = e^{u},y = e^{\nu},\frac{\partial(x,y)}{\partial(u,\nu)} = \left| \begin{matrix}
e^{u} & & 0 \\
0 & & e^{\nu}
\end{matrix} \right| = e^{u}e^{\nu}$

曲线所围成的区域为 $D:\ |u| + |\nu| \leq 1$ . 故

$$A = \iint_{D}^{}\left| \frac{\partial(x,y)}{\partial(u,v)} \right|dudv = \int_{- 1}^{0}e^{u}du\int_{- u - 1}^{u + 1}e^{v}dv + \int_{0}^{1}e^{u}du\int_{u - 1}^{1 - u}e^{v}dv = e - \frac{1}{e}.$$

评注 当平面图形由过原点的直线（或以原点为中心的圆周）与其他曲线所围成时，宜选用极坐标计算.

例64 设曲线为 $f(x) = ax + b - \ln x,$ , 在\[1, 3) 上 $f(x) \geq 0$ ，求常数a，b，使 $\int_{1}^{3}f(x)dx$ 最小.

分析 由于 $f(x) \geq 0$ ，则直线 $y = ax + b$ 位于曲线 $y = \ln x$ 的上方，积分 $\int_{1}^{3}f(x)dx$ 是直线与曲线在区间\[1,3\]所夹的面积，当直线 $y = ax + b$ 为曲线 $y = \ln x$ 的切线时，该面积为最小.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId80.jpg){width="4.680555555555555in" height="3.375in"}

解 由于 $f(x) \geq 0$ ，则当直线 $y = ax + b$ 为曲线 $y = \ln x$ 的切线时（如图3.4所示），积分 $\int_{1}^{3}f(x)dx$ （直线与曲线在区间\[1,3\]所夹面积）为最小.设切点坐标为 $(x_{0},\ln x_{0})$ ，则 $y = \ln x$ 的切线方程为

图 3.4

$$y = \frac{1}{x_{0}}(x - x_{0}) + \ln x_{0},$$

即有 $a = \frac{1}{x_{0}},b = \ln x_{0} - 1 = - (\ln a + 1)$

此时 $S = \int_{1}^{3}f(x)dx = \int_{1}^{3}(ax + b - \ln x)dx = 4a - 2(1 + \ln a) - \int_{1}^{3}\ln xdx$

令 $S_{a}' = 4 - \frac{2}{a} = 0 \Rightarrow a = \frac{1}{2},b = \ln 2 - 1$ , 而 $S_{a}^{'''} = \frac{2}{a^{2}} > 0$ ，所以S取得最小值，

$$S = \int_{1}^{3}f(x)dx = 2 - 4\ln 2 - 3\ln 3.$$

例 65 点A(1, 0, 1)与点 B(0, 1, 0)所成的线段AB 绕 z 轴旋转一周得一旋转曲面 S，求由 S 及平面$z = 0,z = 1$ 所围成立体的体积.

分析 过区间\[0,1\]内任一点 z 作 z 轴的垂平面，只要能算出该平面截立体的面积A(z)，则所求体积为 $V = \int_{0}^{1}A(z)dz$

解 直线AB的方程为 $\frac{x}{- 1} = \frac{y - 1}{1} = \frac{z}{- 1}$ ，即 $\left\{ \begin{matrix}
x = z \\
y = 1 - z
\end{matrix} \right.\$

任取\[0, 1\]上一点z，过它作垂直于z轴的平面，此平面截旋转体得一截面，设此平面与线段AB的交点为 $M(z,1 - z,z)$ ，与z轴的交点则是 $N(0,0,z)$ ，截面面积A( )z 是圆面积，圆心为N，半径

$$r = |MN| = \sqrt{z^{2} + (1 - z)^{2}}$$

则

$$A(z) = \pi r^{2} = \pi\lbrack z^{2} + (1 - z)^{2}\rbrack$$

故

$$V = \int_{0}^{1}A(z)dz = \int_{0}^{1}\pi\lbrack z^{2} + (1 - z)^{2}\rbrack dz = \frac{2}{3}\pi.$$

例 66 设函数f x( ) 在\[0, 1\]上连续，在(0, 1)内大于零，且满足 $xf'(x) = f(x) + \frac{3a}{2}x^{2}$ （a为常数），又设曲线 $y = f(x)$ 与 x = 1 及 $y = 0$ 所围面图形S的面积值为2. 求a为何值时，图形S绕x轴旋转一周所得的旋转体的体积最小.

分析 要求得图形S绕x轴旋转一周所得的旋转体的体积，必须要知道函数 $f(x)$ 的表达式. 再利用体积最小就可得到所需的a的值

解 由已知得

$$\left( \frac{f(x)}{x} \right)' = \frac{xf'(x) - f(x)}{x^{2}} = \frac{3a}{2}$$

故 $\frac{f(x)}{x} = \frac{3a}{2}x + C$ ，即有 $f(x) = \frac{3a}{2}x^{2} + Cx,x \in \lbrack 0,$ 1\] .

再由已知条件有 $2 = \int_{0}^{1}\left( \frac{3a}{2}x^{2} + Cx \right)dx = \frac{a}{2} + \frac{C}{2}$ ，得 $C = 4 - a$ ，因此

$$f(x) = \frac{3a}{2}x^{2} + (4 - a)x$$

旋转体体积

$$V(a) = \pi\int_{0}^{1}f^{2}(x)dx = \frac{\pi}{30}\left( a^{2} + 10a + 160 \right).$$

令 $V'(a) = \frac{\pi}{30}(2a + 10) = 0$ 得 $a = - 5$ . 又 $V^{''}(a) = \frac{\pi}{15} > 0$ ，故 $a = - 5$ 时，旋转体的体积最小.

例 67 计算：由曲线 $y = x^{2}$ 与直线 $y = mx(m > 0)$ 在第一象限内所围成的图形绕该直线旋转所成立体的体积.

分析 作坐标旋转，以直线 $y = mx$ 为新坐标系横轴，再计算旋转体体积；不作坐标旋转，可用微元法求得体积微元再积分.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId83.jpg){width="6.0in" height="3.7721511373578305in"}

方法 1 作坐标旋转，使新坐标系中 $Ox'$ 轴与直线$y = mx$ 重合，旋转角度为 $\varphi$ （如图3.5所示），所以

图 3.5

$$\tan\varphi = \frac{y}{x} = m \Rightarrow \cos\varphi = \frac{1}{\sqrt{1 + m^{2}}},\sin\varphi = \frac{m}{\sqrt{1 + m^{2}}}$$

由旋转公式

$$\binom{x'}{y'} = \begin{pmatrix}
\cos\varphi & \sin\varphi \\
 - \sin\varphi & \cos\varphi
\end{pmatrix}\binom{x}{y} \Rightarrow \left\{ \begin{matrix}
x' = x\frac{1}{\sqrt{1 + m^{2}}} + y\frac{m}{\sqrt{1 + m^{2}}} \\
y' = - x\frac{m}{\sqrt{1 + m^{2}}} + y\frac{1}{\sqrt{1 + m^{2}}}
\end{matrix} \right.\ $$

体积微元

$$dV = \pi y^{'2}dx' = \pi\left( y\frac{1}{\sqrt{1 + m^{2}}} - x\frac{m}{\sqrt{1 + m^{2}}} \right)^{2}d\left( x\frac{1}{\sqrt{1 + m^{2}}} + y\frac{m}{\sqrt{1 + m^{2}}} \right).$$

由 $y = x^{2}$ 得

$$dV = \frac{\pi}{(1 + m^{2})^{3/2}}(x^{2} - mx)^{2}(1 + 2mx)dx$$

所以

$$V = \frac{\pi}{(1 + m^{2})^{3/2}}\int_{0}^{m}(x^{2} - mx)^{2}(1 + 2mx)dx = \frac{\pi m^{5}}{30\sqrt{1 + m^{2}}}.$$

方法2 在曲线上取一点 $P(x,y)$ ，该点到旋转轴的距离为

$$\rho = \frac{|y - mx|}{\sqrt{1 + m^{2}}} = \frac{\left| x^{2} - mx \right|}{\sqrt{1 + m^{2}}}.$$

过该点垂直于旋转轴的截面面积为 $\pi\rho^{2}$ ，沿旋转轴给截面一个厚度d ,dl l在 x 轴上的投影为 dx，则 $dl = \sqrt{1 + m^{2}}dx$ . 于是体积微元为

$$dV = \pi\rho^{2}dl = \frac{\pi(x^{2} - mx)^{2}}{\sqrt{1 + m^{2}}}dx$$

于是

$$V = \frac{\pi}{\sqrt{1 + m^{2}}}\int_{0}^{m}(x^{2} - mx)^{2}dx = \frac{\pi m^{5}}{30\sqrt{1 + m^{2}}}.$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId86.jpg){width="2.75in" height="6.180555555555555in"}

例 68 相切的两个球面有一公共的切锥面. 这三个曲面把空间分成许多部分，只有一个"环形"部分由所有三个曲面围成. 假设两个球面的半径分别是 r和R，试求"环形"部分的体积（答案要求表为r和R的有理函数）.

分析 这是旋转体体积问题. 根据题意画出草图（截面图），找到所求体积与椎体、球体（部分）体积的关系，建立适当的坐标系便于相关体积的计算.

解 设a为锥面的半顶角，两球面的位置如截面图（图3.6）所示，球心在 $O_{l}$ 和 $O_{2}$ ，坐标原点在切点 O. 较大圆的方程是 $x^{2} + y^{2} + 2Rx = 0$ ，较小圆的方程是$x^{2} + y^{2} - 2rx = 0$ .由图可知 $\sin\alpha = \frac{O_{1}P}{O_{1}O_{2}} = \frac{R - r}{R + r}$ ， 从而 $\cos^{2}\alpha = 4Rr/(R + r)^{2}$

设四边形 $A_{1}A_{2}B_{2}B_{1}$ 绕x轴旋转所生成的正圆锥台的体积为 $V_{1}$ . 因为以 $B_{1}T$ 为高的圆锥的体积为

图 3.6

$$V_{B_{1}T} = \frac{1}{3}\pi A_{1}B_{1}^{2} \cdot B_{1}T = \frac{1}{3}\pi R^{2}\cos^{2}\alpha \cdot R\cot\alpha\cos\alpha = \frac{16\pi}{3}R^{3}\frac{r^{2}R^{2}}{(R - r)(R + r)^{3}}$$

以 $B_{2}T$ 为高的圆锥的体积为

$$V_{B_{2}T} = \frac{16\pi}{3}r^{3}\frac{r^{2}R^{2}}{(R - r)(R + r)^{3}},$$

它们的差为

$$V_{1} = \frac{16\pi}{3} \cdot \frac{r^{2}R^{2}}{(R + r)^{3}} \cdot (R^{2} + Rr + r^{2})$$

设 $V_{2}$ 和 $V_{3}$ 分别是大、小两球含于大、小两圆锥体内的体积，则

$$V_{2} = \pi\int_{R(\sin\alpha - 1)}^{0}( - x^{2} - 2Rx)dx = \pi\left\lbrack - \frac{x^{3}}{3} - Rx^{2} \right\rbrack_{R(\sin\alpha - 1)}^{0} = \frac{4\pi R^{3}r^{2}}{3(R + r)^{3}}(3R + r)$$

这里利用了 $R(\sin\alpha - 1) = - 2Rr/(R + r)$

同样有

$$V_{3} = \pi\int_{0}^{r(1 + \sin\alpha)}( - x^{2} + 2rx)dx = \pi\left\lbrack - \frac{x^{3}}{3} + rx^{2} \right\rbrack_{0}^{r(1 + \sin\alpha)} = \frac{4\pi}{3} \cdot \frac{R^{2}r^{3}}{(R + r)^{3}}(R + 3r).$$

于是，所求的体积由下式给出

$$V_{1} - V_{2} - V_{3} = \frac{4\pi}{3} \cdot \frac{R^{2}r^{2}}{(R + r)^{3}}\left\lbrack 4\left( R^{2} + Rr + r^{2} \right) - 3R^{2} - Rr - Rr - 3r^{2} \right\rbrack = \frac{4\pi}{3} \cdot \frac{R^{2}r^{2}}{R + r}.$$

例69 半径为r 的球沉入水中，球的上顶与水平面齐平. 球的密度与水相同，现将球从水中取出，需做多少功？

分析 这是变力做功问题. 功微元可取为将厚度为dy 的薄圆片（球切片的近似）提升2r 高度所做的功.

解 过球心作垂直剖面，取坐标系如图3.7所示. 球面与剖面的交线方程为 $x^{2} + y^{2} = r^{2}$ . 水平面的直线方程为 $y = r$ ，将球从水中取出，上提高度为 2r，取 y 为积分变量，任取小区间 $\lbrack y,y + dy\rbrack \subseteq \lbrack - r,r\rbrack$ 对应这小区间的球片重量的近似值为

$dp = gdV = g\pi x^{2}dy = g\pi(r^{2} - y^{2})$ yd （取水的密度为1，g为重力加速度）.将其提高 $2r,$ ，在水中的行程为 $r - y$ ，在水面上的行程为 $2r - (r - y) = r + y$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId89.jpg){width="4.180555555555555in" height="4.416666666666667in"}

由于水下行程不做功，功微元

$$dw = (r + y)dp = g\pi(r + y)\left( r^{2} - y^{2} \right)dy$$

将球从水中取出做功为 $w = \int_{- r}^{r}dw = \int_{- r}^{r}g\pi(r + y)(r^{2} - y^{2})\ dy = \frac{4}{3}g\pi r^{4}$

图 3.7

评注 变力做功问题的关键是要正确建立功微元，功微元有两个要素：一是力，二是位移. 该题所对应的力是球切片的重力.

例70 某建筑工程打地基时，需用气锤将桩打进土层，气锤每次击打都将克服土层对桩的阻力而做功，设土层对桩的阻力的大小与桩被打进地下的深度成正比（比例系数为k）. 气锤第一次击打将桩打进地下 a 米，根据设计方案，要求气锤每次打桩时所做的功与前一次击打所做的功之比为常数 $r(0 <$ $r < 1)$ . 问

（1）气锤击打3次后，可将桩打进地下多深？

（2）若击打次数不限，气锤至多能将桩打进地下多深？

分析 这是变力做功问题. 题中给出了阻力大小的计算，从而很容易求得气锤每次打桩时所做的功. 根据前后两次击打所做的功之比为常数，易求得第n次击打后桩被打进地下的深度.

解 （1）设第n次击打后，桩被打进地下 $x_{n}$ ，第n次击打时气锤所做的功为 $w_{n}(n = 1,2,3,\ \cdots)$ . 由题意，桩被打进地下x米深时，土层对桩的阻力为kx，则

$$w_{1} = \int_{0}^{x_{1}}kxdx = \frac{k}{2}x_{1}^{2} = \frac{k}{2}a^{2},w_{2} = \int_{x_{1}}^{x_{2}}kxdx = \frac{k}{2}\left( x_{2}^{2} - x_{1}^{2} \right) = \frac{k}{2}\left( x_{2}^{2} - a^{2} \right)$$

由 $w_{2} = rw_{1}$ ，可得 $x_{2}^{2} - a^{2} = ra^{2} \Rightarrow x_{2} = \sqrt{1 + r}a$

$$w_{3} = \int_{x_{2}}^{x_{3}}kxdx = \frac{k}{2}\left( x_{3}^{2} - x_{2}^{2} \right) = \frac{k}{2}\left\lbrack x_{3}^{2} - (1 + r)a^{2} \right\rbrack.$$

由 $w_{3} = rw_{2} = r^{2}w_{1}$ ，可得 $x_{3}^{2} - (1 + r)a^{2} = r^{2}a^{2} \Rightarrow x_{3} = \sqrt{1 + r + r^{2}}a$

（2）利用归纳法. 设 $x_{n} = \sqrt{1 + r + \cdots r^{n - 1}}a$ ，则

$$w_{n + 1} = \int_{x_{n}}^{x_{n + 1}}kxdx = \frac{k}{2}\left( x_{n + 1}^{2} - x_{n}^{2} \right) = \frac{k}{2}\left\lbrack x_{m + 1}^{2} - \left( 1 + r + \ldots + r^{n - 1} \right)a^{2} \right\rbrack$$

由于 $w_{n + 1} = rw_{n} = r^{2}w_{n - 1} = \cdots = r^{n}w_{1}$ ，得 $x_{n + 1}^{2} - (1 + r + \cdots + r^{n - 1})a^{2} = r^{n}a^{2}$

所以， $x_{n + 1} = \sqrt{1 + r + r^{2} + \cdots + r^{n}}a = \sqrt{\frac{1 - r^{n + 1}}{1 - r}}a,\lim_{n \rightarrow \infty}x_{n} = \sqrt{\frac{1}{1 - r}}a.$

不限击打次数，气锤至多能将桩打进地下 $\sqrt{\frac{1}{1 - r}}a$ 米.

例 71 已知两条均匀的竿子，每条的质量为 m，长度为 $2a$ ，相互平行，相距为 b 并且其中心连线与它们垂直，试计算相互引力，并考虑a为零的情形.

分析 将其中一条竿子的长度细分，取其一小段（视为质点），先求得另一竿子对该质点的引力，即为引力微元，再对引力微元沿整条竿子作积分就得到所求的引力（注意：力的累加要按同向分量进行）.

解 设其中一条竿子位于x 轴上的\[0,2 \]a 区间，另一条竿位于其上方，两端点分别为(0, )b 、(2 , )a b （如图3.8 所示）. 由对称性知两竿的引力一定沿两竿中心连线，即为垂直分力，而水平分力为零.

在上方竿子的点P h b( , )处取长度为dh的一小段，下方竿子的点$Q(x,0)$ 处取长度为dx的一小段. 令 $\alpha,\beta,\theta$ 是如图所标记的角度，则这两小段细竿（视为质点）的引力大小为 $G\frac{m}{2a}dh \cdot \frac{m}{2a}dx \cdot \frac{\sin^{2}\theta}{b^{2}}$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId92.jpg){width="5.263888888888889in" height="3.013888888888889in"}

图 3.8

其垂直分量为 $G\frac{m}{2a}dh \cdot \frac{m}{2a}dx \cdot \frac{\sin^{2}\theta}{b^{2}}\sin\theta$ （G 是引力常数）. 因此下方细竿对位于点P 处长度为dh的一小段竿引力的垂直分量为

$$f_{y} = \frac{Gm^{2}}{4a^{2}b^{2}}dh\int_{0}^{2a}\sin^{3}\theta dx.$$

x与θ的关系为 $x + b\cot\theta = h$ . 如果将积分变量换为θ，有 $dx = \frac{b}{\sin^{2}\theta}d\theta$ ，故

$$f_{y} = \frac{Gm^{2}}{4a^{2}b}dh\int_{\alpha}^{\beta}\sin\theta d\theta = \frac{Gm^{2}}{4a^{2}b}dh \cdot (\cos\alpha - \cos\beta) = \frac{Gm^{2}}{4a^{2}b}\left( \frac{h}{\sqrt{h^{2} + b^{2}}} - \frac{h - 2a}{\sqrt{(h - 2a)^{2} + b^{2}}} \right)dh$$

两竿之间的引力的垂直分量为

$$\begin{matrix}
F_{y} = \frac{Gm^{2}}{4a^{2}b}\int_{0}^{2a}\left( \frac{h}{\sqrt{h^{2} + b^{2}}} - \frac{h - 2a}{\sqrt{(h - 2a)^{2} + b^{2}}} \right)dh \\
 = \frac{Gm^{2}}{4a^{2}b}\left\lbrack \sqrt{h^{2} + b^{2}} - \sqrt{(h - 2a)^{2} + b^{2}} \right\rbrack_{0}^{2a} = \frac{Gm^{2}}{2a^{2}b}\left( \sqrt{4a^{2} + b^{2}} - b \right).
\end{matrix}$$

这也就是两竿的相互引力，其方向沿两竿中心连线.

取 $a \rightarrow 0$ ，有 $F_{y}\frac{Gm^{2}}{b^{2}}$ . 所以，当a为零时，其引力即为两质点的引力.

习题 3.2

1.设 $f^{''}(x)$ 连续，当x→0时， $F(x) = \int_{0}^{x}(x^{2} - t^{2})f^{''}(t)dt$ 的导数与 $x^{2}$ 为等价无穷小，求 $f^{''}(0)$

2.设f x( )为非负连续函数，且当 $x > 0$ 时，有 $\int_{0}^{x}f(x)f(x - t)dt = x^{3}$ ，求 f x( ) .

3.设函数 f x( ) 在点 x = 0 处有 f(0) 0= ， f′(0) 2= - ，求 $\lim_{x \rightarrow 0}\frac{\int_{0}^{x}\ln\cos(x - t)dt}{\sqrt{1 - 2f^{2}(x)} - 1}$

4.设 f x( ) 为连续函数， $f(a) \neq 0,f'(a)$ 存在，求 $\lim_{x \rightarrow a}\left\lbrack \frac{1}{f(a)(x - a)} - \frac{1}{\int_{a}^{x}f(t)dt} \right\rbrack$

5.设f x( )连续， $\varphi(x) = \int_{0}^{1}f(xt)dt$ ，且 $\lim_{x \rightarrow 0}\frac{f(x)}{x} = A$ （A为常数），求 $\varphi'(x)$ ，并讨论 $\varphi'(x)$ 在 $x = 0$ 处的连续性.

6.确定方程 $\int_{0}^{x}\sqrt{1 + t^{2}}dt + \int_{\cos x}^{0}e^{- t^{2}}dt = 0$ 在 $( - \infty, + \infty)$ 内根的个数.7.计算下列积分（1） $\int_{- 1/2}^{1/2}\ln\left( \frac{1 - x}{1 + x} \right)\arcsin\sqrt{1 - x^{2}}dx$ ； （2） $\int_{- \pi/2}^{\pi/2}\frac{e^{x}}{1 + e^{x}}{sin}^{4}\ dxdx$ ；（3） $\int_{0}^{\pi}\frac{dx}{1 + a\cos x}(0 < a < 1)$ ； （4） $\int_{0}^{\pi}\frac{\pi + cosx}{x^{2} - \pi x + 2014}dx$ 8.计算积分：（1） $\int_{0}^{2}\left( 1 + x - \frac{1}{x} \right)e^{x + \frac{1}{x}}dx$ （2） $\int_{0}^{2}\frac{x}{e^{x} + e^{2 - x}}dx$

9.定义C( )α 为(1 )x α + 在x = 0处的幂级数展开式中 $x^{2014}$ 的系数. 计算积分$\int_{0}^{1}C( - y - 1)\left( \frac{1}{y + 1} + \frac{1}{y + 2} + \frac{1}{y + 3} + \cdots + \frac{1}{y + 2014} \right)dy$

10.设 $f(x) = \int_{\sqrt{\pi/2}}^{\sqrt{x}}\frac{dt}{1 + (\tan t^{2})^{\sqrt{2}}}$ ，求 $\int_{0}^{\pi/2}\frac{1}{\sqrt{x}}f(x)dx$