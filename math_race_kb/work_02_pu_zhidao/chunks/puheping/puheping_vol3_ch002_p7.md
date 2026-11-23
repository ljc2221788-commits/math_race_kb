chars=11582 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 D 全国大学生数学竞赛试题（非数学类） | part=7/8
$$\begin{aligned}
\lim_{x \rightarrow 0^{+}}\left\lbrack \ln(x\ln a) \cdot \ln\left( \frac{\ln ax}{\ln\frac{x}{a}} \right) \right\rbrack & = \lim_{x \rightarrow 0^{+}}\ln\left( 1 + \frac{2\ln a}{\ln x - \ln a} \right)^{\frac{\ln x - \ln a}{2\ln a}2\ln a\frac{\ln x + \ln(\ln a)}{\ln x - \ln a}} \\
 & = \lim_{x \rightarrow 0^{+}}\ln e^{\ln a^{2}} = 2\ln a
\end{aligned}$$

2.  $y' = - 2e^{- 2x}f(x,x) + e^{- 2x}f_{u}(x,x) + e^{- 2x}f_{v}(x,x) = - 2y + x^{2}e^{- 2x}$

因此，所求的一阶微分方程为 $y' + 2y = x^{2}e^{- 2x}$

解得

$$y = e^{- \int 2dx}\left( \int x^{2}e^{- 2x}e^{\int 2dx}dx + C \right) = \left( \frac{x^{3}}{3} + C \right)e^{- 2x}(C\text{为任意常数})$$

3.  由题意知 $e^{- \int_{0}^{x}f(t)dt} = f(x)$ ，即有 $\int_{0}^{x}f(t)dt = - \ln f(x)$ 两边求导可得 $f'(x) = - f^{2}(x)$ ，且 $f(0) = e^{0} = 1$ 由此可求得 $f(x) = \frac{1}{x + 1}$ .

4.  答案: $\frac{1}{2}\left\lbrack (1 + x^{2})\ln(1 + x^{2}) - x^{2} - 3 \right\rbrack\arctan x - \frac{x}{2}\ln(1 + x^{2}) + \frac{3}{2}x + C$ （见第3章综合题1）

5.  解 设 $F(x,y,z) = 3x^{2} + y^{2} - z^{2} - 27$ ，则曲面法向量为

$$\mathbf{n}_{1} = \left\{ F_{x},F_{y},F_{z} \right\} = 2\left\{ 3x,y, - z \right\}$$

则过直线 $\left\{ \begin{matrix}
10x + 2y - 2z = 27 \\
x + y - z = 0
\end{matrix} \right.\$ 的平面束方程为

$10x + 2y - 2z - 27 + \lambda(x + y - z) = 0$ ，即 $(10 + \lambda)x + (2 + \lambda)y - (2 + \lambda)z - 27 = 0$ 其法向量为

$$\mathbf{n}_{2} = \left\{ 10 + \lambda,2 + \lambda, - (2 + \lambda) \right\}$$

设所求切点为 $P_{0}(x_{0},y_{0},z_{0})$ ，则

$$\left\{ \begin{matrix}
\frac{10 + \lambda}{3x_{0}} = \frac{2 + \lambda}{y_{0}} = \frac{2 + \lambda}{z_{0}} \\
3x_{0}^{2} + y_{0}^{2} - z_{0}^{2} = 27 \\
(10 + \lambda)x_{0} + (2 + \lambda)y_{0} - (2 + \lambda)z_{0} - 27 = 0
\end{matrix} \right.\ $$

解得 $x_{0} = 3,y_{0} = 1,z_{0} = 1,\lambda = - 1$ 或 $x_{0} = - 3,y_{0} = - 17,z_{0} = - 17,\lambda = - 19$ . 所求切平面方程为

$$9x + y - z - 27 = 0\text{或}9x + 17y - 17z + 27 = 0$$

二、解 设引力 $F = (F_{x},F_{y},F_{z})$ 。由对称性得 $F_{x} = 0$ ， $F_{y} = 0$ 。

记 $r = \sqrt{x^{2} + y^{2} + z^{2}}$ ，从原点出发过点 $(x,y,z)$ 的射线与 $z$ 轴的夹角为 $\theta$ 。则有 $\cos\theta = \frac{z}{r}$ 。质点和面积微元 $dS$ 之间的引力为

$$dF = G\frac{\rho dS}{r^{2}},\text{ 而 }dF_{z} = G\frac{\rho dS}{r^{2}}\cos\theta = G\rho\frac{z}{r^{3}}dS$$

所以

$$F_{z} = \int_{\Sigma}^{}G\rho\frac{z}{r^{3}}dS$$

在 $z$ 轴上的区间\[1,2\]上取小区间 $\lbrack z,z + dz\rbrack$ ，相应于该小区间有

$$dS = 2\pi z\sqrt{2}dz = 2\sqrt{2}\pi zdz$$

而 $r = \sqrt{2z^{2}} = \sqrt{2}z$ ，就有 $F_{z} = \int_{1}^{2}G\rho\frac{2\sqrt{2}\pi z^{2}}{2\sqrt{2}z^{3}}dz = G\rho\pi\int_{1}^{2}\frac{1}{z}dz = G\rho\pi\ln 2.$

## 三、证明 当 $t > 0$ 时，对函数 $\ln(1 + x)$ 在区间 $\lbrack 0,t\rbrack$ 上用拉格朗日中值定理，有

$$\ln(1 + t) = \frac{t}{1 + \xi},0 < \xi < t$$

由此得 $\frac{t}{1 + t} < \ln(1 + t) < t$ ，取 $t = \frac{1}{x}$ ，有 $\frac{1}{1 + x} < \ln\left( 1 + \frac{1}{x} \right) < \frac{1}{x}$ .

所以，当 $x \geq 1$ 时，有 $f'(x) > 0$ ，即 $f(x)$ 在 $\lbrack 1, + \infty)$ 上单调增加.

又

$$\begin{aligned}
f'(x) & \leq \sqrt{\frac{1}{x}} - \sqrt{\ln\left( 1 + \frac{1}{x} \right)} \leq \sqrt{\frac{1}{x}} - \sqrt{\frac{1}{x + 1}} = \frac{\sqrt{x + 1} - \sqrt{x}}{\sqrt{x}\sqrt{x + 1}} \\
 & = \frac{1}{\sqrt{x(x + 1)}(\sqrt{x + 1} + \sqrt{x})} \leq \frac{1}{2\sqrt{x^{3}}}
\end{aligned}$$

故 $\int_{1}^{x}f'(t)dt \leq \int_{1}^{x}\frac{1}{2\sqrt{t^{3}}}dt$ ，所以 $f(x) - f(1) \leq 1 - \frac{1}{\sqrt{x}} \leq 1.$

即 $f(x) \leq f(1) + 1$ ， $f(x)$ 有上界。 $f(x)$ 在 $\lbrack 1, + \infty)$ 上单调增加有上界，故 $\lim_{x \rightarrow + \infty}f(x)$ 存在。

## 四、（见第2章综合题10题）

五、答案： $1 + \frac{3\pi}{8}$ （见5.1例8）

六、证明 用反证法. 若 $\sum_{n = 1}^{\infty}|a_{n}|$ 发散，必有 $\sum_{n = 1}^{\infty}|a_{n}| = \infty$ ，则存在自然数 $m_{1} < m_{2} < \ldots < m_{k} < \ldots$ ，使得

$$\sum_{i = 1}^{m_{1}}\left| a_{i} \right| \geq 1,\quad\sum_{i = m_{k - 1} + 1}^{m_{k}}\left| a_{i} \right| \geq k\quad(k = 2,3,\ldots)$$

取 $x_{i} = \frac{1}{k}sgna_{i}(m_{k - 1} \leq i \leq m_{k})$ ，则

$$\sum_{i = m_{k - 1} + 1}^{m_{k}}a_{i}x_{i} = \sum_{i = m_{k - 1} + 1}^{m_{k}}\frac{\left| a_{i} \right|}{k} \geq 1$$

由此可知，存在数列 $\{ x_{n}\} \rightarrow 0(n \rightarrow \infty)$ ，使得 $\sum_{n = 1}^{\infty}a_{n}x_{n}$ 发散，矛盾.所以 $\sum_{n = 1}^{\infty}|a_{n}|$ 收敛

## 第五届预赛试题解答（2013）

一、解 1. $\sin(\pi\sqrt{1 + 4n^{2}}) = \sin(\pi\sqrt{1 + 4n^{2}} - 2n\pi) = \sin\frac{\pi}{2n\pi + \pi\sqrt{1 + 4n^{2}}}$

$$\begin{aligned}
\text{原式} & = \lim_{n \rightarrow \infty}\left( 1 + \sin\frac{\pi}{2n\pi + \pi\sqrt{1 + 4n^{2}}} \right)^{n} = \exp\left\lbrack \lim_{n \rightarrow \infty}n\ln\left( 1 + \sin\frac{\pi}{2n\pi + \pi\sqrt{1 + 4n^{2}}} \right) \right\rbrack \\
 & = \exp\left( \lim_{n \rightarrow \infty}n\sin\frac{\pi}{2n\pi + \pi\sqrt{1 + 4n^{2}}} \right) = \exp\left( \lim_{n \rightarrow \infty}\frac{\pi n}{2n\pi + \pi\sqrt{1 + 4n^{2}}} \right) = e^{\frac{1}{4}}
\end{aligned}$$

2.  方法1 记 $a_{n} = \int_{n\pi}^{(n + 1)\pi}\frac{|\sin x|}{x}dx$ ，则只要证明 $\sum_{n = 0}^{\infty}a_{n}$ 发散

因为 $a_{n} \geq \frac{1}{(n + 1)\pi}\int_{n\pi}^{(n + 1)\pi}|\sin x|dx = \frac{1}{(n + 1)\pi}\int_{0}^{\pi}\sin xdx = \frac{2}{(n + 1)\pi}.$

而 $\sum_{n = 0}^{\infty}\frac{2}{(n + 1)\pi}$ 发散，故 $\sum_{n = 0}^{\infty}a_{n}$ 发散.

方法2（反证法）当 $x > 0$ 时，有 $0 \leq \frac{\sin^{2}x}{x} \leq \left| \frac{\sin x}{x} \right|$ .

若 $\int_{0}^{+ \infty}\left| \frac{\sin x}{x} \right|dx$ 收敛，则 $\int_{0}^{+ \infty}\frac{\sin^{2}x}{x}dx$ 也收敛.

又

$$0 \leq \int_{\frac{\pi}{2}}^{+ \infty}\frac{\cos^{2}x}{x}dx = \int_{0}^{+ \infty}\frac{\sin^{2}x}{x + \frac{\pi}{2}}dx \leq \int_{0}^{+ \infty}\frac{\sin^{2}x}{x}dx$$

故 $\int_{\frac{\pi}{2}}^{+ \infty}\frac{\cos^{2}x}{x}dx$ 也收敛.但 $\int_{\frac{\pi}{2}}^{+ \infty}\frac{\cos^{2}x}{x}dx + \int_{\frac{\pi}{2}}^{+ \infty}\frac{\sin^{2}x}{x}dx = \int_{\frac{\pi}{2}}^{+ \infty}\frac{1}{x}dx = + \infty$ ，矛盾.

3.  方程两边对 x 求导，得 $3x^{2} + 6xy + 3x^{2}y' - 6y^{2}y' = 0$ .

故 $y' = \frac{x(x + 2y)}{2y^{2} - x^{2}}$ ，令 $y' = 0$ ，得 $x(x + 2y) = 0 \Rightarrow x = 0$ 或 $x = - 2y$ .

将 $x = 0$ 和 $x = - 2y$ 代入所给方程，得 $\left\{ \begin{matrix}
x = 0 \\
y = - 1
\end{matrix} \right.\$ 和 $\left\{ \begin{matrix}
x = - 2 \\
y = 1
\end{matrix} \right.\$ .

$$\text{又}y^{''} = \frac{(2y^{2} - x^{2})(2x + 2xy' + 2y) + (x^{2} + 2xy)(4yy' - 2x)}{(2y^{2} - x^{2})^{2}}|_{\begin{matrix}
x = 0 \\
y = - 1 \\
y' = 0
\end{matrix}} = - 1 < 0,\quad y^{''}|_{\begin{matrix}
x = - 2 \\
y = 1 \\
y' = 0
\end{matrix}} = 1 > 0.$$

故 $y(0) = - 1$ 为极大值， $y( - 2) = 1$ 为极小值.

4.  解 如附图 4.1 所示, 设切点 A 的坐标为 $(t,\sqrt[3]{t})$ , 曲线过 A 点的切线方程为

$$y - \sqrt[3]{t} = \frac{1}{3\sqrt[3]{t^{2}}}(x - t)$$

令 y=0，由上式可得切线与 x 轴交点的横坐标 $x_{0} = - 2t$

所以，平面图形的面积 $S = \bigtriangleup Ax_{0}t$ 的面积-曲边梯形 OtA 的面积

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId112.jpg){width="6.0in" height="2.963264435695538in"}

附图 4.1

$S = \frac{1}{2}\sqrt[3]{t} \cdot 3t - \int_{0}^{t}\sqrt[3]{x}dx = \frac{3}{4}t\sqrt[3]{t} = \frac{3}{4} \Rightarrow t = 1$ ，所以，A 的坐标为(1,1).

二、解 记 $f(x) = \frac{x\sin x \cdot \arctan e^{x}}{1 + \cos^{2}x}$ ，则

$$\begin{matrix}
I = \int_{0}^{\pi}\lbrack f(x) + f( - x)\rbrack dx = \int_{0}^{\pi}(\arctan e^{x} + \arctan e^{- x})\frac{x\sin x}{1 + \cos^{2}x}dx \\
 = \frac{\pi}{2}\int_{0}^{\pi}\frac{x\sin x}{1 + \cos^{2}x}dx = \left( \frac{\pi}{2} \right)^{2}\int_{0}^{\pi}\frac{\sin x}{1 + \cos^{2}x}dx = - \left( \frac{\pi}{2} \right)^{2}\arctan(\cos x)|_{0}^{\pi} = \frac{\pi^{3}}{8}
\end{matrix}$$

三、证明 由于 $f(x)$ 在 $x = 0$ 处连续，且 $\lim_{x \rightarrow 0}\frac{f(x)}{x} = 0$ ，则

$$f(0) = \lim_{x \rightarrow 0}f(x) = \lim_{x \rightarrow 0}\frac{f(x)}{x} \cdot x = 0,f'(0) = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x - 0} = 0$$

应用洛必达法则，有

$$\lim_{x \rightarrow 0}\frac{f(x)}{x^{2}} = \lim_{x \rightarrow 0}\frac{f'(x)}{2x} = \lim_{x \rightarrow 0}\frac{f'(x) - f'(0)}{2(x - 0)} = \frac{1}{2}f^{''}(0)$$

所以 $\lim_{n \rightarrow 0}\frac{\left| f\left( \frac{1}{n} \right) \right|}{\frac{1}{n^{2}}} = \frac{1}{2}|f''(0)|$ .由于级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{2}}$ 收敛，从而 $\sum_{n = 1}^{\infty}|f\left( \frac{1}{n} \right)|$ 收敛.

四、证明 因为 $f'(x) \geq m > 0(a \leq x \leq b)$ ，所以 $f(x)$ 在 $\lbrack a,b\rbrack$ 上严格单调递增，从而有反函数。设 $A = f(a)$ ， $B = f(b)$ ， $\varphi$ 是 f 的反函数，则

$$0 < \varphi'(y) = \frac{1}{f'(x)} \leq \frac{1}{m}$$

又 $|f(x)| \leq \pi$ ，则 $- \pi \leq A < B \leq \pi$ ，所以

$$\left| \int_{a}^{b}\sin f(x)dx \right| = = = \left| \int_{A}^{B}\varphi'(y)\sin ydy \right| \leq \int_{0}^{\pi}\frac{1}{m}\sin ydy = \frac{2}{m}$$

五、答案： $- \frac{4\sqrt{6}}{15}\pi$ （见6.2节例5）

六、解 作变换 $\left\{ \begin{matrix}
x = (u - v)/\sqrt{2} \\
y = (u + v)/\sqrt{2}
\end{matrix} \right.\$ ，曲线 $C$ 变为 $uOv$ 平面上的 $\Gamma:\frac{3}{2}u^{2} + \frac{1}{2}v^{2} = r^{2}$ ，也是取正向。且有 $x^{2} + y^{2} = u^{2} + v^{2}$ ， $y\, dx - x\, dy = v\, du - u\, dv$ 。

所以，

$$I_{a}(r) = \int_{\Gamma}^{}\frac{vdu - udv}{\left( u^{2} + v^{2} \right)^{a}}$$

作变换 $\left\{ \begin{matrix}
u = \sqrt{\frac{2}{3}}r\cos\theta \\
v = \sqrt{2}r\sin\theta
\end{matrix} \right.\$ ，则有

$$I_{a}(r) = - \frac{2}{\sqrt{3}}r^{2(1 - a)}\int_{0}^{2\pi}\frac{d\theta}{\left( \frac{2}{3}\cos^{2}\theta + 2\sin^{2}\theta \right)^{a}} = - \frac{2}{\sqrt{3}}r^{2(1 - a)}J_{a}$$

其中 $J_{a} = \int_{0}^{2\pi}\frac{d\theta}{\left( \frac{2}{3}\cos^{2}\theta + 2\sin^{2}\theta \right)^{a}},0 < J_{a} < + \infty.$

因此当 $a > 1$ 和 $a < 1$ ，所求极限分别为0和 $- \infty$ 。而当 $a = 1$ 时，有

$$J_{1} = \int_{0}^{2\pi}\frac{d\theta}{\frac{2}{3}\cos^{2}\theta + 2\sin^{2}\theta} = 4\int_{0}^{\pi/2}\frac{d\tan\theta}{\frac{2}{3} + 2\tan^{2}\theta} = \sqrt{3}\pi$$

故所求极限为

$$\lim_{r \rightarrow + \infty}I_{a}(r) = \left\{ \begin{matrix}
0, & a > 1 \\
 - \infty, & a < 1 \\
 - 2\pi, & a = 1
\end{matrix}. \right.\ $$

七、答案：收敛. 其和为 1.（见 8.2 节例 13）.

## 第五届决赛试题解答（2014）

## 一、解 1. 交换积分顺序

$$\text{原式} = \int_{0}^{2\pi}\frac{\sin^{2}t}{t^{2}}dt\int_{0}^{t}xdx = \frac{1}{2}\int_{0}^{2\pi}\sin^{2}tdt = 2\int_{0}^{\frac{\pi}{2}}\sin^{2}tdt = 2 \cdot \frac{1}{2} \cdot \frac{\pi}{2} = \frac{\pi}{2}$$

2.  答案: $f(x) = \frac{4}{\pi(1 + x^{2})}$ （见 3.2 节例 42）

3.  由两方程定义的曲面在 $P_{0}(x_{0},y_{0},z_{0})$ 的切面分别为

$$\begin{matrix}
F_{x}(P_{0})(x - x_{0}) + F_{y}(P_{0})(y - y_{0}) + F_{z}(P_{0})(z - z_{0}) = 0, \\
G_{x}(P_{0})(x - x_{0}) + G_{y}(P_{0})(y - y_{0}) + G_{z}(P_{0})(z - z_{0}) = 0.
\end{matrix}$$

上述两切面的交线就是 $\Gamma$ 在 $P_{0}$ 点的切线，该切线在 $xOy$ 面上的投影就是 $S$ 过 $(x_{0},y_{0})$ 的切线。消去 $z - z_{0}$ ，我们得到

$$\left( F_{x}G_{z} - G_{x}F_{z} \right)_{P_{0}}\left( x - x_{0} \right) + \left( F_{y}G_{z} - G_{y}F_{z} \right)_{P_{0}}\left( y - y_{0} \right) = 0$$

这里 $x - x_{0}$ 的系数是 $\frac{\partial(F,G)}{\partial(x,z)} \neq 0$ ，故上式是一条直线的方程，这就是所要求的切线

$$\begin{aligned}
4.\text{由关系式}AB = A - B + E,\text{得}(A + E)(B - E) & = 0 \\
 & \Rightarrow rank(A + B) \leq rank(A + E) + rank(B - E) \leq 3
\end{aligned}$$

因为 $rank(\mathbf{A} + \mathbf{B}) = 3$ ，所以 $rank(\mathbf{A} + \mathbf{E}) + rank(\mathbf{B} - \mathbf{E}) = 3$

又 $rank(A + E) \geq 2$ ，考虑到 B 是非单位矩阵，所以 $rank(B - E) \geq 1$ ，因此只有 $rank(A + E) = 2$

$$\mathbf{A} + \mathbf{E} = \begin{pmatrix}
2 & 2 & 1 \\
3 & 5 & a \\
1 & 2 & 3
\end{pmatrix} \rightarrow \begin{pmatrix}
0 & - 2 & - 5 \\
0 & - 1 & a - 9 \\
1 & 2 & 3
\end{pmatrix} \rightarrow \begin{pmatrix}
0 & 0 & 13 - 2a \\
0 & - 1 & a - 9 \\
1 & 2 & 3
\end{pmatrix},\text{从而}a = \frac{13}{2}.$$

## 二、证明 由泰勒公式

$$f(x + h) = f(x) + f'(x)h + \frac{1}{2}f^{''}(x)h^{2} + \frac{1}{6}f^{'''}(x)h^{3} + \frac{1}{24}f^{(4)}(\eta)h^{4}$$

$$f^{''}(x + \theta h) = f^{''}(x) + f^{'''}(x)\theta h + \frac{1}{2}f^{(4)}(\eta)\theta^{2}h^{2}$$

其中 $\xi$ 介于 x 与 $x + h$ 之间， $\eta$ 介于 x 与 $x + \theta h$ 之间，由①，②式与已知条件

$$f(x + h) = f(x) + f'(x)h + \frac{1}{2}f^{''}(x + \theta h)h^{2}$$

可得

$$4(1 - 3\theta)f^{'''}(x) = \lbrack 6f^{(4)}(\eta)\theta^{2} - f^{(4)}(\xi)\rbrack h$$

当 $\theta \neq \frac{1}{3}$ 时，令 $h \rightarrow 0$ 得 $f'''(x) = 0$ ，此时 $f$ 是不超过二次的多项式；