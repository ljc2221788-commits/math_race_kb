chars=11545 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=4/11
七、证明 （1）因为 $r(A) = r$ ，则存在可逆矩阵 P,Q，使得 $A = P\begin{pmatrix}
I_{r} & 0 \\
O & 0
\end{pmatrix}Q$ .

令 $B = P\begin{pmatrix}
O & O \\
O & I_{k - r}
\end{pmatrix}Q$ ，则

$$\mathbf{A} + \mathbf{B} = \mathbf{P}\left\lbrack \begin{pmatrix}
\mathbf{I}_{r} & \mathbf{O} \\
\mathbf{O} & \mathbf{O}
\end{pmatrix} + \begin{pmatrix}
\mathbf{O} & \mathbf{O} \\
\mathbf{O} & \mathbf{I}_{k - r}
\end{pmatrix} \right\rbrack\mathbf{Q}$$

由此可得 $r(A + B) = k$

## (2) 方法 1（直接构造出其公共解）

设 $r(B) = s$ ，则 $r + s < n$ ，若 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n - r}$ 是 AX=0 的基础解系， $\beta_{1},\beta_{2},\cdots,\beta_{n - s}$ 是 BX=0 的基础解系，由于 $n - r + n - s = n + (n - r - s) > n$ ，所以向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n - r}$ ， $\beta_{1},\beta_{2},\cdots,\beta_{n - s}$ 线性相关。所以存在不全为零的数 $k_{1},k_{2},\cdots,k_{n - r}$ ， $l_{1},l_{2},\cdots,l_{n - r}$ ，使

$$k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{n - r}\mathbf{\alpha}_{n - r} + l_{1}\mathbf{\beta}_{1} + l_{2}\mathbf{\beta}_{2} + \ldots + l_{n - s}\mathbf{\beta}_{n - s} = 0.$$

若 $k_{1} = k_{2} = \cdots = k_{n - r} = 0$ ，则 $l_{1},l_{2},\cdots,l_{n - r}$ 不全为零，由上式知 $\beta_{1},\beta_{2},\cdots,\beta_{n - s}$ 线性相关，与其为基础解系矛盾。所以必存在 $k_{j} \neq 0$ ，同理有 $l_{m} \neq 0$ ，那么

$$\gamma = k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{n - r}\mathbf{\alpha}_{n - r} = - (l_{1}\mathbf{\beta}_{1} + l_{2}\mathbf{\beta}_{2} + \ldots + l_{n - s}\mathbf{\beta}_{n - s}) \neq 0$$

就是 AX = 0 与 BX = 0 的公共非零解.

## 方法 2（用矩阵的秩证明）

要证 AX = 0 与 BX = 0 有非零公共解，即证齐次线性方程组 $\begin{pmatrix}
A \\
B
\end{pmatrix}X = 0$ 有非零解，即要证秩 $r\begin{pmatrix}
A \\
B
\end{pmatrix} < n$ ．由于

$$\begin{pmatrix}
\mathbf{A} & \mathbf{O} \\
\mathbf{O} & \mathbf{B}
\end{pmatrix}\binom{\mathbf{I}}{\mathbf{I}} = \binom{\mathbf{A}}{\mathbf{B}},\text{所以}r\binom{\mathbf{A}}{\mathbf{B}} \leq r\begin{pmatrix}
\mathbf{A} & \mathbf{O} \\
\mathbf{O} & \mathbf{B}
\end{pmatrix} = r(\mathbf{A}) + r(\mathbf{B}) < n$$

## 试题三 解答

一、解 1. 由 $f'(x) = \ln\cos x + \int_{0}^{x}g(x - t)\, dt = \ln\cos x + \int_{0}^{x}g(u)\, du$ ，有 $f''(x) = \frac{- \sin x}{\cos x} + g(x)$ . 于是

$$\lim_{x \rightarrow 0}\frac{f^{''}(x)}{x} = \lim_{x \rightarrow 0}\left\lbrack - \frac{1}{\cos x} \cdot \frac{\sin x}{x} + \frac{g(x)}{x} \right\rbrack = - 1 - 2 = - 3$$

进而可推出

$$f^{''}(0) = 0,f^{'''}(0) = \lim_{x \rightarrow 0}\frac{f^{''}(x) - f^{''}(0)}{x} = - 3$$

$$2.y' = - 2e^{- 2x}f(x,x) + e^{- 2x}f_{u}(x,x) + e^{- 2x}f_{v}(x,x) = - 2y + x^{2}e^{- 2x}$$

因此， $y(x)$ 满足一阶微分方程

$$y' + 2y = x^{2}e^{- 2x}$$

解得

$$y = e^{- \int 2dx}\left( \int x^{2}e^{- 2x}e^{\int 2dx}dx + C \right) = \left( \frac{x^{3}}{3} + C \right)e^{- 2x}$$

由 $y(0) = 1$ ，得 $C = 1$ ，所以 $y = \left( \frac{x^{3}}{3} + 1 \right)e^{- 2x}$

3.  记 $\sum:x + z = R(x^{2} + y^{2} + z^{2} \leq R^{2})$ ，取上侧， $P = y,Q = z,R = x$ ，应用斯托克斯公式，有

$$\text{原式} = \iint_{\Sigma}^{}\left( \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z} \right)dydz + \left( \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x} \right)dzdx + \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy$$

$$\begin{matrix}
 = - \iint_{\Sigma}^{}dydz + dzdx + dxdy = - \iint_{\Sigma}^{}\left( \frac{1}{\sqrt{2}} + 0 + \frac{1}{\sqrt{2}} \right)dS \\
 = - \sqrt{2}\iint_{\Sigma}^{}dS = - \sqrt{2}\pi\left( \frac{\sqrt{2}}{2}R \right)^{2} = - \frac{\sqrt{2}}{2}\pi R^{2}
\end{matrix}$$

4.  由 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 的收敛域是 $( - 8,8\rbrack$ 可知，级数 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 的收敛半径是 8，从而级数 $\sum_{n = 2}^{\infty}a_{n}x^{n - 2}$ 的收敛半径也是 8，又因为级数 $\sum_{n = 2}^{\infty}\frac{a_{n}x^{n}}{n(n - 1)}$ 是 $\sum_{n = 2}^{\infty}a_{n}x^{n - 2}$ 两次积分所得，故其收敛半径仍是 8，从而 $\sum_{n = 2}^{\infty}\frac{a_{n}x^{2n}}{n(n - 1)}$ 的收敛半径是 $\sqrt{8} = 2\sqrt{2}$ ；另一方面， $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 在 $x = 8$ 处收敛，所以 $\sum_{n = 0}^{\infty}a_{n}x^{2n}$ 在 $x^{2} = 8$ （即 $|x| = 2\sqrt{2}$ ）处收敛，从而 $\sum_{n = 2}^{\infty}\frac{a_{n}x^{2n}}{n(n - 1)}$ 在 $|x| = 2\sqrt{2}$ 处也收敛，故 $\sum_{n = 2}^{\infty}\frac{a_{n}x^{2n}}{n(n - 1)}$ 的收敛域是 $- 2\sqrt{2} \leq x \leq 2\sqrt{2}$ .

5.  设 $\alpha_{4} = x_{1}\alpha_{1} + x_{2}\alpha_{2} + x_{3}\alpha_{3}$ ，对方程组的增广矩阵作初等变换得

$$\begin{pmatrix}
1 & 5 & 1 \vdots - 2 \\
1 & 3 & 3 \vdots 2 \\
0 & 2 & - 1 \vdots - 3
\end{pmatrix} \rightarrow \begin{pmatrix}
1 & 5 & 1 \vdots - 2 \\
0 & - 2 & 2 \vdots 4 \\
0 & 2 & - 1 \vdots - 3
\end{pmatrix} \rightarrow \begin{pmatrix}
1 & 5 & 1 \vdots - 2 \\
0 & 1 & - 1 \vdots - 2 \\
0 & 0 & 1 \vdots 1
\end{pmatrix} \rightarrow \begin{pmatrix}
1 & 0 & 0 \vdots 2 \\
0 & 1 & 0 \vdots - 1 \\
0 & 0 & 1 \vdots 1
\end{pmatrix},$$

解出 $\alpha_{4} = 2\alpha_{1} - \alpha_{2} + \alpha_{3}$ ，则

$$\mathbf{A}\mathbf{\alpha}_{4} = \mathbf{A}(2\mathbf{\alpha}_{1} - \mathbf{\alpha}_{2} + \mathbf{\alpha}_{3}) = 2\mathbf{A}\mathbf{\alpha}_{1} - \mathbf{A}\mathbf{\alpha}_{2} + \mathbf{A}\mathbf{\alpha}_{3} = 2\begin{pmatrix}
5 \\
3 \\
2
\end{pmatrix} - \begin{pmatrix}
1 \\
3 \\
 - 1
\end{pmatrix} + \begin{pmatrix}
 - 2 \\
2 \\
 - 3
\end{pmatrix} = \begin{pmatrix}
7 \\
5 \\
2
\end{pmatrix}$$

## 二、解 考虑函数极限

$$\begin{matrix}
f(x) = \lim_{y \rightarrow \infty}y\left\lbrack \left( 1 + \frac{x}{y} \right)^{y} - e^{x} \right\rbrack\underset{t \rightarrow 0}{\overset{y = 1/t}{=}}\lim_{t \rightarrow 0}\frac{(1 + tx)^{\frac{1}{t}} - e^{x}}{t} \\
 = e^{x}\lim_{t \rightarrow 0}\frac{e^{\frac{1}{t}\ln(1 + tx) - x} - 1}{t} = e^{x}\lim_{t \rightarrow 0}\frac{\ln(1 + tx) - tx}{t^{2}} = e^{x}\lim_{t \rightarrow 0}\frac{- (tx)^{2}/2 + o(t^{2})}{t^{2}} = - \frac{x^{2}}{2}e^{x}
\end{matrix}$$

上面倒数第二个等式用到了泰勒公式： $\ln(1 + tx) = tx - \frac{(tx)^{2}}{2} + o(t^{2}).$

由 n 阶导数的莱布尼茨公式得

$$\begin{aligned}
f^{(n)}(x) & = - \frac{1}{2}(x^{2}e^{x})^{(n)} = - \frac{1}{2}\left\lbrack x^{2}(e^{x})^{(n)} + C_{n}^{1}(x^{2})'(e^{x})^{(n - 1)} + C_{n}^{2}(x^{2})^{''}(e^{x})^{(n - 2)} \right\rbrack \\
 & = - \frac{1}{2}\left\lbrack x^{2}e^{x} + 2nxe^{x} + n(n - 1)e^{x} \right\rbrack
\end{aligned}$$

## 三、解 过直线 $L$ 的平面束方程为

$$2x - 3z - 6 + \lambda(y - 2z + 4) = 0$$

即

$$2x + \lambda y + ( - 2\lambda - 3)z + 4\lambda - 6 = 0$$

当它与已知平面垂直时，有

$$(2,\lambda, - 2\lambda - 3) \cdot (1,1, - 1) = 0$$

解得 $\lambda = - \frac{5}{3}$ ，代入①式得平面

$$6x - 5y + z - 38 = 0$$

故得

$$L':\left\{ \begin{matrix}
6x - 5y + z - 38 = 0 \\
x + y - z = 5
\end{matrix} \right.\ $$

$L'$ 的方向向量为

$$\mathbf{s} = (6, - 5,1) \times (1,1, - 1) = (4,7,11),\quad\mathbf{e}_{s} = \frac{1}{\sqrt{186}}(4,7,11)$$

而

$$\frac{\partial u}{\partial x} = - 2y\cos(xy)\sin(xy),\quad\frac{\partial u}{\partial y} = - 2x\cos(xy)\sin(xy) + \frac{1}{z^{2}},\quad\frac{\partial u}{\partial z} = - \frac{2y}{z^{3}}$$

在点 $P(0,0,1)$ 有 $\frac{\partial u}{\partial x} = 0$ ， $\frac{\partial u}{\partial y} = 1$ ， $\frac{\partial u}{\partial z} = 0$ ，故所求方向导数为

$$\frac{\partial u}{\partial s} = 0 \cdot \frac{4}{\sqrt{186}} + 1 \cdot \frac{7}{\sqrt{186}} + 0 \cdot \frac{11}{\sqrt{186}} = \frac{7}{\sqrt{186}}$$

四、解 曲面 $1 - z = \sqrt{x^{2} + y^{2}}$ 与平面 $x = z$ 的交线在 $xOy$ 平面上的投影为 $1 - x = \sqrt{x^{2} + y^{2}}$ ，即抛物线 $1 - y^{2} = 2x$ 。因此，积分区域为

$$D = \left\{ (x,y) \mid 0 \leq x \leq \frac{1 - y^{2}}{2}, - 1 \leq y \leq 1 \right\}$$

所求体积为

$$V = \iint_{D}^{}(1 - \sqrt{x^{2} + y^{2}} - x)dxdy$$

利用对称性，在直角坐标系中，有

$$\begin{aligned}
V & = 2\int_{0}^{1}dy\int_{0}^{\frac{1 - y^{2}}{2}}(1 - \sqrt{x^{2} + y^{2}} - x)dx \\
 & = 2\int_{0}^{1}\left\lbrack \frac{1 - y^{2}}{2} - \frac{1 - y^{4}}{8} + \frac{y^{2}}{2}\ln y - \frac{(1 - y^{2})^{2}}{8} \right\rbrack dy \\
 & = 2\int_{0}^{1}\left( \frac{1 - y^{2}}{4} + \frac{y^{2}}{2}\ln y \right)dy = \left\lbrack \frac{y}{2} - \frac{y^{3}}{6} + \frac{y^{3}}{3}\ln y - \frac{y^{3}}{9} \right\rbrack_{0}^{1} = \frac{2}{9}
\end{aligned}$$

或在极坐标系中，有

$$\begin{matrix}
V = 2\int_{0}^{\frac{\pi}{2}}d\varphi\int_{0}^{\frac{1}{1 + \cos\varphi}}\lbrack 1 - \rho(1 + \cos\varphi)\rbrack\rho d\rho = 2\int_{0}^{\frac{\pi}{2}}\left\lbrack \frac{1}{2(1 + \cos\varphi)^{2}} - \frac{1}{3(1 + \cos\varphi)^{2}} \right\rbrack d\varphi \\
 = \frac{1}{3}\int_{0}^{\frac{\pi}{2}}\frac{1}{4}\sec^{4}\frac{\varphi}{2}d\varphi = \frac{1}{6}\int_{0}^{\frac{\pi}{2}}\left( 1 + \tan^{2}\frac{\varphi}{2} \right)d\tan\frac{\varphi}{2} = \frac{2}{9}
\end{matrix}$$

五、解（1）设时刻 $t$ 容器内的含盐量为 $m(t)$ ，由于盐水溶液的体积没有发生改变，仍然是 $100\ L$ ，所以此时容器内盐水的浓度为 $\frac{m}{100}\ g/L$ 。经时间间隔 $\lbrack t,t + dt\rbrack$ ，容器内盐量的改变量为

$$dm = 5 \times 10 \cdot dt - 5 \cdot \frac{m}{100} \cdot dt$$

这是一个可分离变量的微分方程，分离变量积分，得

$$\ln(m - 1000) = - \frac{t}{20} + \ln C,\text{即}m = 1000 + Ce^{- \frac{t}{20}}$$

代入初始条件 $m(0) = 100$ ，得 C=-900，所以在时刻 t 容器内的含盐量为

$$m(20) = 1000 - 900e^{- 1} \approx 668.9g.$$

（2）解不等式 $1000 - 900e^{- \frac{t}{20}} > 800$ ，得 $t > - 20\ln\frac{1000 - 800}{900} \approx 30.1(min)$ ，可知经过约30分6秒后容器内盐水含盐量超过 $800g$

六、解（1）用数学归纳法. 当 $n = 1$ 时，由定义有 $f_{1}(x) = \int_{0}^{x}f_{0}(t)\, dt$ ，欲证等式成立，设 $n = k$ 时成立，则当 $n = k + 1$ 时，

$$\begin{aligned}
 & f_{k + 1}(x) = \int_{0}^{x}f_{k}(t)dt = \int_{0}^{x}dt\int_{0}^{t}\frac{1}{(k - 1)!}f(s)(t - s)^{k - 1}ds \\
 & \quad\frac{\text{交换次序}}{\text{交换次序}}\frac{1}{(k - 1)!}\int_{0}^{x}ds\int_{s}^{x}f(s)(t - s)^{k - 1}dt \\
 & \quad = \frac{1}{(k - 1)!}\int_{0}^{x}f(s) \cdot \frac{1}{k}(t - s)^{k}|_{t = s}^{t = x}ds = \frac{1}{k!}\int_{0}^{x}f(s)(x - s)^{k}ds
\end{aligned}$$

也成立.

对于固定的 $x \in ( - \infty, + \infty)$ ，函数 $f(s)$ 在闭区间 $\lbrack 0,x\rbrack$ 上连续，（若 $x < 0$ ，则区间应写成 $\lbrack x,0\rbrack$ ），当 $\exists M > 0$ ，使 $|f(s)| \leq M$ 。 $\forall s \in \lbrack 0,x\rbrack$ ，从而

$$\left| f_{n}(x) \right| \leq \frac{M}{(n - 1)!}\left| \int_{0}^{x}(x - t)^{n - 1}dt \right| = \frac{M}{n!}\left| \lbrack - (x - t)^{n}\rbrack \right|_{0}^{x}| = \frac{M}{n!}|x|^{n}$$

再由比值判别法，

$$\lim_{n \rightarrow \infty}\frac{\frac{M}{(n + 1)!}|x|^{n + 1}}{\frac{M}{n!}|x|^{n}} = \lim_{n \rightarrow \infty}\frac{|x|}{n + 1} = 0$$

所以级数 $\sum_{n = 0}^{\infty}|f_{n}(x)|$ 收敛，从而 $\sum_{n = 0}^{\infty}f_{n}(x)$ 绝对收敛.

七、解 因为 $\sum_{j = 1}^{2}a_{ij} = 1\ (i = 1,2)$ ，可设 $A = \begin{pmatrix}
a & 1 - a \\
b & 1 - b
\end{pmatrix}(0 < a,b < 1)$ ，又

$$\begin{pmatrix}
a & 1 - a \\
b & 1 - b
\end{pmatrix}\binom{1}{1} = \binom{1}{1}$$

所以 $\lambda_{1} = 1$ 是 A 的特征值，对应特征向量为 $\begin{pmatrix}
1 \\
1
\end{pmatrix}$ .

设 A 的另一个特征值为 $\lambda_{2}$ ，则有 $\lambda_{1} + \lambda_{2} = a + (1 - b)$ ， $\lambda_{2} = a - b$ ，其对应的特征向量为 $\begin{pmatrix}
a - 1 \\
b
\end{pmatrix}$ ， 所以有 $A^{n}\begin{pmatrix}
1 \\
1
\end{pmatrix} = \begin{pmatrix}
1 \\
1
\end{pmatrix},\quad A^{n}\begin{pmatrix}
a - 1 \\
b
\end{pmatrix} = (a - b)^{n}\begin{pmatrix}
a - 1 \\
b
\end{pmatrix}$ ，即

$$\mathbf{A}^{n}\begin{pmatrix}
1 & a - 1 \\
1 & b
\end{pmatrix} = \begin{pmatrix}
1 & (a - b)^{n}(a - 1) \\
1 & (a - b)^{n}b
\end{pmatrix}$$

所以

$$\mathbf{A}^{n} = \begin{pmatrix}
1 & (a - b)^{n}(a - 1) \\
1 & (a - b)^{n}b
\end{pmatrix}\begin{pmatrix}
1 & a - 1 \\
1 & b
\end{pmatrix}^{- 1}$$

由于 $0 < a,b < 1$ ，所以 $- 1 < a - b < 1$ ，从而有 $\lim_{n \rightarrow \infty}(a - b)^{n} = 0$ ，因此有

$$\lim_{m \rightarrow \infty}A^{n} = \lim_{m \rightarrow \infty}\begin{pmatrix}
1 & (a - b)^{n}(a - 1) \\
1 & (a - b)^{n}b
\end{pmatrix}\begin{pmatrix}
1 & a - 1 \\
1 & b
\end{pmatrix}^{- 1} = \begin{pmatrix}
1 & 0 \\
1 & 0
\end{pmatrix}\begin{pmatrix}
1 & a - 1 \\
1 & b
\end{pmatrix}^{- 1} = \frac{1}{1 - a + b}\begin{pmatrix}
b & 1 - a \\
b & 1 - a
\end{pmatrix}$$

## 试题四 解答

一、解 1. 因为 $\lim_{t \rightarrow x}\frac{t\sin(x - t)}{x - t} = x$ ，则所给等式化为

$$\int_{0}^{x^{2}(1 + x)}f(t)dt = x$$

两边求导得

$$f\lbrack x^{2}(1 + x)\rbrack(2x + 3x^{2}) = 1$$

令 x=2 得 $f(12) \cdot 16 = 1$ ，所以 $f(12) = \frac{1}{16}$ .

2.  由 $f(x) = f(x + 4)$ 知 $f(x)$ 是周期函数，周期 $T = 4$ . 所以 $f(19) = f( - 1)$ .