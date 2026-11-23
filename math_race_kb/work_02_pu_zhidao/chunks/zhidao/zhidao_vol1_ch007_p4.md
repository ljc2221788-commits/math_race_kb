chars=11246 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 数学分析 | part=4/6
$$\begin{aligned}
 & w = \lbrack(\lambda x)',(\lambda y)', - \lambda'\rbrack|_{t = t_{0}} = \lambda'\lbrack x,y, - 1\rbrack|_{t = t_{0}} + \lambda\lbrack x',y',0\rbrack|_{t = t_{0}} \\
 & \quad = \lambda'(t_{0})u + \lambda(t_{0})v = - \frac{4(xx' + yy')}{(x^{2} + y^{2} + 1)^{2}}|_{t = t_{0}}u + \lambda(t_{0})v \\
 & \quad = - \lambda^{2}(t_{0})(u \cdot v)u + \lambda(t_{0})v,
\end{aligned}$$

其中

$$\lambda = \frac{2}{x^{2} + y^{2} + 1}.$$

再由

$$\mathbf{u} \cdot \mathbf{u} = \frac{2}{\lambda(t_{0})}$$

知

$$\begin{aligned}
\frac{1}{\lambda(t_{0})}w & = - \lambda(t_{0})(\mathbf{u} \cdot \mathbf{v})\mathbf{u} + \mathbf{v} = - \lambda(t_{0})(\mathbf{u} \cdot \mathbf{u})(\mathbf{u}_{0} \cdot \mathbf{v})\mathbf{u}_{0} + \mathbf{v} \\
 & = - 2(\mathbf{u}_{0} \cdot \mathbf{v})\mathbf{u}_{0} + \mathbf{v}.
\end{aligned}$$

这就是 $\mathbf{v}$ 关于以 $\mathbf{u}$ 为法向量的平面之镜像，其中 $u_{0} = \frac{\mathbf{u}}{|\mathbf{u}|}$ . 因此

$$\begin{aligned}
 & \frac{w_{1}}{\lambda(t_{0})} \cdot \frac{w_{2}}{\lambda(t_{0})} = \lbrack - 2(u_{0} \cdot v_{1})u_{0} + v_{1}\rbrack\lbrack - 2(u_{0} \cdot v_{2})u_{0} + v_{2}\rbrack \\
 & \quad\quad = 4(u_{0} \cdot v_{1})(u_{0} \cdot v_{2}) + v_{1} \cdot v_{2} - 2(u_{0} \cdot v_{1})(u_{0} \cdot v_{2}) \\
 & \quad\quad - 2(u_{0} \cdot v_{1})(u_{0} \cdot v_{2}) = v_{1} \cdot v_{2}.
\end{aligned}$$

特别地， $\frac{w}{\lambda(t_{0})} \cdot \frac{w}{\lambda(t_{0})} = v \cdot v$ ，故 $\varphi$ 是保角映射.

例 8.4 设 U 是 $R^{n + 1}$ 中的开集, $f_{i}(i = 1,2,\cdots,n)$ 是 U 中的无限次可微函数. 记

$$\mathbf{M} = \begin{bmatrix}
\frac{\partial f_{1}}{\partial x_{1}} & \frac{\partial f_{1}}{\partial x_{2}} & \ldots & \frac{\partial f_{1}}{\partial x_{n + 1}} \\
\frac{\partial f_{2}}{\partial x_{1}} & \frac{\partial f_{2}}{\partial x_{2}} & \ldots & \frac{\partial f_{2}}{\partial x_{n + 1}} \\
 \vdots & \vdots & & \vdots \\
\frac{\partial f_{n}}{\partial x_{1}} & \frac{\partial f_{n}}{\partial x_{2}} & \ldots & \frac{\partial f_{n}}{\partial x_{n + 1}}
\end{bmatrix},$$

$M_{j}$ 是从 $\mathbf{M}$ 中去掉第 $j$ 列后得到的方阵. 证明：

$$\sum_{j = 1}^{n + 1}( - 1)^{j}\frac{\partial}{\partial x_{j}}det\mathbf{M}_{j} = 0.$$

证 记 $M_{j,k}$ 是从 $\mathbf{M}$ 中去掉第 $j$ 列后并对其第 $k$ 列上的元素求偏导 $\frac{\partial}{\partial x_{j}}$ 得到的方阵， $M_{jk}^{l}$ 是从 $\mathbf{M}$ 中去掉第 $j,k$ 列及第 $l$ 行后得到的方阵。由行列式的性质可知

$$\begin{matrix}
\sum_{j = 1}^{n + 1}( - 1)^{j}\frac{\partial}{\partial x_{j}}\det\mathbf{M}_{j} \\
 = \sum_{j = 1}^{n + 1}( - 1)^{j}\sum_{k \in \{ 1,2,\ldots,n + 1\} \smallsetminus \{ j\}}^{}\det\mathbf{M}_{j,k} \\
 = \sum_{j = 1}^{n + 1}( - 1)^{j}\sum_{l = 1}^{n}\left\lbrack \sum_{k < j}^{}( - 1)^{k + l}\frac{\partial^{2}f_{l}}{\partial x_{k}\partial x_{j}}\det\mathbf{M}_{jk}^{l} + \sum_{k > j}^{}( - 1)^{k + l - 1}\frac{\partial^{2}f_{l}}{\partial x_{k}\partial x_{j}}\det\mathbf{M}_{jk}^{l} \right\rbrack \\
 = \sum_{k = 1}^{n + 1}( - 1)^{k}\sum_{l = 1}^{n}\left\lbrack \sum_{j < k}^{}( - 1)^{j + l}\frac{\partial^{2}f_{l}}{\partial x_{j}\partial x_{k}}\det\mathbf{M}_{kj}^{l} + \sum_{j > k}^{}( - 1)^{j + l - 1}\frac{\partial^{2}f_{l}}{\partial x_{j}\partial x_{k}}\det\mathbf{M}_{kj}^{l} \right\rbrack \\
 = - \sum_{j = 1}^{n + 1}( - 1)^{j}\sum_{l = 1}^{n}\left\lbrack \sum_{k < j}^{}( - 1)^{k + l}\frac{\partial^{2}f_{l}}{\partial x_{k}\partial x_{j}}\det\mathbf{M}_{jk} + \sum_{k > j}^{}( - 1)^{k + l - 1}\frac{\partial^{2}f_{l}}{\partial x_{k}\partial x_{j}}\det\mathbf{M}_{jk}^{l} \right\rbrack,
\end{matrix}$$

故 $\sum_{j = 1}^{n + 1}( - 1)^{j}\frac{\partial}{\partial x_{j}}det\mathbf{M}_{j} = 0.$

例8.5 证明： $\frac{1}{\sin^{2}x} - \frac{1}{x^{2}} < 1 - \frac{4}{\pi^{2}}\left( 0 < x < \frac{\pi}{2} \right).$

证 由柯西中值定理知

$$\begin{aligned}
\frac{\frac{1}{x^{2}} - \frac{4}{\pi^{2}}}{\frac{1}{\sin^{2}x} - 1} & = \frac{- 2\frac{1}{y^{3}}}{- 2\frac{\cos y}{\sin^{3}y}} = \frac{\tan y\sin^{2}y}{y^{3}} = \frac{\tan^{2}z + 2\sin^{2}z}{3z^{2}} \\
 & = \frac{\tan w\sec^{2}w + \sin 2w}{3w} = \frac{\tan w + \tan^{3}w + \sin 2w}{3w} \\
 & = \frac{\sec^{2}u + 3\tan^{2}u\sec^{2}u + 2\cos 2u}{3}
\end{aligned}$$

$$= \frac{1}{3}\tan^{2}u(1 + 3\sec^{2}u - 4\cos^{2}u) + 1 > 1,$$

其中， $0 < u < w < z < y < x < \frac{\pi}{2}$

例8.6 设 $P(t) = (x(t),y(t),z(t))(t \in \mathbb{R})$ 是一光滑的空间曲线. 证明：

$$\frac{(P' \times P^{''}) \cdot P^{'''}}{|P' \times P^{''}|^{2}}$$

在参数变换下保持不变.

证 设 $t = t(s)$ 是一参数变换. 记 $\frac{dP}{dt} = \dot{P},\frac{dP}{ds} = P',\frac{ds}{dt} = \dot{s}$ , 其他阶数的导数记号以此类推. 那么

$$\dot{P} = \dot{s}P',\quad\ddot{P} = \ddot{s}P' + {\dot{s}}^{2}P^{''},\quad\dot{P} \times \ddot{P} = {\dot{s}}^{3}P' \times P^{''}.$$

注意到 $\dot{P} \times \ddot{P} = (\dot{P} \times \ddot{P})^{\cdot} = 3{\dot{s}}^{2}\ddot{s}P' \times P^{''} + {\dot{s}}^{4}P' \times P^{'''}$ , 因而

$$\begin{aligned}
(\dot{P} \times \ddot{P}) \cdot \dddot{P} & = - (\dot{P} \times \dddot{P}) \cdot \ddot{P} \\
 & = - (3{\dot{s}}^{2}\ddot{s}P' \times P^{''} + {\dot{s}}^{4}P' \times P^{'''}) \cdot (\ddot{s}P' + {\dot{s}}^{2}P^{''}) \\
 & = - {\dot{s}}^{6}(P' \times P^{'''}) \cdot P^{''} = {\dot{s}}^{6}(P' \times P^{''}) \cdot P^{'''}.
\end{aligned}$$

故 $\frac{(\dot{P} \times \ddot{P}) \cdot \ddot{P}}{|\dot{P} \times \ddot{P}|^{2}} = \frac{(P' \times P^{''}) \cdot P^{'''}}{|P' \times P^{''}|^{2}}.$

例8.7 设 $f(x)$ 在实轴上有界且可微，满足 $\left| f(x) + f'(x) \right| \leq 1,x \in ( - \infty,\infty)$ . 求证： $|f(x)| \leq 1,\forall x \in ( - \infty, + \infty)$ .

证 令 $F(x) = e^{x}(f(x) - 1)$ ，则 $F'(x) = e^{x}(f(x) + f'(x) - 1) \leq 0$ ，故有 $F(x)$ 在实轴上单调下降， $\forall x_{0} \in ( - \infty, + \infty),f(x_{0}) \leq 1$ . 若不然，设 $f(x_{0}) > 1$ ，令 $\delta = f(x_{0}) - 1 > 0$ ，则由于 $F(x)$ 在实轴上单调下降可得到 $x < x_{0}$ 时 $F(x) = e^{x}(f(x) - 1) \geq e^{x_{0}}\delta$ ，即有 $f(x) - 1 \geq e^{x_{0} - x}\delta$ ，从而有

$$f(x) \geq e^{x_{0} - x}\delta + 1 \geq \delta + 1 \Rightarrow f'(x) \leq - \delta,$$

又 $x \in ( - \infty,x_{0})$ 时， $f(x)$ 单调下降，且 $f(x) \geq 1 + \delta$ ，故有 $\lim_{x \rightarrow - \infty}f(x) = a \geq 1 + \delta$ ，由微分中值定理，存在点列 $x_{n} \in ( - n - 1, - n)$ ，使得 $f'(x_{n}) = f( - n) - f( - n - 1) \rightarrow 0$ ，矛盾。故有

$$f(x) \leq 1,\quad\forall x \in ( - \infty, + \infty).$$

其次，同上述方法我们考虑 $- f(x)$ ，可得到 $- f(x) \leq 1,\forall x \in ( - \infty, + \infty)$ ，于是有 $|f(x)| \leq 1,\forall x \in ( - \infty, + \infty)$ ，证毕。

例8.8 设 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的函数且满足 $f\left( \frac{x_{1} + x_{2}}{2} \right) < \frac{f(x_{1}) + f(x_{2})}{2},\forall x_{1},x_{2} \in \lbrack a,b\rbrack$ , 则称 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的凸函数, 有如下结论:

(1) 若 $f(x)$ 为 $\lbrack a,b\rbrack$ 二阶可微，且 $f''(x) > 0$ ，则 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的凸函数.

(2) 若 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的有界凸函数，则下列结论成立：

① $\forall\lambda \in \lbrack 0,1\rbrack,f(\lambda x_{1} + (1 - \lambda)x_{2}) \leq \lambda f(x_{1}) + (1 - \lambda)f(x_{2}),x_{1},x_{2} \in \lbrack a,b\rbrack$ ;

② $f\left( \frac{x_{1} + x_{2} + \cdots + x_{n}}{n} \right) \leq \frac{f(x_{1}) + f(x_{2}) + \cdots + f(x_{n})}{n};$

③ $\lambda_{i} \in \lbrack 0,1\rbrack,\sum_{i = 1}^{n}\lambda_{i} = 1,x_{i} \in \lbrack a,b\rbrack \Rightarrow f\left( \sum_{i = 1}^{n}\lambda_{i}x_{i} \right) \leq \sum_{i = 1}^{n}\lambda_{i}f(x_{i});$

④ $f(x)$ 为 $(a,b)$ 上的连续函数.

证 (1) 由于 $\forall x,x_{0} \in \lbrack a,b\rbrack$ , 有

$$\begin{aligned}
f(x) & = f(x_{0}) + f'(x_{0})(x - x_{0}) + \frac{1}{2}f^{''}(\xi(x))(x - x_{0})^{2} \\
 & > f(x_{0}) + f'(x_{0})(x - x_{0}),
\end{aligned}$$

在上式中分别取 $x = x_{1},x = x_{2},x_{0} = \frac{x_{1} + x_{2}}{2}$ ，得到

$$f(x_{1}) > f\left( \frac{x_{2} + x_{1}}{2} \right) + f'\left( \frac{x_{2} + x_{1}}{2} \right)\left( x_{1} - \frac{x_{2} + x_{1}}{2} \right),$$

$$f(x_{2}) > f\left( \frac{x_{2} + x_{1}}{2} \right) + f'\left( \frac{x_{2} + x_{1}}{2} \right)\left( x_{2} - \frac{x_{2} + x_{1}}{2} \right),$$

上两式相加即(1)的证明.

(2) 先证② $n = 2^{2}$ 时，

$$\begin{aligned}
f\left( \frac{x_{1} + x_{2} + x_{3} + x_{4}}{2^{2}} \right) & \leq \frac{1}{2}f\left( \frac{x_{1} + x_{2}}{2} \right) + \frac{1}{2}f\left( \frac{x_{3} + x_{4}}{2} \right) \\
 & \leq \frac{1}{2^{2}}(f(x_{1}) + f(x_{2}) + f(x_{3}) + f(x_{4})),
\end{aligned}$$

以此类推, $n = 2^{k}$ 时命题成立.对于一般的n,取m使得 $2^{m} > n$ ,令

$$x_{i} = \frac{x_{1} + x_{2} + \cdots + x_{n}}{n} = x_{0},\quad i = n + 1,n + 2,\ldots,m,$$

$$\begin{aligned}
f\left( \frac{x_{1} + x_{2} + \cdots + x_{n} + \cdots + x_{2^{m}}}{2^{m}} \right) & = f\left( \frac{nx_{0} + (2^{m} - n)x_{0}}{2^{m}} \right) \\
 & \leq \frac{\sum_{i = 1}^{n}f(x_{i}) + (2^{m} - n)f(x_{0})}{2^{m}},
\end{aligned}$$

即 $2^{m}f(x_{0}) \leq \sum_{i = 1}^{n}f(x_{i}) + (2^{m} - n)f(x_{0})$ ，故命题得证.

再证④ $\forall x \in (a,b)$ ，设 G 为 $|f(x)|$ 的上界，取绝对值充分小的 $\delta,m < n$ ，使得 $x_{1} = x_{2} = \cdots = x_{m} = x + n\delta,x_{m + 1} = \cdots = x_{n} = x$ ，由②知

$$f\left( \frac{x_{1} + x_{2} + \cdots\cdots + x_{n}}{n} \right) \leq \frac{f(x_{1}) + f(x_{2}) + \cdots\cdots + f(x_{n})}{n},$$

$$f\left( \frac{mx + nm\delta + (n - m)x}{n} \right) = f(x + m\delta) \leq \frac{mf(x + n\delta) + (n - m)f(x)}{n},$$

即有 $\frac{f(x + n\delta) - f(x)}{n} \geq \frac{f(x + m\delta) - f(x)}{m}$ , 用 $- \delta$ 代替 $\delta$ , 同时由于

$$f\left( \frac{x + m\delta}{2} + \frac{x - m\delta}{2} \right) \leq \frac{1}{2}(f(x + m\delta) + f(x - m\delta)),$$

知有

$$\begin{aligned}
\frac{f(x + n\delta) - f(x)}{n} & \geq \frac{f(x + m\delta) - f(x)}{m} \geq \frac{f(x) - f(x - m\delta)}{m} \\
 & \geq \frac{f(x) - f(x - n\delta)}{n}.
\end{aligned}$$

取 $m = 1$ 有

$$\frac{G - f(x)}{n} \geq f(x + \delta) - f(x) \geq \frac{f(x) - G}{n},$$

令 $\delta \rightarrow 0$ ，则 $n \rightarrow \infty$ ，故有 $f(x + \delta) - f(x) \rightarrow 0$ ，从而证明了 $f(x)$ 的连续性.

对于①和③的证明，由②和④的结论是很容易的，这里略去.

例8.9 设函数 $u(x,y,z)$ 在闭区域 $x^{2} + y^{2} + z^{2} \leq 1$ 上连续，在开区域 $x^{2} + y^{2} + z^{2} < 1$ 中可微，且满足拉普拉斯方程

$$\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} + \frac{\partial^{2}u}{\partial z^{2}} = 0,\quad x^{2} + y^{2} + z^{2} < 1.$$

若 $(x_{0},y_{0},z_{0})$ 为开区域 $x^{2} + y^{2} + z^{2} < 1$ 中的一点，则

$$u(x_{0},y_{0},z_{0}) = \frac{1}{4\pi r^{2}}\iint_{\Gamma_{r}}^{}u(x,y,z)dS,$$

其中， $\Gamma_{r}$ 为开区域 $x^{2} + y^{2} + z^{2} < 1$ 中以 $(x_{0},y_{0},z_{0})$ 为中心、 $r$ 为半径的球面.

证 记 $f(r) = \iint_{\Gamma_{r}}^{}u(x,y,z)dS.$ 由第一型曲面积分与第二型曲面积分的关系及第二型曲面积分关于球坐标

$x = \cos\theta\sin\varphi,y = \sin\theta\sin\varphi,z = \cos\varphi,0 \leq \theta \leq 2\pi,0 \leq \varphi \leq \pi$ 的参数变换可知，

$$\begin{aligned}
f(r) & = \iint_{\Gamma_{r}}^{}u\left( \frac{x - x_{0}}{r}dydz + \frac{y - y_{0}}{r}dzdx + \frac{z - z_{0}}{r}dxdy \right) \\
 & = \iint_{\Gamma_{r}}^{}u\left( \frac{x - x_{0}}{r}\frac{\partial(y,z)}{\partial(\varphi,\theta)} + \frac{y - y_{0}}{r}\frac{\partial(z,x)}{\partial(\varphi,\theta)} + \frac{z - z_{0}}{r}\frac{\partial(x,y)}{\partial(\varphi,\theta)} \right)d\varphi d\theta \\
 & = \iint_{\Gamma_{r}}^{}ur^{2}\left( \frac{x - x_{0}}{r}\cos\theta\sin^{2}\varphi + \frac{y - y_{0}}{r}\sin\theta\sin^{2}\varphi + \frac{z - z_{0}}{r}\sin\varphi\cos\varphi \right)d\varphi d\theta \\
 & = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}ur^{2}\sin\varphi d\varphi,
\end{aligned}$$

其中，第一个等式中的 $\Gamma_{r}$ 的正方向为球面的外法线方向.那么

$$\begin{matrix}
f'(r) = \int_{0}^{\pi}d\varphi\int_{0}^{2\pi}2ru\sin\varphi d\theta \\
 + \int_{0}^{\pi}d\varphi\int_{0}^{2\pi}r^{2}\sin\varphi\left( \frac{\partial u}{\partial x}\cos\theta\sin\varphi + \frac{\partial u}{\partial y}\sin\theta\sin\varphi + \frac{\partial u}{\partial z}\cos\varphi \right)d\theta.
\end{matrix}$$

注意到