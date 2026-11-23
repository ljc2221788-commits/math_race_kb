chars=11610 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=13/14
$$f'(r) = e^{- \int\frac{1}{r}dr}\left\lbrack \int\pi\ln\left( 1 + r^{2} \right)e^{\int\frac{1}{r}dr}dr + C \right\rbrack = \frac{\pi\left( 1 + r^{2} \right)}{2r}\lbrack\ln\left( 1 + r^{2} \right) - 1\rbrack + \frac{1}{r}C$$

即

$$f'(x) = \frac{\pi\left( 1 + x^{2} \right)}{2x}\left\lbrack \ln\left( 1 + x^{2} \right) - 1 \right\rbrack + \frac{C}{x}.$$

由

$$\lim_{x \rightarrow 0^{+}}f'(x) = \lim_{x \rightarrow 0^{+}}\left\lbrack \frac{\pi\left( 1 + x^{2} \right)\ln\left( 1 + x^{2} \right)}{2x} + \frac{2C - \pi - \pi x^{2}}{2x} \right\rbrack = \lim_{x \rightarrow 0^{+}}\frac{2C - \pi - \pi x^{2}}{2x} = 0$$

知 $C = \frac{\pi}{2}$ . 故 $f'(x) = \frac{\pi(1 + x^{2})}{2x}\lbrack\ln(1 + x^{2}) - 1\rbrack + \frac{\pi}{2x}$ .

(2) 用一次洛必达法则, 再用泰勒公式, 有

$$\begin{aligned}
\lim_{x \rightarrow 0^{+}}\frac{f(x)}{x^{4}} & = \lim_{x \rightarrow 0^{+}}\frac{f'(x)}{4x^{3}} = \frac{\pi}{8}\lim_{x \rightarrow 0^{+}}\frac{1}{x^{3}}\left\lbrack \frac{1 + x^{2}}{x}\ln(1 + x^{2}) - x \right\rbrack \\
 & = \frac{\pi}{8}\lim_{x \rightarrow 0^{+}}\frac{1}{x^{3}}\left\lbrack \frac{1 + x^{2}}{x}\left( x^{2} - \frac{1}{2}x^{4} + o(x^{4}) \right) - x \right\rbrack = \frac{\pi}{8}\lim_{x \rightarrow 0^{+}}\frac{1}{x^{3}}\left( \frac{1}{2}x^{3} + o(x^{3}) \right) = \frac{\pi}{16}.
\end{aligned}$$

6.  解 记 $S(t) = S_{1} + S_{2}$ ，其中 $S_{1}$ 为 $S(t)$ 的上半球面， $S_{2}$ 为 $S(t)$ 的底面圆。由于

$$\oint_{L(t)}^{}f\left( x^{2} + y^{2} \right)\sqrt{x^{2} + y^{2}}ds = tf\left( t^{2} \right)\oint_{L(t)}^{}ds = 2\pi t^{2}f\left( t^{2} \right)$$

$$\begin{matrix}
∯_{S(t)}^{}\left( x^{2} + y^{2} + z^{2} \right)dS = t^{2}∯_{S_{1}}^{}dS + ∯_{S_{2}}^{}\left( x^{2} + y^{2} \right)dS = 2\pi t^{4} + \frac{1}{2}\pi t^{4} = \frac{5}{2}\pi t^{4} \\
\iint_{D(t)}^{}f\left( x^{2} + y^{2} \right)d\sigma = \int_{0}^{2\pi}d\varphi\int_{0}^{t}f\left( \rho^{2} \right)\rho d\rho = 2\pi\int_{0}^{t}f\left( \rho^{2} \right)\rho d\rho \\
\iiint_{\Omega(t)}^{}\sqrt{x^{2} + y^{2} + z^{2}}dV = \int_{0}^{2\pi}d\varphi\int_{0}^{\frac{\pi}{2}}d\theta\int_{0}^{t}\sin\theta r^{3}dr = \frac{1}{2}\pi t^{4}
\end{matrix}$$

则方程可化为

$$2\pi t^{2}f(t^{2}) + \frac{5}{2}\pi t^{4} = 2\pi\int_{0}^{t}f(\rho^{2})\rho d\rho + \frac{1}{2}\pi t^{4},\text{即}t^{2}f(t^{2}) + t^{4} = \int_{0}^{t}f(\rho^{2})\rho d\rho$$

两边求导，并令 $u = t^{2}$ ，化简得 $f'(u) + \frac{1}{2u}f(u) = - 2$ 。

解得 $f(u) = - \frac{4}{3}u + \frac{C}{\sqrt{u}}$ .

7.  解 $R_{x}$ 的质心的 $y$ 坐标为 $\frac{\int_{0}^{x}ds\int_{0}^{g(s)}tdt}{\int_{0}^{x}ds\int_{0}^{g(s)}dt} = \frac{\int_{0}^{x}\frac{1}{2}g^{2}(s)ds}{\int_{0}^{x}g(s)ds},(x > 0)$

由题意有 $\frac{\int_{0}^{x}\frac{1}{2}g^{2}(s)ds}{\int_{0}^{x}g(s)ds} = \frac{1}{x}\int_{0}^{x}g(t)dt$ ，即 $\int_{0}^{x}\frac{1}{2}g^{2}(s)ds = \frac{1}{x}\left( \int_{0}^{x}g(s)ds \right)^{2}.$

(\*)

设 $z = \int_{0}^{x}g(s)ds$ ，那么 $z'(x) = g(x)$ ，代入（\*）有

$$\int_{0}^{x}\frac{1}{2}(z')^{2}dt = \frac{z^{2}}{x},(x > 0)$$

对上式微分，有

$$\begin{aligned}
 & \frac{1}{2}(z')^{2} = \frac{x \cdot 2zz' - z^{2}}{x^{2}} \Rightarrow x^{2}(z')^{2} - 4xzz' + 2z^{2} = 0 \\
 & \Rightarrow (xz' - r_{1}z)(xz' - r_{2}z) = 0,(x > 0),\text{其中}r_{1} = 2 + \sqrt{2},r_{2} = 2 - \sqrt{2}.
\end{aligned}$$

现在 $x,z'$ 和 $z$ 都是连续的，并且 $z > 0$ ，因此最后一个方程蕴含 $xz'/z = r$ ，其中 $r = r_{1}$ 或 $r = r_{2}$ 。分离变量，有 $z'/z = r/x$ ，由此得出 $\ln z = r\ln x + C_{0}$ ，即 $z = C_{1}x^{r},C_{1} > 0$ 。对此式求微分，有 $z' = g(x) = Cx^{r - 1}$ ， $C > 0$ 。但是 $g$ 在 $\lbrack 0, + \infty)$ 上连续，因此我们不可能有 $r = r_{2}$ （由于 $r_{2} - 1 = 1 - \sqrt{2} < 0$ ），所以 $g(x) = Cx^{1 + \sqrt{2}}$ ， $C > 0$ 。

可以检验，这里的 $g(x)$ 确实满足题设中的所有条件.

8.  解 方法1 运动的微分方程是 $m\frac{d^{2}x}{dt^{2}} = - k\frac{dx}{dt}$ .

边界条件是 $x = 0,\frac{dx}{dt} = 1000$ ，当 $t = 0$ ； $x = 1200$ ， $\frac{dx}{dt} = 900$ ，当 $t = T.T$ 是所求时间。

令 $b = \frac{k}{m}$ ，则 $\frac{d^{2}x}{dt^{2}} = - b\frac{dx}{dt}$ ，有

\$\$ \\frac {\\mathrm{d} x}{\\mathrm{d} t} = - b x + c\\tag{①} \$\$

分离变量，积分得

\$\$ \\int\_ {0} \^ {1 2 0 0} \\frac {\\mathrm{d} x}{c - b x} = \\int\_ {0} \^ {T} \\mathrm{d} t = T\\tag{②} \$\$

由①式代入边界条件，得 $1000 = c,900 = - 1200b + c$ ，即 $b = \frac{1}{12}$ 。将这些值代入②式，得

$$T = \int_{0}^{1200}\frac{dx}{1000 - (x/12)} = 12\ln\frac{10}{9}$$

即 $T = - 12\ln\frac{9}{10}$ ，利用 $\ln(1 - x)$ 的级数展开，得

$$- \ln(1 - x) = x + \frac{1}{2}x^{2} + \frac{1}{3}x^{3} + \frac{1}{4}x^{4} + \ldots$$

取 $x = \frac{1}{10}$ ，有

$$\frac{1}{10} + \frac{1}{200} + \frac{1}{3000} < - \ln\frac{9}{10} < \frac{1}{10} + \frac{1}{200} + \frac{1}{3}\sum_{n = 3}^{\infty}\left( \frac{1}{10} \right)^{n}$$

下界为 $0.1 + 0.005 + 0.0003 = 0.1053$ ，上界为 $0.1 + 0.005 + \frac{1}{2700} < 0.1054$

故 $1.2636 < - 12\ln\frac{9}{10} < 1.2648$ ， $T \approx 1.26$ 秒，误差不差过百分之一秒.

方法2 设 $t$ 时刻的速度为 $v$ ，由题意 $\frac{dv}{dt} = \frac{k}{v}$ ( $k$ 为常数) $\Rightarrow \frac{1}{2}v^{2} = kt + c_{1}$ .

由 t=0 时，v=1000 得 $c_{1} = \frac{1000^{2}}{2}$ ，即有 $\frac{1}{2}v^{2} = kt + \frac{1000^{2}}{2}$ (\*)

又 $\frac{dv}{dx} \cdot \frac{dx}{dt} = \frac{k}{v}$ ，即 $v^{2}dv = kdx$ ，积分得 $\frac{1}{3}v^{3} = kx + c_{2}$ ，由 $t = 0$ 时， $x = 0$ ， $v = 1000$ ，得 $c_{2} = \frac{1000^{3}}{3}$ 再由 $t = T$ 时， $x = 1200$ ， $v = 900$ ，得 $k = \frac{900^{3} - 1000^{3}}{3 \times 1200}$ .将这组值代入（\*）式，得

$$T = \frac{900^{2} - 1000^{2}}{2k} = \frac{342}{271} \approx 1.26(\text{秒}).$$

9.  解 水平方向的阻力为 $R_{x} = k_{x}v^{2}$ ，垂直方向的阻力为 $R_{y} = k_{y}v^{2}$ ，摩擦力为 $W = \mu(mg - R_{y})$ 。由牛顿第二定律，有 $\frac{d^{2}s}{dt^{2}} + \frac{k_{x} - \mu k_{y}}{m}\left( \frac{ds}{dt} \right)^{2} + \mu g = 0$ 。

记 $A = \frac{k_{x} - \mu k_{y}}{m},B = \mu g$ ，根据题意知 $A > 0$ 。于是有

$\frac{d^{2}s}{dt^{2}} + A\left( \frac{ds}{dt} \right)^{2} + B = 0$ ，即 $\frac{dv}{dt} + Av^{2} + B = 0$ 。

分离变量得 $\frac{dv}{Av^{2} + B} = - dt$ ，积分得 $\frac{1}{\sqrt{AB}}\arctan\left( \sqrt{\frac{A}{B}}v \right) = - t + C.$

代入初始条件 $t = 0,v = v_{0}$ ，得 $C = \frac{1}{\sqrt{AB}}\arctan\left( \sqrt{\frac{A}{B}}v_{0} \right)$ .

所以 $t = \frac{1}{\sqrt{AB}}\arctan\left( \sqrt{\frac{A}{B}}v_{0} \right) - \frac{1}{\sqrt{AB}}\arctan\left( \sqrt{\frac{A}{B}}v \right).$

当 $v = 0$ 时， $t = \frac{1}{\sqrt{AB}}\arctan\left( \sqrt{\frac{A}{B}}v_{0} \right) = \sqrt{\frac{m}{(k_{x} - \mu k_{y})\mu g}}\arctan\left( \sqrt{\frac{k_{x} - \mu k_{y}}{m\mu g}} \right)$ （秒）.

10. 解 设曲线上任一点的坐标为 $(x,y,z)$ ，点 $(x,y)$ 对应的极坐标为 $(\rho,\theta)$ 。因为 $\frac{h - z}{h} = \frac{\rho}{R} \Rightarrow z = h - \frac{h}{R}\rho$ ，得曲线的参数方程为

$$\left\{ \begin{matrix}
x = \rho\cos\theta \\
y = \rho\sin\theta \\
z = h - \frac{h}{R}\rho
\end{matrix} \right.\ \quad(0 \leq \theta \leq 2\pi,\rho = \rho(\theta))$$

如附图2.11所示，记 $r = (x,y,z)$ ，则曲线的切向量为

$$\dot{\mathbf{r}} = (\dot{x},\dot{y},\dot{z}) = \left( \rho'\cos\theta - \rho\sin\theta,\rho'\sin\theta + \rho\cos\theta, - \frac{h}{R}\rho' \right)$$

垂直于 $xOy$ 面的直线的方向为 $\mathbf{k} = (0,0,1)$ ，由题意知

$$(\mathbf{k},\dot{\mathbf{r}}) = \frac{\pi}{4} \Rightarrow \cos\frac{\pi}{4} = \frac{\mathbf{k} \cdot \dot{\mathbf{r}}}{\parallel \mathbf{k} \parallel \cdot \parallel \dot{\mathbf{r}} \parallel} = \frac{- \frac{h}{R}\rho'}{\sqrt{\rho^{'2} + \rho^{2} + \frac{h^{2}}{R^{2}}\rho^{'2}}},$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId191.jpg){width="4.263888888888889in" height="4.333333333333333in"}

化简得 $\rho' = \pm \frac{R\rho}{\sqrt{h^{2} - R^{2}}}$ ，由题意知 $\rho' = \frac{d\rho}{d\theta} < 0$ ，所以取负号．解得

附图 2.11

$\rho = Ce^{- \frac{R}{\sqrt{h^{2} - R^{2}}}\theta}$ ，由 $\rho(0) = R$ 得 $C = R$ .将 $\rho = Re^{- \frac{R}{\sqrt{h^{2} - R^{2}}}\theta}$ 代入（\*）式即得曲线的参数方程

11. 解 设切线 MT 和向径 OM 的倾角分别为 $\alpha,\beta$ ，显然有 $\tan\alpha = \frac{dy}{dx},\tan\beta = \frac{y}{x}$ . 若 $\omega = \frac{\pi}{2}$ ，则 $MT \perp OM$ ，故 $\frac{dy}{dx} \cdot \frac{y}{x} = - 1$ ，分离变量，两边积分得 $x^{2} + y^{2} = C$ ，所求曲线为圆族. 若 $\omega \neq \frac{\pi}{2}$ ，当 $\alpha = \omega + \beta$ 时（如附图 2.12(a) 所示），记 $\tan\omega = \frac{1}{a}(a \neq 0)$ ，则

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId194.jpg){width="3.7222222222222223in" height="3.5972222222222223in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId197.jpg){width="4.611111111111111in" height="3.25in"}

附图 2.12

$$\tan\alpha = \tan(\omega + \beta) = \frac{\tan\omega + \tan\beta}{1 - \tan\omega\tan\beta},\quad\text{即}\frac{dy}{dx} = \frac{\frac{1}{a} + \frac{y}{x}}{1 - \frac{1}{a} \cdot \frac{y}{x}} = \frac{1 + a \cdot \frac{y}{x}}{a - \frac{y}{x}}$$

此为齐次微分方程，其通解即所求曲线方程为

$$\ln\left( x^{2} + y^{2} \right) - 2a\arctan\frac{y}{x} = C$$

当 $\beta = \omega + \alpha$ 时（如附图2.12(b)所示），记 $\tan\omega = \frac{1}{a}(a \neq 0)$ ，则

$$\begin{aligned}
\tan\beta = \tan(\omega + \alpha) & = \frac{\tan\omega + \tan\alpha}{1 - \tan\omega\tan\alpha},\text{即}\frac{y}{x} = \frac{\frac{1}{a} + \frac{dy}{dx}}{1 - \frac{1}{a} \cdot \frac{dy}{dx}} \\
 & \ln(x^{2} + y^{2}) + 2a\arctan\frac{y}{x} = C
\end{aligned}$$

解得

12. 解 如附图 2.13 所示，设第 1 个人追逐的轨迹方程为 $L_{1}:y = y(x)$ ，在该追逐曲线上任取一点 $P_{1}(x,y)$ ，根据 4 条曲线具有旋转对称性的特点，可知在同一个时刻，有 $P_{2}( - y,x)$ 。由于直线 $P_{1}P_{2}$ 的方向就是曲线 $L_{1}$ 在 $P_{1}$ 点处的切线方向，据此可得微分方程

$$\frac{dy}{dx} = \frac{x - y}{- y - x}$$

这是一阶齐次微分方程，易于求解. 考虑到 4 条曲线具有旋转对称性，化为极坐标形式求解更为理想. 因为只要求出了第 1 个人的运动轨迹方程 $L_{1}:\rho = \rho(\theta)$ ，由旋转对称性就可同时得到其他 3 个人的运动轨迹 $L_{i}:\rho = \rho\left( \theta - \frac{i - 1}{2}\pi \right)(i = 2,3,4)$ .

在换元 $x = \rho\cos\theta,y = \rho\sin\theta$ 下，有 $\frac{dy}{dx} = \frac{\sin\theta d\rho + \rho\cos\theta d\theta}{\cos\theta d\rho - \rho\sin\theta d\theta}$ ，原方程可化为

$$\frac{\sin\theta d\rho + \rho\cos\theta d\theta}{\cos\theta d\rho - \rho\sin\theta d\theta} = \frac{\cos\theta - \sin\theta}{\cos\theta + \sin\theta},\text{化简得}\frac{d\rho}{\rho} = - d\theta.$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId200.jpg){width="4.375in" height="3.986111111111111in"}

解得 $\rho = Ce^{- \theta}$ . 根据初始条件 $\rho\left( \frac{\pi}{4} \right) = \sqrt{2}a$ ，可得 $C = \sqrt{2}ae^{\frac{\pi}{4}}$ ，这样得到了第一个人的运动轨迹方程 $L_{1}:\rho = \sqrt{2}ae^{\frac{\pi}{4} - \theta}$ .

附图2.13

根据前面分析知，另外 3 个人的运动轨迹方程分别为

$$L_{2}:\rho = \sqrt{2}ae^{\frac{3\pi}{4} - \theta},L_{3}:\rho = \sqrt{2}ae^{\frac{5\pi}{4} - \theta},L_{4}:\rho = \sqrt{2}ae^{\frac{7\pi}{4} - \theta}$$

13. 证明 设 m 是质点的质量. t 时刻竿与竖直线交角为 $\theta$ （如附图 2.14 所示），重力 mg 分解为两个分量， $mg\cos\theta$ 沿竿作用， $mg\sin\theta$ 作用方向与竿垂直. 前者被竿的张力（压缩力）所平衡，后者使质点沿半径 a 的圆周作加速运动. 由牛顿第二定律有

$$mg\sin\theta = ma\frac{d^{2}\theta}{dt^{2}}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId203.jpg){width="4.138888888888889in" height="5.111111111111111in"}

两边乘以 $\frac{2}{m} \cdot \frac{d\theta}{dt}$ 得

$$2g\sin\theta\frac{d\theta}{dt} = 2a\frac{d\theta}{dt} \cdot \frac{d^{2}\theta}{dt^{2}}$$

附图 2.14

积分后得 $- 2g\cos\theta + C = \left( \frac{d\theta}{dt} \right)^{2}$ ，由初始条件知，当 t = 0 时， $\theta = 0,\frac{d\theta}{dt} = 0$ ，得 C = 2g．故有

$$a\left( \frac{d\theta}{dt} \right)^{2} = 2g(1 - \cos\theta) = 4g\sin^{2}\frac{\theta}{2}$$

当 $0 \leq \theta \leq \pi$ 时， $\frac{d\theta}{dt}$ 是正的，所以选择正的平方根。从 $\theta = \frac{\pi}{2}$ 到 $\theta = \pi$ 经过的时间为

$$\int_{\pi/2}^{\pi}\frac{dt}{d\theta}d\theta = \int_{\pi/2}^{\pi}\frac{1}{2}\sqrt{\frac{a}{g}}\csc\frac{\theta}{2}d\theta = \sqrt{\frac{a}{g}}\left\lbrack \ln\left| \csc\frac{\theta}{2} - \cot\frac{\theta}{2} \right| \right\rbrack_{\pi/2}^{\pi} = \frac{\sqrt{a}}{g}\ln(\sqrt{2} + 1)$$

注：方程（\*）也可由以下方法得到：

设 t 时刻质点 A 的线速度为 v，其他符号同上。由能量守恒得

$$mga(1 - \cos\theta) = \frac{1}{2}mv^{2} = \frac{1}{2}m\left( a\frac{d\theta}{dt} \right)^{2} \Rightarrow a\left( \frac{d\theta}{dt} \right)^{2} = 4g\sin^{2}\frac{\theta}{2}$$

14. 解 设在时刻 t，物体高度为 x，则根据牛顿第二定律可得到微分方程

$$m\frac{d^{2}x}{dt^{2}} = - mg - k\left( \frac{dx}{dt} \right)^{2}$$

这是一个不显含 x 的可降阶方程，令 $v = \frac{dx}{dt}$ ，方程化为 $m\frac{dv}{dt} = - mg - kv^{2}$ .

分离变量，积分得 $v = \sqrt{\frac{mg}{k}}\tan\left( C - \sqrt{\frac{kg}{m}}t \right)$ . 由 $v(0) = v_{0}$ ，得 $C = \arctan\left( \sqrt{\frac{k}{mg}}v_{0} \right)$ ，所以