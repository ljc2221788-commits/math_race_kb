chars=11665 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=8/10
例37 求最大的数α和最小的数β使得对所有的自然数n，有 $\left( 1 + \frac{1}{n} \right)^{n + \alpha} \leq \mathsf{e} \leq \left( 1 + \frac{1}{n} \right)^{n + \beta}$

分析 只需求出满足条件 $\left( 1 + \frac{1}{n} \right)^{n + f(n)} = \mathsf{e}$ 的函数f (n)的最小与最大值.

解 设 $\left( 1 + \frac{1}{n} \right)^{n + f(n)} = \mathsf{e}$ 得 $f(n) = \frac{1}{\ln\left( 1 + \frac{1}{n} \right)} - n$ ，问题转化为求最大的数α 和最小的数 $\beta$ 使得$\alpha \leq f(n) \leq \beta$ ，即 与 分别为函数f (n)的最小与最大值（或下确界与上确界）.

记 $g(x) = f\left( \frac{1}{x} \right) = \frac{1}{\ln(1 + x)} - \frac{1}{x},x \in (0,1\rbrack$ ，则

$$g'(x) = \frac{(1 + x)\ln^{2}(1 + x) - x^{2}}{x^{2}(1 + x)\ln^{2}(1 + x)}$$

在例32中已证明， $g'(x)$ 的分子 $\varphi(x) = (1 + x)\ln^{2}(1 + x) - x^{2} < 0$ ，所以当 $x \in (0,1)$ 时， $g'(x) < 0,g(x)$ 在(0,1)内单调减少，从而f( )n 单调增加. 有 $f(1) \leq f(n) < \lim_{n\infty}f(n)$

由于

$$\begin{aligned}
\lim_{n \rightarrow \infty}f(n) & = \lim_{x \rightarrow 0^{+}}\left( \frac{1}{\ln(1 + x)} - \frac{1}{x} \right) = \lim_{x \rightarrow 0^{+}}\frac{x - \ln(1 + x)}{x\ln(1 + x)} \\
 & = \lim_{x \rightarrow 0^{+}}\frac{x - \ln(1 + x)}{x^{2}} = \lim_{x \rightarrow 0^{+}}\frac{x}{2x(1 + x)} = \frac{1}{2}.
\end{aligned}$$

又 $f(1) = \frac{1}{\ln 2} - 1$ ，所以 $\frac{1}{\ln 2} - 1 \leq f(n) < \frac{1}{2}$ . 即 $\alpha = \frac{1}{\ln 2} - 1,\beta = \frac{1}{2}$

例 38 已知 $y^{2} = 6x$ ，试从其所有与法线重合的弦中找出一条最短弦.

分析 为便于计算，将曲线方程化为参数形式. 当弦与法线重合时可得到弦的两个端点处参数之间的关系，从而得到弦长的一元函数表达式，再求其最小值.解 抛物线的参数方程为 $\left\{ x = 6t^{2} \right.\$ ，其上点 $A(6t^{2},6t)$ 处的法线斜率为 $- \frac{dx}{dy} = - 2t$ 设 $B(6s^{2},6s)$ 是抛物线上的另一点，则线段AB的斜率为 $\frac{6(s - t)}{6(s^{2} - t^{2})} = \frac{1}{s + t}$ 若此弦与法线重合，则有 $\frac{1}{s + t} = - 2t$ ，即 $s = - t - \frac{1}{2t}$ 设 $f(t) = AB^{2} = (6t - 6s)^{2} + (6t^{2} - 6s^{2})^{2} = \frac{9}{4}\frac{(4t^{2} + 1)^{3}}{t^{4}}$ ，令 $f'(t) = \frac{9(4t^{2} + 1)^{3}(2t^{2} - 1)}{t^{5}} = 0$ 得 $t^{2} = \frac{1}{2}$ 在 $t^{2} = \frac{1}{2}$ 的两侧， $f'(t)$ 由负变正，f t( )取得极小值 $9^{2} \cdot 3$ . 又因为当 $t \rightarrow 0$ 或∞时 $f(t)\infty$ . 所以该极小值也是f t( )的最小值. 即 $AB_{min} = 9\sqrt{3}$

例 39 根据经验，一架水平飞行的飞机其降落曲线为一条三次抛物线，如图 2.1 所示，已知飞机的飞行高度为 h，飞机的着陆点为原点O，且在整个降落过程中，飞机的水平速度始终保持着常数 u. 出于安全考虑，飞机垂直加速度的最大绝大值不得超过 $\frac{g}{10}$ ，此处g为重力加速度.

（1）若飞机从 $x = x_{0}$ 处开始下降，试确定其降落曲线；

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId52.jpg){width="5.333333333333333in" height="3.75in"}

图 2.1

（2）求开始下降点 $x_{0}$ 所能允许的最小值.

分析 由于降落前飞机是水平飞行的，所以在起降点与着陆点飞机的垂直速度均为零，再由起降点与着陆点飞机的高度就可确定出飞机的降落曲线；由降落曲线可求得飞机降落中垂直加速度的最大绝对值，由该值不超过 $\frac{g}{10}$ 就可定出 $x_{0}$ 的最小值.

解 （1）设飞机的降落曲线为 $y = ax^{3} + bx^{2} + cx + d$ ，由题设条件知： $y(0) = 0,y(x_{0}) = h$ . 由于飞机的飞行曲线是光滑的，即y x( )连续可导，所以y x( )还应满足 $y'(0) = 0,y'(x_{0}) = 0$ . 将上述四个条件代入 $y$ 的表达式中，有

$$y(0) = d = 0,y'(0) = c = 0,y\left( x_{0} \right) = ax_{0}^{3} + bx_{0}^{2} + cx_{0} + d = h,y'\left( x_{0} \right) = 3ax_{0}^{2} + 2bx_{0} + c = 0$$

解此方程组，得到 $a = - \frac{2h}{x_{0}^{3}},b = \frac{3h}{x_{0}^{2}},c = d = 0$ ，即飞机的飞行曲线为

$$y = - \frac{2h}{x_{0}^{3}}x^{3} + \frac{3h}{x_{0}^{2}}x^{2} = - \frac{h}{x_{0}^{2}}\left( \frac{2}{x_{0}}x^{3} - 3x^{2} \right)$$

（2）飞行的垂直速度是y关于时间t的导数，故

$$\frac{dy}{dt} = \frac{dy}{dx} \cdot \frac{dx}{dt} = - \frac{h}{x_{0}^{2}}\left( \frac{6}{x_{0}}x^{2} - 6x \right) \cdot \frac{dx}{dt}$$

其中 $\frac{dx}{dt}$ 是飞行的水平速度. 据题设 $\frac{dx}{dt} = u$ ，因此 $\frac{dy}{dt} = - \frac{6hu}{x_{0}^{2}}\left( \frac{x^{2}}{x_{0}} - x \right)$

垂直加速度为 $\frac{d^{2}y}{dt^{2}} = - \frac{6hu}{x_{0}^{2}}\left( \frac{2x}{x_{0}} - 1 \right)\frac{dx}{dt} = - \frac{6hu^{2}}{x_{0}^{2}}\left( \frac{2x}{x_{0}} - 1 \right)$

将垂直加速度记为α( )x ，则 $|\alpha(x)| = \frac{6hu^{2}}{x_{0}^{2}}|\frac{2x}{x_{0}} - 1|,x \in \lbrack 0,x_{0}\rbrack$ ，因此，垂直加速度的最大绝对值为$\max_{x \in \lbrack 0,x_{0}\rbrack}\left. \ \alpha(x) \right.\  = \frac{6hu^{2}}{x_{0}^{2}}$

根据设计要求，有 $\frac{6hu^{2}}{x_{0}^{2}} \leq \frac{g}{h}$ ，此时 $x_{0}$ 应满足 $x_{0} \geq u\sqrt{\frac{60h}{g}}$ ，所以， $x_{0}$ 所能允许的最小值为 $u\sqrt{\frac{60h}{g}}$ 飞机降落所需的水平距离不得小于 $u\sqrt{\frac{60h}{g}}$

例 40 设函数f( )x 在\[ , \]a b 上连续，在( , )a b 内二阶可导，且对 $x \in (a,b),\ \left| f^{''}(x) \right| \geq 1$ . 求证：在曲线 $y = f(x),(a \leq x \leq b)$ 上，存在三个点A、B、C，使 $\bigtriangleup ABC$ 的面积 $S_{\bigtriangleup ABC} \geq \frac{(b - a)^{3}}{16}$

分析 由于题设条件给出了函数f( )x 二阶导数的估计，所以只需将 $S_{\bigtriangleup ABC}$ 用f( )x 的函数值来表示，再用泰勒公式得到所需的估计. 根据所证不等式右边的形式，选择C 点为 $\left( \frac{a + b}{2},f\left( \frac{a + b}{2} \right) \right)$ 是较为适宜的

证明 方法 1 因为在( , )a b 内 $\left| f^{''}(x) \right| \geq 1$ ，由导数的达布（Darboux）定理（例 18）知，要么$f^{''}(x) \geq 1$ ，要么 $f^{''}(x) \leq - 1$

取曲线 $y = f(x)(a \leq x \leq b)$ 上的三点为 $A(a,f(a)),B(b,f(b)),C\left( \frac{a + b}{2},f\left( \frac{a + b}{2} \right) \right)$ ，则AB的方程为

$$y = \frac{f(b) - f(a)}{b - a}(x - a) + f(a),$$

C点到直线AB的距离

$$d = \frac{\left| f(a) + f(b) - 2f\left( \frac{a + b}{2} \right) \right|}{2\sqrt{1 + \left( \frac{f(b) - f(a)}{b - a} \right)^{2}}}$$

由泰勒公式

$$f(a) - f\left( \frac{a + b}{2} \right) = f'\left( \frac{a + b}{2} \right)\frac{a - b}{2} + \frac{1}{2}f^{''}(\xi_{1})\left( \frac{a - b}{2} \right)^{2}$$

$$\begin{matrix}
f(b) - f\left( \frac{a + b}{2} \right) = f'\left( \frac{a + b}{2} \right)\frac{b - a}{2} + \frac{1}{2}f^{''}(\xi_{2})\left( \frac{b - a}{2} \right)^{2} \\
\left( a < \xi_{1} < \frac{a + b}{2} < \xi_{2} < b \right)
\end{matrix}$$

上面两式相加，取绝对值，得

$$\left| f(a) + f(b) - f\left( \frac{a + b}{2} \right) \right| \geq \frac{1}{2}\left( \frac{b - a}{2} \right)^{2}\left| f^{''}\left( \xi_{1} \right) + f^{''}\left( \xi_{2} \right) \right| \geq \frac{1}{4}(b - a)^{2}$$

由①，②两式可得

$$S_{\bigtriangleup ABC} = \frac{1}{2}d \cdot \overline{AB} \geq \frac{(b - a)^{2}}{16\sqrt{1 + \left( \frac{f(b) - f(a)}{b - a} \right)^{2}}}\sqrt{(b - a)^{2} + (f(b) - f(a))^{2}} = \frac{(b - a)^{3}}{16}$$

方法2 先证明一个引理. 再利用该引理推导题设的不等式.

引理 设 g( )x 在 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内二阶可导，且 $\left| g^{''}(x) \right| \geq m > 0\quad(m$ 为常数），又$g(a) = g(b) = 0$ ，则 $\max_{a \leq x \leq b}\left| g(x) \right| \geq \frac{m}{8}(b - a)^{2}$

引理的证明：

由 $\left| g(x) \right|$ 在\[ , \]a b 上连续，故必存在 $x_{0} \in \lbrack a,b\rbrack$ ，使 $\max_{a \leq x \leq b}|g(x)| = |g(x_{0})|$

因 $g(x)$ 不是常数，故 $x_{0} \neq a,x_{0} \neq b$ ，从而 $g(x)$ 在 $x_{0}$ 点取得极值，因此 $g'(x_{0}) = 0$

由泰勒公式，对任意 $x \in (a,b)$ , 有

$$g(x) = g(x_{0}) + \frac{1}{2}g^{''}(\xi)(x - x_{0})^{2},\quad(\xi\text{在}x\text{与}x_{0}\text{之间}).$$

则

$$\left| g\left( x_{0} \right) - g(x) \right| \geq \frac{m}{2}\left( x - x_{0} \right)^{2}.$$

再由连续性及 $g(a) = g(b) = 0$ ，得

$$\left| g\left( x_{0} \right) \right| \geq \frac{m}{2}\left( x_{0} - a \right)^{2},\left| g\left( x_{0} \right) \right| \geq \frac{m}{2}\left( b - x_{0} \right)^{2},$$

从而

$$\left| g\left( x_{0} \right) \right| \geq \max\left\{ \frac{m}{2}\left( x_{0} - a \right)^{2},\frac{m}{2}\left( b - x_{0} \right)^{2} \right\} \geq \frac{m}{8}(b - a)^{2}.$$

下面用两种方法来证明本题的结论：

（1）令 $\varphi(x) = \frac{f(b) - f(a)}{b - a}(x - a) + f(a) - f(x)$ ，则 $\varphi(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在( , )a b 内二阶可导，且$\left| \varphi^{''}(x) \right| = \left| f^{''}(x) \right| \geq 1,\ \varphi(a) = \varphi(b) = 0$ ，由引理，存在 $x_{0} \in (a,b)$ 使 $\left| \varphi(x_{0}) \right| \geq \frac{1}{8}(b - a)^{2}$

令 $\bigtriangleup ABC$ 的顶点为 $A = (a,f(a)),B = (b,f(b)),C = (x_{0},f(x_{0}))$ ，设联结AB的直线与x轴正向的夹角为 $\theta$ ，则C点到直线AB的距离

$$d = |\cos\theta||\varphi(x_{0})| \geq \frac{b - a}{\overline{AB}} \cdot \frac{(b - a)^{2}}{8},$$

故

$$S_{\bigtriangleup ABC} = \frac{1}{2}\overline{AB} \cdot d \geq \frac{1}{16}(b - a)^{3}.$$

（2）令 $F(x) = \frac{1}{2}\left| \begin{matrix}
1 & 1 & 1 \\
a & b & x \\
f(a) & f(b) & f(x)
\end{matrix} \right|\quad(a \leq x \leq b)$ ，则

$$F(a) = F(b) = 0,\quad\left| F^{''}(x) \right| = \left| \frac{1}{2}(b - a)f^{''}(x) \right| \geq \frac{b - a}{2},$$

由引理可知：存在 $x_{0} \in (a,b)$ ，使

$$\left| F\left( x_{0} \right) \right| = \max_{a \leq x \leq b}|F(x)| \geq \frac{b - a}{2} \cdot \frac{(b - a)^{2}}{8} = \frac{(b - a)^{3}}{16},$$

而 $\left| F(x) \right|$ 的几何意义是以 $A = (a,f(a)),B = (b,f(b))$ 和 $(x,f(x))$ 为顶点的三角形面积

例41 如果一个质点在平面内运动，它的坐标可以表示为时间t的函数， $x = t^{3} - t\ ,y = t^{4} + t$ . 证明：曲线在 $t = 0$ 处有一个拐点，并且质点运动的速度在 $t = 0$ 有一个极大值.

分析 直接计算参数曲线的拐点与速度函数的极值即可验证命题的正确性.

证明 因为当 $t = 0$ 时， $\frac{dx}{dt} \neq 0$ . 在 $t = 0$ 的某邻域y可作为x的函数，且有

$$\frac{dy}{dx} = \frac{dy}{dt}/\frac{dx}{dt} = \frac{4t^{3} + 1}{3t^{2} - 1},\quad\frac{d^{2}y}{dx^{2}} = \frac{6t(2t^{3} - 2t - 1)}{(3t^{2} - 1)}.$$

因 $\left. \ \frac{d^{2}y}{dx^{2}} \right|_{i = 0} = 0$ ，且 $\frac{d^{2}y}{dx^{2}}$ 在 $t = 0$ 两侧附近异号，所以曲线在 $t = 0$ 处有一个拐点.

速度的大小V的平方为

$$V^{2} = \left( \frac{dx}{dt} \right)^{2} + \left( \frac{dy}{dt} \right)^{2} = (3t^{2} - 1)^{2} + (4t^{3} + 1) = 2 - 6t^{2} + 8t^{3} + 9t^{4} + 16t^{6}.$$

$$\frac{dV^{2}}{dt} = - 12t + 24t^{2} + 36t^{3} + 96t^{5},\quad\frac{d^{2}V^{2}}{dt^{2}} = - 12 + 48t + 108t^{2} + 480t^{4}$$

由 $\left. \ \frac{dV^{2}}{dt} \right|_{t = 0} = 0$ 及 $\left. \ \frac{d^{2}V^{2}}{dt^{2}} \right|_{t = 0} = - 12 < 0$ ，可知V在t =0处有一个极大值.

评注 由曲线拐点的判别法则易知：函数的拐点一定是其一阶导数的极值点.

例42 求曲线 $2y^{3} - 2y^{2} + 2xy - x^{2} = 1$ 在(1,1)处的曲率半径.

分析 用隐函数求导法则得到 $y',\ y^{''}$ ，代入曲率公式.

解 方程两端对x求导，

$$6y^{2}y' - 4yy' + 2y + 2xy' - 2x = 0$$

所以 $y' = \frac{x - y}{3y^{2} - 2y + x}$ ，在点(1, 1)处有 $y' = 0$

将①式两端对x求导，得

$$(6yy' - 2y' + 1)y' + (3y^{2} - 2y + x)y^{''} + y' - 1 = 0$$

所以 $y^{''} = - \frac{(6yy' - 2y' + 1)y' + y' - 1}{3y^{2} - 2y + x}$ ，在点(1, 1)处有 $y^{''} = \frac{1}{2}$

故曲线 $2y^{3} - 2y^{2} + 2xy - x^{2} = 1$ 在(1, 1)处的曲率

$$\kappa|_{(11)} = \frac{\left| y^{''} \right|}{(1 + y^{2})^{\frac{3}{2}}} = \frac{1}{2}$$

曲率半径为 $R = \frac{1}{\kappa} = 2$

例 43 设f (x)满足 $2f(x) + f\left( \frac{1}{x} \right) = \frac{1}{x}\ ,\ \rho = \rho(x)$ 是曲线 $y = f(x) + x$ 上任一点 $M(x,y)(x \geq 1)$ 处的曲率半径， $s = s(x)$ 是曲线上介于点A(1,1)与M之间的弧长，求 $\frac{d\rho}{ds}$ .

分析 将 x 作为参数，该题即为参数式函数 \$ \$ 的求导问题，为此须先求得 $f(x)$ ，再分别计算 $\rho(x)\ :,\ :\ :s(x)$ 及所求的导数.

解 令 $\cdot t = \frac{1}{x}$ 则 $2f\left( \frac{1}{t} \right) + f(t) = t,$ ，联立已知条件有

$$\left\{ \begin{matrix}
2f\left( \frac{1}{x} \right) + f(x) = x \\
2f(x) + f\left( \frac{1}{x} \right) = \frac{1}{x}
\end{matrix} \Rightarrow f(x) = \frac{2}{x} - x \right.\ $$

则 $y = \frac{2}{x},y' = - \frac{2}{x^{2}},y^{''} = \frac{4}{x^{3}}$ ，曲率半径

$$\rho = \frac{1}{\kappa} = \frac{\left( 1 + y^{'2} \right)^{3/2}}{|y^{''}|} = \frac{1}{4}(x^{4} + 4)^{3/2}x^{- 3},$$

弧长

$$s = \widehat{AM} = \int_{1}^{x}\sqrt{1 + y^{'2}}dx = \int_{1}^{x}\sqrt{1 + \frac{4}{x^{4}}}dx$$

所以

$$\frac{d\rho}{ds} = \frac{d\rho}{dx}/\frac{ds}{dx} = \frac{3}{4}(x^{4} + 4)^{1/2}(1 - 4x^{- 4})/(1 + 4x^{- 4})^{1/2} = \frac{3}{4}(x^{2} - 4x^{- 2}).$$

例44 证明赫尔德不等式：设实数 $\alpha,\beta$ 满足 $\frac{1}{\alpha} + \frac{1}{\beta} = 1$ ，且 $a_{i},b_{i}(i = 1,\cdots,n)$ 为非负实数，则当 $\alpha > 1$ 时， $\sum_{i = 1}^{n}a_{i}b_{i} \leq \left( \sum_{i = 1}^{n}a_{i}^{\alpha} \right)^{\frac{1}{\alpha}}\left( \sum_{i = 1}^{n}b_{i}^{\beta} \right)^{\frac{1}{\beta}}$ ；当 $\alpha < 1$ 时， $\sum_{i = 1}^{n}a_{i}b_{i} \geq \left( \sum_{i = 1}^{n}a_{i}^{\alpha} \right)^{\frac{1}{\alpha}}\left( \sum_{i = 1}^{n}b_{i}^{\beta} \right)^{\frac{1}{\beta}}$

分析 记 $p_{i} = b_{i}^{\beta}$ ，由 $\frac{1}{\alpha} + \frac{1}{\beta} = 1$ 易得，当 $\alpha > 1$ 时

$$\text{原不等式} \Leftrightarrow \sum_{i = 1}^{n}a_{i}p_{i}^{1 - \frac{1}{\alpha}} \leq \left( \sum_{i = 1}^{n}a_{i}^{\alpha} \right)^{\frac{1}{\alpha}}\left( \sum_{i = 1}^{n}p_{i} \right)^{1 - \frac{1}{\alpha}}$$

$$\Leftrightarrow \sum_{i = 1}^{n}\left( p_{i}/\sum_{i = 1}^{n}p_{i} \right)a_{i}p_{i}^{- \frac{1}{\alpha}} \leq \left( \sum_{i = 1}^{n}\left( a_{i}^{\alpha}/\sum_{i = 1}^{n}p_{i} \right) \right)^{\frac{1}{\alpha}}$$

记 $x_{i} = a_{i}p_{i}^{- \frac{1}{\alpha}},\ \lambda_{i} = p_{i}/\sum_{i = 1}^{n}p_{i}$ ，则上面不等式化为 $\left( \sum_{i = 1}^{n}\lambda_{i}x_{i} \right)^{\alpha} \leq \sum_{i = 1}^{n}\lambda_{i}x_{i}^{\alpha}$ ，且 $\sum_{i = 1}^{n}\lambda_{i} = 1$ . 故只需讨论函数 $f(x) = x^{\alpha}(\alpha > 1)$ 的凸性.