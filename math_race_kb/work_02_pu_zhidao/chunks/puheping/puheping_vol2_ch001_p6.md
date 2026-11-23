chars=11693 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=6/11
$$\begin{matrix}
I_{t} = \iiint_{V}^{}(x^{2} + y^{2})f'((x^{2} + y^{2})z)dxdydz = \int_{0}^{1}\left\lbrack \int_{0}^{2\pi}d\varphi\int_{0}^{t}f'(\rho^{2}z)\rho^{3}d\rho \right\rbrack dz \\
 = 2\pi\int_{0}^{1}\left\lbrack \int_{0}^{t}f'(\rho^{2}z)\rho^{3}d\rho \right\rbrack dz
\end{matrix}$$

所以

$$\begin{aligned}
\lim_{t \rightarrow 0^{+}}\frac{I_{t}}{t^{4}} & = \lim_{t \rightarrow 0^{+}}\frac{2\pi\int_{0}^{1}\left\lbrack \int_{0}^{t}f'(\rho^{2}z)\rho^{3}d\rho \right\rbrack dz}{t^{4}} = \lim_{t \rightarrow 0^{+}}\frac{2\pi\int_{0}^{1}f'(t^{2}z)t^{3}dz}{4t^{3}} \\
 & = \lim_{t \rightarrow 0^{+}}\frac{\pi}{2}\int_{0}^{1}f'(t^{2}z)dz = \frac{\pi}{2}f'(0)
\end{aligned}$$

（2）若 $f(x)$ 仅在 x=0 可导，在其余点连续，则不能用高斯公式，此时可分片计算曲面积分.

把 $\Sigma_{t}$ 分为下底面，上底面和侧面，分别记为 $\Sigma_{t}^{b}$ ， $\Sigma_{t}^{u}$ 和 $\Sigma_{t}^{s}$ 。由于下底，上底在 $yOz$ 面上投影面积为零，故

$$\iint_{\Sigma_{t}^{b}}^{}Pdydz = \iint_{\Sigma_{t}^{u}}^{}Pdydz = 0$$

而函数 P 是关于变量 x 的偶函数， $\sum_{t}^{s}$ 关于平面 x=0 对称，故 $\iint_{\Sigma_{t}^{s}}^{}P\, dy\, dz = 0$ ，从而 $\iint_{\Sigma_{t}}^{}P\, dy\, dz = 0$ 。 类似地， $\iint_{\Sigma_{t}}^{}Q\, dz\, dx = 0$ .

由于侧面在 $xOy$ 面上投影面积为零， $\iint_{\Sigma_{t}^{s}}^{}Rdxdy = 0$ ，故 $\iint_{\Sigma_{t}^{s}}^{}Rdxdy$ 等于在 $\sum_{t}^{b}$ 和 $\sum_{t}^{u}$ 上的积分之和，即有

$$\begin{aligned}
 & I_{t} = \left( \iint_{\Sigma_{t}^{b}}^{} + \iint_{\Sigma_{t}^{u}}^{} \right)f((x^{2} + y^{2})z)dxdy = - \iint_{(\Sigma_{t}^{b})_{xy}}^{}f(0)d\sigma + \iint_{(\Sigma_{t}^{u})_{xy}}^{}f(x^{2} + y^{2})d\sigma \\
 & \quad\quad = - \pi f(0)t^{2} + 2\pi\int_{0}^{t}f(\rho^{2})\rho d\rho\quad((\Sigma_{t}^{b})_{xy}\text{与}(\Sigma_{t}^{u})_{xy}\text{是对应曲面在}xOy\text{面的投影区域}).
\end{aligned}$$

$$\begin{aligned}
\lim_{t \rightarrow 0^{+}}\frac{I_{t}}{t^{4}} & = \lim_{t \rightarrow 0^{+}}\frac{- \pi f(0)t^{2} + 2\pi\int_{0}^{t}f(\rho^{2})\rho d\rho}{t^{4}} \\
 & = \lim_{t \rightarrow 0^{+}}\frac{- 2\pi f(0)t + 2\pi f(t^{2})t}{4t^{3}} = \frac{\pi}{2}\lim_{t \rightarrow 0^{+}}\frac{f(t^{2}) - f(0)}{t^{2}} = \frac{\pi}{2}f'(0)
\end{aligned}$$

例 7 已知 $\Sigma$ 是 yOz 面上经过原点的单调上升光滑曲线 $y = f(z)(0 \leq z \leq h)$ 绕 z 轴旋转一周所成的曲面，其法向量与 z 轴正向夹角小于 $\frac{\pi}{2}$ . 现有稳定流动的密度为 1 的不可压缩流体，其速度场为 $v = x(1 + z)i - yzj + k$ ，设在单位时间内流过曲面 $\Sigma$ 的流体的质量为 $\Phi(h)$ ，为使当 h 增加时， $\Phi(h)$ 增加的速度恒为 $\pi,y = f(z)$ 应为什么曲线？

分析 由曲面积分的物理意义知 $\Phi(h) = \iint_{\Sigma}^{}\mathbf{v} \cdot d\mathbf{S}$ ，问题即求满足方程 $\Phi'(h) = \pi$ 的光滑曲线 $y = f(z)(0 \leq z \leq h)$ ，为此需要先计算曲面积分 $\iint_{\Sigma}^{}\mathbf{v} \cdot d\mathbf{S}$ .

解 曲面 $\Sigma$ 的方程为 $x^{2} + y^{2} = f^{2}(z)$ , 添加有向平面 $S:z = h,(x^{2} + y^{2} \leq f^{2}(h))$ , 法向量为 $z$ 轴负向. 设曲面 $\Sigma$ 和 $S$ 所围成的区域为 $\Omega$ , 则

$$\begin{matrix}
\Phi(h) = \iint_{\Sigma}^{}\mathbf{v} \cdot \mathbf{d}\mathbf{S} = \iint_{\Sigma}^{}x(1 + z)dydz - yzdzdx + dxdy \\
 = \left( \iint_{\Sigma + S}^{} - \iint_{S}^{} \right)x(1 + z)dydz - yzdzdx + dxdy \\
 = - \iiint_{\Omega}^{}dxdydz - \iint_{S}^{}dxdy = - \int_{0}^{h}dz\iint_{D(z)}^{}dxdy + \iint_{D_{xy}}^{}dxdy \\
 = - \int_{0}^{h}\pi f^{2}(z)dz + \pi f^{2}(h)
\end{matrix}$$

其中区域 $D(z)$ : $\left\{ \begin{aligned}
x^{2} + y^{2} & \leq f^{2}(z) \\
z = z
\end{aligned} \right.\$ ，区域 $D_{xy}$ : $\left\{ \begin{aligned}
x^{2} + y^{2} & \leq f^{2}(h) \\
z = 0
\end{aligned} \right.\$ .

由题意

$$\frac{d\Phi(h)}{dh} = - \pi f^{2}(h) + 2\pi f(h)f'(h) = \pi,f(0) = 0$$

解微分方程得 $f(h) = \sqrt{e^{h} - 1}$ ，即所求曲线为 $y = \sqrt{e^{z} - 1}$ .

例 8 证明：物体在水中所受的浮力等于物体排开水的重力.

分析 物体在水中所受的浮力是物体表面受到水的压力的和，所以只需证明物体表面所受水的压力和等于物体排开水的重力即可.

证明 在水平面上建立 $xOy$ 坐标面，铅直向下为 $z$ 轴，（如图6.12所示），设物体 $\Omega$ 的表面 $\Sigma$ 是一个光滑的闭曲面，其方程为 $f(x,y,z) = 0$ .

在曲面 $\sum$ 上任取一包含点 $P(x,y,z)$ 的面积元素 $dS,\sum$ 在点 $P$ 处的单位外法向量为 $\mathbf{e}_{n}$ ，由于在点 $P$ 处的水压强为 $\rho gz$ ，所以作用在 $dS$ 上的压力元素为 $dF = \rho gzdS$ ，由于压力是一个向量，所以

$$d\mathbf{F} = - \mathbf{e}_{n}dF = - \rho gz\mathbf{e}_{n}dS = - \rho gz\mathbf{dS}$$

F 在 x 轴方向的分力为

$$\begin{matrix}
F_{x} = \iint_{\Sigma}^{}\mathbf{i} \cdot d\mathbf{F} = - \iint_{\Sigma}^{}\rho gz(1,0,0) \cdot (dydz,dzdx,dxdy) = - \iint_{\Sigma}^{}\rho gzdydz \\
 = - \iiint_{\Omega}^{}\frac{\partial(\rho gz)}{\partial x}dxdydz = 0
\end{matrix}$$

类似地，F 在 y 轴方向的分力也为零，在 z 轴方向的分力为

$$\begin{aligned}
F_{z} & = ∯_{\Sigma}^{}\mathbf{k} \cdot d\mathbf{F} = - ∯_{\Sigma}^{}\rho gz(0,0,1) \cdot (dydz,dzdx,dxdy) \\
 & = - ∯_{\Sigma}^{}\rho gzdxdy = - \iiint_{\Omega}^{}\frac{\partial(\rho gz)}{\partial z}dxdydz = - \rho gV
\end{aligned}$$

其中 V 是 $\Omega$ 的体积. 这就证明了阿基米德浮力定理.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId76.jpg){width="3.3333333333333335in" height="3.7916666666666665in"}

图6.12

## 习题6.2

1.  计算 $I = \iint_{S}^{} - y\, dz\, dx + (z + 1)\, dx\, dy$ ，其中 $S$ 为圆柱面 $x^{2} + y^{2} = 4$ 被平面 $x + z = 2$ 和 $z = 0$ 所截部分的外侧.

2.  计算曲面积分 $\iint_{S}^{}\frac{x\, dy\, dz + z^{2}\, dx\, dy}{x^{2} + y^{2} + z^{2}}$ ，其中 $S$ 是由曲面 $x^{2} + y^{2} = R^{2}$ 及两平面 $z = R$ ， $z = - R(R > 0)$ 所围成立体表面的外侧.

3.  设函数 $u(x,y,z)$ 在由球面 $S:x^{2} + y^{2} + z^{2} = 2z$ 所包围的闭区域 $\Omega$ 上具有二阶连续偏导数，且满足关系式 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} + \frac{\partial^{2}u}{\partial z^{2}} = x^{2} + y^{2} + z^{2}$ . $\mathbf{n}$ 为 $S$ 的外法线方向的单位向量，试计算 $\iint_{S}^{}\frac{\partial u}{\partial\mathbf{n}}dS$ .

4.  计算向量场 $\mathbf{r} = (x,y,z)$ 对有向曲面 S 的通量.

<!-- -->

(1) S 为球面 $x^{2} + y^{2} + z^{2} = 1$ 的外侧;

(2) S 为锥面 $z = \sqrt{x^{2} + y^{2}}$ 与平面 z = 1 所围锥体表面的外侧.

<!-- -->

5.  设 $u = \frac{1}{(x^{2} + y^{2} + z^{2})^{1/2}}$ ，求向量场 grad $u$ 通过曲面 $S$ : $1 - \frac{z}{5} = \frac{(x - 2)^{2}}{16} + \frac{(y - 1)^{2}}{9}(z \geq 0)$ 上侧的通量.

6.  设 S 是锥面 $x = \sqrt{y^{2} + z^{2}}$ 与两球面 $x^{2} + y^{2} + z^{2} = 1$ , $x^{2} + y^{2} + z^{2} = 2$ 所围成立体表面的外侧，计算曲面积分 $\iint_{S}^{}x^{3}\, dy\, dz + \lbrack y^{3} + f(yz)\rbrack\, dz\, dx + \lbrack z^{3} + f(yz)\rbrack\, dx\, dy$ ，其中 $f(u)$ 是连续可微的奇函数.

7.  设 S 是以 L 为边界的光滑曲面，试求可微函数 $\varphi(x)$ 使曲面积分 $\iint_{S}^{}(1 - x^{2})\varphi(x)dydz + 4xy\varphi(x)dzdx + 4xzdxdy$ 与曲面 S 的形状无关.

8.  设函数 $u(x,y,z)$ 和 $v(x,y,z)$ 在闭区域 $\Omega$ 上具有一阶及二阶连续偏导数，证明

$$\iiint_{\Omega}^{}u\Delta vdxdydz = ∯_{S}^{}u\frac{\partial v}{\partial n}dS - \iiint_{\Omega}^{}\left( \frac{\partial u}{\partial x}\frac{\partial v}{\partial x} + \frac{\partial u}{\partial y}\frac{\partial v}{\partial y} + \frac{\partial u}{\partial z}\frac{\partial v}{\partial z} \right)dxdydz$$

其中 S 是闭区域 $\Omega$ 的整个边界曲面， $\frac{\partial v}{\partial n}$ 为函数 $v(x,y,z)$ 沿 S 的外法线方向的方向导数.

## 综合题6

1.  假设 L 为平面上一条不经过原点的光滑闭曲线，试确定 k 的值，使曲线积分 $\oint_{L}^{}\frac{x\, dx - ky\, dy}{x^{2} + 4y^{2}} = 0$ ，并说明理由.

2.  半径为 $a$ 的圆在内半径为 $3a$ 的一个圆环的内侧滚动，求在动圆圆周上一点生成的闭曲线所包围的面积.

3.  设 $f(x)$ 在\[1,4\]上具有连续的导数,且 $f(1) = f(4)$ , 计算曲线积分 $I = \oint_{L}^{}\frac{1}{y}f(xy)\, dy$ . 其中 $L$ 是由 $y = x,y = 4x,xy = 1,xy = 4$ 所围成区域 $D$ 的正向边界.

4.  设 $f(x)$ 、 $g(x)$ 为连续可微函数，且 $w = yf(xy)dx + xg(xy)dy$ .

（1）若存在u，使得du=w，求f-g.

(2) 若 $f(x) = \varphi'(x)$ ，求 u 使得 du=w.

<!-- -->

5.  设函数 $f(x) = \int_{x}^{x + \frac{\pi}{2}}|\cos t|\, dt$ , $L$ 是从点 $A(1,0)$ 到原点的位于第一象限的光滑曲线，并且与线段 $\overline{OA}$ 围成的闭区域 $D$ 的面积为 1.

（1）求 $f(x)$ 在 $\lbrack 0,\pi\rbrack$ 上的最大值 $a$ 与最小值 $b$ ；

（2）对（1）的a,b,求曲线积分 $I = \int_{L}^{}(3 + by + e^{x}\sin y)dx + (ax + e^{x}\cos y)dy.$

6.  已知曲线积分 $\int_{L}^{}\frac{1}{\varphi(x) + y^{2}}(x\, dy - y\, dx) \equiv A$ （常数）．其中 $\varphi(x)$ 是可导函数且 $\varphi(1) = 1,L$ 是绕原点 $(0,0)$ 一周的任意正向闭曲线，试求出 $\varphi(x)$ 及 $A$

7.  已知点 $A(1,0,0)$ 与点 $B(1,1,1)$ ， $\sum$ 是由直线 $AB$ 绕 $Oz$ 轴旋转一周而成的旋转曲面介于平面 $z = 0$ 与 $z = 1$ 之间部分的外侧，函数 $f(u)$ 在 $( - \infty, + \infty)$ 内具有连续导数，计算曲面积分

$$I = \iint_{\Sigma}^{}\lbrack xf(xy) - 2x\rbrack dydz + \left\lbrack y^{2} - yf(xy) \right\rbrack dzdx + (z + 1)^{2}dxdy$$

8.  计算曲面积分 $I = \iint_{S}^{}(xy + y - z)\, dy\, dz + \lbrack yz + \cos(z + x)\rbrack\, dz\, dx + (6z + e^{x + y})\, dx\, dy$ ，其中 $S$ 为曲面 $|x - y + z| + |y - z + x| + |z - x + y| = 1$ 的外侧.

9.  设 $S$ 为一光滑闭曲面，原点不在 $S$ 上， $\mathbf{n}$ 为 $S$ 上点 $(x,y,z)$ 处的外法向量， $\mathbf{r} = (x,y,z)$ ，计算曲面积分 $I = \iint_{S}^{}\frac{\cos(\mathbf{r},\mathbf{n})}{r^{2}}dS$ ，其中 $r = \parallel \mathbf{r} \parallel$ .

10. 设 $A = \iint_{S}^{}x^{2}z\, dy\, dz + y^{2}z\, dz\, dx + z^{2}x\, dx\, dy$ ， $S$ 是曲面 $az = x^{2} + y^{2}(0 \leq z \leq a)$ 的第一卦限部分的上侧。求二阶可导函数 $f(x)$ ，使之满足 $f(0) = A,f'(0) = - A$ ，并使 $y\lbrack f(x) + 3e^{2x}\rbrack\, dx + f'(x)\, dy$ 是某个函数的全微分。

## 第7章 常微分方程

## 知识结构

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId83.jpg){width="6.0in" height="3.6017825896762905in"}

7.1 各类方程求解

微积分中的常微分方程主要有三类：一阶方程、可降阶方程、二阶常系数线性方程. 其解题思路可归结为以下几个步骤：

（1）观察方程，必要时先将方程化简整理，判定方程的类型.

(2) 根据方程的类型, 确定解题方法.

（3）若在解题过程中进行了变量替换，在求得通解后，一定要还原为原变量.

各类方程的求解方法可概括如下:

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId86.jpg){width="6.0in" height="4.1930500874890635in"}

## 1. 一阶微分方程

变量可分离方程、一阶线性方程与全微分方程是一阶微分方程中的三种基本形式，其他类型的方程都可通过变量代换转化为这三种之一来求解。如果未知函数所满足的关系式不是微分方程的形式，则需要通过适当的运算（通常为求导运算）或等价转换来建立微分方程。

例1 设 $f(x)$ 在 $(0, + \infty)$ 内可导， $f(x) > 0$ ，且 $\lim_{x \rightarrow + \infty}f(x) = 1$ ，又 $\lim_{h \rightarrow 0}\left\lbrack \frac{f(x + xh)}{f(x)} \right\rbrack^{\frac{1}{h}} = e^{\frac{1}{x}}$ ，求 $f(x)$ .

分析 利用导数的定义算出等式左边的极限就可得到关于 $f(x)$ 的微分方程.

解

$$\begin{aligned}
e^{\frac{1}{x}} & = \lim_{h \rightarrow 0}\left\lbrack \frac{f(x + xh)}{f(x)} \right\rbrack^{\frac{1}{h}} = \lim_{h \rightarrow 0}\left\lbrack 1 + \frac{f(x + xh) - f(x)}{f(x)} \right\rbrack^{\frac{1}{h}} \\
 & = \exp\left( \lim_{h \rightarrow 0}\frac{f(x + xh) - f(x)}{f(x)} \cdot \frac{1}{h} \right) = \exp\left( f'(x) \cdot \frac{x}{f(x)} \right)
\end{aligned}$$

所以 $\frac{1}{x} = f'(x) \cdot \frac{x}{f(x)}$ ，即 $\frac{f'(x)}{f(x)} = \frac{1}{x^{2}}$

两边积分得 $f(x) = Ce^{- \frac{1}{x}}$ . 由 $\lim_{x \rightarrow + \infty}f(x) = 1$ 得 $C = 1$ ，故 $f(x) = e^{- \frac{1}{x}}$

评注 要求未知函数首先要建立关于未知函数的方程（代数方程或微分方程），该题的关键是用导数的定义来计算极限.

例 2 确定所有满足如下条件的函数 f, f 处处可微且对所有 $xy \neq 1$ 的实数 x, y，都有 $f(x) + f(y) = f\left( \frac{x + y}{1 - xy} \right)$ .

分析 由于 $f$ 处处可微，且所给等式关于变量 $x,y$ 对称，所以在等式两边分别对 $x,y$ 求偏导数就容易消掉复合函数部分的导数，从而得到形式较简单的微分方程.

解 方法1 在所给等式两边分别对 $x$ 和 $y$ 求偏导数，得

化简得

$$\begin{matrix}
f'(x) = \frac{1 + y^{2}}{(1 - xy)^{2}}f'\left( \frac{x + y}{1 - xy} \right),\quad f'(y) = \frac{1 + y^{2}}{(1 - xy)^{2}}f'\left( \frac{x + y}{1 - xy} \right) \\
(1 + x^{2})f'(x) = (1 + y^{2})f'(y)
\end{matrix}$$

由于上式的左端仅依赖于 x 而右端仅依赖于 y，故它们必为常数 K，于是有

积分得

$$\begin{matrix}
f'(x) = \frac{K}{1 + x^{2}} \\
f(x) = K\arctan x + C.
\end{matrix}$$

又在题设条件的等式中取 $y = 0$ 得 $f(x) + f(0) = f(x)$ ，故 $f(0) = 0$ ，所以 $C = 0$ 。故所求函数为 $f(x) = K\arctan x$ ，其中 $K$ 为常数。

方法2 令 $x = \tan\theta,y = \tan\varphi$ ，所给等式化为 $f(\tan\theta) + f(\tan\varphi) = f(\tan(\theta + \varphi))$ 记 $g(x) = f(\tan x)$ ，则有 $g(x) + g(y) = g(x + y)$ ， $g(0) = 0$ 。由此可得

$$\lim_{\Delta x \rightarrow 0}\frac{g(x + \Delta x) - g(x)}{\Delta x} = \lim_{\Delta x \rightarrow 0}\frac{g(\Delta x)}{\Delta x},\text{即}g'(x) = g'(0).$$

积分得

$$g(x) = g'(0)x,\text{即}f(\tan x) = f'(0)x,f(x) = f'(0)\arctan x.$$

评注（1）当直接利用代数方程求未知函数有困难时，要考虑利用函数的可导性来建立微分方程.求解中要尽可能利用初等运算使方程形式得到简化.

(2) 求可分离变量微分方程初值问题的解有两种方法: 一是先求通解, 再由初始条件确定其中的常数;

二是对最后的方程 $f(y)dy = g(x)dx$ 作定积分 $\int_{y_{0}}^{y}f(t)dt = \int_{x_{0}}^{x}g(t)dt$ （其中 $y(x_{0}) = y_{0}$ 为初始条件）.

(3) 由方法2可知, 该题中的条件 " $f$ 处处可微" 可减弱为 " $f'(0)$ 存在".

例3 求方程 $xdy - ydx = \sqrt{x^{2} + y^{2}}dx$ 的通解.

分析 这是齐次方程，作变量代换 $u = \frac{y}{x}$ ，方程化为可分离变量方程.

解 $\frac{dy}{dx} = \frac{y + \sqrt{x^{2} + y^{2}}}{x} = \frac{y}{x} \pm \sqrt{1 + \left( \frac{y}{x} \right)^{2}}$ （ $x > 0$ 根式取正， $x < 0$ 根式取负）

当 $x > 0$ 时，令 $u = \frac{y}{x}$ .方程化为

$$u + xu' = u + \sqrt{1 + u^{2}},\text{即}\frac{du}{\sqrt{1 + u^{2}}} = \frac{dx}{x}$$

积分得通解

$\ln(u + \sqrt{1 + u^{2}}) = \ln|x| + \ln|C|$ ，即 $\frac{u + \sqrt{1 + u^{2}}}{x} = C$

代回原变量为

$$y + \sqrt{x^{2} + y^{2}} = Cx^{2}.$$

当x\<0时，类似可得通解 $- y + \sqrt{x^{2} + y^{2}} = C$ .

例4 求微分方程 $2yy' = e^{\frac{x^{2} + y^{2}}{x}} + \frac{x^{2} + y^{2}}{x} - 2x$ 的通解.