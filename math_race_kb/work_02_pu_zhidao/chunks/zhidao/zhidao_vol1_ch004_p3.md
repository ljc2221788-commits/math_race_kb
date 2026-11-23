chars=11641 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 曲线积分与曲面积分 第3讲 | part=3/6
$$\begin{matrix}
I = \frac{1}{2}\iint_{D}^{}(f_{xx}^{''} + f_{yy}^{''})dxdy - \frac{1}{2}\iint_{D}^{}(x^{2} + y^{2})(f_{xx}^{''} + f_{yy}^{''})dxdy \\
 = \frac{1}{2}\iint_{D}^{}(1 - x^{2} - y^{2})e^{- (x^{2} + y^{2})}dxdy = \frac{1}{2}\int_{0}^{2\pi}d\theta\int_{0}^{1}(1 - \rho^{2})e^{- \rho^{2}}\rho d\rho = \frac{\pi}{2e}.
\end{matrix}$$

例3.13 设函数 $u(x,y)$ 在有界闭区域 $D$ 上有二阶连续偏导数，且满足

$$\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D.$$

记 $D$ 的边界为 $\partial D,\partial D$ 的外法线向量为 $\mathbf{n}$ . 若当 $(x,y) \in \partial D$ 时, $u(x,y) = A$ .

(1) 求曲线积分 $\oint_{\partial D}^{}u\frac{\partial u}{\partial n}ds$ 的值；

(2) 证明： $u(x,y) = A,(x,y) \in D.$

证 由流量格林公式知

$$\oint_{\partial D}^{}u\frac{\partial u}{\partial n}ds = \oint_{\partial D}^{}\left\lbrack u\frac{\partial u}{\partial x},u\frac{\partial u}{\partial y} \right\rbrack \cdot n^{0}ds = \iint_{D}^{}\left\lbrack u\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} \right) + \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma.$$

因为 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D$ ，所以，有

$$\oint_{\partial D}^{}u\frac{\partial u}{\partial n}ds = \iint_{D}^{}\left\lbrack \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma.$$

(1) 因为 $u(x,y) = A,(x,y) \in \partial D$ , 则

$$\oint_{\partial D}^{}u\frac{\partial u}{\partial n}ds = A\oint_{\partial D}^{}\frac{\partial u}{\partial n}ds = A\oint_{\partial D}^{}\left\lbrack \frac{\partial u}{\partial x},\frac{\partial u}{\partial y} \right\rbrack \cdot n^{0}ds = A\iint_{D}^{}\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} \right)d\sigma = 0.$$

(2) 由 (1) 知 $\oint_{\partial D}^{}u\frac{\partial u}{\partial n}ds = \iint_{D}^{}\left\lbrack \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma = 0$ ，从而 $\left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} = 0.$

于是， $\frac{\partial u}{\partial x} = 0,\frac{\partial u}{\partial y} = 0.$ 因此， $u(x,y) =$ 常数， $(x,y) \in D.$ 又因为当 $(x,y) \in \partial D$ 时， $u(x,y) = A$ ，由连续性知， $u(x,y) = A,(x,y) \in D.$

例3.14 设曲线 $C:y = \sin x,0 \leq x \leq \pi$ ，证明：

$$\frac{3\sqrt{2}}{8}\pi^{2} \leq \int_{c}^{}xds \leq \frac{\sqrt{2}}{2}\pi^{2}.$$

证 先将对弧长的曲线积分化为定积分： $I = \int_{C}^{}xds = \int_{0}^{\pi}x\sqrt{1 + \cos^{2}x}dx$ ，则由定积分的性质，得

$$I = \frac{\pi}{2}\int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx = \frac{\pi}{2}\int_{0}^{\pi}\sqrt{(\sqrt{2} - \sin x)(\sqrt{2} + \sin x)}dx.$$

利用调和平均值、几何平均值与算术平均值不等式

$$\frac{2}{\frac{1}{a} + \frac{1}{b}} \leq \sqrt{ab} \leq \frac{a + b}{2}$$

得

$$\frac{\sqrt{2}}{2}(1 + \cos^{2}x) \leq \sqrt{(\sqrt{2} - \sin x)(\sqrt{2} + \sin x)} \leq \sqrt{2}.$$

所以，有

$$\frac{3\sqrt{2}}{4}\pi = \int_{0}^{\pi}\frac{\sqrt{2}}{2}(1 + \cos^{2}x)dx \leq \int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx \leq \int_{0}^{\pi}\sqrt{2}dx = \sqrt{2}\pi.$$

因此， $\frac{3\sqrt{2}}{8}\pi^{2} \leq \int_{c}^{}xds \leq \frac{\sqrt{2}}{2}\pi^{2}.$

注 定积分的性质：设 $f(x)$ 在闭区间 $\lbrack 0,1\rbrack$ 上连续，则

$$\int_{0}^{\frac{\pi}{2}}f(\sin x)dx = \int_{0}^{\frac{\pi}{2}}f(\cos x)dx;$$

$$\int_{0}^{\pi}xf(\sin x)dx = \frac{\pi}{2}\int_{0}^{\pi}f(\sin x)dx.$$

例3.15 已知点 $A(1,0,0)$ 与点 $B(1,1,1),\Sigma$ 是由直线 $AB$ 绕 $Oz$ 轴旋转一周而成的旋转曲面介于平面 $z = 0$ 与 $z = 1$ 之间部分的外侧，函数 $f(u)$ 在$( - \infty, + \infty)$ 内具有连续导数,计算曲面积分

$$I = \iint_{\Sigma}^{}\lbrack xf(xy) - 2x\rbrack dydz + \lbrack y^{2} - yf(xy)\rbrack dzdx + (z + 1)^{2}dxdy.$$

解 直线 $AB$ 的方程为 $\frac{x - 1}{0} = \frac{y}{1} = \frac{z}{1}$ , 直线 $AB:\left\{ \begin{matrix}
x = 1, \\
y = z
\end{matrix} \right.\$ 绕 $z$ 轴旋转而成的旋转曲面 $\Sigma$ 的方程为 $x^{2} + y^{2} = 1 + z^{2}$ , 即 $x^{2} + y^{2} - z^{2} = 1$ , 其图形如图3.1所示.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId48.jpg){width="6.0in" height="6.69124343832021in"}

记 $P = xf(xy) - 2x,Q = y^{2} - yf(xy),R = (z + 1)^{2}$ ，则

图3.1

$$\begin{matrix}
\frac{\partial P}{\partial x} = f(xy) + xyf'(xy) - 2,\quad\frac{\partial Q}{\partial y} = 2y - f(xy) - xyf'(xy), \\
\frac{\partial R}{\partial z} = 2(z + 1),
\end{matrix}$$

于是 $\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} = 2y + 2z.$

补面 $\Sigma_{1}:z = 0(x^{2} + y^{2} \leq 1)$ , 下侧; $\Sigma_{2}:z = 1(x^{2} + y^{2} \leq 2)$ , 上侧. 由高斯公式知

$$\begin{aligned}
I_{0} & = \iint_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{}Pdydz + Qdzdx + Rdxdy = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV \\
 & = \iiint_{\Omega}^{}(2y + 2z)dV,
\end{aligned}$$

由对称性知， $\iiint_{\Omega}^{}ydV = 0$ ，利用截面法得

$$\iiint_{\Omega}^{}zdV = \int_{0}^{1}zdz\iint_{D_{z}:x^{2} + y^{2} \leq 1 + z^{2}}^{}d\sigma = \pi\int_{0}^{1}(z + z^{3})dz = \frac{3}{4}\pi,$$

故 $I_{0} = \iint_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{} = \frac{3}{2}\pi.$

又

$$I_{1} = \iint_{\Sigma_{1}}^{}Pdydz + Qdzdx + Rdxdy = \iint_{\Sigma_{1}}^{}dxdy = - \iint_{D}^{}dxdy = - \pi,$$

$$I_{2} = \iint_{\Sigma_{2}}^{}Pdydz + Qdzdx + Rdxdy = \iint_{\Sigma_{2}}^{}4dxdy = \iint_{D}^{}4dxdy = 8\pi,$$

所以， $I = I_{0} - I_{1} - I_{2} = \frac{3}{2}\pi - ( - \pi) - 8\pi = - \frac{11}{3}\pi.$

例3.16 设曲面 $\Sigma$ 为球面 $x^{2} + y^{2} + z^{2} = a^{2}$ , $M_{0}(x_{0},y_{0},z_{0})$ 是空间中任意一点, 计算曲面积分 $\iint_{\Sigma}^{}\frac{dS}{\rho}$ , 其中, $\rho = \sqrt{(x - x_{0})^{2} + (y - y_{0})^{2} + (z - z_{0})^{2}}$ .

解 当 $M_{0} = (0,0,0)$ 时， $\rho = a,I = \frac{1}{a}\iint_{\Sigma}^{}dS = 4\pi a.$

当 $M_{0} \neq (0,0,0)$ 时，令 $r_{0} = \sqrt{x_{0}^{2} + y_{0}^{2} + z_{0}^{2}}$ ， $\varphi$ 为 $OP$ 与 $OM_{0}$ 的夹角，其中 $P(x,y,z)$ 为球面上的一点，则由余弦定理知 $\rho = \sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}$ . 由对称性，不妨设 $M_{0}$ 在 $Oz$ 轴正向上，则在球面坐标下： $x = a\cos\theta\sin\varphi,y = a\sin\theta\sin\varphi,z = a\cos\varphi$ ，且

$$dS = a^{2}\sin\varphi d\varphi d\theta,\quad 0 \leq \theta \leq 2\pi,\quad 0 \leq \varphi \leq \pi.$$

于是

$$\begin{matrix}
I = \iint_{\Sigma}^{}\frac{dS}{\rho} = \iint_{D}^{}\frac{a^{2}\sin\varphi d\varphi d\theta}{\sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}} = a^{2}\int_{0}^{2\pi}d\theta\int_{0}^{\pi}\frac{\sin\varphi}{\sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}}d\varphi \\
 = 2\pi a^{2}\int_{0}^{\pi}\frac{\sin\varphi}{\sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}}d\varphi = \frac{2\pi a^{2}}{r_{0}}\left. \ \sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}} \right|_{0}^{\pi}. \\
 = 2\pi a^{2}\int_{0}^{\pi}\frac{\sin\varphi}{\sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}}d\varphi = \frac{2\pi a}{r_{0}}\left. \ \sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}} \right|_{0}^{\pi}. \\
 = \frac{2\pi a}{r_{0}}(a + r_{0} - |a - r_{0}|) = \left\{ \begin{matrix}
4\pi a, & r_{0} \leq a, \\
\frac{4\pi a^{2}}{r_{0}}, & r_{0} > a.
\end{matrix} \right.\ 
\end{matrix}$$

## 数列与级数

大学数学竞赛指导

第4讲

例4.1 计算 $\lim_{n \rightarrow \infty}\left( \frac{1}{n + 1} + \frac{1}{n + 3} + \ldots + \frac{1}{n + (2n + 1)} \right).$

## 解 方法1

$$\begin{aligned}
\text{原式} & = \frac{1}{2}\lim_{n \rightarrow \infty}\frac{2}{n}\left( \frac{1}{1 + \frac{1}{n}} + \frac{1}{1 + \frac{3}{n}} + \ldots + \frac{1}{1 + \frac{2n - 1}{n}} \right) \\
 & \quad + \frac{1}{2}\lim_{n \rightarrow \infty}\frac{2}{n}\frac{1}{1 + \frac{2n + 1}{n}} \\
 & = \frac{1}{2}\int_{0}^{2}\frac{1}{1 + x}dx + 0 = \frac{1}{2}\ln 3.
\end{aligned}$$

注（1）将区间 $\lbrack 0,2\rbrack$ 分成 $n$ 等份，得 $n$ 个小区间 $\left\lbrack 0,\frac{2}{n} \right\rbrack$ ， $\left\lbrack \frac{2}{n},\frac{4}{n} \right\rbrack,\ldots,\left\lbrack \frac{2n - 2}{n},\frac{2n}{n} \right\rbrack$ ，依次取每个小区间的中点 $\frac{1}{n}$ ， $\frac{3}{n},\ldots,\frac{2n - 1}{n}$ ，作函数 $f(x) = \frac{1}{1 + x}$ 的积分和，得

$$\int_{0}^{2}\frac{1}{1 + x}dx = \lim_{n \rightarrow \infty}\frac{2}{n}\sum_{k = 1}^{n}\frac{1}{1 + \frac{2k - 1}{n}}.$$

这相当于定积分的中点和形式.

(2) 用定积分求特殊和式的极限常用左和与右和形式. 设函数 $f(x)$ 在区间 $\lbrack a,b\rbrack$ 上可积, 则对应的左和与右和极限分别为

$$\int_{a}^{b}f(x)dx = \lim_{n \rightarrow \infty}\frac{b - a}{n}\sum_{k = 1}^{n}f\left( a + (k - 1)\frac{b - a}{n} \right),$$

$$\int_{a}^{b}f(x)dx = \lim_{n \rightarrow \infty}\frac{b - a}{n}\sum_{k = 1}^{n}f\left( a + k\frac{b - a}{n} \right).$$

例如，

$$\begin{matrix}
\lim_{n \rightarrow \infty}\left( \frac{1}{n + 2} + \frac{1}{n + 4} + \ldots + \frac{1}{n + 2n} \right) \\
 = \frac{1}{2}\lim_{n \rightarrow \infty}\frac{2}{n}\left\lbrack \frac{1}{1 + \frac{2}{n}} + \frac{1}{1 + \frac{4}{n}} + \ldots + \frac{1}{1 + \frac{2n}{n}} \right\rbrack \\
 = \frac{1}{2}\int_{0}^{2}\frac{1}{1 + x}dx = \frac{1}{2}\ln 3.
\end{matrix}$$

(3) 用定积分求特殊和式的极限要注意积分区间与被积函数的选取，例如

$$\begin{matrix}
\lim_{n \rightarrow \infty}\left( \frac{1}{n + 2} + \frac{1}{n + 4} + \ldots + \frac{1}{n + 2n} \right) \\
 = \lim_{n \rightarrow \infty}\frac{1}{n}\left\lbrack \frac{1}{1 + 2\frac{1}{n}} + \frac{1}{1 + 2\frac{2}{n}} + \ldots + \frac{1}{1 + 2\frac{n}{n}} \right\rbrack,
\end{matrix}$$

右端可以视为函数 $f(x) = \frac{1}{1 + 2x}$ 在区间\[0,1\]上的右和极限，所以其值等于

$$\int_{0}^{1}\frac{1}{1 + 2x}dx = \frac{1}{2}\ln 3.$$

方法2 记 $I_{n} = \frac{1}{n + 1} + \frac{1}{n + 3} + \ldots + \frac{1}{n + (2n + 1)}$ ，则

$$I_{n} \leq \frac{1}{n} + \left( \frac{1}{n + 2} + \ldots + \frac{1}{n + 2n} \right) \rightarrow \frac{1}{2}\int_{0}^{2}\frac{1}{1 + x}dx = \frac{1}{2}\ln 3,$$

$$I_{n} \geq \left( \frac{1}{n + 2} + \ldots + \frac{1}{n + 2n} \right) + \frac{1}{n + 2n + 2} \rightarrow \frac{1}{2}\int_{0}^{2}\frac{1}{1 + x}dx\frac{1}{2}\ln 3.$$

由夹逼定理知， $\lim_{n \rightarrow \infty}I_{n} = \frac{1}{2}\ln 3.$

## 方法3 因为

$$I_{n} = \frac{1}{n + 1} + \frac{1}{n + 3} + \ldots + \frac{1}{n + (2n + 1)} = \sum_{k = 0}^{n}\frac{1}{n + 2k + 1},$$

而 $\frac{1}{n + x}$ 在 $( - 1, + \infty)$ 内单调减少，所以

$$\frac{1}{2}\int_{2k + 1}^{2k + 3}\frac{1}{n + x}dx \leq \frac{1}{n + 2k + 1} \leq \frac{1}{2}\int_{2k + 1}^{2k + 1}\frac{1}{n + x}dx.$$

于是，

$$\frac{1}{2}\sum_{k = 0}^{n}{\int_{2k + 1}^{2k + 2}\frac{1}{n + x}}dx \leq \sum_{k = 0}^{n}\frac{1}{n + 2k + 1} \leq \frac{1}{2}\sum_{k = 0}^{n}{\int_{2k - 1}^{2k + 1}\frac{1}{n + x}}dx,$$

$$\text{上式左端} = \frac{1}{2}\int_{1}^{2n + 2}\frac{1}{n + x}dx = \frac{1}{2}\ln\frac{3n + 2}{n + 1} \rightarrow \frac{1}{2}\ln 3,\quad n \rightarrow \infty,$$

上式右端 $= \frac{1}{2}\int_{- 1}^{2n + 1}\frac{1}{n + x}dx = \frac{1}{2}\ln\frac{3n + 1}{n - 1} \rightarrow \frac{1}{2}\ln 3,\quad n \rightarrow \infty,$ 由夹逼定理知， $\lim_{n \rightarrow \infty}I_{n} = \frac{1}{2}\ln 3.$

方法 4 因为 $1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} - \ln n = C + o(1)$ ，其中 C 为欧拉常数，所以，

$$\begin{matrix}
\frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{n + (2n + 1)} = \ln\frac{3n + 1}{n} + o(1). \\
I_{n} \leq \frac{1}{2}\left( \frac{1}{n} + \frac{1}{n + 1} + \ldots + \frac{1}{n + 2n} + \frac{1}{n + (2n + 1)} \right) = \frac{1}{2}\ln\frac{3n + 1}{n - 1} + o(1), \\
I_{n} \geq \frac{1}{2}\left( \frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{n + (2n + 1)} + \frac{1}{n + (2n + 2)} \right) \\
 = \frac{1}{2}\ln\frac{3n + 2}{n} + o(1),
\end{matrix}$$

由夹逼定理知， $\lim_{n \rightarrow \infty}I_{n} = \frac{1}{2}\ln 3.$

注 除了用定积分解决这种和式极限外,其他常见办法包括构造有限的不等式并使用夹逼定理或者使用欧拉常数公式:

$$1 + \frac{1}{2} + \frac{1}{3} + \ldots + \frac{1}{n} - \ln n = C + o(1),$$

其中 $o(1)$ 为当 $n \rightarrow \infty$ 时的无穷小量，C 为欧拉常数.

例 4.2 (1) 设 $y_{n} = x_{n - 1} + 2x_{n}(n = 2,3,\cdots)$ ，试证：当数列 $\{ y_{n}\}$ 收敛时， $\{ x_{n}\}$ 也收敛.

(2) 设 $y_{n} = x_{n - 1} + x_{n}(n = 2,3,\cdots)$ ，问当数列 $\{ y_{n}\}$ 收敛时， $\{ x_{n}\}$ 是否也收敛？为什么？

证 方法 1 （1）依题意，不妨设 $\lim y_{n} = 3a$ ，则

$\forall\varepsilon > 0,\exists N \in \mathbb{N}$ , 当 $n \geq N$ 时, 恒有 $|y_{n} - 3a| < \varepsilon$ , 即