chars=11578 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第5章 多元数量值函数积分学 | part=2/5
分析 积分区域与被积函数均关 $\mathcal{F}\mathbf{x},\mathbf{y}$ 对称，故只需考虑积分区域在y x≥ 内的部分. 为去掉被积函数中的绝对值符号，需用圆 $x^{2} + y^{2} - x - y = 0$ 将积分区域分块.

解 由对称性，所求积分为 $y \geq x$ 内对应区域积分的二倍，利用极坐标，有

$$I = 2\int_{\pi/4}^{5\pi/4}d\varphi\int_{0}^{1}\left| \rho - \sqrt{2}\sin\left( \varphi + \frac{\pi}{4} \right) \right|\rho^{2}d\rho\overset{\varphi = \theta - \pi/4}{=}2\int_{0}^{\pi}d\varphi\int_{0}^{1}|\rho - \sqrt{2}\cos\theta|\rho^{2}d\rho$$

记积分的区域 $D:0 \leq \theta \leq \pi,0 \leq \rho \leq 1$ . 把D 分解为 $D_{1} \cup D_{2}$ ，其中

$$D_{1}:0 \leq \theta \leq \frac{\pi}{2},0 \leq \rho \leq 1,D_{2}:\frac{\pi}{2} \leq \theta \leq \pi,0 \leq \rho \leq 1.$$

圆 $\rho = \sqrt{2}\cos\theta$ 将 $D_{1}$ 分成两块，其中一块为

$$D_{3}:\frac{\pi}{4} \leq \theta \leq \frac{\pi}{2},\sqrt{2}\cos\theta \leq \rho \leq 1.$$

记 $I_{i} = \iint_{D_{i}}^{}\left. \ \rho - \sqrt{2}\cos\theta \right.\ \rho^{2}d\theta d\rho,(i = 1,2,3)$ ，则 $I = 2(I_{1} + I_{2})$

注意到 $\left( \rho - \sqrt{2}\cos\theta \right)\rho^{2}$ 在 $D_{1} \smallsetminus D_{3},D_{2},D_{3}$ 的符号分别为负，正，正，则

$$\begin{matrix}
I_{3} = \int_{\pi/4}^{\pi/2}d\theta\int_{\sqrt{2}\cos\theta}^{1}(\rho - \sqrt{2}\cos\theta)\rho^{2}d\rho = \frac{3\pi}{32} + \frac{1}{4} - \frac{\sqrt{2}}{3} \\
I_{1} = \iint_{D_{1}}^{}(\sqrt{2}\cos\theta - \rho)\rho^{2}d\theta d\rho + 2I_{3} = \frac{\sqrt{2}}{3} - \frac{\pi}{8} + 2I_{3} = \frac{\pi}{16} + \frac{1}{2} - \frac{\sqrt{2}}{3} \\
I_{2} = \iint_{D_{2}}^{}(\rho - \sqrt{2}\cos\theta)\rho^{2}d\theta d\rho = \frac{\pi}{8} + \frac{\sqrt{2}}{3} \\
I = 2(I_{1} + I_{2}) = 1 + \frac{3\pi}{8}
\end{matrix}$$

所以

例9 计算积分 $\iint_{D}^{}{cos}\frac{x - y}{x + y}d\sigma,$ ，其中 $D = \{(x,y)|x + y \leq 1,x \geq 0,y \geq 0\}$

分析 从被积函数表达式可知，无论先对那个变量积分都是困难的，所以可考虑用极坐标或作变换 $u = x - y,\ \nu = x + y$

解 方法1 画出区域D如图5.7(a)所示. 直线 $x + y = 1$ 的极坐标方程为 $\rho = \frac{1}{\cos\varphi + \sin\varphi}$ 如图，则

$$\begin{aligned}
D & = \left\{ (\rho,\varphi) \mid 0 \leq \rho \leq \frac{1}{\cos\varphi + \sin\varphi},0 \leq \varphi \leq \frac{\pi}{2} \right\} \\
\iint_{D}^{}\cos\frac{x - y}{x + y}d\sigma & = \int_{0}^{\frac{\pi}{2}}d\varphi\int_{0}^{\frac{1}{\cos\varphi + \sin\varphi}}\cos\left( \frac{\cos\varphi - \sin\varphi}{\cos\varphi + \sin\varphi} \right)\rho d\rho \\
 & = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\cos\left( \frac{1 - \tan\varphi}{1 + \tan\varphi} \right) \cdot \frac{1}{(\cos\varphi + \sin\varphi)^{2}}d\varphi \\
 & = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\cos\left\lbrack \tan\left( \varphi - \frac{\pi}{4} \right) \right\rbrack\frac{1}{2\cos^{2}\left( \varphi - \frac{\pi}{4} \right)}d\left( \varphi - \frac{\pi}{4} \right) \\
 & = \frac{1}{4}\int_{0}^{\frac{\pi}{2}}\cos\left\lbrack \tan\left( \varphi - \frac{\pi}{4} \right) \right\rbrack d\tan\left( \varphi - \frac{\pi}{4} \right) \\
 & = \frac{1}{4}\sin\left\lbrack \tan\left( \varphi - \frac{\pi}{4} \right) \right\rbrack_{0}^{\frac{\pi}{2}} = \frac{1}{2}\sin 1.
\end{aligned}$$

方法2 令 $u = x - y,\nu = x + y$ ，则 $x = \frac{u + \nu}{2},y = \frac{\nu - u}{2}$ . 在该变换 \$\\operatorname { \\mathrm { \~ \\text F \~ } }\$ ，直线 $x = 0$ $y = 0$ $x + y = 1$

分别变为： $u = - \nu,u = \nu,\nu = 1$ . 如图 5.7(b)所示.

记变换后的区域为 $D'$ 如图，则有 $D':\left\{ \begin{matrix}
 - \nu \leq u \leq \nu \\
0 \leq \nu \leq 1
\end{matrix} \right.\$ 又 $J = \frac{\widehat{\sigma}(x,y)}{\widehat{\sigma}(u,\nu)} = \left| \begin{matrix}
\frac{1}{2} & \frac{1}{2} \\
 - \frac{1}{2} & \frac{1}{2}
\end{matrix} \right| = \frac{1}{2}$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId162.jpg){width="2.5972222222222223in" height="2.5555555555555554in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId165.jpg){width="3.5555555555555554in" height="2.4444444444444446in"}

所以

图 5.7

$$\begin{matrix}
I = \iint_{D'}^{}\cos\frac{u}{v}|J|dudv = \frac{1}{2}\int_{0}^{1}dv\int_{- v}^{v}\cos\frac{u}{v}du \\
 = \frac{1}{2}\int_{0}^{1}2\sin 1 \cdot vdv = \frac{1}{2}\sin 1.
\end{matrix}$$

评注 （1）二重积分的换元公式：

设 $f(x,y)$ 在 $xOy$ 平面上的闭区域D 上连续，变换 $T:x = x(u,\nu),\ y = y(u,\nu)$ 将 $uO_{\nu}$ 平面上的闭区域 $D'$ 变为 $xOy$ 平面上的区域D ，且满足：

$x(u,\nu),y(u,\nu)$ 在 $D'$ 上具有一阶连续偏导数；

● 在 $D'$ 上雅可比行列式 $J(u,\nu) = \frac{\partial(x,y)}{\partial(u,\nu)} \neq 0;$

则有

$$\iint_{D}^{}f(x,y)dxdy = \iint_{D'}^{}f\lbrack x(u,v),y(u,v)\rbrack|J(u,v)|dudv.$$

（2）换元公式中变换 $T:x = x(u,\nu),\ y = y(u,\nu)$ 的选取，通常由被积函数的特点或积分区域的形状来确定，其目的是使积分便于计算.

例 10 设D 是半径为 r 的一个圆所围成的平面区域. 设 $(x,y)$ 是D 的一点，并考虑以 $(x,y)$ 为圆心δ为半径的一个圆，用 $l(x,y)$ 表示此圆在D外边的那段弧的长度. 试求 $a = \lim_{\delta \rightarrow 0^{+}}\frac{1}{\delta^{2}}\iint_{D}^{}l(x,y)dxdy$

分析 积分区域是圆形，适宜于用极坐标计算. 问题的关键是将函数 $l(x,y)$ 用极坐标表示出来.

解 取已知圆圆心为原点，设点 $(x,y) \in D$ 的极坐标为 $(\rho,\varphi)$ ，则 $l(x,y) = L(\rho)$

显然，当 $0 \leq \rho \leq r - \delta$ 时，有 $L(\rho) = 0$ .（如图 5.8(a)所示）

当 $r - \delta < \rho \leq r$ 时，对 $\bigtriangleup OPQ$ （如图5.8(b)所示），由余弦定理知

$$L(\rho) = 2\delta\theta = 2\delta\arccos\left( \frac{r^{2} - \rho^{2} - \delta^{2}}{2\rho\delta} \right)$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId168.jpg){width="3.2916666666666665in" height="3.5555555555555554in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId171.jpg){width="3.5277777777777777in" height="3.7083333333333335in"}

则

图 5.8

$$\begin{matrix}
a = \lim_{\delta \rightarrow 0^{+}}\frac{1}{\delta^{2}}\int_{0}^{2\pi}{\int_{0}^{r}L}(\rho)\rho d\rho d\varphi \\
 = \lim_{\delta \rightarrow 0^{+}}\frac{1}{\delta^{2}}\int_{0}^{2\pi}{\int_{r - \delta}^{r}2}\delta\rho\arccos\left( \frac{r^{2} - \rho^{2} - \delta^{2}}{2\rho\delta} \right)d\rho d\varphi \\
 = \lim_{\delta \rightarrow 0^{+}}\frac{4\pi}{\delta}\int_{r - \delta}^{r}\rho\arccos\left( \frac{r^{2} - \rho^{2} - \delta^{2}}{2\rho\delta} \right)d\rho
\end{matrix}$$

令 $\rho = r - \delta u$ ，有

$$a = \lim_{\delta \rightarrow 0^{+}}4\pi\int_{0}^{1}(r - \delta u)\arccos\left( \frac{2ur - \delta\left( 1 + u^{2} \right)}{2(r - \delta u)} \right)du$$

因为当 $u \in \lbrack 0,1\rbrack$ 和 $\delta \in \left\lbrack 0,\frac{1}{2}r \right\rbrack$ 时，被积函数是 u 和δ的连续函数，且积分区域是有界的，所以极限 a存在，而且

$$\begin{matrix}
a = 4\pi\int_{0}^{1}\lim_{\delta \rightarrow 0^{+}}(r - \delta u)\arccos\left( \frac{2ur - \delta(1 + u^{2})}{2(r - \delta u)} \right)du = 4\pi\int_{0}^{1}r\arccos udu \\
 = 4\pi r\lbrack u\arccos u\rbrack|_{0}^{1} + 4\pi r\int_{0}^{1}\frac{udu}{\sqrt{1 - u^{2}}} = 0 + 4\pi r\lbrack - \sqrt{1 - u^{2}}\rbrack|_{0}^{1} = 4\pi r.
\end{matrix}$$

例11 求抛物面 $z = 1 + x^{2} + y^{2}$ 的一个切平面，使得它与该抛物面及圆柱面 $(x - 1)^{2} + y^{2} = 1$ 围成的体积最小. 试写出切平面方程并求出最小的体积.

分析 确定切平面的关键是定出切点坐标，这可从所求的体积为最小而得到，所以需先求出其体积的表达式.

解 方法 1 抛物面 $z = 1 + x^{2} + y^{2}$ 2 的法向量为 $\mathbf{\eta} = (2x,2y, - 1)$ ，设切点为 $(x_{0},y_{0},z_{0})$ ，则切平面方程为

即

$$\begin{matrix}
2x_{0}(x - x_{0}) + 2y_{0}(y - y_{0}) - (z - z_{0}) = 0 \\
z = 2x_{0}x + 2y_{0}y + (2 - z_{0})
\end{matrix}$$

所求立体的体积为

$$V = \iint_{D}^{}\left\lbrack \left( 1 + x^{2} + y^{2} \right) - \left( 2x_{0}x + 2y_{0}y + 2 - z_{0} \right) \right\rbrack dxdy,\text{其中}D:(x - 1)^{2} + y^{2} \leq 1.$$

利用极坐标，易求得

$$V = \frac{5}{2}\pi - \lbrack 2\pi x_{0} + (2 - z_{0})\pi\rbrack$$

下面求 在条件V $z_{0} = 1 + x_{0}^{2} + y_{0}^{2}$ 下的极值：

$$L(x,y,z,\lambda) = \frac{5}{2}\pi - \lbrack 2\pi x + (2 - z)\pi\rbrack + \lambda\lbrack 1 + x^{2} + y^{2} - z\rbrack$$

由 $\left\{ \begin{matrix}
L_{x} = - 2\pi + 2x\lambda = 0 \\
L_{y} = 2y\lambda = 0 \\
L_{z} = \pi - \lambda = 0 \\
L_{\lambda} = 1 + x^{2} + y^{2} - z = 0
\end{matrix} \right.\$ ，解得 $\left\{ \begin{matrix}
x = 1 \\
y = 0 \\
z = 2
\end{matrix} \right.\$

由于所求的体积一定存在最小值，所以(1,0,2)即为所求的切点坐标. 代入①式得切平面方程 $z = 2x$ ，代入②式得最小体积 $V = \frac{\pi}{2}$

方法2 由图5.9来看，由图形的几何特性知，要使所求的体积达到最小，切点只能是圆柱的中心线 $\left\{ \begin{matrix}
x = 1 \\
y = 0
\end{matrix} \right.\$ 与抛物面 $z = 1 + x^{2} + y^{2}$ 的交点(1,0,2). 切平面的法向量为

$$\mathbf{n} = (2x,2y, - 1) \mid_{(1,0,2)} = (2,0, - 1)$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId174.jpg){width="3.013888888888889in" height="5.138888888888889in"}

切平面方程为

$$2 \cdot (x - 1) + 0 \cdot (y - 0) - 1 \cdot (z - 2) = 0,\text{即}z = 2x$$

图 5.9

所求的最小体积为

$$V = \iint_{D}^{}\left\lbrack \left( 1 + x^{2} + y^{2} \right) - 2x \right\rbrack dxdy = \frac{\pi}{2},\text{其中}D:(x - 1)^{2} + y^{2} \leq 1.$$

例12 求由曲面 $x^{2} + y^{2} = cz,x^{2} - y^{2} = \pm a^{2},xy = \pm b^{2}$ 和 $z = 0$ 围成区域的体积（其中 $a,b,c$ 为正实数）.分析 这是曲顶柱体的体积问题，上顶为曲面 $z = \frac{1}{c}(x^{2} + y^{2})$ ，下底为 $z = 0$ ，其侧面为四个双曲柱面 $x^{2} - y^{2} = \pm a^{2},xy = \pm b^{2}$ . 由对称性知，所求体积是第一卦限中体积的四倍. 为便于积分计算，选用极坐标更好.

解 由所给曲面的对称性可知，所求体积是第一卦限中体积的四倍. 第一卦限中立体在 $xOy$ 面的投影区域D由曲线 $x^{2} - y^{2} = \pm a^{2},xy = b^{2}$ 及两坐标轴所围成（如图5.10所示），记其中区域 $OABO$ 为 $D_{1}$ ，$\angle AOB$ 为 $\alpha$ ；记区域OBCO为 $D_{2},\angle AOC$ 为 $\beta$ . 曲线 $\widehat{AB},\widehat{BC},\widehat{CE}$ 的极坐标方程分别为

$$\rho_{1}^{2} = \frac{a^{2}}{\cos 2\varphi},\rho_{2}^{2} = \frac{2b^{2}}{\sin 2\varphi},\rho_{3}^{2} = \frac{- a^{2}}{\cos 2\varphi}$$

因此，立体区域的体积为

$$\begin{matrix}
V = 4\iint_{D}^{}\frac{1}{c}(x^{2} + y^{2})dxdy \\
 = \frac{4}{c}\int_{0}^{\alpha}d\varphi\int_{0}^{\rho_{1}(\varphi)}\rho^{3}d\rho + \frac{4}{c}\int_{\alpha}^{\beta}d\varphi\int_{0}^{\rho_{2}(\varphi)}\frac{1}{c}\rho^{3}d\rho + \frac{4}{c}\int_{\beta}^{\frac{\pi}{2}}d\varphi\int_{0}^{\rho_{3}(\varphi)}\frac{1}{c}\rho^{3}d\rho \\
 = \frac{1}{c}\int_{0}^{\alpha}\frac{a^{4}}{\cos^{2}2\varphi}d\varphi + \frac{1}{c}\int_{\alpha}^{\beta}\frac{4b^{4}}{\sin^{2}2\varphi}d\varphi + \frac{1}{c}\int_{\beta}^{\frac{\pi}{2}}\frac{a^{4}}{\cos^{2}2\varphi}d\varphi
\end{matrix}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId177.jpg){width="3.0972222222222223in" height="3.1666666666666665in"}

图 5.10

由于 $\rho_{1}(\alpha) = \rho_{2}(\alpha),\rho_{2}(\beta) = \rho_{3}(\beta)$ ，所以 $\tan 2\alpha = \frac{2b^{2}}{a^{2}}$ 1 $\tan 2\beta = - \frac{2b^{2}}{a^{2}}$ 于是

$$V = \frac{a^{2}b^{2}}{c} - \frac{2b^{4}}{c}\left( - \frac{a^{2}}{2b^{2}} - \frac{a^{2}}{2b^{2}} \right) + \frac{a^{4}}{2c}\left( 0 + \frac{2b^{2}}{a^{2}} \right) = \frac{4}{c}a^{2}b^{2}.$$

例13 求曲线 $y^{2} = x$ 与直线 $x = 1$ 围成的均匀薄板关于通过原点的任一直线的转动惯量，并讨论该转动惯量在何种情况下取得最大值、最小值？

分析 如图5.11所示，为求得薄板关于一直线的转动惯量，需求得薄板上的点到直线的距离，再用微元法得到该转动惯量.

解 设薄板的密度为1，过原点的直线为 $l:\ y = kx\quad(0 \leq k < + \infty)$ . 薄片上任一点 $(x,y)$ 到该直线l的距离为

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId180.jpg){width="3.9027777777777777in" height="3.861111111111111in"}

图 5.11

$$d = \frac{|y - kx|}{\sqrt{1 + k^{2}}}$$

薄片绕 l 的转动惯量为

$$\begin{matrix}
I_{l} = \iint_{D}^{}d^{2}d\sigma = \iint_{D}^{}\frac{(y - kx)^{2}}{1 + k^{2}}dxdy = \int_{0}^{1}dx\int_{- \sqrt{x}}^{\sqrt{x}}\frac{(y - kx)^{2}}{1 + k^{2}}d(y - kx) \\
 = \frac{1}{3(1 + k^{2})}\int_{0}^{1}(2x^{3/2} + k^{2}x^{5/2})dx = \frac{28 + 60k^{2}}{105(1 + k^{2})}.
\end{matrix}$$

因为 $\frac{dI_{l}}{dk} = \frac{64k}{105(1 + k^{2})^{2}} > 0$ ，所以 $k = 0$ 时， $I_{l} = \frac{4}{15}$ 为最小值； $k \rightarrow \infty$ 时，

$I_{l} = \frac{4}{7}$ 为最大值. 即绕 x 轴转动惯量最小，绕 y 轴的转动惯量最大

例14 一块均匀的平面薄板以任意方式沉侵在液体中，试证薄板一侧所受液体的侧压力等于当此薄板水平放在和它的质心同样深度时，板上液柱的重量.

分析 用微元法算出平面薄板以任意方式沉侵在液体中的侧压力，由质心坐标公式算出质心坐标，再验证题目的结果.

解 设液体的密度为 $\mu$ ，薄板 $D$ 与液面的倾斜角为$\alpha\left( 0 \leq \alpha \leq \frac{\pi}{2} \right)$ . 在薄板 D 所在的平面上建立直角坐标系，使 y轴与液面齐平（如图 5.12 所示）. 则薄板上点 $(x,y)$ 处的面积微元dσ在液体中的深度为xsinα，压力微元d $p = \mu gx\sin\alpha d\sigma$ 薄板D上的侧压力为

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId183.jpg){width="5.263888888888889in" height="3.361111111111111in"}

图 5.12

$$p = \iint_{D}^{}\mu gx\sin\alpha d\sigma$$

质心的x坐标为 $\overline{\overline{x}} = \frac{D}{\iint_{D}^{}\mu d\sigma}$ ，质心深度为 $\overline{x}\sin\alpha$ . 以质心深度为高，薄板D水平放置为底的液柱的

重量为

$$W = (\bar{x}\sin\alpha)\mu g\iint_{D}^{}d\sigma = \sin\alpha\frac{\iint_{D}^{}\mu xd\sigma}{\iint_{D}^{}\mu d\sigma}\mu g\iint_{D}^{}d\sigma = \sin\alpha\iint_{D}^{}\mu gxd\sigma = p$$

## 2.重积分的相关证明