chars=11575 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=7/12
$$\int_{0}^{\sqrt{2\pi}}\sin x^{2}dx = \frac{1}{2}\int_{0}^{2\pi}\frac{\sin t}{\sqrt{t}}dt = \frac{1}{2}\left\lbrack \int_{0}^{\pi}\frac{\sin t}{\sqrt{t}}dt + \int_{\pi}^{2\pi}\frac{\sin t}{\sqrt{t}}dt \right\rbrack$$

对第二个积分，令 $u = t - \pi$ 则

$$\int_{\pi}^{2\pi}\frac{\sin t}{\sqrt{t}}dt = \int_{0}^{\pi}\frac{\sin(u + \pi)}{\sqrt{u + \pi}}du = - \int_{0}^{\pi}\frac{\sin u}{\sqrt{u + \pi}}du$$

所以

$$\int_{0}^{\sqrt{2\pi}}\sin x^{2}dx = \frac{1}{2}\int_{0}^{\pi}\left( \frac{\sin t}{\sqrt{t}} - \frac{\sin t}{\sqrt{t + \pi}} \right)dt > 0.$$

评注 若积分不等式的一端为常数，可考虑用定积分的不等式性质（有限区间上被积函数大的积分值也大）作证明.

例 40 设 $I_{n} = \int_{0}^{\frac{\pi}{4}}\tan^{n}xdx$ ，n为大于1的正整数，证明： $\frac{1}{2(n + 1)} < I_{n} < \frac{1}{2(n - 1)}$

分析 作积分变量代换 $t = \tan x$ ，将被积函数化为有理函数形式，再作适当的放大与缩小就可得到所证的不等式.

证明 令 $t = \tan x$ ，则 $I_{n} = \int_{0}^{\frac{\pi}{4}}\tan^{n}xdx = \int_{0}^{1}\frac{t^{n}}{1 + t^{2}}dt$

因为 $\left( \frac{t}{1 + t^{2}} \right)' = \frac{1 - t^{2}}{(1 + t^{2})^{2}} > 0$ $(0 < t < 1)$ ，所以 $\frac{t}{1 + t^{2}} < \frac{1}{1 + 1^{2}} = \frac{1}{2}$

于是

$$\frac{1}{2}\int_{0}^{1}t^{n}dt < \int_{0}^{1}\frac{t^{n}}{1 + t^{2}}dt < \frac{1}{2}\int_{0}^{1}t^{n - 1}dt$$

即

$$\frac{1}{2(n + 1)} < I_{n} < \frac{1}{2n} < \frac{1}{2(n - 1)}.$$

例 41 设 f( )x 在\[0, 1\]上连续，且 $1 \leq f(x) \leq 3$ ，证明： $1 \leq \int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{1}{f(x)}dx \leq \frac{4}{3}$

分析 由柯西不等式很容易得到左侧不等式；右侧不等式可利用均值不等式作估计.

证明 由柯西不等式有

$$\int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{1}{f(x)}dx \geq \left( \int_{0}^{1}\sqrt{f(x)}\sqrt{\frac{1}{f(x)}}dx \right)^{2} = 1.$$

又由于 $(f(x) - 1)(f(x) - 3) \leq 0$ ，故有 $\frac{(f(x) - 1)(f(x) - 3)}{f(x)} \leq 0$ ，即

$$f(x) + \frac{3}{f(x)} \leq 4,\text{从而}\int_{0}^{1}\left( f(x) + \frac{3}{f(x)} \right)dx \leq 4.$$

由均值不等式 $ab \leq \frac{(a + b)^{2}}{4}$ ，得

综上

$$\begin{matrix}
\int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{3}{f(x)}dx \leq \frac{\left( \int_{0}^{1}f(x)dx + \int_{0}^{1}\frac{3}{f(x)}dx \right)^{2}}{4} \leq 4. \\
1 \leq \int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{1}{f(x)}dx \leq \frac{4}{3}.
\end{matrix}$$

评注 （1）一般，若f( )x 在\[0,1\]上连续，且 $0 < m \leq f(x) \leq M$ ，则

$$1 \leq \left( \int_{0}^{1}\frac{dx}{f(x)} \right)\left( \int_{0}^{1}f(x)dx \right) \leq \frac{(m + M)^{2}}{4mM}.$$

（2）柯西不等式：

设 f ( ) x 与 g( ) x 在 $\lbrack a,b\rbrack$ 上可积，则有

$$\left( \int_{a}^{b}f(x)g(x)dx \right)^{2} \leq \int_{a}^{b}f^{2}(x)dx \cdot \int_{a}^{b}g^{2}(x)dx$$

当 $f(x) = kg(x)$ 时，等号成立.

例 42 设f( )x 是\[0,1\]上的连续函数，且满足 $\int_{0}^{1}f(x)dx = 1$ ，求一个这样的函数f( )x 使得积分$I = \int_{0}^{1}(1 + x^{2})f^{2}(x)dx$ 取得最小值.

分析 利用柯西不等式，并选择使等号成立的f( )x 即可.

解

$$\begin{aligned}
 & 1 = \int_{0}^{1}f(x)dx = \int_{0}^{1}f(x)\frac{\sqrt{1 + x^{2}}}{\sqrt{1 + x^{2}}}dx \\
 & \leq \left( \int_{0}^{1}(1 + x^{2})f^{2}(x)dx \right)^{1/2}\left( \int_{0}^{1}\frac{1}{1 + x^{2}}dx \right)^{1/2}(\text{柯西不等式}) \\
 & = \left( \int_{0}^{1}(1 + x^{2})f^{2}(x)dx \right)^{1/2}\left( \frac{\pi}{4} \right)^{1/2}
\end{aligned}$$

所以

$$\int_{0}^{1}\left( 1 + x^{2} \right)f^{2}(x)dx \geq \frac{4}{\pi}.$$

取 $f(x) = \frac{4}{\pi(1 + x^{2})}$ 可使等号成立，从而满足题设条件的要求.

评注 这不是通常意义下函数的最小（大）值问题，不能用求函数极值的方法来解决. 满足题设条件的函数有很多，只要能使 $\int_{0}^{1}(1 + x^{2})f^{2}(x)dx = \frac{4}{\pi}$ 的函数均可.

例 43 若 $f'(x)$ 在\[0, 2π\]上连续，且 $f'(x) \geq 0,\forall n$ （正整数）有

$$\left| \int_{0}^{2\pi}f(x)\sin nxdx \right| \leq \frac{2\lbrack f(2\pi) - f(0)\rbrack}{n}.$$

分析 由于 $\int_{0}^{2\pi}f'(x)dx = f(2\pi) - f(0)$ ，因此可考虑使用分部积分，使之出现 $f'(x)$

证明 $\int_{0}^{2\pi}{f(x)\sin nxdx} = - \frac{1}{n}\int_{0}^{2\pi}{f(x)d\cos nx} = - \frac{1}{n}(f(2\pi) - f(0)) + \frac{1}{n}\int_{0}^{2\pi}{f'(x)\cos nxdx}$

所以

$$\left| \int_{0}^{2\pi}f(x)\sin nxdx \right| \leq \frac{f(2\pi) - f(0)}{n} + \frac{1}{n}\int_{0}^{2\pi}\left| f'(x)\cos x \right|dx$$

$$\leq \frac{f(2\pi) - f(0)}{n} + \frac{1}{n}\int_{0}^{2\pi}f'(x)dx = \frac{2}{n}\lbrack f(2\pi) - f(0)\rbrack.$$

例 44 设f( )x 在\[0,1\]上有连续导数，则

$$\int_{0}^{1}|f(x)|dx \leq \max\left\{ \int_{0}^{1}|f'(x)|dx\left| \int_{0}^{1}f(x)dx \right| \right\}.$$

分析 若f( )x 在\[0,1\]内不变号，显然有 \$\\int \\displaylimits \_ { 0 } \^ { 1 } \\Bigl \| f ( x ) \\Bigr \| \\mathrm { d } x = \\left\| \\int \\displaylimits \_ { 0 } \^ { 1 } f ( x ) \\mathrm { d } x \\right\|\$ ，所以只需证明当f( )x 在\[0,1\]内变号时，有 $\int_{0}^{1}|f(x)|dx \leq \int_{0}^{1}|f'(x)|dx$

证明 因为f( )x 在\[0,1\]上连续，若f( )x 在\[0,1\]内无零点，则f( )x 在\[0,1\]内不变号，此时

$$\int_{0}^{1}|f(x)|dx = \left| \int_{0}^{1}f(x)dx \right|,$$

也即满足 $\int_{0}^{1}|f(x)|dx \leq \max\left\{ \int_{0}^{1}|f'(x)|dx,\left| \int_{0}^{1}f(x)dx \right| \right\}$

若 f( )x 在\[0,1\] 内有零点 c，则 $f(x) = \int_{c}^{x}f'(t)dt$ ，此时

$$\int_{0}^{1}|f(x)|dx = \int_{0}^{1}\left| \int_{c}^{x}f'(t)dt \right|dx \leq \int_{0}^{1}\left( \int_{c}^{x}|f'(t)|dt \right)dx \leq \int_{0}^{1}\left( \int_{0}^{1}|f'(t)|dt \right)dx = \int_{0}^{1}|f'(t)|dt,$$

所以，原不等式得证.

例 45 设 f( )x 在 $\lbrack a,b\rbrack$ 上连续且单调增加，证明： $\int_{a}^{b}xf(x)dx \geq \frac{a + b}{2}\int_{a}^{b}f(x)dx$

分析 移项，将参数b或a 作为自变量引入辅助函数，利用函数的单调性就可证明不等式；该题还可有很多不同的证明方法.

证明 方法1 作辅助函数，令

$$F(x) = \int_{a}^{x}tf(t)dt - \frac{a + x}{2}\int_{a}^{x}f(t)dt,\quad x \in \lbrack a,b\rbrack.$$

显然 $F(a) = 0$ ，且

$$\begin{aligned}
F'(x) & = xf(x) - \frac{1}{2}\int_{a}^{x}f(t)dt - \frac{a + x}{2}f(x) \\
 & = \frac{x - a}{2}f(x) - \frac{1}{2}\int_{a}^{x}f(t)dt = \frac{1}{2}\int_{a}^{x}\lbrack f(x) - f(t)\rbrack dt \geq 0
\end{aligned}$$

即 $F(x)$ 单调增加. 所以 $F(x) \geq 0$ ，从而 $F(b) \geq 0$ ，即

$$\int_{a}^{b}xf(x)dx \geq \frac{a + b}{2}\int_{a}^{b}f(x)dx.$$

方法2 利用积分的不等式性质证明.

由于f( )x 在\[a, b\]上单调增加，则有

$$\left( x - \frac{a + b}{2} \right)\left\lbrack f(x) - f\left( \frac{a + b}{2} \right) \right\rbrack \geq 0$$

$$\int_{a}^{b}\left( x - \frac{a + b}{2} \right)\left\lbrack f(x) - f\left( \frac{a + b}{2} \right) \right\rbrack dx \geq 0$$

又

$$\int_{a}^{b}\left( x - \frac{a + b}{2} \right)f\left( \frac{a + b}{2} \right)dx\overset{t = x - (a + b)/2}{=}f\left( \frac{a + b}{2} \right)\int_{- \frac{b - a}{2}}^{\frac{b - a}{2}}tdt = 0$$

代入上面积分式，可得 $\int_{a}^{b}xf(x)dx \geq \frac{a + b}{2}\int_{a}^{b}f(x)dx$

方法3 用积分中值定理证明.

$$\int_{a}^{b}\left( x - \frac{a + b}{2} \right)f(x)dx = \int_{a}^{\frac{a + b}{2}}\left( x - \frac{a + b}{2} \right)f(x)dx + \int_{\frac{a + b}{2}}^{b}\left( x - \frac{a + b}{2} \right)f(x)dx$$

由积分第一中值定理， $\exists\xi_{1} \in \left\lbrack 0,\frac{a + b}{2} \right\rbrack,\ \xi_{2} \in \left\lbrack \frac{a + b}{2},b \right\rbrack.$ , 使

$$\begin{aligned}
 & I = f(\xi_{1})\int_{a}^{\frac{a + b}{2}}\left( x - \frac{a + b}{2} \right)dx + f(\xi_{2})\int_{\frac{a + b}{2}}^{b}\left( x - \frac{a + b}{2} \right)dx \\
 & = \left\lbrack f(\xi_{2}) - f(\xi_{1}) \right\rbrack\frac{(b - a)^{2}}{2} \geq 0(\text{因为}f(x)\text{单调增加})
\end{aligned}$$

方法4 作两次积分再化简.

由f( )x 单调增加知， $\forall t,x \in \lbrack a,b\rbrack$ ，有

$$(x - t)\lbrack f(x) - f(t)\rbrack \geq 0$$

在上式中固定t，对x积分，得

$$\int_{a}^{b}xf(x)dx - t\int_{a}^{b}f(x)dx + tf(t)(b - a) - f(t)\frac{b^{2} - a^{2}}{2} \geq 0$$

上式对t从a到b积分得

$$(b - a)\int_{a}^{b}xf(x)dx - \frac{b^{2} - a^{2}}{2}\int_{a}^{b}f(x)dx + (b - a)\int_{a}^{b}tf(t)dt - \frac{b^{2} - a^{2}}{2}\int_{a}^{b}f(t)dt \geq 0$$

将上式中变量t改为x，化简可得

$$\int_{a}^{b}xf(x)dx \geq \frac{a + b}{2}\int_{a}^{b}f(x)dx$$

评注 （1）若不等式的两边含有同一参数（或常数），将该参数（或常数）作为自变量引入辅助函数，再用微分学的方法寻求不等式的证明，会使问题更容易处理.

（2）积分中值定理将函数与定积分联系起来，为我们用积分形式研究函数或用函数研究定积分提供了理论依据；积分中值定理常用来消除定积分号，使问题得到简化，方法3中将积分区间对分的目的是为了使函数 $x - \frac{a + b}{2}$ 在对应的积分区间内保持符号，使之满足积分第一中值定理的条件.

（3）本例的几何意义为：若曲线 $y = f(x)$ 单调上升，则曲边梯形 $\{(x,y)|a \leq x \leq b,0 \leq y \leq f(x)\}$ 的形心一定落在直线 $x = \frac{a + b}{2}$ 的右边.

例 46 设f(x)，g(x)在\[0, 1\]上的导数连续，且 $f(0) = 0,f'(x) \geq 0,g'(x) \geq 0$ . 证明：对任何 $a \in \lbrack 0,1\rbrack$ ，有

$$\int_{0}^{a}g(x)f'(x)dx + \int_{0}^{1}f(x)g'(x)dx \geq f(a)g(1)$$

分析 两边作差，将参数a 作为自变量引入辅助函数，再用函数的单调性证明.

证明 方法1 设

$$F(x) = \int_{0}^{x}g(t)f'(t)dt + \int_{0}^{1}f(t)g'(t)dt - f(x)g(1),$$

则 $F(x)$ 在\[0,1\]上的导数连续，并且 $F'(x) = g(x)f'(x) - f'(x)g(1) = f'(x)\lbrack g(x) - g(1)\rbrack$

由于 $x \in \lbrack 0,1\rbrack$ 时， $f'(x) \geq 0\ ,g'(x) \geq 0$ 因此 $F'(x) \leq 0$ ，即 $F(x)\overleftarrow{iff}\lbrack 0,1\rbrack$ 上单调递减.

注意到

$$F(1) = \int_{0}^{1}g(t)f'(t)dt + \int_{0}^{1}f(t)g'(t)dt - f(1)g(1),$$

而

$$\int_{0}^{1}g(t)f'(t)dt = \int_{0}^{1}g(t)df(t) = g(t)f(t)|_{0}^{1} - \int_{0}^{1}f(t)g'(t)dt = f(1)g(1) - \int_{0}^{1}f(t)g'(t)dt$$

故 $F(1) = 0$ . 因此 $x \in \lbrack 0,1\rbrack$ 时， $F(x) \geq 0$ . 由此可得对任何 $a \in \lbrack 0,1\rbrack$ ，有

$$\int_{0}^{a}g(x)f'(x)dx + \int_{0}^{1}f(x)g'(x)dx \geq f(a)g(1).$$

方法2 作分部积分化简右端的积分式.

$$\int_{0}^{a}g(x)f'(x)dx = g(x)f(x)|_{0}^{a} - \int_{0}^{a}f(x)g'(x)dx = f(a)g(a) - \int_{0}^{a}f(x)g'(x)dx$$

从而

$$\begin{aligned}
\int_{0}^{a}g(x)f'(x)dx + \int_{0}^{1}f(x)g'(x)dx & = f(a)g(a) - \int_{0}^{a}f(x)g'(x)dx + \int_{0}^{1}f(x)g'(x)dx \\
 & = f(a)g(a) + \int_{a}^{1}f(x)g'(x)dx.
\end{aligned}$$

由于 $x \in \lbrack 0,1\rbrack$ 时， $g'(x) \geq 0$ ，因此 $f(x)g'(x) \geq f(a)g'(x)\ ,\ x \in \lbrack a,1\rbrack$

$$\int_{a}^{1}f(x)g'(x)dx \geq \int_{a}^{1}f(a)g'(x)dx = f(a)\lbrack g(1) - g(a)\rbrack.$$

从而

$$\int_{0}^{a}g(x)f'(x)dx + \int_{0}^{1}f(x)g'(x)dx \geq f(a)g(a) + f(a)\lbrack g(1) - g(a)\rbrack = f(a)g(1).$$

例 47 在 \[0,1\] 上，设 $f(x)$ 有满足 $0 < f'(x) \leq 1$ 的连续导数，而且假定 $f(0) = 0$ 证明：$\left( \int_{0}^{1}f(x)dx \right)^{2} \geq \int_{0}^{1}\left\lbrack f(x) \right\rbrack^{3}dx$ . 并给出一个出现等式的例子.

分析 将积分上限 1 换为参数引入辅助函数，将不等式转化为函数不等式，再用微分学的方法证明；还可以将积分转化为重积分来解决.

证明 方法1 因为 $0 < f'(x) \leq 1,f(0) = 0$ ，则 $f(x) > f(0) = 0$

令 $F(t) = \left( \int_{0}^{t}f(x)dx \right)^{2} - \int_{0}^{t}f^{3}(x)dx$ ， t ∈\[0,1\] . 则 $F(0) = 0$ ，且

$$F'(t) = f(t)\left( 2\int_{0}^{t}f(x)dx - \lbrack f(t)\rbrack^{2} \right) \triangleq f(t)G(t)$$

其中 $G(t) = 2\int_{0}^{t}f(x)dx - \lbrack f(t)\rbrack^{2}$ ， 则 $G(0) = 0$ 和 $G'(t) = 2f(t)\left\lbrack 1 - f'(t) \right\rbrack \geq 0$

因此 $G(t) \geq 0$ ，于是 $F'(t) = f(t)G(t) \geq 0$ ，所以 $F(t) \geq 0$ ，特别 $F(1) \geq 0$ . 所以原不等式成立.

仅当对一切 $t,\quad f(t)G(t) = F'(t) = 0$ 时等式成为可能. 由此推出：对某个 k，在 $\lbrack 0,k\rbrack$ 上 $f(t) = 0$ 且在 $(k,1)$ 内 $f(t) > 0$ ，同时 $G'(t) = 0$ ，然后在( ,1)k 上有 $f'(t) = 1$ . 这仅当 $k = 0$ 或 $k = 1$ 才行，否则 $f'(k)$ 不存在，所以出现等式的唯一的答案是 $f(x) = x$

方法2 设 $F(x) = \left\lbrack \int_{0}^{x}f(t)dt \right\rbrack^{2},G(x) = \int_{0}^{x}f^{3}(t)dt$ 只需证明 $\frac{F(1)}{G(1)} \geq 1$

显然，在区间\[0,1\]上， $F(x)$ 、G x( )满足柯西中值定理的条件，且 $F(0) = G(0) = 0$ ，故对任意$x \in \lbrack 0,1\rbrack$ ，存在一点 $\xi \in (0,x)$ ，使

$$\frac{F(x)}{G(x)} = \frac{F(x) - F(0)}{G(x) - G(0)} = \frac{F'(\xi)}{G'(\xi)} = \frac{2f(\xi)\int_{0}^{\xi}f(t)dt}{f^{3}(\xi)} = \frac{2\int_{0}^{\xi}f(t)dt}{f^{2}(\xi)}.$$

对函数 $\int_{0}^{x}f(t)dt$ 和 $f^{2}(x)$ ，在区间\[0, \]ξ 同样满足柯西中值定理的条件，且 $\int_{0}^{0}f(t)dt = 0,f^{2}(0) = 0$ 因而存在一点 $\eta \in (0,\xi)$ ，使

$$\frac{2\int_{0}^{\xi}f(t)dt}{f^{2}(\xi)} = \frac{2\int_{0}^{\xi}f(t)dt - 2\int_{0}^{0}f(t)dt}{f^{2}(\xi) - f^{2}(0)} = \frac{2f(\eta)}{2f(\eta)f'(\eta)} = \frac{1}{f'(\eta)} \geq 1\quad(0 < f'(x) \leq 1,x \in (0,1)).$$

于是，对任意 $x \in \lbrack 0,1\rbrack$ $\frac{F(x)}{G(x)} \geq 1$ ，特别， $\frac{F(1)}{G(1)} \geq 1$

方法3 设 $f(1) = c$ ，由题设推出f有反函数g，且在 $0 \leq y \leq c$ 上有 $g'(y) = \frac{1}{f'(x)} \geq 1$

记 $A = \left( \int_{0}^{1}f(x)dx \right)^{2},B = \int_{0}^{1}\lbrack f(x)\rbrack^{3}dx$ . 作积分换元 $x = g(y)$ ，有

$$\begin{aligned}
 & A = \left( \int_{0}^{c}yg'(y)dy \right)^{2} = \int_{0}^{c}{\int_{0}^{c}y}g'(y)zg'(z)dzdy \\
 & \quad\quad = 2\int_{0}^{c}dz\int_{0}^{z}yg'(y)zg'(z)dy(\text{被积函数与积分区域关于直线}y,z\text{对称})
\end{aligned}$$

由于 $g'(y) \geq 1$ ， 则

$$A \geq \int_{0}^{c}zg'(z)\left( \int_{0}^{z}2ydy \right)dz = \int_{0}^{c}z^{3}g'(z)dz = B.$$

方法 4

$$\int_{0}^{1}\lbrack f(x)\rbrack^{3}dx = \int_{0}^{1}f(x)dx\int_{0}^{x}2f(y)f'(y)dy$$

因为 $0 < f'(x) \leq 1,f(0) = 0$ ，则 $f(x) > f(0) = 0$ . 所以