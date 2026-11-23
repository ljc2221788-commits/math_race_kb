chars=11686 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第4章 多元函数微分学 | part=3/7
$$z <_{v}^{u}\bigotimes_{y}^{x}\bigotimes_{\theta}^{r}$$

分析 这里 $u = x^{2} - y^{2},\nu = \cos xy$ ，函数的复合结构如图4.2所示.

只需分别求出 $\frac{\partial z}{\partial r},\frac{\partial z}{\partial\theta}$ .代入等式左边化简即可

图 4.2

证明

$$\begin{aligned}
\frac{\partial z}{\partial r} & = \frac{\partial z}{\partial x} \cdot \frac{\partial x}{\partial r} + \frac{\partial z}{\partial y} \cdot \frac{\partial y}{\partial r} = \left( \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial x} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial x} \right)\frac{\partial x}{\partial r} + \left( \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial y} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial y} \right)\frac{\partial y}{\partial r} \\
 & = 2(x\cos\theta - y\sin\theta)\frac{\partial z}{\partial u} - \sin xy \cdot (y\cos\theta + x\sin\theta)\frac{\partial z}{\partial v} \\
\frac{\partial z}{\partial\theta} & = \frac{\partial z}{\partial x} \cdot \frac{\partial x}{\partial\theta} + \frac{\partial z}{\partial y} \cdot \frac{\partial y}{\partial\theta} = \left( \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial x} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial x} \right)\frac{\partial x}{\partial\theta} + \left( \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial y} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial y} \right)\frac{\partial y}{\partial\theta} \\
 & = - 2r(x\sin\theta + y\cos\theta)\frac{\partial z}{\partial u} + r\sin xy \cdot (y\sin\theta - x\cos\theta)\frac{\partial z}{\partial v}
\end{aligned}$$

代入所证等式左端化简即可得到所证等式右端.

评注 该例的函数有两层中间变量，其偏导数的计算按链式法则可从内到外，也可从外到内，即

$$\frac{\partial z}{\partial r} = \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial r} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial r} = \frac{\partial z}{\partial u} \cdot \left( \frac{\partial u}{\partial x} \cdot \frac{\partial x}{\partial r} + \frac{\partial u}{\partial y} \cdot \frac{\partial y}{\partial r} \right) + \frac{\partial z}{\partial v} \cdot \left( \frac{\partial v}{\partial x} \cdot \frac{\partial x}{\partial r} + \frac{\partial v}{\partial y} \cdot \frac{\partial y}{\partial r} \right).$$

例 11 设 $u = f(x,y,z)\ ,f$ 是可微函数，若 $\frac{f_{x}}{x} = \frac{f_{y}}{y} = \frac{f_{z}}{z}$ ，证明u仅为r的函数. 其中 $r = \sqrt{x^{2} + y^{2} + z^{2}}$

分析 引入球坐标 $x = r\cos\theta\sin\varphi,y = r\sin\theta\sin\varphi,z = r\cos\varphi$ ，则u为 $r,\theta,\varphi$ 的函数，只需证明 $\frac{\partial u}{\partial\theta}$ 与 $\frac{\widehat{\alpha}u}{\widehat{\sigma}\varphi}$ 均等于0.

证明 $u = f(x,y,z) = f(r\cos\theta\sin\varphi,r\sin\theta\sin\varphi,r\cos\varphi),\quad ∯_{x}^{} = \frac{f_{y}}{y} = \frac{f_{z}}{z} = t$ ，则

$$f_{x} = tx,f_{y} = ty,f_{z} = tz$$

于是

$$\begin{aligned}
\frac{\partial u}{\partial\theta} & = f_{x} \cdot r( - \sin\theta)\sin\varphi + f_{y} \cdot r\cos\theta\sin\varphi \\
 & = txr( - \sin\theta)\sin\varphi + tyr\cos\theta\sin\varphi = t( - xy + xy) = 0 \\
\frac{\partial u}{\partial\varphi} & = f_{x} \cdot r\cos\theta\cos\varphi + f_{y} \cdot r\sin\theta\cos\varphi - f_{z} \cdot r\sin\varphi \\
 & = tr^{2}(\cos^{2}\theta\sin\varphi\cos\varphi + \sin^{2}\theta\sin\varphi\cos\varphi - \sin\varphi\cos\varphi) \\
 & = tr^{2}(\sin\varphi\cos\varphi - \sin\varphi\cos\varphi) = 0
\end{aligned}$$

由此可知u仅为r的函数.

例 12 设函数 $z = z(x,y)$ 具有二阶连续偏导数，变换 $\left\{ \begin{matrix}
u = x + a\sqrt{y} \\
\nu = x + 2\sqrt{y}
\end{matrix} \right.\$ 把方程 $\frac{\partial^{2}z}{\partial x^{2}} - y\frac{\partial^{2}z}{\partial y^{2}} - \frac{1}{2}.\frac{\partial z}{\partial y} = 0$ 化为 $\frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}u\widehat{\sigma}\nu} = 0$ ，试确定a的值.

分析 将 $u,\nu$ 作为中间变量分别计算 $\frac{\partial z}{\partial y},\frac{\partial^{2}z}{\partial y^{2}},\frac{\partial^{2}z}{\partial x^{2}}$ ，代入方程化简再与方程 $\frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}u\widehat{\sigma}\nu} = 0$ 作比较即可确定a的值.

解

$$\frac{\partial z}{\partial x} = \frac{\partial z}{\partial u} + \frac{\partial z}{\partial v},$$

$$\frac{\partial z}{\partial y} = \frac{\partial z}{\partial u} \cdot \frac{a}{2\sqrt{y}} + \frac{\partial z}{\partial v} \cdot \frac{1}{\sqrt{y}} = \frac{1}{\sqrt{y}}\left( \frac{a}{2} \cdot \frac{\partial z}{\partial u} + \frac{\partial z}{\partial v} \right),$$

$$\frac{\partial^{2}z}{\partial x^{2}} = \frac{\partial^{2}z}{\partial u^{2}} + 2\frac{\partial^{2}z}{\partial u\partial v} + \frac{\partial^{2}z}{\partial v^{2}},$$

$$\frac{\partial^{2}z}{\partial y^{2}} = - \frac{1}{2}y^{- \frac{3}{2}}\left( \frac{a}{2} \cdot \frac{\partial z}{\partial u} + \frac{\partial z}{\partial v} \right) + \frac{1}{\sqrt{y}}\left( \frac{\partial^{2}z}{\partial u^{2}} \cdot \frac{a^{2}}{4\sqrt{y}} + \frac{\partial^{2}z}{\partial u\partial v} \cdot \frac{a}{\sqrt{y}} + \frac{\partial^{2}z}{\partial v^{2}} \cdot \frac{1}{\sqrt{y}} \right),$$

代入方程 $\frac{\partial^{2}z}{\partial x^{2}} - y\frac{\partial^{2}z}{\partial y^{2}} - \frac{1}{2}.\frac{\partial z}{\partial y} = 0$ ，得到

$$\frac{\partial^{2}z}{\partial x^{2}} - y\frac{\partial^{2}z}{\partial y^{2}} - \frac{1}{2} \cdot \frac{\partial z}{\partial y} = \left( 1 - \frac{a^{2}}{4} \right)\frac{\partial^{2}z}{\partial u^{2}} + (2 - a)\frac{\partial^{2}z}{\partial u\partial u} = 0,$$

于是有 $\left\{ 1 - \frac{a^{2}}{4} = 0 \right.\$ ，所以 $a = - 2$

评注 （1）化简中用到了 $\frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}u\widehat{\sigma}\nu} = \frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}\nu\widehat{\sigma}u}$ ，二阶混合偏导数在其连续点处是相等的.

（2）求复合函数 $f(u(x,y),\nu(x,y))$ 的高阶偏导数时应注意： $f_{u},f_{\nu}$ 与f 具有相同的函数结构，对$f_{u},f_{\nu}$ 求偏导数时仍按与f 相同的链式法则进行.

（3）在变换 $\left\{ \begin{matrix}
u = x - 2\sqrt{y} \\
\nu = x + 2\sqrt{y}
\end{matrix} \right.\$ 下，原方程化为 $\frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}u\widehat{\sigma}\nu} = 0$ . 进一步求解此方程可得 $z = f(u) + g(\nu)$ ，即原方程的解为 $z = f(x - 2\sqrt{y}) + g(x + 2\sqrt{y})$ ，其中f,g 为任意二阶连续可微函数.

例 13 设 $\varphi \in C^{(2)},z = \varphi(\mathtt{e}^{x}\cos y,\mathtt{e}^{x}\sin y)$ , 求 $\Delta z = z_{xx} + z_{yy}$

分析 为便于计算，可引入中间变量 $u = \mathbf{e}^{x}\cos y\ ,\quad\nu = \mathbf{e}^{x}\sin y$ ，函数结构如图4.3所示

解 令 $u = e^{x}\cos y\ ,\quad\nu = e^{x}\sin y$ ，则 $z_{x} = \varphi_{u}u_{x} + \varphi_{\nu}\nu_{x}$

$$z_{xx} = \varphi_{uu}u_{x}^{2} + 2\varphi_{uv}u_{x}v_{x} + \varphi_{vv}v_{x}^{2} + + \varphi_{u}u_{xx} + \varphi_{v}v_{xx}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId113.jpg){width="2.3194444444444446in" height="0.9861111111111112in"}

将上式中的x换为y可得 $z_{yy}$ ，相加可得

$$\Delta z = \varphi_{uu}(u_{x}^{2} + u_{y}^{2}) + 2\varphi_{uv}(u_{x}v_{x} + u_{y}v_{y}) + \varphi_{vv}(v_{x}^{2} + v_{y}^{2}) + \varphi_{u}\Delta u + \varphi_{v}\Delta v$$

图 4.3

（\*）

由 $u,\nu$ 的表达式，有

$$u_{x} = e^{x}\cos y = v_{y},u_{y} = - e^{x}\sin y = - v_{x},$$

据此得到

$$u_{x}^{2} + u_{y}^{2} = v_{x}^{2} + v_{y}^{2} = e^{2x},\quad u_{x}v_{x} + u_{y}v_{y} = 0,\quad\Delta u = \Delta v = 0.$$

代入（\*）得到

$$\Delta z = e^{2x}\left( \varphi_{uu} + \varphi_{vv} \right).$$

评注 （1）引入中间变量 $u,\nu$ 可使函数结构清晰，书写简洁. 在演算过程中出现的 $u_{x},u_{y},\nu_{x},\nu_{y}$ 等不宜过早写出其具体表达式（延迟代入），以免多余的计算（对有消去项或约分化简的情况更为如此）.

（2）题中得到的（*）式与函数* $\varphi,u,\nu$ *的具体形式无关，所以（*）式可视为二元复合函数Δz的计算公式. 且由此可看出：若 $\varphi(u,\nu)$ 满足拉普拉斯方程 $\varphi_{uu} + \varphi_{vv} = 0$ ，且变换 $u = u(x,y),\ \nu = \nu(x,y)$ 满足 $u_{x} = \nu_{y},u_{y} = - \nu_{x}$ ，则仍有 $\varphi_{xx} + \varphi_{yy} = 0$

（3）计算中利用对称性，可使计算工作量减少. 常见的对称性有以下两种形式：

10 抽象形式的对称. 如本例中 $z_{x} = \varphi_{u}u_{x} + \varphi_{\nu}\nu_{x}$ ，将 x 换为 y 即得 $z_{y} = \varphi_{u}u_{y} + \varphi_{\nu}\nu_{y};z_{xx}$ 与 $z_{yy}$ 的关系也一样.

$2^{0}$ 具体变量的对称. 若 $f(x,y) = f(y,x)\ ,\ z = f(u(x),\nu(y))$ ，则互换u x( ) 与 v y( ) ， $u'(x)$ 与 $\nu'(y)$ 即可从 $z_{x}$ 得到 $z_{y},\ ,\ z_{xx}$ 与z 的关系也一样. $z_{yy}$

例 14 设 $z = z(x,y)$ 是由方程 $x^{2} + y^{2} - z = \varphi(x + y + z)$ 所确定的函数，其中 $\varphi$ 具有二阶导数，且 $\varphi' \neq - 1$ . （1）求 dz ; （2）记 $u(x,y) = \frac{1}{x - y}\left( \frac{\widehat{\sigma}z}{\widehat{\sigma}x} - \frac{\widehat{\sigma}z}{\widehat{\sigma}y} \right)$ ，求 $\frac{\partial u}{\partial x}.$ .

分析 这是隐函数的求导问题. 对（1），可利用隐函数的偏导数公式计算 $\frac{\partial z}{\partial x},\frac{\partial z}{\partial y}$ ，再写出dz，也可方程两边求微分，解出dz. 对（2），只需将（1）中所求的 $\frac{\partial z}{\partial x},\frac{\partial z}{\partial y}$ 代入 $u(x,y)$ ，整理后再求 $\frac{\widehat{\sigma}u}{\widehat{\sigma}x}$

解 （1）对 $x^{2} + y^{2} - z = \varphi(x + y + z)$ 两边微分，得

$$2xdx + 2ydy - dz = \varphi'(x + y + z)(dx + dy + dz),$$

解得

（2）

$$\begin{matrix}
dz = \frac{1}{(1 + \varphi')}\lbrack(2x - \varphi')dx - (2y - \varphi')dy\rbrack \\
u(x,y) = \frac{1}{x - y}\left( \frac{2x - \varphi'}{1 + \varphi'} - \frac{2y - \varphi'}{1 + \varphi'} \right) = \frac{2}{1 + \varphi'} \\
\frac{\partial u}{\partial x} = - \frac{2}{(1 + \varphi')^{2}} \cdot \varphi^{''} \cdot \left( 1 + \frac{\partial z}{\partial x} \right) = - \frac{2\varphi^{''}}{(1 + \varphi')^{2}} \cdot \left( 1 + \frac{2x - \varphi'}{1 + \varphi'} \right) = - \frac{2(1 + 2x)\varphi^{''}}{(1 + \varphi')^{3}}
\end{matrix}$$

评注 读者不难发现该例中的方程 $x^{2} + y^{2} - z = \varphi(x + y + z)$ 与函数 $u(x,y) = \frac{1}{x - y}\left( \frac{\partial z}{\partial x} - \frac{\partial z}{\partial y} \right)$ 均关于x,y对称，所以将x, y互换就可由 $\frac{\partial z}{\partial x}$ 得到 $\frac{\partial z}{\partial y}$ ，也可由 $\frac{\partial u}{\partial x}$ 得到 $\frac{\partial u}{\partial y}$

例15 已知函数 $z = z(x,y)$ 满足 $x^{2}\frac{\partial z}{\partial x} = y^{2}\frac{\partial z}{\partial y} = z^{2}$ . 设 $u = x\ ,\quad\nu = \frac{1}{y} - \frac{1}{x}\ ,\quad\psi = \frac{1}{z} - \frac{1}{x}$ ，对函数$\psi = \psi(u,\nu)$ ，求证 $\frac{\partial\psi}{\partial u} = 0$

分析 这是由方程组所确定的隐函数的求导问题. 为利用关系式 $x^{2}\frac{\partial z}{\partial x} = y^{2}\frac{\partial z}{\partial y} = z^{2}$ 化简运算，在计算 $\frac{\partial\psi}{\partial u}$ 时需将x,y作为中间变量（化为 $u,\nu$ 的函数）处理.

证明 由 $\left\{ \begin{matrix}
u = x \\
\nu = \frac{1}{y} - \frac{1}{x}
\end{matrix} \right.\$ ，解得 $\left\{ \begin{matrix}
x = u, \\
y = \frac{u}{1 + u\nu}
\end{matrix} \right.\$ . 这样 $\psi = \frac{1}{z} - \frac{1}{x}$ 便是 $u,\nu$ 的复合函数，对u求偏导数得

$$\frac{\partial\psi}{\partial u} = - \frac{1}{z^{2}}\left( \frac{\partial z}{\partial x}\frac{\partial x}{\partial u} + \frac{\partial z}{\partial y}\frac{\partial y}{\partial u} \right) + \frac{1}{u^{2}} = - \frac{1}{z^{2}}\left( \frac{\partial z}{\partial x} + \frac{\partial z}{\partial y}\frac{1}{(1 + uv)^{2}} \right) + \frac{1}{u^{2}},$$

利用 $\frac{1}{1 + u\nu} = \frac{y}{x}$ 和 $z(x,y)$ 满足的等式，有

$$\frac{\partial\psi}{\partial u} = - \frac{1}{z^{2}x^{2}}\left( x^{2}\frac{\partial z}{\partial x} + y^{2}\frac{\partial z}{\partial y} \right) + \frac{1}{u^{2}} = - \frac{1}{x^{2}} + \frac{1}{u^{2}} = 0.$$

例 16 设 $z = f(x,y)$ 在 $\mathbf{R}^{2}$ 上有连续的一阶偏导数， $w = w(u,\nu)$ 是由方程组 $u = x^{2} + y^{2}$ $\nu = \frac{1}{x} + \frac{1}{y},z = \mathbf{e}^{w + x + y}$ 所确定的隐函数，试将方程 $y\frac{\partial z}{\partial x} - x\frac{\partial z}{\partial y} = (y - x)z(x \neq y)$ 化为 $\frac{\partial w}{\partial u},\frac{\partial w}{\partial\nu}$ 所满足的一个关系式.

分析 这与上例是同类型问题. 为将 $\frac{\partial w}{\partial u},\frac{\partial w}{\partial\nu}$ 引入所给方程，需将 $z = f(x,y)$ 看着由 $z = \mathbf{e}^{w + x + y}$ $w = w(u,\nu)\ u = u(x,y),\nu = \nu(x,y)$ 复合而成，只需计算 $\frac{\partial z}{\partial x},\frac{\partial z}{\partial y}$ 代入方程化简即可.

解 方法 1 将 $z = f(x,y)$ 看成由 $z = e^{w + x + y},\ w = w(u,\nu)\ u = u(x,y),\nu = \nu(x,y)$ 复合而成，由链式法则有

$$\frac{\partial z}{\partial x} = \frac{\partial f}{\partial x} + \frac{\partial f}{\partial w}\frac{\partial w}{\partial x} = e^{w + x + y} + e^{w + x + y}\left( \frac{\partial w}{\partial u} \cdot \frac{\partial u}{\partial x} + \frac{\partial w}{\partial v} \cdot \frac{\partial v}{\partial x} \right) = z\left( 1 + 2x \cdot \frac{\partial w}{\partial u} - \frac{1}{x^{2}} \cdot \frac{\partial w}{\partial v} \right),$$

利用 $x,y$ 的对称性，有