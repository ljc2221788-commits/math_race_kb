$$ x=acos^{3}t, y=asin^{3}t, t\in [0,2\pi ], $$

利用被积函数与积分曲线的对称性,可简化计算过程。

解 如图 11-1 所示, L 关于 x 轴、y 轴对称, 且 $x^{\frac{4}{3}}+y^{\frac{4}{3}}$ 关于 x, y 是偶函数; 又 L 关于 y = x 对称, 所以, 若记 $L_{1}$ 为 L 在第一象限中的一段, 则

![](wj_v2/rId9.jpg)

$$ \begin{aligned} I&=4\int (x^{\frac{4}{3}}+y^{\frac{4}{3}})ds=8\int x^{\frac{4}{3}}ds \\ &=8\int a^{\frac{4}{3}}\cos ^{4}t\cdot 3asintcostdt=4a^{\frac{7}{3}}. \end{aligned} $$

图11-1

例11-2 求 $I=\oint [(x+2)^{2}+(y-3)^{2}]ds$ ，其中 $L:{\begin{array}{l} x^{2}+y^{2}+z^{2}=R^{2} \\ x+y+z=0 \end{array}$ （ $R>0$ ）。

分析 在 $L$ 方程中, $x,y,z$ 依次轮换, 方程不变, 即 $L$ 满足轮换对称的条件, 于是

$$ I=\oint x^{2}ds=\oint y^{2}ds=\oint z^{2}ds_{\circ } $$

对被积函数作恒等变形,使之能利用对称性以及 L 方程,则可简化积分。

解 利用对称性，

$$ \begin{aligned} I&=\oint (x^{2}+y^{2}+4x-6y+13)ds \\ &=\frac{2}{3}\oint (x^{2}+y^{2}+z^{2})ds-\frac{2}{3}\oint (x+y+z)ds+13\oint ds \\ &=\frac{4\pi }{3}R^{3}+26\pi R_{\circ } \end{aligned} $$

例11-3 求 $I=\oint \frac{|y|}{x^{2}+y^{2}+z^{2}} ds$ ，其中 $L:{\begin{array}{l} x^{2}+y^{2}+z^{2}=4a^{2} \\ x^{2}+y^{2}=2ax \end{array}(z\ge 0,a>0)$ 。

分析 L 的图形如图 11-2 所示, 它在 xOy 平面上的投影曲线为 $x^{2}+y^{2}=2ax$ , 其参数方程为

$x=a(1+\cos t), y=asint, t\in [0,2\pi ]$ 将参数方程代入 $x^{2}+y^{2}+z^{2}=4a^{2}$ 中，可得 $z=asin\frac{t}{2}$ 。利用对称性并将 $L$ 的方程代入被积函数可化简积分。

![](wj_v2/rId12.jpg)

解 利用对称性并将 L 的方程代入被积函数, 可得

图11-2

$I=\frac{2}{4a^{2}}\oint yds=\frac{1}{2a^{2}}\oint yds(L_{1}$ 为 $L$ 在第一象限中的一段）。

因 $L$ 的参数方程为

$$ x=a(1+\cos t), y=asint, z=asin\frac{t}{2}, t\in [0,2\pi ], $$

所以

$$ ds=\sqrt{x^{'2}(t)+y^{'2}(t)+z^{'2}(t)}dt=a\sqrt{1+\cos ^{2}\frac{t}{2}}dt, $$

于是

$$ \begin{aligned} I&=\frac{1}{2a^{2}}\oint yds=\frac{1}{2a^{2}}\int asint\cdot a\sqrt{1+\cos ^{2}\frac{t}{2}}dt \\ &=-\int \sqrt{1+\cos ^{2}\frac{t}{2}}d(1+\cos ^{2}\frac{t}{2})=\frac{2}{3}(2\sqrt{2}-1). \end{aligned} $$

例 11-4 设 L 是平面区域 D 的边界正向曲线, D 的面积为 $\sigma $ , n 是 L 的单位外法矢量: $n=icos\alpha +jsin\alpha $ , 求 $I=\oint (xcos\alpha +ysin\alpha )ds$ 。

分析 由于 L 为抽象曲线, 因而该曲线积分无法直接利用参数式化为定积分计算。因条件中有 D 的面积, 故先将第一型曲线积分改写为第二型曲线积分, 再应用格林公式可得结论。

设 $\tau =\{\omega _{1},\omega _{2}\}$ 是 L 的正向单位切矢量（见图 11-3），则第一型曲线积分与第二型曲线积分的转换公式为

或

$$ \begin{aligned} &\int F\cdot \tau ds=\int F\cdot dr \\ &\int (P\omega _{1}+Q\dot{\omega _{2}})ds=\int Pdx+Qdy. \end{aligned} $$

![](wj_v2/rId15.jpg)

求解的关键是确定 L 的正向单位切矢量 $\tau $ 。

图11-3

解 将 $n=\{\cos \alpha ,\sin \alpha \}$ 按逆时针方向转 $\frac{\pi }{2}$ , 便得 $\tau $ , 即

$$ \tau =\{\cos (\alpha +\frac{\pi }{2}),\sin (\alpha +\frac{\pi }{2})\}=\{-\sin \alpha ,\cos \alpha \}. $$

于是， $I=\oint (xcos\alpha +ysin\alpha )ds=\oint xdy-ydx=\iint 2dxdy=2\sigma .$

例11-5 (1) 证明曲线积分的估计式

$$ |\int Pdx+Qdy|\le LM, $$

其中 L 为 AB 的弧长, $M=\max _{(x,y)\in AB}\sqrt{P^{2}+Q^{2}}$ 。

- 利用上述不等式估计积分

$$ I_{R}=\int \frac{ydx-xdy}{(x^{2}+xy+y^{2})^{2}}, $$

并证明 $\lim _{R\to +\infty }I_{R}=0$ 。

分析 M 表达式中含有 $\sqrt{P^{2}+Q^{2}}$ ，这通常是矢量函数“取模”得到的，此外结果中含有弧长，故先将第二型曲线积分改写为第一型曲线积分的矢量形式，再应用柯西不等式 $(a_{1}b_{1}+a_{2}b_{2})^{2}\le (a_{1}^{2}+a_{2}^{2})(b_{1}^{2}+b_{2}^{2})$ ，易得到结果。

证明（1）因 $\int Pdx+Qdy=\int (P\frac{dx}{ds}+Q\frac{dy}{ds})ds$ ，而

$$ |P\frac{dx}{ds}+Q\frac{dy}{ds}|\le \sqrt{(P^{2}+Q^{2})[(\frac{dx}{ds})^{2}+(\frac{dy}{ds})^{2}]}=\sqrt{P^{2}+Q^{2}}, $$

从而

$$ \begin{aligned} &|\int Pdx+Qdy|\le \int |P\frac{dx}{ds}+Q\frac{dy}{ds}|ds\le \int \sqrt{P^{2}+Q^{2}}ds \\ & \le \int Mds=LM_{\circ } \end{aligned} $$

- 由于 $\max _{(x,y)\in AB}\sqrt{P^{2}+Q^{2}}=\max _{x^{2}+y^{2}=R^{2}}\sqrt{\frac{x^{2}+y^{2}}{(x^{2}+xy+y^{2})^{4}}}=\frac{4}{R^{3}}$ ,

故

$$ |\int \frac{ydx-xdy}{(x^{2}+xy+y^{2})^{2}}|\le 2\pi R\cdot \frac{4}{R^{3}}=\frac{8\pi }{R^{2}}; $$

由于 $|I_{R}|\le \frac{8\pi }{R^{2}}$ ，故 $\lim _{R\to +\infty }I_{R}=0$ 。

类似可证明空间曲线积分的估计式 $|\int Pdx+Qdy+Rdz|\le LM$ ，其中 $L$ 为 $AB$ 的弧长， $M=\max _{(x,y,z)\in AB}\sqrt{P^{2}+Q^{2}+R^{2}}$ 。

[题型11-2] 平面第二型曲线积分的计算

策略 （1）利用曲线的参数式计算。参数式计算是基本方法，设 L 的参数方程为

$$ x=x(t), y=y(t), t:\alpha \to \beta , $$

则 $\int P(x,y)dx+Q(x,y)dy=\int [P(x(t),y(t))x^{'}(t)+Q(x(t),y(t))y^{'}(t)]dt,$

其关键是曲线参数式要容易找到,化成的关于参数的定积分要容易计算;注意定积分的下限和上限始终对应曲线的起点和终点。若所给的直角坐标方程含有乘积项 xy,可考虑用旋转变换(正交变换)找到相应参数方程。

- 利用格林公式计算。设 L 为光滑且自身不相交的闭曲线，D 为 L 所围平面区域，若 $P(x,y)$ 、 $Q(x,y)$ 在 D 上有连续偏导数，则

$$ \oint P(x,y)dx+Q(x,y)dy=\pm \iint (Q_{x}-P_{y})dxdy, $$

其中，L 为正向（反向）曲线时，符号取正（负）。若 L 非封闭，则采取补线的方式，使之封闭，然后再用格林公式。

（3）利用平面路径无关条件计算。若 $Q_{x}=P_{y}$ ，则可选择适当路径（如折线）计算。若原函数方便求出，直接用原函数求曲线积分。

（4）若封闭平面曲线内有“奇点”（即 $Q_{x},P_{y}$ 在该点不连续），先添加若干适当光滑的、充分小的封闭曲线“挖去”这些“奇点”，然后在去掉“奇点”的区域上重复前述方法。

例11-6 设椭圆 $\frac{x^{2}}{4}+\frac{y^{2}}{9}=1$ 在点 $A(1,\frac{3\sqrt{3}}{2})$ 处的切线交 $y$ 轴于点 $B,L$ 是从 $A$ 到 $B$ 的直线段，求 $I=\int (\frac{\sin y}{x+1}-\sqrt{3}y)dx+[\cos yln(x+1)-\sqrt{3}]dy$ 。

分析 首先求出切线方程。但直接化作定积分计算会导致计算过程十分复杂，于是考虑借助于格林公式化作二重积分计算。由于积分曲线不封闭，故采用添补线段法处理。通常添补的辅助线是坐标轴上的线段或与坐标轴平行的线段。这样沿辅助线段的积分至少有 dx=0 或 dy=0，因此在补线上的曲线积分容易算出。

解 容易求得椭圆在点 $A$ 处的切线方程为

$$ y-\frac{3\sqrt{3}}{2}=-\frac{3}{2\sqrt{3}}(x-1), $$

令 $x=0$ ，得点 $B$ 的坐标 $(0,2\sqrt{3})$ ，取点 $C$ 的坐标 $(0,\frac{3\sqrt{3}}{2})$

![](wj_v2/rId18.jpg)

补直线段 $BC:x=0$ (y 从 $2\sqrt{3}$ 到 $\frac{3\sqrt{3}}{2}$ ); CA: $y=\frac{3\sqrt{3}}{2}$ (x 从 0 到 1), 则 $L+BC+CA$ 封闭, 且取逆时针方向 (见图 11-4)。因

图11-4

$$ P_{y}=\frac{\cos y}{x+1}-\sqrt{3},Q_{x}=\frac{\cos y}{x+1},Q_{x}-P_{y}=\sqrt{3}, $$

于是

$$ \oint (\frac{\sin y}{x+1}-\sqrt{3}y)dx+[\cos yln(x+1)-\sqrt{3}]dy=\sqrt{3}\iint dxdy=\frac{3}{4}, $$

而

$$ \int (\frac{\sin y}{x+1}-\sqrt{3}y)dx+[\cos yln(x+1)-\sqrt{3}]dy=\int (-\sqrt{3})dy=\frac{3}{2}; $$

$$ \begin{aligned} \int (\frac{\sin y}{x+1}-\sqrt{3}y)dx+[\cos yln(x+1)-\sqrt{3}]dy&=\int (\frac{\sin \frac{3\sqrt{3}}{2}}{x+1}-\frac{9}{2})dx \\ &=\sin \frac{3\sqrt{3}}{2}ln2-\frac{9}{2}, \end{aligned} $$

所以

$$ I=\frac{15}{4}-\sin \frac{3\sqrt{3}}{2}ln2。 $$

例11-7 计算 $I=\int [\varphi (y)e^{x}-my]dx+[\varphi ^{'}(y)e^{x}-m]dy$ ，其中 $\varphi ,\varphi ^{'}$ 为连续函数， $AmB$ 为连接点 $A(x_{1},y_{1}),B(x_{2},y_{2})$ 的任一路径，它与直线段 $AB$ 围成的区域 $D$ 的面积等于给定值 $S$ 。

分析 由于积分曲线段 AmB 方程未知, 只好补充有向线段形成闭路; 闭路上的积分可以借助格林公式计算, 而减去的有向线段部分恰好可以改写为全微分而求出结果。

解 如图 11-5 所示, 在曲线 AmB 上的积分可以写成闭路 AmBA 上的积分与直线段 AB 上的积分之和, 即 $I=I_{1}+I_{2}$ , 其中

$$ I_{1}=\oint [\varphi (y)e^{x}-my]dx+[\varphi ^{'}(y)e^{x}-m]dy, $$

![](wj_v2/rId21.jpg)

$$ I_{2}=\int [\varphi (y)e^{x}-my]dx+[\varphi ^{'}(y)e^{x}-m]dy, $$

图11-5

由格林公式

$$ \begin{aligned} I_{1}&=\pm \iint \{\frac{\partial }{\partial x}[\varphi ^{'}(y)e^{x}-m]-\frac{\partial }{\partial y}[\varphi (y)e^{x}-my]\}dxdy \\ &=\pm m\iint dxdy=\pm mS. \end{aligned} $$

其中，当 AmBA 为逆时针方向时，取“+”，否则取“-”。

为计算 $I_{2}$ ，将被积函数表达式改写成

$$ \begin{aligned} &[\varphi (y)e^{x}-my]dx+[\varphi ^{'}(y)e^{x}-m]dy \\ &=[\varphi (y)e^{x}-my]dx+[\varphi ^{'}(y)e^{x}-mx]dy+m(x-1)dy \\ &=d[\varphi (y)e^{x}-mxy]+m(x-1)dy, \end{aligned} $$

而

$$ \int d[\varphi (y)e^{x}-mxy]=[\varphi (y)e^{x}-mxy]_{A}^{B}=\varphi (y_{2})e^{x_{2}}-\varphi (y_{1})e^{x_{1}}-m(x_{2}y_{2}-x_{1}y_{1}), $$

因为线段 $AB$ 的方程为 $y=y_{1}+\frac{y_{2}-y_{1}}{x_{2}-x_{1}}(x-x_{1})$ ，故 $dy=\frac{y_{2}-y_{1}}{x_{2}-x_{1}}dx$ 。于是

$$ \begin{aligned} \int m(x-1)dy&=m\frac{y_{2}-y_{1}}{x_{2}-x_{1}}\int (x-1)dx=\frac{m}{2}\frac{y_{2}-y_{1}}{x_{2}-x_{1}}[(x_{2}-1)^{2}-(x_{1}-1)^{2}] \\ &=\frac{m}{2}(y_{2}-y_{1})(x_{1}+x_{2}-2). \end{aligned} $$

将所有结果相加,得

$$ I=\pm mS+\varphi (y_{2})e^{x_{2}}-\varphi (y_{1})e^{x_{1}}-m(x_{2}y_{2}-x_{1}y_{1})+\frac{m}{2}(y_{2}-y_{1})(x_{1}+x_{2}-2)。 $$

例11-8 计算曲线积分 $I=\oint \frac{x dy-y dx}{[(\alpha x+\beta y)^{2}+(\gamma x+\delta y)^{2}]^{n}}(\alpha \delta -\beta \gamma >0)$ ，其中 $L$ 为椭圆 $(\alpha x+\beta y)^{2}+(\gamma x+\delta y)^{2}=1$ 的逆时针方向。

分析 由于所给平面曲线非标准形式(一般指含有乘积项 xy, 几何图形表现为曲线对称轴和坐标轴不重合), 故采用两种方法, 一种方法是选择适当的参数方程直接计算; 另一种方法是用格林公式化为二重积分, 再用一般变换公式求出结果。

解 方法一 由已知条件,先化简被积表达式,得

$$ I=\oint xdy-ydx, $$

由所给的曲线方程形式,可设曲线 L 的参数方程为

$$ {\begin{array}{l} \alpha x+\beta y=\cos t \\ \gamma x+\delta y=\sin t \end{array}(t:0\to 2\pi )。 $$

则

$$ {\begin{array}{l} x=\frac{1}{\alpha \delta -\beta \gamma }(\delta \cos t-\beta \sin t), \\ y=\frac{1}{\alpha \delta -\beta \gamma }(\alpha \sin t-\gamma \cos t), \end{array} $$

所以

$$ \begin{aligned} I&=\int \frac{1}{\alpha \delta -\beta \gamma }(\delta \cos t-\beta \sin t)d[\frac{1}{\alpha \delta -\beta \gamma }(\alpha \sin t-\gamma \cos t)] \\ &-\int \frac{1}{\alpha \delta -\beta \gamma }(\alpha \sin t-\gamma \cos t)d[\frac{1}{\alpha \delta -\beta \gamma }(\delta \cos t-\beta \sin t)]. \end{aligned} $$

再由 $[0,2\pi ]$ 上三角函数系1, $\sin x,\cos x,sin2x,cos2x,\cdots $ 的正交性,可得

$$ I=\frac{1}{(\alpha \delta -\beta \gamma )^{2}}\int (\alpha \delta -\beta \gamma )dt=\frac{2\pi }{\alpha \delta -\beta \gamma }。 $$

方法二 由格林公式, 得

$$ I=\oint xdy-ydx=2\iint dxdy, $$

其中 $D$ 是曲线 $L$ 所围区域，这是一个非标准椭圆区域。为求出其面积，需作下面的一般变换。

令 ${\begin{array}{l} u=\alpha x+\beta y, \\ v=\gamma x+\delta y, \end{array}$ 则

[Unreadable]

$$ \frac{\partial (x,y)}{\partial (u,v)}=\frac{1}{\frac{\partial (u,v)}{\partial (x,y)}}=\frac{1}{|\begin{matrix} \alpha  & \beta  \\ \gamma  & \delta  \end{matrix}|}=\frac{1}{\alpha \delta -\beta \gamma }, $$

且将区域 $D$ 化为圆域 $D^{'}:u^{2}+v^{2}\le 1$ ，所以

于是

$$ \begin{aligned} &\iint f(x,y)dxdy=\iint f[x(u,v),y(u,v)]|\frac{\partial (x,y)}{\partial (u,v)}|dudv, \\ &  I=\frac{2}{\alpha \delta -\beta \gamma }\iint dudv=\frac{2\pi }{\alpha \delta -\beta \gamma }. \end{aligned} $$

注 方法一是计算曲线积分的基本方法,但由于曲线方程是非标准方程,计算过程显得较复杂;而方法二通过格林公式转换后,积分化为很简单的形式,易通过一般变换求得其结果。

例11-9 设 $I(r)=\oint \frac{x dy-y dx}{(x^{2}+y^{2})^{k}}$ , 其中 $k$ 为常数, $L$ 为曲线 $x^{2}+xy+y^{2}=r^{2}$ , 依逆时针方向, 求 $\lim _{r\to +\infty }I(r)$ 。

分析 因为所给积分曲线为非标准形式,故先作变换去掉乘积项后,易知曲线的参数方程,从而计算结果。

解 作变换 $x=u+v,y=u-v$ ，将 $L$ 的方程化为

$$ \frac{u^{2}}{(\frac{r}{\sqrt{3}})^{2}}+\frac{v^{2}}{r^{2}}=1, $$

从而 $L$ 的参数方程为 $u=\frac{r}{\sqrt{3}}\cos \theta ,v=rsin\theta ,\theta \in [-\pi ,\pi ]$ ，故

$$ x=\frac{r}{\sqrt{3}}\cos \theta +rsin\theta , y=\frac{r}{\sqrt{3}}\cos \theta -rsin\theta , $$

于是

$$ \begin{aligned} I(r)&=\oint \frac{xdy-ydx}{(x^{2}+y^{2})^{k}}=\frac{2^{1-k}3^{k-\frac{1}{2}}}{r^{2(k-1)}}\int \frac{d\theta }{(\cos ^{2}\theta +3\sin ^{2}\theta )^{k}} \\ &=\frac{2^{2-k}3^{k-\frac{1}{2}}}{r^{2(k-1)}}\int \frac{d\theta }{(\cos ^{2}\theta +3\sin ^{2}\theta )^{k}}. \end{aligned} $$

因此，当 $k>1$ 时，有

$$ \lim_{r\to +\infty }I(r)=\lim_{r\to +\infty }\frac{2^{2-k}3^{k-\frac{1}{2}}}{r^{2(k-1)}}\int \frac{d\theta }{(\cos ^{2}\theta +3\sin ^{2}\theta )^{k}}=0; $$

当 $k<1$ 时，有

$$ \lim_{r\to +\infty }I(r)=\lim_{r\to +\infty }\frac{2^{2-k}3^{k-\frac{1}{2}}}{r^{2(k-1)}}\int \frac{d\theta }{(\cos ^{2}\theta +3\sin ^{2}\theta )^{k}}=+\infty ; $$

当 $k=1$ 时，有

$$ \begin{aligned} \lim_{r\to +\infty }I(r)&=2\sqrt{3}\int \frac{d\theta }{\cos ^{2}\theta +3\sin ^{2}\theta }=4\sqrt{3}\int \frac{d\theta }{\cos ^{2}\theta +3\sin ^{2}\theta } \\ &=4\int \frac{d(\sqrt{3}\tan \theta )}{1+(\sqrt{3}\tan \theta )^{2}}=4\arctan (\sqrt{3}\tan \theta )|_{0}^{\frac{\pi }{2}}=2\pi . \end{aligned} $$

[题型11-3] 空间第二型曲线积分

[题至11-5]一空间第一方程 策略 先考虑将积分曲线化为参数方程直接计算,其次考虑用斯托克斯公式或其他方法计算。对空间曲线 ${\begin{array}{l} F(x,y,z)=0, \\ G(x,y,z)=0, \end{array}$ 可用以下3种方法求得参数方程。

- 从 ${\begin{array}{l} F(x,y,z)=0, \\ G(x,y,z)=0 \end{array}$ 中解出两个变量。不妨设可解出 $y,z$ ，则参数方程为

$$ x=x, y=y(x), z=z(x)。 $$

- 从 ${\begin{array}{l} F(x,y,z)=0, \\ G(x,y,z)=0 \end{array}$ 中消去一个变量，如消去 $z$ ，得平面曲线 $f(x,y)=0$ ，这实际上是空间曲线在 $xOy$ 平面上的投影。先写出 $f(x,y)=0$ 的参数方程 $x=x(t)$ ， $y=y(t)$ ，然后代入原方程中的某一个方程，得 $z=z(t)$ 。空间曲线的参数方程为

$$ x=x(t), y=y(t), z=z(t)。 $$

- 将柱面坐标或球面坐标代入, 得

或

$$ {\begin{array}{l} F(rcos\theta ,rsin\theta ,z)=0, \\ G(rcos\theta ,rsin\theta ,z)=0, \end{array}{\begin{array}{l} F(\rho \sin \varphi \cos \theta ,\rho \sin \varphi \sin \theta ,\rho \cos \varphi )=0, \\ G(\rho \sin \varphi \cos \theta ,\rho \sin \varphi \sin \theta ,\rho \cos \varphi )=0, \end{array} $$

若能将其中两个变量表示成另一个变量的函数,也可得到参数方程。

若空间曲线方程为 ${\begin{array}{l} F(x,y,z)=0, \\ Ax+By+Cz+D=0(C\ne 0), \end{array}$ 则可以通过其中的平面方程解出 $z$ ，将原曲线积分化作 $xOy$ 平面上的第二型曲线积分，简化计算。这种方法称为“降维法”。

例11-10 求 $I=\oint (z-y)dx+(x-z)dy+(x-y)dz$ ，其中 $L:{\begin{array}{l} x^{2}+y^{2}=1, \\ x-y+z=2, \end{array}$ 且从 $z$ 轴正方向看， $L$ 取顺时针方向。

解 方法一 用参数方程直接化作定积分。不难得到 $L$ 的参数方程为

$$ {\begin{array}{l} x=\cos t \\ y=\sin t \\ z=2-\cos t+\sin t \end{array}(t从2\pi 到0), $$

所以

$$ \begin{aligned} I&=-\int [(2-\cos t)(-\sin t)+(2\cos t-\sin t-2)\cos t+(\cos t-\sin t)(\sin t+\cos t)]dt \\ &=-\int (-2\cos t-2\sin t+3\cos ^{2}t-\sin ^{2}t)dt=-\int (1+2cos2t)dt=-2\pi 。 \end{aligned} $$

方法二 利用斯托克斯公式化为第二型曲面积分。由于从 $z$ 轴正向看去， $L$ 取顺时针方向，依右手规则，取 $L$ 所围成的平面 $x-y+z=2$ 的下侧为积分曲面 $S,S$ 的单位法矢量为 $n=\{-\frac{1}{\sqrt{3}},\frac{1}{\sqrt{3}},-\frac{1}{\sqrt{3}}\}$ 。于是

$$ \begin{aligned} I&=-\frac{1}{\sqrt{3}}\iint |\begin{matrix} 1 & -1 & 1 \\ \frac{\partial }{\partial x} & \frac{\partial }{\partial y} & \frac{\partial }{\partial z} \\ z-y & x-z & x-y \end{matrix}|dS=-\frac{1}{\sqrt{3}}\iint 2\sqrt{3}dxdy \\ &=-2\pi (dS=\sqrt{3}dxdy)。 \end{aligned} $$

方法三 代入平面方程,化成平面曲线积分。记 $L_{1}$ 为 $L$ 在 $xOy$ 平面上的投影,取顺时针方向,将 $z=2-x+y$ 代入,得

$$ \begin{aligned} I&=\oint (2-x+y-y)dx+(x-2+x-y)dy+(x-y)(-dx+dy) \\ &=\oint (2-2x+y)dx+(3x-2-2y)dy=-\iint (3-1)dxdy=-2\pi 。 \end{aligned} $$

例11-11 设曲线 $\Gamma $ 为曲面 $x^{2}+y^{2}+2z^{2}=a^{2}$ 和平面 $x+y+z=0$ 的交线。若曲线取逆时针方向，求力 $F=\{x-y,y-z,z-x\}$ 绕 $\Gamma $ 一周所做的功。

分析 该题的困难在于无论是用“降维法”还是用斯托克斯公式,最后都要涉及在坐标面的投影是非标准型方程的问题。需通过变换将平面曲线化为标准型再求其面积。

解 方法一 由功的定义,知

$$ W=\oint F\cdot ds=\oint (x-y)dx+(y-z)dy+(z-x)dz, $$

记 $L:{\begin{array}{l} x^{2}+y^{2}+2(x+y)^{2}=a^{2}, \\ z=0 \end{array}$ 为 $\Gamma $ 在 $xOy$ 平面上的投影且取逆时针方向，将 $z=-x-y,dz=-dx-dy$ 代入，得

$$ W=\oint 3xdx+3(x+y)dy=3\iint dxdy(D:3x^{2}+4xy+3y^{2}\le a^{2})。 $$

做代换 ${\begin{aligned} u&=x+\frac{2}{3}y \\ v&=\frac{\sqrt{5}}{3}y \end{aligned}$ 或 ${\begin{aligned} x&=u-\frac{2}{\sqrt{5}}y \\ y&=\frac{3}{\sqrt{5}}v \end{aligned}$ ，则 $|J|=\frac{3}{\sqrt{5}}$ ，积分区域 D 变为 $D^{'}:u^{2}+v^{2}\le \frac{a^{2}}{3}$

所以

$$ W=3\cdot \frac{3}{\sqrt{5}}\iint dxdy=\frac{3}{\sqrt{5}}\pi a^{2}。 $$

注 对 $3x^{2}+4xy+3y^{2}=a^{2}$ 作正交变化也是不错的选择。

记 $f=3x^{2}+4xy+3y^{2}$ ，其对应矩阵为 $A=(\begin{matrix} 3 & 2 \\ 2 & 3 \end{matrix})$ 。由

$$ |A-\lambda E|=|\begin{matrix} 3-\lambda  & 2 \\ 2 & 3-\lambda  \end{matrix}|=(1-\lambda )(5-\lambda ), $$

得特征值为 $\lambda _{1}=5,\lambda _{2}=1$ ，对应的正交特征矢量为

$$ \xi _{1}=\frac{1}{\sqrt{2}}(\frac{1}{1}), \xi _{2}=\frac{1}{\sqrt{2}}(\frac{-1}{1}), $$

相应的正交变换为 $x=\frac{1}{\sqrt{2}}(u-v),y=\frac{1}{\sqrt{2}}(u+v)$ ，代入 $f$ ，得 $f=5u^{2}+v^{2}$ ，从而区域 $D$ 的面积为 $\frac{1}{\sqrt{5}}\pi a^{2}$ 。

方法二 设 $\Sigma $ 是由 $\Gamma $ 张成的且以 $\Gamma $ 为边界的曲面，方向朝上，由公式，得

$$ W=\iint |\begin{matrix} dydz & dzdx & dxdy \\ \frac{\partial }{\partial x} & \frac{\partial }{\partial y} & \frac{\partial }{\partial z} \\ x-y & y-z & z-x \end{matrix}|=\iint dydz+dzdx+dxdy. $$

由 $z=-x-y$ ，得 $z_{x}^{'}=-1,z_{y}^{'}=-1$ 。用“统一投影法”得

$$ W=\iint (1+1+1)dxdy=3\iint dxdy=\frac{3}{\sqrt{5}}\pi a^{2}, $$

其中最后一个等号用了方法一关于 $D$ 的面积的结论。

[题型11-4]曲线积分与路径无关的条件的应用

策略 先判断平面曲线积分是否与路径无关,若无关则可求出待定函数(如果存在)或选择合适的路径计算曲线积分。

例11-12 已知曲线积分 $\int \frac{1}{\varphi (x)+y^{2}}(x dy-y dx)=A$ （常数），其中 $\varphi (x)$ 是可导函数且 $\varphi (1)=1,L$ 是绕原点 $(0,0)$ 一周的任意正向闭曲线，试求出 $\varphi (x),A$ 。

分析 原积分曲线所围区域含有奇点 $(0,0)$ 。故先证明题设条件下曲线积分与路径无关，从而求出 $\varphi (x)$ ，再取适当路径求出A。

解 如图 11-6 所示, 在平面上任取一条不经过原点, 也不包含原点的正向闭曲线 C, 在 C 上任取两点 M, N, 分别作两条包含原点的曲线 $\vec{MRNPM}$ 和 $\vec{MRNQM}$ 。由于

![](wj_v2/rId24.jpg)

$$ \begin{array}{l} \int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx) \\ =A=\int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx), \end{array} $$

图11-6

即

所以

$$ \begin{array}{l} \int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx)+\int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx) \\ =\int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx)+\int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx), \\ \int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx)-\int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx) \\ =\int \frac{1}{\varphi (x)+y^{2}}(xdy-ydx)=\oint \frac{1}{\varphi (x)+y^{2}}(xdy-ydx)=0, \end{array} $$

由 $C$ 的任意性知，积分与路径无关，所以 $\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}$ ，即

$$ \frac{-\varphi (x)+y^{2}}{[\varphi (x)+y^{2}]^{2}}=\frac{\varphi (x)+y^{2}-x\varphi ^{'}(x)}{[\varphi (x)+y^{2}]^{2}},得-\varphi (x)+y^{2}=\varphi (x)+y^{2}-x\varphi ^{'}(x), $$

由此可解得 $\varphi (x)=x^{2}$ 。

为计算 $A$ ，可令 $L:x^{2}+y^{2}=1$ ，取正向，所围区域记为 $D$ ，则

$$ A=\int \frac{xdy-ydx}{x^{2}+y^{2}}=\int xdy-ydx_{\circ } $$

再由格林公式, 得

$$ A=2\iint dxdy=2\pi 。 $$

例11-13 设函数 $u(x,y),v(x,y)$ 具有一阶连续偏导数，且满足 $\frac{\partial u}{\partial x}=\frac{\partial v}{\partial y},\frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x}$ ，证明： $\oint \frac{1}{x^{2}+y^{2}}[(xv-yu)dx+(xu+yv)dy]=2\pi u(0,0)$ ，其中 $C$ 为包围原点的正向闭曲线。

分析 因为所给积分曲线方程未知,故先证明题设条件下曲线积分与路径无关,再选择适当的积分路径计算。

证明 设 $P=\frac{xv-yu}{x^{2}+y^{2}},Q=\frac{xu+yv}{x^{2}+y^{2}}$ , 则

$$ P_{y}=\frac{1}{(x^{2}+y^{2})^{2}}[(xv_{y}-u-yu_{y})(x^{2}+y^{2})-2y(xv-yu)], $$

$$ Q_{x}=\frac{1}{(x^{2}+y^{2})^{2}}[(u+xu_{x}+yv_{x})(x^{2}+y^{2})-2x(xu+yv)], $$

将已知 $u_{x}=v_{y},u_{y}=-v_{x}$ 代入上式，从而有，当 $(x,y)\ne (0,0)$ 时， $P_{y}=Q_{x}$ ，故当 $(x,y)\ne (0,0)$ 时，积分与路径无关。

取 $C_{1}:x^{2}+y^{2}=\varepsilon ^{2}$ ，正向且含在 $C$ 内， $C,C_{1}$ 所围区域为 $D,C_{1}$ 所围区域为 $D_{1}$ （见图11-7），由格林公式得

![](wj_v2/rId27.jpg)

$$ \begin{aligned} I&=\oint \frac{1}{x^{2}+y^{2}}[(xv-yu)dx+(xu+yv)dy] \\ & +\oint \frac{1}{x^{2}+y^{2}}[(xv-yu)dx+(xu+yv)dy] \\ &=\iint 0dxdy+\oint \frac{1}{x^{2}+y^{2}}[(xv-yu)dx+(xu+yv)dy] \\ &=\oint \frac{1}{x^{2}+y^{2}}[(xv-yu)dx+(xu+yv)dy] \\ &=\frac{1}{\varepsilon ^{2}}\iint [2u+x(u_{x}-v_{y})+y(v_{x}+u_{y})]dxdy \\ &=\frac{1}{\varepsilon ^{2}}\iint 2udxdy=\frac{2}{\varepsilon ^{2}}\cdot u(\xi ,\eta )\cdot \pi \varepsilon ^{2}=2\pi u(\xi ,\eta ), \end{aligned} $$

图11-7

其中， $(\xi ,\eta )$ 为 $D_{1}$ 内某一点。上式两边取极限，得

$$ I=\lim_{\varepsilon \to 0}I=\lim_{\varepsilon \to 0}2\pi u(\xi ,\eta )=2\pi u(0,0)。 $$

[题型11-5] 综合题

例11-14 若 $\Delta u=\frac{\partial ^{2}u}{\partial x^{2}}+\frac{\partial ^{2}u}{\partial y^{2}}=0$ ，则称 $u=u(x,y)$ 为调和函数。

- 证明 $u=u(x,y)$ 为调和函数的充要条件是 $\oint \frac{\partial u}{\partial n}ds=0$ ，其中 $L$ 为任意封闭

曲线, $\frac{\partial u}{\partial }$ 为沿曲线L的外法线方向。

- 设 $u=u(x,y)$ 在单连通区域 $G$ 内是调和函数，记 $v(x,y)=\int \frac{\partial u}{\partial n}ds$ ，证明 $v(x,y)$ 在 $G$ 内也是调和函数。

分析 本题关键是要将函数 $u=u(x,y)$ 沿曲线 $L$ 的外法线方向的方向导数沿曲线 $L$ 的第一型曲线积分化为第二型曲线积分，再由格林公式转换为二重积分。

证明 （1）由格林公式，得

$$ \oint \frac{\partial u}{\partial n}ds=\oint u_{x}dy-u_{y}dx=\iint (u_{xx}+u_{yy})dxdy, $$

显然，由上式即知 $u=u(x,y)$ 为调和函数的充要条件是 $\oint \frac{\partial u}{\partial n}ds=0$ 。

- 由(1)知曲线积分 $\int \frac{\partial u}{\partial n}ds$ 与路径无关, 可选积分路径为折线: $(x_{0},y_{0})\to (x,y_{0})\to (x,y)$ , 于是

$$ v(x,y)=\int \frac{\partial u}{\partial n}ds=\int u_{x}dy-u_{y}dx=\int -u_{y}dx+\int u_{x}dy, $$

所以 $v_{x}=-u_{y},v_{y}=u_{x};v_{xx}=-u_{yx},v_{yy}=u_{xy},v_{xx}+v_{yy}=-u_{yx}+u_{xy}=0$ ; 故 $v(x,y)$ 在 G 内也是调和函数。

例11-15 设函数 $f(x,y)$ 在区域 $D:x^{2}+y^{2}\le 1$ 上有二阶连续偏导数，且 $\frac{\partial ^{2}f}{\partial x^{2}}+\frac{\partial ^{2}f}{\partial y^{2}}=e^{-(x^{2}+y^{2})}$ 。证明： $\iint (x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y})dxdy=\frac{\pi }{2e}$ 。

分析关键是要将条件等式左边 $\frac{\partial ^{2}f}{\partial x^{2}}+\frac{\partial ^{2}f}{\partial y^{2}}$ 理解为曲线积分 $\oint \frac{\partial f}{\partial x}dy-\frac{\partial f}{\partial y}dx$ 应用格林公式的结果。为此通过一系列的转换，将目标等式的左边导出含有形式 $\oint \frac{\partial f}{\partial x}dy-\frac{\partial f}{\partial y}dx$ 的积分。

证明 令 $x=rcos\theta ,y=rsin\theta $ ，则

$$ \iint (x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y})dxdy=\int d\theta \int (rcos\theta \frac{\partial f}{\partial x}+rsin\theta \frac{\partial f}{\partial y})rdr, $$

交换积分次序,得

$$ \iint (x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y})dxdy=\int rdr\int (rcos\theta \frac{\partial f}{\partial x}+rsin\theta \frac{\partial f}{\partial y})d\theta 。 $$

若记 $L_{r}$ 为半径为 $r$ 的正向圆周 $x^{2}+y^{2}=r^{2},D_{r}$ 为 $L_{r}$ 所围区域（见图11-8），则

$$ \begin{aligned} \iint (x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y})dxdy&=\int rdr\int (rcos\theta \frac{\partial f}{\partial x}+rsin\theta \frac{\partial f}{\partial y})d\theta  \\ &=\int rdr[\oint (\frac{\partial f}{\partial x}dy-\frac{\partial f}{\partial y}dx)] \end{aligned} $$

$$ \begin{array}{l} =\int rdr\iint (\frac{\partial ^{2}f}{\partial x^{2}}+\frac{\partial ^{2}f}{\partial y^{2}})dxdy \\ =\int rdr\iint e^{-(x^{2}+y^{2})}dxdy \\ =\int r(\int dt\int e^{-s^{2}}sds)dr \\ =2\pi \int r(\int e^{-s^{2}}sds)dr=\frac{\pi }{2e}. \end{array} $$

![](wj_v2/rId30.jpg)

例11-16 设 $f(x,y)$ 为具有二阶连续偏导数的

图11-8

二次齐次函数，即对任何 $x,y,t$ 有 $f(tx,ty)=t^{2}f(x,y)$ 成立。

- 证明: $(x\frac{\partial }{\partial x}+y\frac{\partial }{\partial y})^{2}f(x,y)=2f(x,y)$ ;

- 设 D 是由 $L:x^{2}+y^{2}=4$ 所围成的闭区域, 证明:

$$ \oint f(x,y)ds=\iint div(gradf(x,y))d\sigma 。 $$

分析 本题涉及齐次函数、梯度、方向导数、格林公式的综合应用。

证明 （1）由方程 $f(tx,ty)=t^{2}f(x,y)$ 两边对 t 求导，得

$$ xf_{1}(tx,ty)+yf_{2}(tx,ty)=2tf(x,y), $$

继续对 $t$ 求导得

$$ x^{2}f_{11}(tx,ty)+2xyf_{12}(tx,ty)+y^{2}f_{22}(tx,ty)=2f(x,y), $$

两边同乘 $t^{2}$ 得

$$ (tx)^{2}f_{11}(tx,ty)+2(tx)(ty)f_{12}(tx,ty)+(ty)^{2}f_{22}(tx,ty)=2t^{2}f(x,y)=2f(tx,ty), $$

由此得

$$ x^{2}f_{xx}(x,y)+2xyf_{xy}(x,y)+y^{2}f_{yy}(x,y)=2f(x,y), $$

即

$$ (x\frac{\partial }{\partial x}+y\frac{\partial }{\partial y})^{2}f(x,y)=2f(x,y)。 $$

- 由式 $xf_{1}(tx,ty)+yf_{2}(tx,ty)=2tf(x,y)$ 得

$$ txf_{1}(tx,ty)+tyf_{2}(tx,ty)=2t^{2}f(x,y)=2f(tx,ty), $$

即

$$ xf_{x}(x,y)+yf_{y}(x,y)=2f(x,y), $$

而 $div(gradf(x,y))=f_{xx}+f_{yy}, \oint f(x,y)ds=\frac{1}{2}\oint [xf_{x}+yf_{y}]ds,$

由 $L:x^{2}+y^{2}=4$ 得单位外法矢量 $n^{\circ }=\frac{1}{2}\{x,y\}$ ，故沿 $L$ 正向的单位切矢量为 $\tau ^{\circ }=\frac{1}{2}\{-y,x\}$ ，又恒有 $\tau ^{\circ }=\{\frac{dx}{ds},\frac{dy}{ds}\}$ ，所以

$$ \oint f(x,y)ds=\frac{1}{2}\oint [xf_{x}+yf_{y}]ds=\oint f_{x}dy-f_{y}dx, $$

再由格林公式得

$$ \oint f(x,y)ds=\oint f_{x}dy-f_{y}dx=\iint (f_{xx}+f_{yy})d\sigma =\iint div(gradf(x,y))d\sigma 。 $$

11.3 精选备赛练习

11.1 (1) 设 $f(x,y)$ 为连续函数，且对任意平面曲线 $C$ 都有 $\oint f(x,y)ds=0$ ，证明： $f(x,y)\equiv 0$ 。

- 设 $f(x,y,z)$ 为连续函数，且对任意空间曲面 $\Sigma $ 都有 $\iint f(x,y,z)d\sigma =0$ 。证明： $f(x,y,z)\equiv 0$ 。

- 设 $P(x,y)$ , $Q(x,y)$ 有连续偏导数，且对任意封闭曲线 C，有 $\int P dx+Q dy=0$ 。证明： $\frac{\partial P}{\partial y}-\frac{\partial Q}{\partial x}\equiv 0$ 。

11.2 （1）设 $\Gamma $ 为自点 $A(x_{1},y_{1},z_{1})$ 到点 $B(x_{2},y_{2},z_{2})$ 的有向光滑曲线弧，函数 $f(x),g(y),h(z)$ 连续。证明：

$$ \int f(x)dx=\int f(x)dx; \int g(y)dy=\int g(y)dy; \int h(z)dz=\int h(z)dz. $$

- 设 L 为自点 $A(x_{1},y_{1})$ 到点 $B(x_{2},y_{2})$ 的有向光滑曲线， $f(u)$ 为连续函数， $u_{1}=x_{1}y_{1},u_{2}=x_{2}y_{2}$ 。证明： $\int f(xy)(ydx+xdy)=\int f(u)du$ 。

- 设 $L$ 为自点 $A(x_{1},y_{1})$ 到点 $B(x_{2},y_{2})$ 的有向光滑曲线, $\varphi (x,y)$ 有连续偏导数, $f(u)$ 为连续函数, $\varphi (x_{1},y_{1})=u_{1}$ , $\varphi (x_{2},y_{2})=u_{2}$ 。证明:

$$ \int f[\varphi (x,y)](\varphi _{x}^{'}dx+\varphi _{y}^{'}dy)=\int f(u)du. $$

11.3 设有向光滑曲线弧 $\Gamma $ 在 $xOy$ 平面上的投影曲线为 $L$ , 其正向与 $\Gamma $ 的正向相应, 且 $\Gamma $ 在光滑曲面 $z=\varphi (x,y)$ 上, 函数 $P(x,y,z),Q(x,y,z),R(x,y,z)$ 连续。证明:

$$ \begin{aligned} (1)\int P(x,y,z)dx+Q(x,y,z)dy&=\int P[x,y,\varphi (x,y)]dx+Q[x,y, \\ \varphi (x,y)]dy; \end{aligned} $$

$$ \int R(x,y,z)dz=\int R[x,y,\varphi (x,y)](\varphi _{x}^{'}dx+\varphi _{y}^{'}dy)。 $$

11.4 设当 $\alpha \to 0$ 时， $I_{\alpha }=\oint \frac{ydx-xdy}{(x^{2}+y^{2}+xy)^{2}}$ （其中 $C$ 为有向圆周 $x^{2}+y^{2}=\frac{1}{\alpha ^{2}}$ ）。证明： $I_{\alpha }$ 与 $\alpha ^{2}$ 为同阶无穷小量。

11.5 设空间曲线 $C$ 由立方体: $0\le x\le 1,0\le y\le 1,0\le z\le 1$ 的表面与平面 $x+y+z=3/2$ 相截而成。计算: $|\oint (z^{2}-y^{2})dx+(x^{2}-z^{2})dy+(y^{2}-x^{2})dz|$ 。

11.6 设 $f(x)$ 在 $(-\infty ,+\infty )$ 内具有连续导数，求 $I=\int \frac{1+y^{2}f(xy)}{y}dx+\frac{x}{y^{2}}[y^{2}f(xy)-1]dy$ ，其中 $L$ 是从点 $A(3,2/3)$ 到点 $B(1,2)$ 的直线段。

11.7 求 $I=\oint (y^{2}+z^{2})dx+(z^{2}+x^{2})dy+(x^{2}+y^{2})dz$ ，其中 $L$ 是球面 $x^{2}+y^{2}+z^{2}=2bx$ 与柱面 $x^{2}+y^{2}=2ax(b>a>0)$ 的交线 $(z\ge 0)$ 。 $L$ 的方向规定为沿 $L$ 的方向运动时，从 $z$ 轴正向往负向看，曲线 $L$ 所围的部分总在左边。

11.8 设函数 $f(x),g(x)$ 具有二阶连续导数。曲线积分

$$ \oint [y^{2}f(x)+2ye^{x}+2yg(x)]dx+2[yg(x)+f(x)]dy=0, $$

其中 C 为平面上任一简单封闭曲线。

- 求 $f(x),g(x)$ 使 $f(0)=g(0)=0$ ;

- 计算沿任一条曲线从点 $(0,0)$ 到点 $(1,1)$ 的积分。

11.9 设 $P(x,y),Q(x,y)$ 具有一阶连续偏导数，且对任意实数 $x_{0},y_{0}$ 和任意正实数 $R$ 皆有 $\int P(x,y)dx+Q(x,y)dy=0$ ，其中 $L$ 是半圆： $y=y_{0}+\sqrt{R^{2}-(x-x_{0})^{2}}$ 。证明： $P(x,y)\equiv 0,\frac{\partial Q}{\partial x}\equiv 0$ 。

11.10 设 $L$ 是不经过点 $(2,0),(-2,0)$ 的分段光滑简单闭曲线，试就 $L$ 的不同情形计算曲线积分

$$ I=\oint [\frac{y}{(2-x)^{2}+y^{2}}+\frac{y}{(2+x)^{2}+y^{2}}]dx+[\frac{2-x}{(2-x)^{2}+y^{2}}-\frac{2+x}{(2+x)^{2}+y^{2}}]dy。 $$

11.11 已知函数 $f(x,y)$ 有一阶连续偏导数，曲线积分 $\int f(x,y) dx+xcosy dy=t^{2}$ 与路径无关，求 $f(x,y)$ 。

11.12 设 $\varphi ,\psi $ 有连续导数，对平面上任意一条分段光滑曲线 $L$ ，积分 $I=\int 2[x\varphi (y)+\psi (y)]dx+[x^{2}\psi (y)+2xy^{2}-2x\varphi (y)]dy$ 与路径无关。

- 当 $\varphi (0)=-2,\psi (0)=1$ 时，求 $\varphi (x),\psi (x)$ ;

- 设 L 是从点 $(0,0)$ 到点 $(\pi ,\pi /2)$ 的分段光滑曲线，求 I。

11.13 设 $f(x)$ 连续可导, $f(1)=1$ , $G$ 为不含原点的单连通区域。任取 $M,N\in G$ , 在 $G$ 内曲线积分 $\int \frac{1}{2x^{2}+f(y)}(ydx-xdy)$ 与路径无关。

- 求 $f(x)$ ;

- 求 $\int \frac{1}{2x^{2}+f(y)}(ydx-xdy)$ ，其中 $\Gamma :x^{\frac{2}{3}}+y^{\frac{2}{3}}=a^{\frac{2}{3}}$ ，取正向。

11.14 设 $f(u)$ 为连续函数, C 为 xOy 平面上分段光滑闭曲线, 证明:

$$ \oint f(x^{2}+y^{2})(xdx+ydy)=0。 $$

11.15 设曲线 $L:x^{2}+y^{2}+x+y=0$ 的方向为逆时针，证明：

$$ \frac{\pi }{2}<\int -ysinx^{2}dx+xcosy^{2}dy<\frac{\pi }{\sqrt{2}}。 $$

11.16 设 $\Gamma $ 是两球 $x^{2}+y^{2}+z^{2}=1$ 与 $x^{2}+y^{2}+z^{2}=2z$ 的交线，其方向与 $z$ 周的正向满足右手法则，求 $I=\oint |y-x|dy+zdz$ 。

11.17 若对平面上任何简单闭曲线 $C$ 恒有 $\oint 2xyf(x^{2})dx+[f(x^{2})-x^{4}]dy=0$ ，其中 $f(x)$ 在 $(-\infty ,+\infty )$ 上有连续的一阶导数，且 $f(0)=2$ ，试求：

- $f(x)$ ;

- $\int 2xyf(x^{2})dx+[f(x^{2})-x^{4}]dy$ 。

11.18 设 $u(x,y)$ 在圆盘 $D:x^{2}+y^{2}<1$ 内有二阶连续偏导数，且 $\frac{\partial ^{2}u}{\partial x^{2}}+\frac{\partial ^{2}u}{\partial y^{2}}=e^{-(x^{2}+y^{2})}$ ，证明： $\int \frac{\partial u}{\partial n}ds=\pi (1-e^{-1})$ （ $n$ 是 $C$ 的外单位法矢量）。

11.19 求 $I=\oint \frac{(x+y)dx-(x-y)dy}{x^{2}+y^{2}}$ , 其中 $C$ 是绕原点两周的正向闭曲线。

11.20 计算曲线积分 $I=\oint (z-y) dx+(x-z) dy+(x-y) dz$ ，其中 $C$ 是两曲面 $x^{2}+y^{2}=1,x-y+z=2$ 的交线，从 $z$ 轴正向往负向看 $C$ 是顺时针。

11.21 计算 $I=\oint (y^{2}-z^{2}) dx+(2z^{2}-x^{2}) dy+(3x^{2}-y^{2}) dz$ ，其中 $C$ 是平面 $x+y+z=2$ 与柱面 $|x|+|y|=1$ 的交线，从 $z$ 轴正向往负向看 $C$ 是逆时针。

11.22 已知平面区域 $D=\{(x,y)|0\le x\le \pi ,0\le y\le \pi \}$ , $L$ 为 $D$ 的边界, 试证:

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\oint xe^{-\sin y}dy-ye^{\sin x}dx; $$

- $\oint xe^{\sin y}dy-ye^{-\sin x}dx\ge \frac{41}{16}\pi ^{2}$ 。

11.23 已知方程 $(6y+x^{2}y^{2})dx+(8x+x^{3}y)dy=0$ 的两边乘以 $y^{3}f(x)$ 后成为全微分方程。试求出可导函数 $f(x)$ ，并解此微分方程。

11.24 确定常数 $\lambda $ ，使在右半平面 $x>0$ 上的矢量 $A(x,y)=2xy(x^{4}+y^{2})^{\lambda }i-x^{2}(x^{4}+y^{2})^{\lambda }j$ 为某二元函数 $u(x,y)$ 的梯度，并求 $u(x,y)$ 。

11.25 设 $C$ 是圆周 $(x-1)^{2}+(y-1)^{2}=1$ 的正向边界曲线， $f(x)$ 为大于零的连续函数。证明： $\oint xf(y)dy-\frac{y}{f(x)}dx\ge 2\pi $ 。

11.26 设 L 是以点 $(1,0)$ 为中心，以 R 为半径的圆周，取逆时针方向，R>1。证明：

- $I=\oint \frac{x dy-y dx}{4x^{2}+y^{2}}=\pi $ ;

$$ I=\oint \frac{xdy-ydx}{a^{2}x^{2}+b^{2}y^{2}}=\frac{2\pi }{ab}. $$

11.27 已知曲线积分 $I=\int \frac{(x-1) dy-y dx}{(x-1)^{2}+f(y)}=A$ (常数)，其中 $f(y)$ 是可导函数且 $f(1)=4,L$ 是绕点(1,0)一周的任意正向闭曲线。试求 $f(y)$ 及常数 $A$ 。

11.28 设函数 $u(x,y)$ 在区域 $D:x^{2}+y^{2}\le a^{2}(a>0)$ 上有二阶连续偏导数，且 $\frac{\partial ^{2}u}{\partial x^{2}}+\frac{\partial ^{2}u}{\partial y^{2}}=\sin (x^{2}+y^{2})$ ，求 $I=\iint (x\frac{\partial u}{\partial x}+y\frac{\partial u}{\partial y})$ 。

11.4 答案与提示

11.1 （1）提示：用反证法；（2）提示：用反证法；（3）提示：用格林公式。

11.2 （1）提示：化为参数方程；（2）提示：利用全微分；（3）提示：令 $u=\varphi (x,y)$ ，其他与上题类似。

11.3（1）提示：利用参数方程；（2）证明同上，注意到 $dz=\varphi _{x}^{'}dx+\varphi _{y}^{'}dy$ ，将左边化为参数方程的定积分即可。

11.4 提示:化为参数方程。

11.5 $\frac{9}{2}$ 。用斯托克斯公式。

11.6 -4。提示:先验证积分与路径无关。

11.7 $2a^{2}b\pi $ 。提示:利用斯托克斯公式。

11.8 (1) $f(x)=\frac{1}{4}(e^{x}-e^{-x})+\frac{1}{2}xe^{x},g(x)=-\frac{1}{4}(e^{x}-e^{-x})+\frac{1}{2}xe^{x};$

- $I=2\int [yg(1)+f(1)]dy=\frac{1}{4}(7e-e^{-1})$ 。

11.9 提示:作辅助线 $\vec{AB}:y=y_{0}(x:x_{0}-R\to x_{0}+R)$ 。

11.10 重新组合,得

$$ \begin{aligned} I&=\oint \frac{y}{(2-x)^{2}+y^{2}}dx+\frac{2-x}{(2-x)^{2}+y^{2}}dy+\oint \frac{y}{(2+x)^{2}+y^{2}}dx-\frac{2+x}{(2+x)^{2}+y^{2}}dy \\ &=I_{1}+I_{2} \end{aligned} $$

对 $I_{1}$ ，当 $(x,y)\ne (2,0)$ 时，易验证 $P_{y}=Q_{x}$ ，对 $I_{2}$ ，当 $(x,y)\ne (-2,0)$ 时，易验证 $P_{y}=Q_{x}$ 。

- 当 $(2,0)$ , $(-2,0)$ 均在 L 所围区域 D 外部时, $I_{1}=0$ , $I_{2}=0$ , $\Rightarrow I=0$ 。

- 当 $(2,0),(-2,0)$ 均在 $L$ 所围区域 $D$ 内部时， $I_{1}=-2\pi ,I_{2}=-2\pi \Rightarrow I=$

-4\pi 。

- 当 $(2,0)$ , $(-2,0)$ 一个在 D 内, 一个在 D 外时, 综合 $(1)$ , $(2)$ 得 $I=-2\pi $ 。

11.11 $f(x,y)=\sin y+2x-\sin x^{2}-2x^{2}\cos x^{2}$

11.12 (1) $\varphi (x)=\sin x+x^{2}-2,\psi (x)=\cos x+2x$ ; (2) $I=\pi ^{2}(1+\pi ^{2}/4)$ 。

11.13 (1) $f(x)=x^{2}$ ; (2) $-\sqrt{2}\pi $ .

11.14 提示: 先验证曲线积分与路径无关。

11.15 提示:用格林公式及区域的轮换对称性。

11.16 $\frac{3(2+\pi )}{16}$ 。提示:化 $\Gamma $ 为参数方程。

11.17 (1) $f(x)=4e^{x}-2(x+1)$ ; (2) $8e-10$ .

11.18 提示:考虑方向导数和格林公式。

11.19 $-4\pi $ 。提示: 将 C 自其交点处分为两个闭路 $C=L_{1}+L_{2}$ 。

11.20 $-2\pi $ 。提示:用斯托克斯公式或化为参数方程。

11.21 -24。提示:考虑斯托克斯公式。

11.22 提示:(1) 区域具有轮换对称性,用格林公式即可;(2) 利用泰勒级数导出关于被积函数的不等式。

11.23 $10x^{3}y^{4}+x^{5}y^{5}=C$

11.24 $-\arctan \frac{y}{x^{2}}+C$ 。提示:平面单连通区域内矢量 $A=Pi+Qj$ 为梯度 $\Leftrightarrow P_{y}=Q_{x}$ ，由此确定 $\lambda $ 。

11.25 提示:用格林公式和对称性。

11.26 提示:用格林公式。

11.27 $f(y)=4y^{2},\pi $ 。提示:先由条件证明积分与路径无关,可参照例11-12计算。

11.28 $\frac{\pi }{2}(a^{2}-\sin a^{2})$ 。提示：可参照例11-15计算。

12.1 内容概述

与曲线积分一样,曲面积分也有两类:与曲面的侧无关的第一型曲面积分和与曲面的侧有关的第二型曲面积分。

第一型曲面积分 $\iint f(x,y,z)dS$ 一般是用投影法化为二重积分计算，选择的投影坐标面应使二重积分便于计算。

“投影法”也是计算第二型曲面积分的基本方法,所不同的是,在组合形式的曲面积分

$$ \iint P(x,y,z)dydz+Q(x,y,z)dzdx+R(x,y,z)dxdy $$

中,每一个积分有对应的投影坐标面,且与曲面的侧有关。当然,可以利用公式

$$ \begin{aligned} &\iint P(x,y,z)dydz+Q(x,y,z)dzdx+R(x,y,z)dxdy \\ &=\iint [P(x,y,z)(-z_{x})+Q(x,y,z)(-z_{y})+R(z,y,z)]dxdy \end{aligned} $$

“统一投影”。

两类曲面积分的关系为

$$ \begin{array}{l} \iint P(x,y,z)dydz+Q(x,y,z)dzdx+R(x,y,z)dxdy \\ =\iint [P(x,y,z)\cos \alpha +Q(x,y,z)\cos \beta +R(x,y,z)\cos \gamma ]dS, \end{array} $$

其中 $n=\{\cos \alpha ,\cos \beta ,\cos \gamma \}$ 是曲面 $\Sigma $ 指定侧的单位法矢量。该关系式的用处之一是简化曲面积分的计算。

高斯公式是计算第二型曲面积分的常用方法,公式成立的条件不可忽略,同时,化成的三重积分要容易计算。

12.2 典型例题分析

[题型12-1] 第一型曲面积分的计算

策略 第一型曲面积分 $\iint f(x,y,z)dS$ 一般是用投影法化为二重积分计算。例如，若 $\Sigma $ 可表示为显函数： $z=z(x,y),(x,y)\in D_{xy}$ ，将 $\Sigma $ 投影到 $xOy$ 坐标平面上得平面区域 $D_{xy}$ ，且 $z(x,y)$ 在 $D_{xy}$ 上有一阶连续偏导数，则

$$ \iint f(x,y,z)dS=\iint f[x,y,z(x,y)]\sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy, $$

要求 $\Sigma $ 上任意两点在相应坐标面上的投影点不能重合(否则,应将 $\Sigma $ 剖分),所得到的二重积分容易计算。

此外，在化曲面积分为二重积分之前，要充分利用对称性、将积分曲面方程代入被积函数等对曲面积分进行化简。必要时需相互转换两类积分才易得到结果。

例12-1 求 $I=\iint (x+|y|) dS$ ，其中 $\Sigma :|x|+|y|+|z|=1$ 。

分析 因曲面 $\Sigma $ 关于坐标平面 $yOz$ 对称，所以 $∯ x dS=0$ ；又在 $\Sigma $ 的方程中， $x,y,z$ 依次轮换，方程不变，即 $\Sigma $ 满足轮换对称的条件，于是

$$ ∯ |y|dS=∯ |x|dS=∯ |z|dS_{\circ } $$

因此利用对称性以及 L 的方程, 可简化积分。

解 由对称性,有

$$ \begin{aligned} I&=∯ (x+|y|)dS=∯ |y|dS=\frac{1}{3}∯ (|x|+|y|+|z|)dS=\frac{1}{3}∯ dS \\ &=\frac{1}{3}\cdot \frac{1}{2}\cdot 8\sqrt{3}=\frac{4}{3}\sqrt{3}. \end{aligned} $$

例12-2 设 $P$ 为椭球面 $S:x^{2}+y^{2}+z^{2}-yz=1$ 上的动点。若 $S$ 在点 $P$ 处切平面与 $xOy$ 垂直，求点 $P$ 的轨迹 $C$ ，并计算

$$ I=\iint \frac{(xsiny^{2}+\sqrt{3})|y-2z|}{\sqrt{4+y^{2}+z^{2}-4yz}}dS, $$

其中 $\Sigma $ 是椭球面 S 位于 C 上方的部分。

分析 $^{6}$ 先求点 P 的轨迹 C，然后利用曲面微分 $dS=\sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy$ 化简被积函数，最后利用二重积分被积函数奇偶性易计算积分。

解 椭球面 S 上点 $P(x,y,z)$ 处的法矢量是 $n=\{2x,2y-z,2z-y\}$ ，由点 P 处的切平面与 xOy 平面垂直得 $n\cdot k=0$ ，其中 $k=\{0,0,1\}$ ，即 zz-y=0。所以，点 P 的轨迹 C 的方程为

$$ {\begin{array}{l} 2z-y=0, \\ x^{2}+y^{2}+z^{2}-2yz=1, \end{array} 即 {\begin{array}{l} 2z-y=0, \\ x^{2}+\frac{3}{4}y^{2}=1. \end{array} $$

取 $D=\{(x,y)|x^{2}+\frac{3}{4}y^{2}\le 1\}$ ，设 $\Sigma $ 的方程为 $z=z(x,y),(x,y)\in D$ ，由 $x^{2}+y^{2}$ $+z^{2}-yz=1$ ，得

$$ \begin{array}{l} z_{x}=\frac{2x}{y-2z}, z_{y}=\frac{2y-z}{y-2z}, \\ \sqrt{1+z_{x}^{2}+z_{y}^{2}}=\sqrt{1+(\frac{2x}{y-2z})^{2}+(\frac{2y-z}{y-2z})^{2}}=\frac{\sqrt{4+y^{2}+z^{2}-4yz}}{|y-2z|}, \end{array} $$

所以

$$ \begin{array}{l} I=\iint \frac{(xsiny^{2}+\sqrt{3})|y-2z|}{\sqrt{4+y^{2}+z^{2}-4yz}}\sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy=\iint (xsiny^{2}+\sqrt{3})dxdy \\ =\sqrt{3}\iint dxdy=2\pi 。 \end{array} $$

例 12-3 设曲面 $\Sigma $ 的直角坐标方程为 $z=z(x,y),(x,y)\in D$ ，其面积元素和它在 D 上的投影元素 dx dy 有关系式 $dS=\sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy$ 。

- 若在 D 上采用极坐标, 试给出曲面面积元素与 drd\theta  的关系式。

- 当动点 $P$ 在曲线 $\Gamma :{\begin{array}{l} x^{2}+y^{2}=4, \\ z=1 \end{array}$ 上移动时，线段 $OP$ 形成一个以原点 $O$ 为顶点的锥面 $\Sigma $ ，试写出 $\Sigma $ 的方程，并求 $\Sigma $ 介于 $z=0$ 与 $z=1$ 之间的质量（面密度 $\mu (x,y,z)=|y|$ ，单位略）。

分析 （1）根据极坐标和直角坐标的关系导出曲面面积元素与 $drd\theta $ 的关系式； (2) 先求出锥面 $\Sigma $ 的方程，再将所求质量表示为第一型曲面积分。

解（1）由直角坐标与极坐标的关系 $r=\sqrt{x^{2}+y^{2}},\theta =\arctan \frac{y}{x}$ ，得

$$ r_{x}=\frac{x}{r}=\cos \theta , r_{y}=\frac{y}{r}=\sin \theta , $$

$$ \theta _{x}=\frac{-\frac{y}{x^{2}}}{1+(\frac{y}{x})^{2}}=\frac{-y}{x^{2}+y^{2}}=-\frac{\sin \theta }{r}, \theta _{y}=\frac{\frac{1}{x}}{1+(\frac{y}{x})^{2}}=\frac{x}{x^{2}+y^{2}}=\frac{\cos \theta }{r}. $$

因此，

$$ z_{x}=z_{r}\cdot r_{x}+z_{\theta }\cdot \theta _{x}=z_{r}\cdot \cos \theta +z_{\theta }(-\frac{\sin \theta }{r}), $$

$$ z_{y}=z_{r}\cdot r_{y}+z_{\theta }\cdot \theta _{y}=z_{r}\cdot \sin \theta +z_{\theta }\cdot \frac{\cos \theta }{r}, $$

$$ z_{x}^{2}+z_{y}^{2}=z_{r}^{2}+\frac{1}{r^{2}}z_{\theta }^{2}, $$

因此

$$ dS=\sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy=\sqrt{1+z_{r}^{2}+\frac{1}{r^{2}}z_{\theta }^{2}}rdrd\theta 。 $$

- 设 P 点的坐标为 $P(x_{0},y_{0},z_{0})$ ，则连接 OP 两点的直线方程为 L： ${\begin{aligned} x&=x_{0}t, \\ y&=y_{0}t, \end{aligned}$ 由于 P 在曲线 $\Gamma $ 上，所以满足其方程： ${\begin{array}{l} \frac{x^{2}}{t^{2}}+\frac{y^{2}}{t^{2}}=4, \\ z=t, \end{array}$ 即 $x^{2}+y^{2}=4z^{2}$ 。故

$$ \begin{array}{l} M=\iint |y|dS=\iint |y|\sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy \\ =\frac{\sqrt{5}}{2}\iint |y|dxdy=2\sqrt{5}\int \sin \theta d\theta \int r^{2}dr=\frac{16\sqrt{5}}{3}. \end{array} $$

例12-4 求 $I=\iint h dS$ ，其中 $\Sigma $ 为椭球面 $\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}=1,h$ 是原点到 $\Sigma $ 的切平面的距离。

分析 关键是求 h 的表达式。

解 设 $(x,y,z)$ 为椭球面上任意一点，在该点的单位外法矢量 $n=\{\cos \alpha ,\cos \beta ,\cos \gamma \}$ 。又设 $r=\{x,y,z\}$ ，则h为r在n上的投影，即

$$ h=r\cdot n=xcos\alpha +ycos\beta +zcos\gamma , $$

于是，记 $\Omega $ 是 $\Sigma $ 所围区域，由高斯公式，得

$$ I=\iint (xcos\alpha +ycos\beta +zcos\gamma )dS=3\iiint dv=4\pi abc。 $$

[题型12-2]第二型曲面积分的计算

策略 假设 $\Sigma $ 为分片光滑的有向曲面, $P,Q,R$ 在 $\Sigma $ 上连续, 则

$$ \iint P(x,y,z)dydz+Q(x,y,z)dzdx+R(x,y,z)dxdy $$

的计算方法如下：

（1）分面投影法计算。将 $\Sigma $ 分别向相应坐标面投影，化第二型曲面积分为三个二重积分。以计算 $\iint R(x,y,z)dx dy$ 为例，将 $\Sigma $ 投影到 $xOy$ 坐标平面，得平面区域 $D_{xy}$ ，且 $\Sigma $ 可表示为 $z=z(x,y),(x,y)\in D_{xy}$ ，则

$$ \iint R(x,y,z)dxdy=\pm \iint R[x,y,z(x,y)]dxdy, $$

曲面取上(下)侧时,符号为正(负)。这里同样要求 $\Sigma $ 上任意两点在相应坐标面上的投影点不能重合(否则,应将 $\Sigma $ 剖分)。

- 利用高斯公式计算。若 $\Sigma $ 为封闭曲面, $\Omega $ 为 $\Sigma $ 所围成的单连通区域, P, Q, R 在 $\Omega $ 内具有连续一阶偏导数, 则

$$ \iint P(x,y,z)dydz+Q(x,y,z)dzdx+R(x,y,z)dxdy=\pm \iiint (P_{x}+Q_{y}+R_{z})dv, $$

其中 $\Sigma $ 取外侧(内侧)时, 符号为正(负)。若 $\Sigma $ 不是封闭曲面, 则可添加一块适当曲面 $\Sigma _{1}$ , 使得 $\Sigma +\Sigma _{1}$ 为封闭曲面, 然后再用高斯公式计算。

（3）化为第一型曲面积分计算。若曲面 $\Sigma $ 指向定侧的单位法矢量 $n=\{\cos \alpha ,\cos \beta ,\cos \gamma \}$ ，则

$$ \iint P(x,y,z)dydz+Q(x,y,z)dzdx+R(x,y,z)dxdy $$

$$ =\iint [P(x,y,z)\cos \alpha +Q(x,y,z)\cos \beta +R(x,y,z)\cos \gamma ]dS_{\circ } $$

余下同题型12-1。

（4）统一投影法计算。将 $\Sigma $ 向某一个坐标面投影，化第二型曲面积分为一个二重积分。如将 $\Sigma $ 投影到 $xOy$ 坐标面，得平面区域 $D_{xy},\Sigma $ 可表示为 $z=z(x,y),(x,y)\in D_{xy}$ ，且 $z(x,y)$ 存在连续偏导数，则

$$ \begin{aligned} &\iint P(x,y,z)dydz+Q(x,y,z)dzdx+R(x,y,z)dxdy \\ &=\pm \iint [P(x,y,z(x,y))(-z_{x})+Q(x,y,z(x,y))(-z_{y}) \\ & +R(x,y,z(x,y))]dxdy. \end{aligned} $$

曲面取上(下)侧时,符号为正(负)。这里同样要求 $\Sigma $ 上任意两点在 xOy 坐标平面上的投影点不能重合(否则,应将 $\Sigma $ 剖分)。

- 若 $\Sigma $ 所围区域为空间复连通区域, 其上的曲面积分较为复杂, 可参考例 12-10(11)、例 12-11、例 12-12 处理。

例12-5 计算曲面积分 $I=\iint xz^{2} dy dz-\sin x dx dy$ ，其中 $\Sigma $ 是曲线 ${\begin{array}{l} y=\sqrt{1+z^{2}} \\ x=0 \end{array}(1\le z\le 2)绕 z 轴旋转一周而成的曲面，其法矢量与 z 轴的正向夹角为锐角。$

分析 首先要写出旋转曲面方程,再添加曲面使之封闭,利用高斯公式计算或利用“统一投影法”计算。

解 方法一 旋转曲面方程为

$$ x^{2}+y^{2}-z^{2}=1。 $$

补 $\Sigma _{1}:z=1(x^{2}+y^{2}\le 2)$ 取上侧， $\Sigma _{2}:z=2(x^{2}+y^{2}\le 5)$ 取下侧，则 $\Sigma +\Sigma _{1}+\Sigma _{2}$ 封闭，且取内侧，如图12-1所示，所以

$$ \begin{aligned} I&=\iint -\iint -\iint  \\ &=-\iiint z^{2}dv-\iint \sin xdxdy+\iint \sin xdxdy \\ &=-\int z^{2}\pi (1+z^{2})dz=-\frac{128}{15}\pi . \end{aligned} $$

![](wj_v2/rId38.jpg)

图12-1

方法二 将 $x^{2}+y^{2}-z^{2}=1(1\le z\le 2)$ 统一投影到 $xOy$ 平面上。因 $z=\sqrt{x^{2}+y^{2}-1}$ ，所以 $\frac{\partial z}{\partial x}=\frac{x}{z},\frac{\partial z}{\partial y}=\frac{y}{z}$ ，投影区域 $D_{xy}:2\le x^{2}+y^{2}\le 5$ ，故

$$ \begin{aligned} I&=\iint [xz^{2}(-\frac{x}{z})-\sin x]dxdy=-\iint x^{2}\sqrt{x^{2}+y^{2}-1}dxdy \\ &=-\int d\theta \int (rcos\theta )^{2}\sqrt{r^{2}-1}rdr=-\frac{128}{15}\pi 。 \end{aligned} $$

例12-6 设 $\Sigma $ 为平面 $x-y+z=1$ 介于三坐标面之间的有限部分，其法矢量与 $z$ 轴交角为锐角， $f(x,y,z)$ 连续，求

$$ I=\iint [f(x,y,z)+2x]dydz+[2f(x,y,z)+y]dzdx+[f(x,y,z)+z]dxdy. $$

分析 因被积表达式含有未知函数 $f(x,y,z)$ , 所以不能用分面投影计算, 也不能补面后用高斯公式, 因为条件只告诉了 $f(x,y,z)$ 连续。因此只能将三个积分合并为一个积分, 才可能简化计算。

解 方法一 化为第一型曲面积分计算。

由 $\Sigma $ 方程 $x-y+z=1$ 得其法矢量为 $n=\{1,-1,1\},n^{\circ }=\frac{1}{\sqrt{3}}\{1,-1,1\}$ ，所以 $I=\iint \{[f(x,y,z)+2x]\frac{1}{\sqrt{3}}+[2f(x,y,z)+y](-\frac{1}{\sqrt{3}})+[f(x,y,z)+z]\frac{1}{\sqrt{3}}\}dS$ $=\frac{1}{\sqrt{3}}\iint (2x-y+z)dS=\frac{1}{\sqrt{3}}\iint xdS.$

改写 $\Sigma $ 方程为 $z=1-x+y$ ，将其投影到 xOy 平面，其投影区域（见图 12-2）为

$$ D=\{(x,y)|x-y<1,x\ge 0,y\le 0\}, $$

又 $z_{x}^{'}=-1,z_{y}^{'}=1$ ，则

$$ \begin{aligned} I&=\frac{1}{\sqrt{3}}\iint x\sqrt{1+(z_{x})^{2}+(z_{y})^{2}}dxdy \\ &=\iint xdxdy=\int dx\int xdy=\frac{1}{6}. \end{aligned} $$

![](wj_v2/rId41.jpg)

方法二 利用“统一投影法”化为二重积分计算。

图12-2

利用公式 $I=\pm \iint [P(-z_{x})+Q(-z_{y})+R]dxdy$ ，并由 $\Sigma $ 法矢量与 $z$ 轴交角为锐角，应取“+”，可得

$$ \begin{aligned} I&=\iint \{[f+2x](-z_{x})+[2f+y](-z_{y})+[f+z]\}dxdy=\iint xdxdy \\ &=\int dx\int xdy=\frac{1}{6}. \end{aligned} $$

例12-7 设 $\Sigma $ 是空间有界闭区域 $\Omega $ 的整个边界曲面， $u(x,y,z),v(x,y,z)$ 在 $\Omega $ 上有二阶连续的偏导数， $\frac{\partial u}{\partial n}$ 、 $\frac{\partial v}{\partial n}$ 分别表示 $u(x,y,z)$ 、 $v(x,y,v)$ 沿 $\Sigma $ 的外法线的方向导数。证明：

- $\iiint u\Delta v dx dy dz=\iint u\frac{\partial v}{\partial n} dS-\iiint (\nabla u\cdot \nabla v) dx dy dz$ (格林第一公式);

- $\iiint (u\Delta v-v\Delta u) dx dy dz=∯ (u\frac{\partial v}{\partial n}-v\frac{\partial u}{\partial n}) dS$ (格林第二公式)。

其中 $\Delta =\frac{\partial ^{2}}{\partial x^{2}}+\frac{\partial ^{2}}{\partial y^{2}}+\frac{\partial ^{2}}{\partial z^{2}}$ 为三维拉普拉斯算子。

证明 (1)

$$ \frac{\partial v}{\partial n}=\frac{\partial v}{\partial x}\cos \alpha +\frac{\partial v}{\partial y}\cos \beta +\frac{\partial v}{\partial z}\cos \gamma =\nabla v\cdot n, $$

所以

$$ \begin{aligned} ∯ u\frac{\partial v}{\partial n}dS&=∯ u\nabla v\cdot ndS=\iiint div(u\nabla v)dxdydz \\ &=\iiint [udiv(\nabla v)+\nabla v\cdot \nabla u]dxdydz \\ &=\iiint u\Delta vdxdydz+\iiint (\nabla u\cdot \nabla v)dxdydz, \end{aligned} $$

即

$$ \iiint u\Delta vdxdydz=∯ u\frac{\partial v}{\partial n}dS-\iiint (\nabla u\cdot \nabla v)dxdydz. $$

$$ \begin{aligned} \iint (u\frac{\partial v}{\partial n}-v\frac{\partial u}{\partial n})dS&=\iint (u\nabla \dot{v}-v\nabla u)\cdot ndS \\ &=\iiint div(u\nabla v-v\nabla u)dxdydz \\ &=\iiint (\nabla u\cdot \nabla v+u\Delta v-\nabla u\cdot \nabla v-v\Delta u)dxdydz \\ &=\iiint (u\Delta v-v\Delta u)dxdydz. \end{aligned} $$

例12-8 设有向曲面 $\Sigma $ 关于 $xOy$ 平面对称，在 $z\ge 0$ 部分记为 $\Sigma _{1}$ ，在 $z<0$ 部分记为 $\Sigma _{2}$ ，又 $\Sigma _{1}$ 与 $\Sigma _{2}$ 的侧相反，即若 $\Sigma _{1}$ 在某点的法矢量指向与 $z$ 轴正向交角为锐（钝）角，则 $\Sigma _{2}$ 在对应点的法矢量指向与 $z$ 轴正向交角为钝（锐）角，证明：

$$ \iint R(x,y,z)dxdy={\begin{matrix} 0, & 当R(x,y,-z)=R(x,y,z), \\ 2\iint R(x,y,z)dxdy, & 当R(x,y,-z)=-R(x,y,z). \end{matrix} $$

分析 结合函数的奇偶性,分片计算即可。

证明 不妨设 $\Sigma _{1}$ 在某点的法矢量指向与 $z$ 轴正向交角为锐角，若 $\Sigma _{1}$ 的方程为 $z=z(x,y),(x,y)\in D_{xy}$ ，则 $\Sigma _{1}$ 在 $xOy$ 坐标平面的投影为平面区域 $D_{xy}$ 。由此可得， $\Sigma _{2}$ 在某点的法矢量指向与 $z$ 轴正向交角为钝角， $\Sigma _{2}$ 的方程为 $z=-z(x,y),(x,y)\in D_{xy},\Sigma _{2}$ 在 $xOy$ 坐标平面的投影也为 $D_{xy}$ 。于是

$$ \begin{aligned} \iint R(x,y,z)dxdy&=\iint R(x,y,z)dxdy+\iint R(x,y,z)dxdy \\ &=\iint R(x,y,z(x,y))dxdy+\iint R(x,y,-z(x,y))(-dxdy) \\ &={\begin{matrix} 0, & 当R(x,y,-z)=R(x,y,z), \\ 2\iint R(x,y,z)dxdy, & 当R(x,y,-z)=-R(x,y,z). \end{matrix} \end{aligned} $$

注 该结论是第二型曲面积分积分区域的对称性与函数的奇偶性定理。其他两个积分 $\iint P(x,y,z)dydz$ 与 $\iint Q(x,y,z)dzdx$ 有类似结论。

例12-9 求 $I=\iint (\frac{dy dz}{x}+\frac{dz dx}{y}+z^{5} dx dy)$ ，其中 $\Sigma $ 为椭球面 $\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}=1$ 外侧。

分析 虽然此题积分曲面是封闭的,但不直接使用高斯公式为好,因为偏导数之和 $-\frac{1}{x^{2}}-\frac{1}{y^{2}}+5z^{4}$ 并不能简化计算。根据被积函数的特点,分项计算反而更容易,其中第一、二项的计算要用到例12-8中的结论。

解 $I_{1}=\iint \frac{dydz}{x}=2\iint \frac{dydz}{a\sqrt{1-\frac{y^{2}}{b^{2}}-\frac{z^{2}}{c^{2}}}}$ ，其中 $D_{yz}:\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}\le 1$ 。

令 ${\begin{array}{l} y=brcos\theta , \\ z=crsin\theta , \end{array}$ 则区域 $D_{yz}$ 变为 ${\begin{array}{l} 0\le r\le 1, \\ 0\le \theta \le 2\pi , \end{array}|J|=abr$ ，所以

$$ I_{1}=2\int d\theta \int \frac{bcrdr}{a\sqrt{1-r^{2}}}=\frac{4bc\pi }{a}\int \frac{rdr}{\sqrt{1-r^{2}}}=\frac{4bc\pi }{a}。 $$

同理可得

$$ I_{2}=\iint \frac{dzdx}{y}=\frac{4ac\pi }{b}。 $$

由高斯公式,有

$$ I_{3}=\iint z^{5}dxdy=\iiint 5z^{4}dxdydz=10\int z^{4}\cdot \pi ab(1-\frac{z^{2}}{c^{2}})dz=\frac{4}{7}\pi abc^{5}。 $$

将三个结果加起来,有

$$ I=\frac{4\pi bc}{a}+\frac{4\pi ac}{b}+\frac{4\pi abc^{5}}{7}=4\pi abc(\frac{1}{a^{2}}+\frac{1}{b^{2}}+\frac{c^{4}}{7})。 $$

[题型12-3] 综合题

例12-10 设曲面 $\Sigma _{1}:z=\sqrt{4a^{2}-x^{2}-y^{2}},\Sigma _{2}:x^{2}+y^{2}=2ax(0\le z\le 2a)$ 。

- 求 $\Sigma _{1},\Sigma _{2}$ 及 z=0 所围立体的体积；

- 求 $\Sigma _{1}$ 被 $\Sigma _{2}$ 所截部分的表面积；

- 求 $\Sigma _{2}$ 被 $\Sigma _{1}$ 所截部分的侧面积；

- 若 $S$ 表示 $\Sigma _{1}$ 被 $\Sigma _{2}$ 所截的部分曲面，求 $I=\iint (x^{2}+y^{2}+z^{2}) dS$ ;

- 若 $S$ 表示 $\Sigma _{1}$ 被 $\Sigma _{2}$ 所截的部分曲面, 求 $I=\iint x^{2} dS$ ;

（6）若 S 表示 $\Sigma _{1}$ 被 $\Sigma _{2}$ 所截的部分曲面，密度为常数 $\rho $ ，求其位于原点、质量为 m 的质点的引力；

- 若 $S$ 表示 $\Sigma _{2}$ 被 $\Sigma _{1}$ 所截的部分曲面, 求 $I=\iint (x^{2}+y^{2}-2ax+3)dS$ ;

- 若 $\Sigma $ 表示 $\Sigma _{1}$ 被 $\Sigma _{2}$ 所截曲面的上侧部分, 求 $I=\iint x dy dz+y dz dx+z dx dy$ ;

- 若 $\Gamma $ 表示曲面 $\Sigma _{1},\Sigma _{2}$ 的交线在第一卦限的部分曲线, 从 $z$ 轴正向往负向看是逆时针, 设力 $F=xi+yj+2zk$ , 求该力沿曲线 $\Gamma $ 从 $A(2a,0,0)$ 到 $B(0,0,2a)$ 所做的功。

- 若其他条件同(9)，力为 $F=xi+yj+zk$ ，此时所做的功为多少？若 B 点为 $\Gamma $ 上任一点，所做的功又为多少？如何从物理上解释？

- 求 $I=\iint \frac{(x-a)dydz+ydzdx+zdxdy}{[(x-a)^{2}+y^{2}+z^{2}]^{\frac{3}{2}}}$ , 其中 $\Sigma _{1}$ 取上侧。

分析 本题涉及曲面面积、曲面所围立体体积；第一、第二型曲线积分；第一、第二型曲面积分，以及其相关应用问题。希望通过在相同曲面或曲线背景下，解答不同角度的问题，从而熟悉和掌握曲线和曲面积分涉及的基本概念与基本方法。

解（1） $\Sigma _{1},\Sigma _{2}$ 及 $z=0$ 所围立体的体积如图 12-3 所示。由二重积分的几何意义，得

![](wj_v2/rId44.jpg)

$$ V=\iint \sqrt{4a^{2}-x^{2}-y^{2}}dxdy, D_{xy}:x^{2}+y^{2}\le 2ax。 $$

图12-3

利用极坐标并结合对称性,有

$$ V=2\int d\theta \int r\sqrt{4a^{2}-r^{2}}dr=\frac{16a^{3}}{3}(\frac{\pi }{2}-\frac{2}{3})。 $$

- 记所截部分曲面为 $\Sigma $ , 其面积为 $S$ , 则 $\Sigma :z=\sqrt{4a^{2}-x^{2}-y^{2}}$ , 在 $xOy$ 平面上的投影为 $D_{xy}:x^{2}+y^{2}\le 2ax$ , 所以

$$ S=\iint dS=\iint \sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy=\iint \frac{2a}{\sqrt{4a^{2}-x^{2}-y^{2}}}dxdy, $$

利用极坐标并结合对称性,有

$$ S=4a\int d\theta \int \frac{rdr}{\sqrt{4a^{2}-r^{2}}}=8a^{2}(\frac{\pi }{2}-1)。 $$

注 由(1)、(2)结果易知,若用两个圆柱面 $x^{2}+y^{2}=\pm 2ax$ 截球面 $x^{2}+y^{2}+z^{2}\le 4a^{2}$ , 则所剩立体的表面积为 $32a^{2}$ , 体积为 $\frac{128}{9}a^{3}$ , 都与 $\pi $ 无关。从而否定了“由球面组成的曲面的表面积必与 $\pi $ 有关”和“边界曲面含有部分球面的立体的体积必与 $\pi $ 有关”的两个猜测。这类立体(被圆柱面截得的部分球体)常冠以它的发现者意大利数学家维维安尼之名。

（3）方法一 利用第一类曲线积分之几何意义来计算。

$$ S=\int f(x,y)dS, $$

其中 $L$ 是平面曲线 $x^{2}+y^{2}=2ax,f(x,y)=\sqrt{4a^{2}-x^{2}-y^{2}}$ 。将 $L$ 化为参数方程 ${\begin{array}{l} x=a+acost \\ y=asint \end{array}$ （ $0\le t\le 2\pi $ ），并利用对称性，得

$$ \begin{aligned} S&=\int \sqrt{4a^{2}-x^{2}-y^{2}}dS=2\int \sqrt{4a^{2}-a^{2}(1+\cos t)^{2}-a^{2}\sin ^{2}t}adt \\ &=2a^{2}\int \sqrt{2(1-\cos t)}dt=4a^{2}\int \sin \frac{t}{2}dt=8a^{2}. \end{aligned} $$

方法二 直接计算。

曲面方程为 $y=\sqrt{2ax-x^{2}}$ ，在 $xOz$ 平面的投影曲线为 $z^{2}+2ax=4a^{2}$ ，由于公式 $S=\iint \sqrt{1+y_{x}^{2}+y_{z}^{2}} dx dz$ ，这里 $y_{x}=\frac{a-x}{\sqrt{2ax-x^{2}}}$ ， $y_{z}=0$ ，所以，由对称性，有

$$ \begin{aligned} S&=2\iint \sqrt{1+(\frac{a-x}{\sqrt{2ax-x^{2}}})^{2}}dxdz=2\iint \frac{a}{\sqrt{2ax-x^{2}}}dxdz \\ &=2\int dx\int \frac{a}{\sqrt{2ax-x^{2}}}dxdz=2a\int \sqrt{\frac{4a^{2}-2ax}{2ax-x^{2}}}dx \\ &=2a\int \frac{\sqrt{2a}}{\sqrt{x}}dx=8a^{2}. \end{aligned} $$

（4）因为 $S$ 是 $\Sigma _{1}$ 被 $\Sigma _{2}$ 所截的部分曲面，而在 $\Sigma _{1}$ 上总有 $x^{2}+y^{2}+z^{2}=4a^{2}$ ，因此，

$$ I=\iint 4a^{2}dS=4a^{2}\iint dS=4a^{2}\times 8a^{2}(\frac{\pi }{2}-1)=32a^{4}(\frac{\pi }{2}-1)。 $$

（5）这题很容易误以为 $I=\iint x^{2} dS=\frac{1}{3}\iint (x^{2}+y^{2}+z^{2}) dS$ ，实际上积分曲面 $S$ 关于坐标面并不对称，故应该按常规方法计算。

$$ \begin{array}{l} I=\iint x^{2}dS=\iint x^{2}\sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy=2a\iint \frac{x^{2}}{\sqrt{4a^{2}-x^{2}-y^{2}}}dxdy \\ =4a\int d\theta \int \frac{(rcos\theta )^{2}}{\sqrt{4a^{2}-r^{2}}}rdr \end{array} $$

$$ \begin{array}{l} =4a\int \cos ^{2}\theta [\frac{1}{2}\sqrt{4a^{2}-r^{2}}(-\frac{16}{3}a^{2}-\frac{2r^{2}}{3})]_{0}^{2acos\theta }d\theta  \\ =\frac{32a^{4}}{3}\int (2\cos ^{2}\theta -2\sin \theta \cos ^{2}\theta -\sin \theta \cos ^{4}\theta )d\theta =\frac{32a^{4}}{3}(\frac{\pi }{2}-\frac{13}{15}). \end{array} $$

- 由牛顿引力定律, 引力元素大小为 $|dF|=k\frac{m\cdot \rho dS}{r^{2}}$ , 所以

$$ dF_{x}=km\rho \frac{xdS}{r^{3}}, dF_{y}=km\rho \frac{ydS}{r^{3}}, dF_{z}=km\rho \frac{zdS}{r^{3}}; $$

由对称性知， $F_{y}=0$ ，则

$$ \begin{array}{l} F_{x}=km\rho \iint \frac{xdS}{r^{3}}=\frac{km\rho }{8a^{3}}\iint \frac{2ax}{\sqrt{4a^{2}-x^{2}-y^{2}}}dxdy \\ =2\cdot \frac{km\rho }{4a^{2}}\int d\theta \int \frac{rcos\theta }{\sqrt{4a^{2}-r^{2}}}rdr \\ =\frac{km\rho }{2a^{2}}\int \cos \theta [-\frac{r}{2}\sqrt{4a^{2}-r^{2}}+2a^{2}\arcsin \frac{r}{2a}]_{0}^{2acos\theta }d\theta  \\ =\frac{km\rho }{2a^{2}}\int \cos \theta [-2a^{2}\sin \theta \cos \theta +2a^{2}(\frac{\pi }{2}-\theta )]d\theta  \\ =\frac{km\rho }{2a^{2}}\cdot \frac{4a^{2}}{3}=\frac{2km\rho }{3}, \end{array} $$

$$ \begin{aligned} F_{z}&=km\rho \iint \frac{zdS}{r^{3}}=\frac{km\rho }{8a^{3}}\iint z\cdot \frac{2a}{z}dxdy=\frac{km\rho }{8a^{3}}\cdot 2a\cdot \pi a^{2}=\frac{km\rho \pi }{4}, \\ & F=\{\frac{2km\rho }{3},0,\frac{km\rho \pi }{4}\}. \end{aligned} $$

故引力为

- 因 $S$ 是 $\Sigma _{2}$ 的部分曲面, 而在 $\Sigma _{2}$ 上恒有 $x^{2}+y^{2}=2ax$ , 所以

$$ I=\iint (x^{2}+y^{2}-2ax+3)dS=\iint (0+3)dS=3\iint dS, $$

利用(3)的结论,得

$$ I=3\times 8a^{2}=24a^{2}。 $$

- 利用“统一投影法”，化为 $xOy$ 平面上的二重积分。

$$ \begin{aligned} 因z&=\sqrt{4a^{2}-x^{2}-y^{2}},z_{x}^{'}=-\frac{x}{z},z_{y}^{'}=-\frac{y}{z}, \\ &I=\iint xdydz+ydzdx+zdxdy=\iint [x(\frac{x}{z})+y(\frac{y}{z})+z]dxdy \\ &=4a^{2}\iint \frac{dxdy}{\sqrt{4a^{2}-x^{2}-y^{2}}}, \\ &目(3)的结论, 得I=16a^{3}(\frac{\pi }{2}-1). \end{aligned} $$

- 所做的功

$$ W=\int F\cdot dr=\int xdx+ydy+2zdz $$

将 $\Gamma $ 化为参数方程 $\Gamma :{\begin{array}{l} x=a+acost, \\ y=asint, \\ z=2asin\frac{t}{2}, \end{array}$ $t:0\to \pi $ ，所以

$$ \begin{aligned} W&=\int [a(1+\cos t)(-asint)+asint\cdot acost+2\cdot 2asin\frac{t}{2}\cdot 2acos\frac{t}{2}\cdot \frac{1}{2}]dt \\ &=a^{2}\int \sin tdt=2a^{2}. \end{aligned} $$

- 方法一 同(9) $W=\int x dx+y dy+z dz=\int 0 dt=0$ 。

方法二 因 $rotF=|\begin{matrix} i & j & k \\ \frac{\partial }{\partial x} & \frac{\partial }{\partial y} & \frac{\partial }{\partial z} \\ x & y & z \end{matrix}|=0$ ，故 $W$ 与路径无关，只与起始点有关；又 $x dx+y dy+z dz=\frac{1}{2} d(x^{2}+y^{2}+z^{2})=dU,$ 所以 $W=\int dU=U(B)-U(A)=2a^{2}-2a^{2}=0.$

若 $B$ 点为 $\Gamma $ 上任一点，功为0，这是因为 $W=\int F\cdot e_{\tau }dS$ ，由所给的 $\Gamma $ 方程，得 $2x+2yy_{x}^{'}+2zz_{x}^{'}=0$

即 $\{x,y,z\}\{1,y_{x}^{'},z_{x}^{'}\}=0$ 或 $F\cdot e_{\tau }=0$ ，亦即力F的方向始终垂直于运动方向（切线方向） $e_{\tau }$ ，从而W=0。

- 作辅助面 $\Sigma _{1}^{'}:(x-a)^{2}+y^{2}+z^{2}=\varepsilon ^{2}(z\ge 0)$ , 且半径 $\varepsilon $ 足够小使 $\Sigma _{1}^{'}$ 完全包含在 $\Sigma _{1}$ 内, 取内侧; $\Sigma _{2}$ 表示在 $xOy$ 平面上介于曲面 $\Sigma _{1}$ 和 $\Sigma _{1}^{'}$ 之间并取下侧的曲面 (见图 12-4), 记 $\Sigma _{1},\Sigma _{1}^{'},\Sigma _{2}$ 所围空间区域为 $\Omega $ , 则

![](wj_v2/rId47.jpg)

$$ I=\iint -\iint -\iint 。 $$

图12-4

由高斯公式,有

$$ \begin{aligned} ∯ &=\iiint {\frac{\partial }{\partial x}\frac{x-a}{[(x-a)^{2}+y^{2}+z^{2}]^{\frac{3}{2}}}+\frac{\partial }{\partial y}\frac{y}{[(x-a)^{2}+y^{2}+z^{2}]^{\frac{3}{2}}} \\ & +\frac{\partial }{\partial z}\frac{x-a}{[(x-a)^{2}+y^{2}+z^{2}]^{\frac{3}{2}}}}dv \\ &=\iiint 0dv=0; \end{aligned} $$

由于 $\Sigma _{2}$ 的方程为 $z=0$ ，所以 $\iint =0$ ，故

$$ I=-\iint =\frac{1}{\varepsilon ^{3}}\iint (x-a)dydz+ydzdx+zdxdy. $$

作曲面 $\Sigma _{3}:z=0((x-a)^{2}+y^{2}\le \varepsilon ^{2})$ ，取下侧， $-\Sigma _{1}^{'}$ 和 $\Sigma _{3}$ 所围区域为 $\Omega _{1}$ ，再由高斯公式，有

$$ I=\frac{1}{\varepsilon ^{3}}[\iint -\iint ]=\frac{1}{\varepsilon ^{3}}[\iiint 3dv-0]=2\pi 。 $$

例 12-11 设函数 f 在空间区域 $\Omega $ 上有二阶连续偏导数，且为调和函数，即满足关系式： $\Delta f=\frac{\partial ^{2}f}{\partial x^{2}}+\frac{\partial ^{2}f}{\partial y^{2}}+\frac{\partial ^{2}f}{\partial z^{2}}=0$ ; S 为 $\Omega $ 内的封闭曲面。

- 证明: $\iint \frac{\partial f}{\partial n}dS=0$ ( $n$ 为 $S$ 的外法线方向);

- 对于 S 内的任意点 A，证明： $f(A)=\frac{1}{4\pi }\iint [\frac{1}{r}\frac{\partial f}{\partial n}-f\frac{\partial }{\partial n}(\frac{1}{r})]dS$ ，其中 n 为 S 的外法线方向，r 为 S 内的动点 P 与 A 的距离。

证明 （1）方法一 由第一、第二型曲面积分关系及高斯公式，得

$$ \begin{aligned} \iint \frac{\partial f}{\partial n}dS&=\iint (f_{x}\cos \alpha +f_{y}\cos \beta +f_{z}\cos \gamma )dS \\ &=\iint (f_{x}dydz+f_{y}dzdx+f_{z}dxdy) \\ &=\iiint (f_{xx}+f_{yy}+f_{zz})dv=0. \end{aligned} $$

其中 V 是 S 所包围的空间区域。

方法二 在格林第一公式

$$ ∯ v\frac{\partial u}{\partial n}dS=\iiint \nabla u\cdot \nabla vdxdydz+\iiint v\Delta udxdydz $$

中，令 $v=1,u=f$ ，并注意到 $\Delta u=0,\nabla v=0$ ，很快得到结果。

- 在 S 内作一个以 A 为中心, 半径为 $\varepsilon $ 的球面 $S_{\varepsilon }$ , 取外侧; S 和 $S_{\varepsilon }^{-}$ 之间的空间区域为 $V_{\varepsilon }$ , 则

$$ \begin{aligned} \iint [\frac{1}{r}\frac{\partial f}{\partial n}-f\frac{\partial }{\partial n}(\frac{1}{r})]dS&=\iint [\frac{1}{r}\frac{\partial f}{\partial n}-f\frac{\partial }{\partial n}(\frac{1}{r})]dS+\iint [\frac{1}{r}\frac{\partial f}{\partial n}-f\frac{\partial }{\partial n}(\frac{1}{r})]dS \\ &=I_{1}+I_{2} \end{aligned} $$

对 $I_{1}$ 可用两种方法计算：

① 利用高斯公式。设点为 $A(x_{0},y_{0},z_{0}),r=\sqrt{(x-x_{0})^{2}+(y-y_{0})^{2}+(z-z_{0})^{2}}$ , $n=\{\cos \alpha ,\cos \beta ,\cos \gamma \}$ 为外法线矢量，则

$$ \begin{array}{l} I_{1}=\iint [(\frac{f_{x}}{r}+\frac{(x-x_{0})f}{r^{3}})\cos \alpha +(\frac{f_{y}}{r}+\frac{(y-y_{0})f}{r^{3}})\cos \beta +(\frac{f_{z}}{r}+\frac{(z-z_{0})f}{r^{3}})\cos \gamma ]dS \\ =\iint (\frac{f_{x}}{r}+\frac{(x-x_{0})f}{r^{3}})dydz+(\frac{f_{y}}{r}+\frac{(z-z_{0})f}{r^{3}})dzdx+(\frac{f_{z}}{r}+\frac{(z-z_{0})f}{r^{3}})dxdy \\ =\iiint [\frac{\partial }{\partial x}(\frac{f_{x}}{r}+\frac{(x-x_{0})f}{r^{3}})+\frac{\partial }{\partial y}(\frac{f_{y}}{r}+\frac{(y-y_{0})f}{r^{3}})+\frac{\partial }{\partial z}(\frac{f_{z}}{r}+\frac{(z-z_{0})f}{r^{3}})]dv \\ =\iiint [(\frac{f_{xx}}{r}+\frac{r^{2}-3(x-x_{0})^{2}}{r^{5}}f)+(\frac{f_{yy}}{r}+\frac{r^{2}-3(y-y_{0})^{2}}{r^{5}}f) \\ +(\frac{f_{zz}}{r}+\frac{r^{2}-3(z-z_{0})^{2}}{r^{5}}f)]dv \\ =\iiint [\frac{f_{xx}+f_{yy}+f_{zz}}{r}+\frac{3r^{2}-3r^{2}}{r^{5}}f]dv=0. \end{array} $$

② 在格林第二公式 $\iint (v\frac{\partial u}{\partial n}-u\frac{\partial v}{\partial n})dS=\iiint (v\Delta u-u\Delta v)dxdydz$ 中，令 $v=\frac{1}{r}$ ， $u=f,\Sigma =S+S_{\varepsilon },\Omega =V_{\varepsilon }$ ，且 $\Delta f=0,\Delta (\frac{1}{r})=0$ ，即可推得 $I_{1}=0$ 。

下面计算 $I_{2}$ 。

在 $S_{\varepsilon }$ 上 $r=\varepsilon ,\frac{\partial }{\partial n}(\frac{1}{r})=-\frac{1}{r^{2}}$ , 所以有 $I_{2}=\frac{1}{\varepsilon }\iint \frac{\partial f}{\partial n}dS+\frac{1}{\varepsilon ^{2}}\iint fdS$ 。

由(1)的结果知第一个积分为0,再由积分中值定理,得

$$ I_{2}=\frac{1}{\varepsilon ^{2}}\times 4\pi \varepsilon ^{2}f(\xi ,\eta )=4\pi f(\xi ,\eta ), $$

其中 $(\xi ,\eta )$ 为 $S_{\varepsilon }$ 所围区域内某一点。综上有

$$ \iint [\frac{1}{r}\frac{\partial f}{\partial n}-f\frac{\partial }{\partial n}(\frac{1}{r})]dS=4\pi f(\xi ,\eta )。 $$

然后令 $\varepsilon \to 0\Rightarrow f(\xi ,\eta )\to f(A)$ , 故有

$$ f(A)=\frac{1}{4\pi }\iint [\frac{1}{r}\frac{\partial f}{\partial n}-f\frac{\partial }{\partial n}(\frac{1}{r})]dS_{\circ } $$

例12-12 证明： $∯ \cos (r,n)dS=\iiint \frac{2}{r}d\xi d\eta d\zeta $ ，其中 $\Sigma $ 为包围空间区域 $\Omega $ 的封闭曲面， $n$ 为封闭曲面 $\Sigma $ 上动点（ $\xi ,\eta ,\zeta $ ）处的外法线，而 $r=\sqrt{(\xi -x)^{2}+(\eta -y)^{2}+(\zeta -z)^{2}},r$ 为从点 $(x,y,z)$ 到点 $(\xi ,\eta ,\zeta )$ 的矢径。

证明 分两种情形。

- 若曲面 $\Sigma $ 不包围点 $(x,y,z)$ ，则有

$$ \cos (r,n)=\cos (r,x)\cos \alpha +\cos (r,y)\cos \beta +\cos (r,z)\cos \gamma , $$

其中 $\cos \alpha ,\cos \beta ,\cos \gamma $ 为 $n$ 的方向余弦。由于

$$ \cos (r,x)=\frac{\xi -x}{r}, \cos (r,y)=\frac{\eta -y}{r}, \cos (r,z)=\frac{\zeta -z}{r}, $$

故由高斯公式，得

$$ \begin{aligned} \iint \cos (r,n)dS&=\iint (\frac{\xi -x}{r}\cos \alpha +\frac{\eta -y}{r}\cos \beta +\frac{\zeta -z}{r}\cos \gamma )dS \\ &=\iiint [\frac{\partial }{\partial \xi }(\frac{\xi -x}{r})+\frac{\partial }{\partial \eta }(\frac{\eta -y}{r})+\frac{\partial }{\partial \zeta }(\frac{\zeta -z}{r})]d\xi d\eta d\zeta  \\ &=\iiint \frac{2}{r}d\xi d\eta d\zeta 。 \end{aligned} $$

- 若曲面 $\Sigma $ 包围点 $(x,y,z)$ , 则不能对 $\Omega $ 应用高斯公式。必须用一小区域将点 $(x,y,z)$ 挖掉, 即以点 $(x,y,z)$ 为中心, $\varepsilon $ 为半径作一开球域 $\Omega _{\varepsilon }$ ( $\varepsilon $ 充分小), 其边界 (球面) 以 $\Sigma _{\varepsilon }$ 表示, 取内侧。因为

$$ ∯ \cos (r,n)dS=∯ \cos (r,n)dS-∯ \cos (r,n)dS, $$

再对闭域 $\Omega -\Omega _{\varepsilon }$ 应用高斯公式，仿照情形(1)的解法，得

$$ \begin{aligned} \iint \cos (r,n)dS&=\iiint [\frac{\partial }{\partial \xi }(\frac{\xi -x}{r})+\frac{\partial }{\partial \eta }(\frac{\eta -y}{r})+\frac{\partial }{\partial \zeta }(\frac{\zeta -z}{r})]d\xi d\eta d\zeta  \\ &=\iiint \frac{2}{r}d\xi d\eta d\zeta , \end{aligned} $$

但在 $\Sigma _{\varepsilon }$ 上， $n$ 的方向与 $r$ 的方向相反，故 $\cos (r,n)=-1$ ，于是

$$ ∯ \cos (r,n)dS=-4\pi \varepsilon ^{2}. $$

所以

$$ ∯ \cos (r,n)dS=\iiint \frac{2}{r}d\xi d\eta d\zeta +4\pi \varepsilon ^{2}, $$

在上式中令 $\varepsilon \to +0$ ，取极限，得

$$ ∯ \cos (r,n)dS=\iiint \frac{2}{r}d\xi d\eta d\zeta 。 $$

12.3 精选备赛练习

12.1 设 $f(x,y,z)$ 为连续函数，且对任意空间曲面 $\Sigma $ 都有 $\iint f(x,y,z)d\sigma =0$ 。证明： $f(x,y,z)\equiv 0$ 。

12.2 设 $P(x,y,z),Q(x,y,z),R(x,y,z)$ 有连续偏导数，且对任意封闭曲面 $\Sigma $ 都有 $\iint Pdydz+Qdzdx+Rdxdy=0$ 。证明： $\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\equiv 0$ 。

12.3 设对于半空间 $x>0$ 内任意的光滑有向封闭曲面 $\Sigma $ , 都有

$$ ∯ \frac{x^{2}}{2}f(x)dydz-xyf(x)dzdx-\frac{x^{2}}{z}zdxdy=0, $$

其中 $f(x)$ 在 $(0,+\infty )$ 内具有连续的一阶导数，证明： $f^{'}(x)=1$ 。

12.4 计算 $I=\iint \frac{2 dy dz}{xcos^{2}x}+\frac{dz dx}{\cos ^{2}y}-\frac{dx dy}{zcos^{2}z}$ , 其中 $\Sigma :x^{2}+y^{2}+z^{2}=1$ 取外侧。

12.5 计算 $I=\iint 2(1-x^{2}) dy dz+8xy dz dx-4xz dx dy$ ，其中 $\Sigma $ 是由曲线 $x=e^{y}$ ( $0\le y\le a$ ) 绕 $x$ 轴旋转而成的旋转曲面外侧。

12.6 求 $I=\iint \frac{x dy dz+y dz dx+x dx dy}{(x^{2}+y^{2}+z^{2})^{3/2}}$ ，其中 $\Sigma $ 是曲面 $1-\frac{z}{7}=\frac{(x-2)^{2}}{25}+\frac{(y-1)^{2}}{16}(z\ge 0)$ 的上侧。

12.7 设 $f(u)$ 有连续导数，计算 $I=\iint \frac{1}{y}f(\frac{x}{y})dydz+\frac{1}{x}f(\frac{x}{y})dzdx+zdxdy$ 其中 $\Sigma $ 是 $y=x^{2}+z^{2}+6,y=8-x^{2}-z^{2}$ 所围立体的外侧。

12.8 求 $I=\iint (x^{3}\cos \alpha +y^{3}\cos \beta +z^{3}\cos \gamma ) dS$ ，其中 $\Sigma :z^{2}=x^{2}+y^{2}(-1\le z\le 0)$ ， $\cos \alpha ,\cos \beta ,\cos \gamma $ 是 $\Sigma $ 上任一点 $(x,y,z)$ 的法矢量的方向余弦，且 $\cos \gamma <0$ 。

12.9 求 $I=\iint 4xz dy dz-2z dz dx+(1-z^{2}) dx dy$ ，其中 $\Sigma $ 为 $z=a^{y}(0\le y\le 2,a>0,a\ne 1)$ 绕 $z$ 轴旋转所成的曲面下侧。

12.10 计算 $I=\iint \frac{ax dy dz+(z+a)^{2} dx dy}{\sqrt{x^{2}+y^{2}+z^{2}}}$ ，其中 $\Sigma $ 为下半球面 $z=-\sqrt{a^{2}-x^{2}-y^{2}}$ 的上侧， $a$ 为大于零的常数。

12.11 求 $I=\iint 2x^{3}dy dz+2y^{3}dz dx+3(z^{2}-1)dx dy$ ，其中 $\Sigma :z=1-x^{2}-y^{2}$ ( $z\ge 0$ ) 上侧。

12.12 设 $S$ 为椭球面 $\frac{x^{2}}{2}+\frac{y^{2}}{2}+z^{2}=1$ 的上半部分，点 $P(x,y,z)\in S,\pi $ 为 $S$ 在点 $P$ 的切平面， $\rho (x,y,z)$ 为点 $O(0,0,0)$ 到平面 $\pi $ 的距离。求 $I=\iint \frac{z}{\rho (x,y,z)}dS$ 。

12.13 设曲面 $\Sigma $ 为 $x^{2}+y^{2}+(z-1)^{2}=r^{2}$ 的外侧面， $f(x)$ 为连续函数，且 $f(0)=a\ne 0$ ，又知当 $r\to 0$ 时，曲面积分 $\iint xf(yz) dy dz+yf(xz) dz dx+zf(xy) dx dy$ 与 $r^{k}$ 是同阶无穷小，求 $k$ ，并证明：

$$ \lim_{r\to 0}\frac{1}{r^{k}}[\iint xf(yz)dydz+yf(xz)dzdx+zf(xy)dxdy]=4\pi a。 $$

12.14 设 $\Sigma $ 是球面 $x^{2}+y^{2}+z^{2}-2ax-2ay-2az+a^{2}=0$ （常数 $a>0$ ）。证明：

$$ I=∯ (x+y+z-\sqrt{3}a)dS\le 12\pi a^{3}。 $$

12.15 计算 $I=\iint x^{2} dy dz+y^{2} dz dx+z^{2} dx dy$ ，其中 $\Sigma :(x-1)^{2}+(y-1)^{2}+\frac{z^{2}}{4}=1(y\ge 1)$ 外侧。

12.4 答案与提示

12.1 提示:用反证法。

12.2 提示:用高斯公式。

12.3 提示: 利用高斯公式。

12.4 $4\pi tan1$ 。提示:考虑对称性及奇偶性。

12.5 $2\pi a^{2}(e^{2a}-1)$ 。提示：作辅助面 $\Sigma _{1}:x=e^{a}(y^{2}+z^{2}\le a^{2})$ ，取前侧，再用高斯公式。

12.6 $2\pi $ 。提示: 见例 12-10(11)。

12.7 $\pi $ 。提示: 直接用高斯公式计算。

12.8 $\frac{\pi }{10}$ 。提示: 作辅助曲面 $\Sigma _{1}:z=-1(x^{2}+y^{2}\le 1)$ 取上侧, 再用高斯公式。

12.9 $2\pi [2a^{4}-\frac{a^{4}}{\ln a}+\frac{1}{4(\ln a)^{2}}(a^{4}-1)]+4\pi (a^{4}-1)$ 。提示：旋转曲面方程为 $z=a^{\sqrt{x^{2}+y^{2}}}$ ，作 $\Sigma _{1}:z=a^{2}(x^{2}+y^{2}\le 4)$ ，取上侧，再用高斯公式。

12.10 $-\frac{1}{2}\pi a^{3}$ 。提示：作辅助曲面 $\Sigma _{1}:z=0(x^{2}+y^{2}\le a^{2})$ ，取下侧，再用高斯公式。

12.11 $-\pi $ 。提示:作辅助曲面 $\Sigma _{1}:z=0(x^{2}+y^{2}\le 1)$ ，取下侧。

12.12 $\frac{3}{2}\pi $ 。提示：先求切平面 $\pi $ 的方程，再求点 $O(0,0,0)$ 到平面 $\pi $ 的距离。

12.13 k=3。提示:考虑高斯公式和积分中值定理。

12.14 提示: 将球面方程化为标准形式, 考虑对称性。

12.15 $\frac{25}{3}\pi $ 。

13.1 内容概述

这一讲的主要内容是数项级数的判敛、幂级数的求和、函数展开成幂级数。数项级数的判敛包括使用比较判别法、比值判别法、根值判别法对正项级数判敛；使用莱布尼兹判别法以及条件收敛与绝对收敛对变号级数的判敛，含有抽象通项的级数的敛散性证明是一个重点，柯西收敛准则的使用成为关键。幂级数部分包括求收敛半径、收敛域，函数展开为泰勒级数，求幂级数的和函数，利用幂级数求数项级数的和，以及用幂级数考虑反常积分的敛散与计算。

13.2 典型例题分析

[题型13-1]通过计算数项级数的部分和求级数的和

策略 将通项写成某数列相邻项之差以利于计算部分和时求和抵消。

例13-1 若 $a>1$ ，求级数 $\sum \frac{2^{n}}{a^{2^{n}}+1}$ 的和。

分析 通项的分子分母同乘 $a^{2^{n}}-1$ 后，可写成数列 $\frac{2^{n}}{a^{2^{n}}-1}$ 相邻两项之差。

解 $\frac{2^{n}}{a^{2^{n}}+1}=\frac{2^{n}(a^{2^{n}}-1)}{a^{2^{n+1}}-1}=\frac{2^{n}(a^{2^{n}}+1)-2^{n+1}}{a^{2^{n+1}}-1}=\frac{2^{n}}{a^{2^{n}}-1}-\frac{2^{n+1}}{a^{2^{n+1}}-1},$

级数的前 $n$ 项部分和为

$$ S_{n}=\sum \frac{2^{k}}{a^{2^{k}}+1}=\sum (\frac{2^{k}}{a^{2^{k}}-1}-\frac{2^{k+1}}{a^{2^{k+1}}-1})=\frac{1}{a-1}-\frac{2^{n}}{a^{2^{n}}-1}。 $$

因为 $a>1,\lim _{n\to \infty }\frac{2^{n}}{a^{2^{n}}-1}=0$ ，从而级数的和为 $S=\lim _{n\to \infty }S_{n}=\frac{1}{a-1}$ 。

例13-2 求级数 $\sum \arctan \frac{2}{n^{2}}$ 的和。

分析 利用恒等式 $\arctan \frac{a-b}{1+ab}=\arctan a-\arctan b$ ，将通项写成反三角之差。

解 因为

$$ \arctan \frac{2}{n^{2}}=\arctan \frac{(n+1)-(n-1)}{1+(n+1)(n-1)}=\arctan (n+1)-\arctan (n-1) $$

$$ \begin{aligned} &级数的部分和为 \\ &S_{n}=(arctan2-arctan0)+(arctan3-arctan1)+\ldots +(\arctan (n+1)-\arctan (n-1)) \\ &=\arctan (n+1)+\arctan n-arctan1, \end{aligned} $$

所以级数的和为

$$ S=\lim_{n\to \infty }S_{n}=\frac{\pi }{2}+\frac{\pi }{2}-\frac{\pi }{4}=\frac{3\pi }{4}。 $$

例 13-3 求级数 $\sum \frac{1+\frac{1}{2}+\cdots +\frac{1}{n}}{(n+1)(n+2)}$ 的和。

分析 注意到 $\frac{1}{(n+1)(n+2)}=\frac{1}{n+1}-\frac{1}{n+2}$ ，可将通项写成差式。

解 记 $b_{n}=1+\frac{1}{2}+\ldots +\frac{1}{n}(=\ln n+C+\varepsilon )$ ，则级数部分和为

$$ \begin{aligned} S_{n}&=\sum (\frac{b_{k}}{k+1}-\frac{b_{k}}{k+2})=\sum (\frac{b_{k}}{k+1}-\frac{b_{k+1}}{k+2})+\sum \frac{b_{k+1}-b_{k}}{k+2} \\ &=\frac{b_{1}}{2}-\frac{b_{n+1}}{n+2}+\sum \frac{1}{(k+2)(k+1)}=\frac{1}{2}-\frac{b_{n+1}}{n+2}+\frac{1}{2}-\frac{1}{n+2}, \\ 的和为&S=\lim_{n\to \infty }S_{n}=1 \end{aligned} $$

所以级数的和为

注 这里级数不能写成 $\sum \frac{b_{n}}{n+1}-\sum \frac{b_{n}}{n+2}$ , 因为相减的两个级数都是发散的。例 13-4 设 $a_{n}-a_{n-1}=d>0$ , 求级数 $\sum \frac{1}{a_{n}a_{n+1}\cdots a_{n+m}}$ 的和 (其中 $m$ 为正整数)。分析 $\{a_{n}\}$ 为等差数列, 有 $a_{n+m}=a_{n}+md$ , 则 $\frac{md}{a_{n}a_{n+1}\cdots a_{n+m}}=\frac{a_{n+m}-a_{n}}{a_{n}a_{n+1}\cdots a_{n+m}}$ 可写成差式 $\frac{1}{a_{n}a_{n+1}\cdots a_{n+m-1}}-\frac{1}{a_{n+1}\cdots a_{n+m}}$ 。

解 级数的前 $n$ 项部分和为

$$ \begin{aligned} S_{n}&=\sum \frac{1}{a_{k}a_{k+1}\cdots a_{k+m}}=\frac{1}{md}\sum (\frac{1}{a_{k}a_{k+1}\cdots a_{k+m-1}}-\frac{1}{a_{k+1}a_{k+2}\cdots a_{k+m}}) \\ &=\frac{1}{md}(\frac{1}{a_{1}a_{2}\cdots a_{m}}-\frac{1}{a_{n+1}a_{n+2}\cdots a_{n+m}}), \end{aligned} $$

因 $a_{n+i}=a_{1}+(n+i-1)d\to \infty (n\to \infty )$ ，所以级数的和为

$$ S=\lim_{n\to \infty }S_{n}=\frac{1}{md}\frac{1}{a_{1}a_{2}\cdots a_{m}}。 $$

[题型 13-2] 利用比值判别法、根值判别法对正项级数判敛

策略 若 $\lim _{n\to \infty }\frac{a_{n+1}}{a_{n}}=l$ 或 $\lim _{n\to \infty }\sqrt[n]{a_{n}}=l$ ，则 $l<1$ 时级数收敛， $l>1$ 时级数发散， $l=1$ 时需要另法判定。当通项含有连乘积或阶乘时，常使用比值法，通项出现 $n$ 次幂时，常使用根值法。

例13-5 设 $a>0$ ，判别级数 $\sum \frac{a^{\frac{1}{2}n(n+1)}}{(1+a)(1+a^{2})\cdots (1+a^{n})}$ 的敛散性。

分析 通项有连乘积用比值判别法,有失效情形再考察通项的单调性、极限,检查级数收敛的必要条件是否满足。

解 计算易得 $\frac{u_{n}}{u_{n-1}}=\frac{a^{n}}{1+a^{n}}\to {\begin{matrix} 0, & a<1 \\ \frac{1}{2}, & a=1(n\to \infty ), \\ 1, & a>1 \end{matrix}$

当 $a\le 1$ 时，比值极限小于1，原级数收敛；当 $a>1$ 时，比值极限等于1，比值判别法失效。令 $b=\frac{1}{a}<1$ ，此时

$$ \begin{aligned} u_{n}&=\frac{1}{(1+b)(1+b^{2})\cdots (1+b^{n})}(利用不等式e^{x}>1+x,x>0) \\ &>\frac{1}{e^{b}e^{b^{2}}\cdots e^{b^{n}}}>\frac{1}{e^{b/(1-b)}}, \end{aligned} $$

收敛的必要条件 $u_{n}\to 0(n\to \infty )$ 不满足，所以原级数发散。

注 当 $a>1$ 时, $\frac{u_{n}}{u_{n+1}}=\frac{1+a^{n+1}}{a^{n+1}}\to 1$ , 比值判别法失效, 也可考虑用 Raabe 判别法。因 $n(\frac{u_{n}}{u_{n+1}}-1)=\frac{n}{a^{n+1}}\to 0<1$ , 故级数发散。

例 13-6 判别 $\sqrt{2}+\sqrt{\dot{2}-\sqrt{2}}+\sqrt{2-\sqrt{2+\sqrt{2}}}+\sqrt{2-\sqrt{2+\sqrt{2+\sqrt{2}}}}+\cdots $ 的敛散性。

分析 观察到通项数列有递推特征,计算比值的极限,用比值判别法判敛。

解设 $v_{1}=\sqrt{2},v_{n+1}=\sqrt{2+v_{n}}$ ，则 $v_{n}\to 2(n\to \infty )$ 。记级数的通项为 $u_{n}$ ，则

$$ \begin{aligned} \frac{u_{n+1}}{u_{n}}&=\frac{\sqrt{2-v_{n}}}{\sqrt{2-v_{n-1}}}=\frac{\sqrt{2^{2}-v_{n}^{2}}}{\sqrt{2-v_{n-1}}}\cdot \frac{1}{\sqrt{2+v_{n}}}=\frac{\sqrt{4-(2+v_{n-1})}}{\sqrt{2-v_{n-1}}}\cdot \frac{1}{\sqrt{2+v_{n}}} \\ &=\frac{1}{\sqrt{2+v_{n}}}\to \frac{1}{2}<1, \end{aligned} $$

由比值判别法知级数收敛。

例13-7 判别级数 $\sum (\sqrt{n}\sin \frac{1}{\sqrt{n}})^{n^{2}}$ 的敛散性。

分析 通项为幂指式,计算根值的极限,用根值判别法判敛。

解 设通项为 $u_{n}$

$$ \begin{aligned} \lim_{n\to \infty }\sqrt[n]{u_{n}}&=\lim_{n\to \infty }(\sqrt{n}\sin \frac{1}{\sqrt{n}})^{n}=\exp \lim_{n\to \infty }nln(\sqrt{n}\sin \frac{1}{\sqrt{n}}) \\ &=\exp \lim_{n\to \infty }n(\sqrt{n}\sin \frac{1}{\sqrt{n}}-1)=\exp \lim_{n\to \infty }n^{\frac{3}{2}}(\sin \frac{1}{\sqrt{n}}-\frac{1}{\sqrt{n}}) \\ &=\exp \lim_{n\to \infty }n^{\frac{3}{2}}\cdot (-\frac{1}{3!}(\frac{1}{\sqrt{n}})^{3}+o((\frac{1}{\sqrt{n}})^{3}))=\exp (-\frac{1}{6})<1. \end{aligned} $$

由根值判别法知级数收敛。

[题型13-3] 使用比较判别法及其极限形式对正项级数的判敛

策略 用不等关系对级数的通项进行变形以利于使用比较判别法，用等价关系对通项进行变形以利于使用比较判别法的极限形式。等比级数 $\sum aq^{n},p-$ 级数 $\sum \frac{1}{n^{p}}$ 、级数 $\sum \frac{1}{nln^{p}n}$ 常作为比较判别法的比较对象。泰勒公式常用于分离通项（无穷小）的主部，寻找通项的等价无穷小。

例13-8 判别级数 $\sum (\frac{1}{\sqrt{n}}-\sqrt{\ln \frac{n+1}{n}})$ 的敛散性。

分析 利用不等式 $\frac{1}{n+1}<\ln (1+\frac{1}{n})<\frac{1}{n}$ 对通项进行放大和缩小处理。

解 记通项为 $a_{n}$ , 则 $0<a_{n}<\frac{1}{\sqrt{n}}-\frac{1}{\sqrt{n+1}}$ , 而正项级数 $\sum (\frac{1}{\sqrt{n}}-\frac{1}{\sqrt{n+1}})$ 的部分和为 $1-\frac{1}{\sqrt{n+1}}$ , 有上界 1, 故此级数收敛, 再由比较判别法知道原级数收敛。

例13-9 讨论级数 $\sum \frac{\ln n!}{n^{\alpha }}(\alpha >0)$ 的敛散性。

分析 对通项进行放缩,与 p- 级数对比,用比较判别法及其极限形式判敛。

解 当 $\alpha \le 2$ 时，通项 $a_{n}=\frac{ln2+ln3+\cdots +\ln n}{n^{\alpha }}>\frac{n-2}{n^{\alpha }}\sim \frac{1}{n^{\alpha -1}}$ ，因级数 $\sum \frac{1}{n^{\alpha -1}}$ 发散，用比较判别法及其极限形式得原级数发散。

当 $\alpha >2$ 时, $a_{n}<\frac{nlnn}{n^{\alpha }}=\frac{\ln n}{n^{\alpha -1}}$ , 取 $p:1<p<\alpha -1$ , 则 $\varepsilon =\alpha -1-p>0$ , 因为 $n^{p}\frac{\ln n}{n^{\alpha -1}}=\frac{\ln n}{n^{\varepsilon }}\to 0(n\to \infty )$ , 而 $\sum \frac{1}{n^{p}}(p>1)$ 收敛, 用比较判别法及其极限形式知 $\sum \frac{\ln n}{n^{\alpha -1}}$ 收敛, 故原级数收敛。

例 13-10 设 $\alpha >0$ ，讨论级数 $\sum \frac{n}{1^{\alpha }+2^{\alpha }+\cdots +n^{\alpha }}$ 的敛散性。

分析 级数通项的分母为一和式,将和式往黎曼和形式变化,用定积分计算和式极限,并用比较判别法的极限形式判敛。

解 记通项为 $a_{n}$ , 则

$$ \frac{\frac{1}{n^{\alpha }}}{a_{n}}=\frac{1^{\alpha }+2^{\alpha }+\cdots +n^{\alpha }}{n^{\alpha +1}}=\sum (\frac{k}{n})^{\alpha }\frac{1}{n}\to \int x^{\alpha }dx=\frac{1}{1+\alpha }, $$

由比较判别法的极限形式知，原级数与 $p$ 级数 $\sum \frac{1}{n^{\alpha }}$ 敛散性相同，即当 $\alpha >1$ 时，原级

数收敛；当 $0<\alpha \le 1$ 时，原级数发散。

例13-11 判别级数 $\sum \int \cos ^{n}xdx$ 的敛散性。

分析 通项是积分计算有困难, 若直接用积分性质只能放大为 $\frac{\pi }{4}$ , 缩小为 $\frac{\pi }{4}\cdot (\frac{\sqrt{2}}{2})^{n}$ , 比较判别法用不了。但通项可写成 $\int \cos ^{n}xdx-\int \cos ^{n}xdx$ , 而 $\int \cos ^{n}xdx$ 可以计算出来, $\sum \int \cos ^{n}xdx$ 可以用比较判别法判敛。

解 记 $b_{n}=\int \cos ^{n}xdx$ ，有 $b_{n}>b_{n+1}$ ，而

$$ b_{n}\cdot b_{n+1}=\frac{\pi }{2}\cdot \frac{n!!}{(n+1)!!}\cdot \frac{(n-1)!!}{n!!}=\frac{\pi }{2}\cdot \frac{1}{n+1}, $$

所以 $b_{n}>\sqrt{\frac{\pi }{2}}\cdot \frac{1}{\sqrt{n+1}}$ ，由级数 $\sum \frac{1}{\sqrt{n+1}}$ 发散及比较判别法知 $\sum b_{n}$ 发散。

又 $\int \cos ^{n}xdx\le (\frac{1}{\sqrt{2}})^{n}\cdot \frac{\pi }{4}$ ，知 $\sum \int \cos ^{n}xdx$ 收敛。利用级数的线性性质得 $\sum \int \cos ^{n}xdx$ 发散。

例13-12 讨论级数 $\sum \frac{1}{n^{p}}(1-\frac{xlnn}{n})^{n}$ 的敛散性与参数 $p,x$ 的关系。

分析 $n$ 充分大时, $1-\frac{xlnn}{n}>0$ , 级数为正项级数, 可与 $p-$ 级数进行比较, 用比较判别法的极限形式判敛。

解 通项 $u_{n}=\frac{1}{n^{p}}(1-\frac{xlnn}{n})^{n}=\frac{1}{n^{p}}[(1-\frac{xlnn}{n})^{-\frac{n}{xlnn}}]^{-xlnn}$ , 因 $(1-\frac{xlnn}{n})^{-\frac{n}{xlnn}}\to e$ , 而 $e^{-xlnn}=\frac{1}{n^{x}}$ , 取 $v_{n}=\frac{1}{n^{p+x}}$ , 计算 $\lim _{n\to \infty }\frac{u_{n}}{v_{n}}$ 。因

$$ \begin{aligned} \lim_{n\to \infty }\ln \frac{u_{n}}{v_{n}}&=\lim_{n\to \infty }\ln \{n^{x}(1-\frac{xlnn}{n})^{n}\}=\lim_{n\to \infty }\{xlnn+nln(1-\frac{xlnn}{n})\} \\ &=\lim_{n\to \infty }\{xlnn+n[-\frac{xlnn}{n}-\frac{1}{2}\frac{x^{2}\ln ^{2}n}{n^{2}}+o(\frac{x^{2}\ln ^{2}n}{n^{2}})]\} \\ &=\lim_{n\to \infty }[-\frac{1}{2}\frac{x^{2}\ln ^{2}n}{n}+o(\frac{x^{2}\ln ^{2}n}{n})]=0, \end{aligned} $$

所以 $\lim _{n\to \infty }\frac{u_{n}}{v_{n}}=1$ ，原级数与 $\sum v_{n}=\sum \frac{1}{n^{p+x}}$ 有相同的敛散性，即当且仅当 $p+x>1$ 时原级数收敛。

例13-13 判别级数 $\sum (\sqrt[n]{a}-\sqrt{1+\frac{1}{n}})(a>0)$ 的敛散性。

分析 利用泰勒公式将通项(无穷小)变形,寻找通项的等价无穷小。

解 由泰勒公式

$$ e^{x}=1+x+x^{2}/2+o(x^{2}), (1+x)^{\alpha }=1+\alpha x+\frac{1}{2}\alpha (\alpha -1)x^{2}+o(x^{2}), $$

$$ \sqrt[n]{a}=e^{\frac{1}{n}\ln a}=1+\frac{1}{n}\ln a+\frac{1}{2n^{2}}\ln ^{2}a+o(\frac{1}{n^{2}}), \sqrt{1+\frac{1}{n}}=1+\frac{1}{2n}-\frac{1}{8n^{2}}+o(\frac{1}{n^{2}}) $$

故级数通项为 $a_{n}=(\ln a-\frac{1}{2})\frac{1}{n}+(\frac{1}{2}\ln ^{2}a+\frac{1}{8})\frac{1}{n^{2}}+o(\frac{1}{n^{2}})$

当 $\ln a-\frac{1}{2}\ne 0$ ，即 $a\ne \sqrt{e}$ 时， $a_{n}\sim (\ln a-\frac{1}{2})\frac{1}{n}(n\to \infty )$ 且不变号，知原级数发散。

当 $\ln a-\frac{1}{2}=0$ ，即 $a=\sqrt{e}$ 时， $a_{n}\sim \frac{1}{4n^{2}}(n\to \infty )$ ，知原级数收敛。

[题型13-4] 变号级数判敛

策略 对于变号级数, 可先看其绝对值级数 $\sum |u_{n}|$ 是否收敛。当绝对值级数收敛时, 原级数为绝对收敛; 当绝对值级数发散时, 可分为以下几种情形。

（1）若用比值法判别出绝对值级数是发散的，此时通项 $|u_{n}|$ 是单调增加不趋于零的，故 $u_{n}$ 也不趋于零，原级数 $\sum u_{n}$ 发散。

- 若级数为莱布尼兹型交错级数 $\sum (-1)^{n-1}a_{n}$ (即 $a_{n}$ 单调减少趋于零), 此时原级数 $\sum u_{n}$ 收敛, 或确切地说是条件收敛。

- 其他情况可利用求部分和法、加括号法、分项法等来讨论原级数的敛散性。

例13-14 判定级数 $\sum sin[\pi (3+\sqrt{5})^{n}]$ 的敛散性。

分析 通项的符号不明确, 可用正弦函数的周期性将通项与 $sin[\pi (3-\sqrt{5})^{n}]$ 联系。

解 考虑 $(3+\sqrt{5})^{n}+(3-\sqrt{5})^{n}=\sum C_{n}^{k}3^{n-k}(\sqrt{5})^{k}+\sum C_{n}^{k}3^{n-k}(-\sqrt{5})^{k}$ $=\sum C_{n}^{k}[1+(-1)^{k}]3^{n-k}(\sqrt{5})^{k}$ $=2[3^{n}+C_{n}^{2}3^{n-2}\cdot 5+C_{n}^{4}3^{n-4}\cdot 5^{2}+\cdots ]$ $=A_{n}$

是偶数,所以

$$ sin[\pi (3+\sqrt{5})^{n}]=sin[A_{n}\pi -\pi (3-\sqrt{5})^{n}]=-sin[\pi (3-\sqrt{5})^{n}], $$

$$ |sin[\pi (3+\sqrt{5})^{n}]|=sin[\pi (3-\sqrt{5})^{n}]\le \pi (3-\sqrt{5})^{n}, $$

而正项等比级数 $\sum \pi (3-\sqrt{5})^{n}$ 收敛, 故原级数绝对收敛。

例13-15 判定级数 $\sum \sin \pi \frac{n^{2}+n\alpha +\beta }{n}$ 的敛散性。

分析 通项 $u_{n}$ 能写成 $sin[n\pi +\alpha \pi +\frac{\beta \pi }{n}]=(-1)^{n}\sin (\alpha \pi +\frac{\beta \pi }{n})$ 。

解 当 $\alpha $ 为整数时, $u_{n}=(-1)^{n+\alpha }\sin \frac{\beta }{n}\pi $ , 若 $\beta \ne 0$ , 级数是莱布尼兹型交错级数且 $|u_{n}|\sim \frac{|\beta |}{n}\pi $ , 故级数为条件收敛; 若 $\beta =0$ , 级数通项为 0, 当然收敛。

当 $\alpha $ 不为整数时， $\lim _{n\to \infty }|u_{n}|=|\sin \alpha \pi |\ne 0$ ，级数发散。

例13-16 设 $u_{n}\ne 0$ ，且 $\lim _{n\to \infty }\frac{n}{u_{n}}=1$ ，判定级数 $\sum (-1)^{n+1}(\frac{1}{u_{n}}+\frac{1}{u_{n+1}})$ 的敛散性。

分析 级数是交错级数,但不能确定是莱布尼兹型的,其绝对值级数又是发散的,这时可通过计算部分和考虑此交错级数的敛散。

解 由 $\lim _{n\to \infty }\frac{n}{u_{n}}=1$ ，知 $\frac{1}{u_{n}}\sim \frac{1}{n},\frac{1}{u_{n}}+\frac{1}{u_{n+1}}\sim \frac{2}{n}$ ，原级数非绝对收敛。但原级数 $\sum (-1)^{n+1}(\frac{1}{u_{n}}+\frac{1}{u_{n+1}})$ 的前 $n$ 项部分和为

$$ S_{n}=\sum (-1)^{k+1}(\frac{1}{u_{k}}+\frac{1}{u_{k+1}})=\frac{1}{u_{1}}+(-1)^{n+1}\frac{1}{u_{n+1}}, $$

其极限为 $\frac{1}{u_{1}}$ ，即原级数收敛，从而原级数是条件收敛的。

例13-17 讨论级数 $\sum \ln (1+\frac{(-1)^{n-1}}{n^{p}})(p>0)$ 的敛散性。

分析 用泰勒公式将级数的通项分离为泰勒多项式与高阶无穷小之和,再用分项法给出级数的敛散。

解 此级数的通项为

$$ u_{n}=\ln (1+\frac{(-1)^{n-1}}{n^{p}})=\frac{(-1)^{n-1}}{n^{p}}-\frac{1}{2}\frac{1}{n^{2p}}+o(\frac{1}{n^{2p}}), $$

记

$$ b_{n}=\frac{1}{2}\frac{1}{n^{2p}}+o(\frac{1}{n^{2p}})\sim \frac{1}{2}\frac{1}{n^{2p}},u_{n}=\frac{(-1)^{n-1}}{n^{p}}-b_{n}。 $$

当 $p>1$ 时， $\sum \frac{(-1)^{n-1}}{n^{p}}$ 绝对收敛， $\sum b_{n}$ 收敛，故 $\sum u_{n}$ 绝对收敛。

当 $0<p\le \frac{1}{2}$ 时， $\sum \frac{(-1)^{n-1}}{n^{p}}$ 条件收敛， $\sum b_{n}$ 发散，故 $\sum u_{n}$ 发散。

当 $\frac{1}{2}<p\le 1$ 时， $\sum \frac{(-1)^{n-1}}{n^{p}}$ 条件收敛， $\sum b_{n}$ 收敛，故 $\sum u_{n}$ 条件收敛。

例 13-18 讨论级数 $1-\frac{1}{2^{x}}+\frac{1}{3}-\frac{1}{4^{x}}+\cdots +\frac{1}{2n-1}-\frac{1}{(2n)^{x}}+\cdots (x>0)$ 的敛散性。

分析 级数为交错级数, $x\ne 1$ 时它不是莱布尼兹型的,用分项法、加括法判敛。

解（1）当 $x=1$ 时，级数为 $1-\frac{1}{2}+\frac{1}{3}-\frac{1}{4}+\ldots +\frac{1}{2n-1}-\frac{1}{2n}+\ldots $ ，它是条件收敛的。

- 当 x > 1 时，级数为 $1+\frac{1}{3}+\cdots +\frac{1}{2n-1}+\cdots $ 与 $\frac{1}{2^{x}}+\frac{1}{4^{x}}+\cdots +\frac{1}{(2n)^{x}}+\cdots $ 的差，前者发散，后者收敛，故原级数发散。

- 当 0 < x < 1 时，级数加括号变为 $1-(\frac{1}{2^{x}}-\frac{1}{3})-(\frac{1}{4^{x}}-\frac{1}{5})-\cdots -(\frac{1}{(2n)^{x}}-\frac{1}{2n+1})-\cdots $ ，去掉第一项后不变号，且 $\frac{1}{(2n)^{x}}-\frac{1}{2n+1}\sim \frac{1}{(2n)^{x}}$ ，由 $\sum \frac{1}{(2n)^{x}}$ 发散，知原级数发散。

[题型13-5]通项包含有抽象数列的级数的敛散性证明

策略 常用方法有：

- 定义或基本性质(适合于任意项级数);

- 比较判别法及其极限形式(适合于正项级数);

- 柯西收敛准则 $(\sum a_{n}$ 收敛的充要条件为 $\forall \varepsilon >0,\exists N,\forall n>N,m\ge 0,|a_{n}+a_{n+1}+\cdots +a_{n+m}|<\varepsilon )$ 。

例13-19 设 $\sum a_{n}$ 为正项级数, 数列 $\{a_{n}\}$ 单调减少, 试证明级数 $\sum a_{n}$ 收敛的充分必要条件是级数 $\sum 2^{n}a_{2^{n}}$ 收敛。

分析 将两级数的部分和关联,利用正项级数收敛的充要条件为部分和有上界来证明。

证明 记 $S_{n}=\sum a_{k},\sigma _{n}=\sum 2^{k}a_{2^{k}}$ ，则由数列 $\{a_{n}\}$ 单调减少可得

$$ \begin{array}{l} S_{2^{n}}=a_{1}+a_{2}+(a_{3}+a_{4})+(a_{5}+\ldots +a_{8})+\ldots +(a_{2^{n-1}+1}+\ldots +a_{2^{n}}) \\ >a_{2}+2a_{4}+4a_{8}+\ldots +2^{n-1}a_{2^{n}}=\frac{1}{2}\sigma _{n}, \end{array} $$

另一方面

$$ S_{2^{n}-1}=a_{1}+(a_{2}+a_{3})+(a_{4}+\ldots +a_{7})+\ldots +(a_{2^{n-1}}+\ldots +a_{2^{n}-1}) $$

$$ <a_{1}+2a_{2}+4a_{4}+\ldots +2^{n-1}a_{2^{n-1}}=a_{1}+\sigma _{n-1}。 $$

所以 $\{\sigma _{n}\}$ 有上界的充要条件为 $\{S_{2^{n}}\}$ 有上界，故级数 $\sum a_{n}$ 收敛的充要条件是级数 $\sum 2^{n}a_{2^{n}}$ 收敛。

例13-20 设 $\sum u_{n}$ 为正项级数， $\{v_{n}\}$ 为正实数列，记 $a_{n}=\frac{u_{n}v_{n}}{u_{n+1}}-v_{n+1}$ ，如果 $\lim _{n\to \infty }a_{n}=a$ ，且 $a$ 为正实数或正无穷，证明级数 $\sum u_{n}$ 收敛。

分析 注意到 $\lim _{n\to \infty }\frac{u_{n}v_{n}-u_{n+1}v_{n+1}}{u_{n+1}}=a$ ，验证 $\sum (u_{n}v_{n}-u_{n+1}v_{n+1})$ 收敛，用正项级数比较判别法证明。

证明 由 $\lim _{n\to \infty }a_{n}=a>0$ 得，存在 $N$ ，当 $n\ge N$ 时， $a_{n}>0$ ，即 $\frac{u_{n}v_{n}}{u_{n+1}}-v_{n+1}>0$ ，或 $u_{n}v_{n}-u_{n+1}v_{n+1}>0$ 。

而正项级数 $\sum (u_{n}v_{n}-u_{n+1}v_{n+1})$ 的部分和 $u_{N}v_{N}-u_{n+1}v_{n+1}<u_{N}v_{N}$ 有上界，故级数收敛，再由比较判别法得 $\sum u_{n}$ 收敛。

例13-21 设 $a_{n}>0,\lim _{n\to \infty }\frac{\ln \frac{1}{a_{n}}}{\ln n}=q$ ，试证明当 $q>1$ 时 $\sum a_{n}$ 收敛，当 $q<1$ 时 $\sum a_{n}$ 发散。

分析 从极限条件可得 $\ln \frac{1}{a_{n}}\sim qlnn$ ，即 $\ln \frac{1}{a_{n}}\sim \ln n^{q},a_{n}$ 可与 $\frac{1}{n^{q}}$ 比较。

证明 当 $q>1$ 时，取 $p$ 使得 $q>p>1$ ，由 $\lim _{n\to \infty }\frac{\ln \frac{1}{a_{n}}}{\ln n}=q>p$ ，对充分大的 $n$ 都有 $\frac{\ln \frac{1}{a_{n}}}{\ln n}>p$ ，即 $a_{n}<\frac{1}{n^{p}}$ ，所以原级数收敛；当 $q<1$ 时，由 $\lim _{n\to \infty }\frac{\ln \frac{1}{a_{n}}}{\ln n}=q<1$ ，对充分大的 $n$ 都有 $\frac{\ln \frac{1}{a_{n}}}{\ln n}<1$ ，即 $a_{n}>\frac{1}{n}$ ，所以原级数发散。

注 此题易犯如下错误:从 $\ln \frac{1}{a_{n}}\sim \ln n^{q}$ 得 $a_{n}\sim \frac{1}{n^{q}}$ 是错误的。如取 $a_{n}=\frac{1}{nln^{\beta }n}$ ，此时 $\ln \frac{1}{a_{n}}\sim \ln n$ ，但是 $a_{n}\sim \frac{1}{n}$ 不成立。这也说明题中 q=1 时敛散性不定。

例 13-22 设级数 $\sum u_{n}(u_{n}>0)$ 发散，又 $S_{n}=u_{1}+u_{2}+\cdots +u_{n}$ ，证明：

- $\sum \frac{u_{n}}{S_{n}}$ 发散；(2) $\sum \frac{u_{n}}{S_{n}^{2}}$ 收敛。

分析 级数通项 $\frac{u_{n}}{S_{n}}$ 不容易缩小, 比较判别法用不了, 考虑用柯西收敛准则证明其发散; 而通项 $\frac{u_{n}}{S_{n}^{2}}\le \frac{u_{n}}{S_{n}S_{n-1}}$ 容易放大, 直接用比较判别法证明。

证明 由正项级数 $\sum u_{n}$ 发散, 知 $S_{n}\to \infty $ 。

- $\forall n,\exists p$ , 使 $S_{n+p}>2S_{n}$ , 此时 $\frac{u_{n+1}}{S_{n+1}}+\frac{u_{n+2}}{S_{n+2}}+\cdots +\frac{u_{n+p}}{S_{n+p}}>\frac{u_{n+1}+u_{n+2}+\cdots +u_{n+p}}{S_{n+p}}=1-\frac{S_{n}}{S_{n+p}}>\frac{1}{2}$ ,

表明 $\sum \frac{u_{n}}{S_{n}}$ 不满足柯西收敛准则，故发散。

- $\frac{u_{n}}{S_{n}^{2}}\le \frac{u_{n}}{S_{n}S_{n-1}}=\frac{S_{n}-S_{n-1}}{S_{n}S_{n-1}}=\frac{1}{S_{n-1}}-\frac{1}{S_{n}}$ , 正项级数 $\sum (\frac{1}{S_{n-1}}-\frac{1}{S_{n}})$ 的前 $n$ 项部分和为 $\frac{1}{S_{1}}-\frac{1}{S_{n+1}}\le \frac{1}{S_{1}}$ , 是收敛的, 由比较判别法知 $\sum \frac{u_{n}}{S_{n}^{2}}$ 收敛。

注 此题变化为 $p>1$ 时，级数 $\sum \frac{u_{n}}{S_{n}^{p}}$ 也收敛。只需利用微分中值公式

$$ S_{n}^{1-p}-S_{n-1}^{1-p}=(1-p)S^{-p}u_{n} (S_{n-1}<S<S_{n}) $$

即得通项的放大， $\frac{u_{n}}{S_{n}^{p}}<S^{-p}u_{n}=\frac{1}{p-1}(\frac{1}{S_{n-1}^{p-1}}-\frac{1}{S_{n}^{p-1}})$ ，仿上得证。

例13-23 设 $b_{n}>0$ ，若 $\lim _{n\to \infty }n(\frac{b_{n}}{b_{n+1}}-1)=r$ ，证明：

- 当 $r_{\circ }>0$ 时, 级数 $\sum (-1)^{n-1}b_{n}$ 收敛;

- 当 $r>1$ 时, 级数 $\sum b_{n}$ 收敛。

分析 从极限条件来推证数列 $\{b_{n}\}$ 单调减少趋于零，用莱布尼兹判别法证交错级数收敛，将 $b_{n}$ 与 $\frac{1}{n^{\beta }}$ 对比证 $\sum b_{n}$ 收敛。

证明 （1）由 $\lim _{n\to \infty }n(\frac{b_{n}}{b_{n+1}}-1)=r>0$ 可知，对充分大的 n，有 $n(\frac{b_{n}}{b_{n+1}}-1)>0$ ，故数列 $\{b_{n}\}$ 单调减少有下界 0，从而收敛，进而级数 $\sum (b_{n}-b_{n+1})$ 也收敛。又 $\lim _{n\to \infty }\frac{b_{n}-b_{n+1}}{n^{-1}b_{n+1}}=r>0$ ，由比较判别法，知 $\sum n^{-1}b_{n+1}$ 也收敛。若 $\{b_{n}\}$ 的极限为正数，应有 $\sum n^{-1}b_{n+1}$ 发散，导致矛盾，所以 $\{b_{n}\}$ 的极限为零。交错级数 $\sum (-1)^{n-1}b_{n}$ 为莱布尼兹型，故收敛。

- 若 $\alpha >\beta $ ，由 $f(x)=1+\alpha x-(1+x)^{\beta }=(\alpha -\beta )x+o(x^{2})$ ，知存在 $\delta >0$ ，当 $0<x<\delta $ 时， $f(x)=1+\alpha x-(1+x)^{\beta }>0$ ，即 $1+\alpha x>(1+x)^{\beta }$ 。

因 $\lim _{n\to \infty }n(\frac{b_{n}}{b_{n+1}}-1)=r>1$ ，让 $r>\alpha >\beta >1$ ，则对充分大的 $n$ ，有 $n(\frac{b_{n}}{b_{n+1}}-1)>$ $\alpha $ ，即有 $\frac{b_{n}}{b_{n+1}}>1+\frac{\alpha }{n}>(1+\frac{1}{n})^{\beta }=\frac{(n+1)^{\beta }}{n^{\beta }}$ ，表明数列 $\{n^{\beta }b_{n}\}$ 从某项单调减少，必有上界 $M$ ，所以 $b_{n}\le M/n^{\beta }$ ，故级数 $\sum b_{n}$ 收敛。

注 第(1)小题的证明也可如下考虑:由 $\lim _{n\to \infty }n(\frac{b_{n}}{b_{n+1}}-1)=r>0$ , 让 $r>\alpha >\beta >0$ , 则对充分大的 n, 有 $n(\frac{b_{n}}{b_{n+1}}-1)>\alpha $ , 即有 $\frac{b_{n}}{b_{n+1}}>1+\frac{\alpha }{n}>(1+\frac{1}{n})^{\beta }=\frac{(n+1)^{\beta }}{n^{\beta }}$ , 表明数列 $\{n^{\beta }b_{n}\}$ 从某项单调减少, 必有上界 M, 所以 $b_{n}\le M/n^{\beta },\{b_{n}\}$ 单调减少趋于零。

第（2）小题的证明可作如下考虑：由 $\lim _{n\to \infty }n(\frac{b_{n}}{b_{n+1}}-1)=r>1$ ，得 $\lim _{n\to \infty }\frac{nb_{n}-(n+1)b_{n+1}}{b_{n+1}}=r-1>\alpha >0$ ，对充分大的 $n$ ，有 $\frac{nb_{n}-(n+1)b_{n+1}}{b_{n+1}}>\alpha >0,$ 由级数 $\sum (nb_{n}-(n+1)b_{n+1})$ 收敛，可得 $\sum b_{n+1}$ 也收敛。

例 13-24 设 $\{a_{n}\}$ 满足不等式 $0\le a_{k}\le 100a_{n}$ ，其中 $n\le k\le 2n,n=1,2,\cdots $ ，又级数 $\sum a_{n}$ 收敛，证明： $\lim _{n\to \infty }na_{n}=0$ 。

分析 利用柯西收敛准则 $(\sum a_{n} 收敛\Leftrightarrow \forall m\ge 0,\lim _{n\to \infty }|a_{n}+a_{n+1}+\cdots +a_{n+m}|=0)$ 及题设不等式条件对 $na_{n}$ 估值。

证明 由 $\sum a_{n}$ 收敛，知 $a_{n}+a_{n+1}+\cdots +a_{2n-1}\to 0(n\to \infty )$ ，又 $0\le a_{2n}\le 100a_{n}$ ， $0\le a_{2n}\le 100a_{n+1},\cdots ,0\le a_{2n}\le 100a_{2n-1}$ ，所以 $0\le na_{2n}\le 100(a_{n}+a_{n+1}+\cdots +a_{2n-1})\to 0$ ，即 $\lim _{n\to \infty }(2n)a_{2n}=0$ ，又 $0\le (2n+1)a_{2n+1}\le (2n+1)100a_{2n}<200(2n)a_{2n}\to 0$ ，故 $\lim _{n\to \infty }(2n+1)a_{2n+1}=0$ ，综上得 $\lim _{n\to \infty }na_{n}=0$ 。

例13-25 若正项级数 $\sum a_{n}$ 收敛，且 $\{a_{n}\}$ 单调减少，证明： $\lim _{n\to \infty }na_{n}=0$ 。

分析 利用柯西收敛准则及数列 $\{a_{n}\}$ 的单调性对 $na_{n}$ 估值。

证明 由 $\sum a_{n}$ 收敛, 知 $a_{n}+a_{n+1}+\cdots +a_{2n-1}\to 0(n\to \infty )$ , 又 $\{a_{n}\}$ 正值单调减少, 有 $na_{2n}\le a_{n}+a_{n+1}+\cdots +a_{2n-1}\to 0(n\to \infty )$ , 即 $\lim _{n\to \infty }(2n)a_{2n}=0$ 。

又 $(2n+1)a_{2n+1}\le (2n+1)a_{2n}<2(2n)a_{2n}\to 0(n\to \infty )$ ，即 $\lim _{n\to \infty }(2n+1)a_{2n+1}=$ 0，综上所述得 $\lim _{n\to \infty }na_{n}=0$ 。

例13-26 若对于任意收敛于0的数列 $\{x_{n}\}$ , 级数 $\sum a_{n}x_{n}$ 都是收敛的, 试证明级数 $\sum a_{n}$ 绝对收敛。

分析 用反证法。在级数 $\sum a_{n}$ 非绝对收敛时，寻找一个收敛于0的数列 $\{x_{n}\}$ ，使级数 $\sum a_{n}x_{n}$ 发散，导致矛盾即可。

证明 设级数 $\sum |a_{n}|$ 发散, 即 $\sum |a_{n}|=+\infty $ , 则 $\forall k,n,\exists m$ , 使 $\sum |a_{i}|\ge k$ 。因此: 对 $k=1,n=1$ , 存在 $m_{1}$ , 使 $\sum |a_{i}|\ge 1$ ; 对 $k=2,n=m_{1}+1$ , 存在 $m_{2}$ , 使 $\sum |a_{i}|\ge 2$ ;

由此得到 $1\le m_{1}<m_{2}<\cdots <m_{k}<\cdots $ ，使 $\sum |a_{i}|\ge k$ 。取 $x_{i}=\frac{1}{k}\sgn a_{i}$ ， $m_{k-1}<i\le m_{k}$ ，则 $\sum a_{i}x_{i}=\sum |a_{i}|\frac{1}{k}\ge 1$ 。这时数列 $\{x_{n}\}$ 收敛于 0，但级数 $\sum a_{n}x_{n}$ 不满足柯西收敛准则，是发散的，与题设矛盾。故 $\sum a_{n}$ 应为绝对收敛。

[题型13-6] 求幂级数的收敛区间与收敛域

策略 套用公式 $R=\lim _{n\to \infty }|\frac{a_{n}}{a_{n+1}}|$ 或 $R=\lim _{n\to \infty }\frac{1}{\sqrt[n]{a_{n}|}}$ ，或者对绝对值级数使用比值法求收敛半径，写收敛区间 $(x_{0}-R,x_{0}+R)$ ，讨论端点的敛散性。注意逐项求导与逐项积分不改变收敛半径，但收敛区间端点敛散性可能变化。

例13-27 求幂级数 $\sum (1-nln(1+\frac{1}{n}))x^{n}$ 的收敛域。

分析 先套用公式求收敛半径,确定收敛区间,再考察收敛区间端点级数的敛散性。

解 幂级数的系数 $a_{n}=1-nln(1+\frac{1}{n})=1-n(\frac{1}{n}-\frac{1}{2n^{2}}+o(\frac{1}{n^{2}}))=\frac{1}{2n}+$ $o(\frac{1}{n})\sim \frac{1}{2n},a_{n+1}\sim \frac{1}{2(n+1)}\sim \frac{1}{2n}$ ，由收敛半径公式 $R=\lim _{n\to \infty }\frac{|a_{n}|}{|a_{n+1}|}$ 得幂级数的收敛半径为1，从而收敛区间为 $(-1,1)$ 。

当 $x=-1$ 时，幂级数成为 $\sum (-1)^{n}(1-nln(1+\frac{1}{n}))$ ，这里 $a_{n}=1-nln(1+\frac{1}{n})\sim \frac{1}{2n}$ 趋于零，下面证明 $\{a_{n}\}$ 单调减少。设 $f(x)=1-\frac{\ln (1+x)}{x}(0<x\le 1)$ ，则

$$ \begin{aligned} f^{'}(x)&=\frac{\ln (1+x)-\frac{x}{1+x}}{x^{2}}=\frac{\ln (1+x)-\ln (1+0)-\frac{x}{1+x}}{x^{2}} \\ &=\frac{\frac{x}{1+\xi }-\frac{x}{1+x}}{x^{2}}>0(0<\xi <x) \end{aligned} $$

所以 $a_{n}=f(\frac{1}{n})$ 单调减少，交错级数 $\sum (-1)^{n}a_{n}$ 为莱布尼兹型，是收敛的，且为条件收敛。

当 $x=1$ 时，幂级数成为正项级数 $\sum (1-nln(1+\frac{1}{n}))$ ，通项等价于 $\frac{1}{2n}$ ，级数是发散的。

综上所述，幂级数的收敛域为 $[-1,1)$ 。

注 $\sum (-1)^{n}(1-nln(1+\frac{1}{n}))$ 的条件收敛也可如下证明： $a_{n}=1-nln(1+\frac{1}{n})=1-n[\frac{1}{n}-\frac{1}{2n^{2}}+\frac{1}{3n^{3}}+o(\frac{1}{n^{3}})]=\frac{1}{2n}-\frac{1}{3n^{2}}(1+o(1))$ ，记 $b_{n}=\frac{1}{3n^{2}}(1+o(1))$ ，级数为 $\sum (-1)^{n}\frac{1}{n}$ （条件收敛）与 $\sum (-1)^{n}b_{n}$ （绝对收敛）之差。

例13-28 求幂级数 $\sum \frac{1}{n(3^{n}+(-2)^{n})}x^{n}$ 的收敛域。

分析 先套用公式求收敛半径,确定收敛区间,再考察收敛区间端点级数的敛散性。

解 幂级数的系数 $a_{n}=\frac{1}{n3^{n}}\cdot \frac{1}{1+(-\frac{2}{3})^{n}}\sim \frac{1}{n3^{n}},a_{n+1}\sim \frac{1}{(n+1)3^{n+1}}\sim \frac{1}{n3^{n+1}}$ 由收敛半径公式 $R=\lim _{n\to \infty }\frac{|a_{n}|}{|a_{n+1}|}$ 得幂级数的收敛半径为3，从而收敛区间为 $(-3,3)$ 。

当 $x=-3$ 时，幂级数成为交错级数 $\sum (-1)^{n}\frac{1}{n(1+(-\frac{2}{3})^{n})}$ ，由于

$$ \frac{1}{n(1+(-\frac{2}{3})^{n})}=\frac{1}{n}(1-(-\frac{2}{3})^{n}+o(-\frac{2}{3})^{n})=\frac{1}{n}-\frac{1}{n}(-\frac{2}{3})^{n}(1+o(1)), $$

记 $b_{n}=\frac{1}{n}(-\frac{2}{3})^{n}(1+o(1))$ ，交错级数为 $\sum (-1)^{n}\frac{1}{n}$ 与 $\sum (-1)^{n}b_{n}$ 之差，前者条件收敛，后者绝对收敛，故交错级数为条件收敛。

当 $x=3$ 时，幂级数成为正项级数 $\sum \frac{1}{n(1+(-\frac{2}{3})^{n})}$ ，通项等价于 $\frac{1}{n}$ ，级数是发散的。

综上所述，幂级数的收敛域为 $[-3,3)$ 。

例13-29 设 $\{a_{n}\}$ 为正项数列， $A_{n}=\sum a_{k}$ 。若 $A_{n}\to \infty $ ，且 $\frac{a_{n}}{A_{n}}\to 0$ ，证明幂级数 $\sum a_{n}x^{n}$ 的收敛半径为 1。

分析 构造一个幂级数 $\sum A_{n}x^{n}$ ，考虑它与 $\sum a_{n}x^{n}$ 的收敛半径之间的关系。

证明 设 $\sum a_{n}x^{n}$ 与 $\sum A_{n}x^{n}$ 的收敛半径分别为 $r,R$ , 易知 $r\ge R$ 。由 $A_{n}\to \infty $ 知幂级数 $\sum a_{n}x^{n}$ 在 1 处发散, 从而 $r\le 1$ 。又由 $\frac{a_{n}}{A_{n}}\to 0$ 得 $R=\lim _{n\to \infty }\frac{A_{n-1}}{A_{n}}=\lim _{n\to \infty }(1-\frac{a_{n}}{A_{n}})=1$ 。综上所述得 $r=1$ 。

[题型13-7] 将函数展开为幂级数

策略 主要是使用间接展开法, 即利用基本展开式进行变量替换、加减运算、幂级数的逐项求导与逐项求积等来展开函数。基本展开式如下: (1) $\frac{1}{1-x}=\sum x^{n},|x|<1;$ (2) $e^{x}=\sum \frac{x^{n}}{n!},|x|<+\infty ;$ (3) $\sin x=\sum (-1)^{n}\frac{x^{2n+1}}{(2n+1)!},|x|<+\infty ;$ (4) $\cos x=\sum (-1)^{n}\frac{x^{2n}}{(2n)!},|x|<+\infty ;$ (5) $\ln (1+x)=\sum (-1)^{n}\frac{x^{n+1}}{n+1},-1<x\le 1;$ (6) $\arctan x=\sum (-1)^{n}\frac{x^{2n+1}}{2n+1},-1\le x\le 1;$

- $(1+x)^{\alpha }=\sum \frac{\alpha (\alpha -1)\cdots (\alpha -n+1)}{n!}x^{n},-1<x<1$ 。

例13-30 将下列函数展开成 $x$ 的幂级数：

- $f(x)=\ln (1+x^{2}+x^{4})$ (2） $f(x)=\arctan \frac{x-x^{2}}{1+x^{3}}$ （3） $f(x)=\int t^{2}\cos tdt;$ (4） $f(x)=\frac{d^{2}}{dx^{2}}(\frac{e^{x^{2}}-1}{x^{2}})$

分析 将(1)、(2)中函数写作二函数之差再展开；(3)、(4)用逐项求导与逐项求积来展开。

解（1）当 $|x|<1$ 时， $f(x)=\ln (1-x^{6})-\ln (1-x^{2})$ ，利用 $\ln (1-t)=-\sum \frac{t^{n}}{n}$ ，有

$$ f(x)=-\sum \frac{x^{6n}}{n}+\sum \frac{x^{2n}}{n}=\sum a_{k}x^{k},|x|<1, $$

其中 $a_{2n+1}=0$ ，当 $n\ne 3m$ 时 $a_{2n}=\frac{1}{n}>1$ ，当 $n=3m$ 时 $a_{2n}=a_{6m}=-\frac{2}{3m}$

- $f(x)=\arctan \frac{x-x^{2}}{1+x^{3}}=\arctan x-\arctan x^{2}$ ，利用 $\arctan t=\sum \frac{(-1)^{n}t^{2n+1}}{2n+1}$ ，

有

$$ f(x)=\sum \frac{(-1)^{n}x^{2n+1}}{2n+1}-\sum \frac{(-1)^{n}x^{4n+2}}{2n+1}=\sum a_{k}x^{k},|x|<1, $$

其中 $a_{2n+1}=\frac{(-1)^{n}}{2n+1},a_{4n+2}=\frac{(-1)^{n+1}}{2n+1}(n=0,1,2,\cdots )$ ，其他系数为零。

- 由 $t^{2}\cos t=\sum \frac{(-1)^{n}t^{2n+2}}{(2n)!},t\in (-\infty ,+\infty )$ , 逐项积分得

$$ f(x)=\int t^{2}\cos tdt=\sum \frac{(-1)^{n}x^{2n+3}}{(2n+3)(2n)!},x\in (-\infty ,+\infty )。 $$

- 由 $\frac{e^{x^{2}}-1}{x^{2}}=\sum \frac{x^{2n-2}}{n!},t\in (-\infty ,+\infty )$ , 逐项求导两次得

$$ f(x)=\sum \frac{(2n-2)(2n-3)x^{2n-4}}{n!},x\in (-\infty ,+\infty )。 $$

例13-31 将函数 $f(x)=\cos ^{4}x+\sin ^{4}x$ 展开成 $x-\frac{\pi }{3}$ 的幂级数。

分析 利用倍角公式将函数中正余弦的幂次降下来,再作变量替换展开函数。

解 $f(x)=1-2\cos ^{2}x\cdot \sin ^{2}x=1-\frac{1}{2}\sin ^{2}2x=\frac{3}{4}+\frac{1}{4}cos4x$ ，令 $x-\frac{\pi }{3}=t$ ，则

$$ f(x)=\frac{3}{4}+\frac{1}{4}\cos (\frac{4\pi }{3}+4t)=\frac{3}{4}-\frac{1}{8}cos4t+\frac{\sqrt{3}}{8}sin4t $$

$$ \begin{array}{l} =\frac{5}{8}-\frac{1}{8}\sum \frac{(-1)^{n}4^{2n}t^{2n}}{(2n)!}+\frac{\sqrt{3}}{8}\sum \frac{(-1)^{n-1}4^{2n-1}t^{2n-1}}{(2n-1)!} \\ =\frac{5}{8}-\frac{1}{8}\sum \frac{(-1)^{n}4^{2n}}{(2n)!}(x-\frac{\pi }{3})^{2n}+\frac{\sqrt{3}}{8}\sum \frac{(-1)^{n-1}4^{2n-1}}{(2n-1)!}(x-\frac{\pi }{3})^{2n-1}, \\ x\in (-\infty ,+\infty ) \end{array} $$

例13-32 (1) 设 $y=x^{3}\sin x$ ，则 $y^{(10)}(0)=?(2)$ 设 $y=\frac{1+x}{\sqrt{1-x}}$ ，则 $y^{(10)}(0)=?$

分析 将函数间接展开为泰勒级数 $f(x)=\sum a_{n}(x-x_{0})^{n}$ ，利用泰勒级数的系数公式 $a_{n}=\frac{f^{(n)}(x_{0})}{n!}$ 来求函数在定点的高阶导数。

解 (1) $y=x^{3}\sum (-1)^{n}\frac{x^{2n+1}}{(2n+1)!}=\sum (-1)^{n}\frac{x^{2n+4}}{(2n+1)!}$ ，级数中 $x^{10}$ 的系数为 $a_{10}=\frac{(-1)^{3}}{(2\cdot 3+1)!}=\frac{-1}{7!}$ ，由系数公式 $a_{10}=\frac{y^{(10)}(0)}{10!}$ 得 $y^{(10)}(0)=-720$ 。

- $y=(1+x)(1-x)^{-\frac{1}{2}}=(1-x)^{-\frac{1}{2}}+x(1-x)^{-\frac{1}{2}}$ ，将其展开为幂级数，级数中 $x^{10}$ 的系数为 $(\frac{-1/2}{10})-(\frac{-1/2}{9})=\frac{1}{10!}\cdot \frac{-1}{2}\cdot \frac{-3}{2}\cdot \cdots \cdot \frac{-19}{2}-\frac{1}{9!}\cdot \frac{-1}{2}\cdot \frac{-3}{2}\cdot \cdots \cdot \frac{-17}{2}=\frac{1}{10!}\cdot \frac{39\cdot 17!!}{2^{10}}$ ，所以 $y^{(10)}(0)=10!a_{10}=\frac{39\cdot 17!!}{2^{10}}$ 。

例13-33 设 $f(x)={\begin{matrix} \frac{1}{x}\int \frac{\sin t}{t}dt, & x\ne 0, \\ A, & x=0. \end{matrix}$

（1）确定常数 A，使 $f(x)$ 在 $(-\infty ,+\infty )$ 内任意次可导，并求它的幂级数展开式；

- 求 $f^{(8)}(0)$ 与 $f^{(9)}(0)$ 。

分析 要 $f(x)$ 可导, 需 $f(x)$ 在 x=0 处连续, 这足以确定 A。将函数展开为麦克劳林级数, 用系数确定函数在零点的高阶导数。

解 (1)

$$ A=\lim_{x\to \infty }\frac{\int \frac{\sin t}{t}dt}{x}=\lim_{x\to 0}\frac{\sin x}{x}=1.又 $$

$$ \int \frac{\sin t}{t}dt=\int \sum \frac{(-1)^{n}t^{2n}}{(2n+1)!}dt=\sum \int \frac{(-1)^{n}t^{2n}}{(2n+1)!}dt=\sum \frac{(-1)^{n}x^{2n+1}}{(2n+1)!(2n+1)}, $$

所以 $f(x)=\sum \frac{(-1)^{n}x^{2n}}{(2n+1)!(2n+1)}$ ，因为幂级数在收敛区间内任意次可导，所以 $f(x)$ 在 $R$ 内任意次可导。

- 由 $f(x)=\sum a_{n}x^{n}$ 知, $f^{(n)}(0)=n!a_{n}$ , 所以 $f^{(8)}(0)=8!a_{8}=8!\frac{(-1)^{4}}{9!\cdot 9}=$

$\frac{1}{81}$ ; 而 $f^{(9)}(0)=9!a_{9}=0$ 。

例13-34 设 $f(x)=\frac{1}{1-x-x^{2}},a_{n}=\frac{1}{n!}f^{(n)}(0)$ ，证明级数 $\sum \frac{a_{n+1}}{a_{n}a_{n+2}}$ 收敛。

分析 将函数展开为麦克劳林级数, 则 $a_{n}$ 为其系数。验证 $\{a_{n}\}$ 为斐波那契数列, 即满足 $a_{n+2}=a_{n+1}+a_{n}$ 。

证明 因 $f(x)=\sum a_{n}x^{n},a_{n}=\frac{1}{n!}f^{(n)}(0)$ ，则 $(1-x-x^{2})\sum a_{n}x^{n}=1$ ，即

$$ \sum a_{n}x^{n}-\sum a_{n}x^{n+1}-\sum a_{n}x^{n+2}=1 $$

或

$$ \sum (a_{n+2}-a_{n+1}-a_{n})x^{n+2}=1-a_{0}-(a_{1}-a_{0})x, $$

所以 $a_{0}=a_{1}=1,a_{n+2}-a_{n+1}-a_{n}=0(n\ge 0)$ , 且 $a_{n}\to \infty $ 。故

$$ \sum \frac{a_{n+1}}{a_{n}a_{n+2}}=\sum \frac{a_{n+2}-a_{n}}{a_{n}a_{n+2}}=\sum (\frac{1}{a_{n}}-\frac{1}{a_{n+2}})=\frac{1}{a_{1}}+\frac{1}{a_{2}}=2。 $$

[题型13-8] 求幂级数的和函数

策略 利用以下基本求和公式：

- $\sum x^{n}=\frac{1}{1-x},|x|<1$ ; (2) $\sum \frac{x^{n}}{n!}=e^{x},|x|<+\infty $ ;

- $\sum nx^{n}=\frac{x}{(1-x)^{2}},|x|<1$ ; (4) $\sum \frac{x^{n}}{n}=-\ln (1-x),-1\le x<1$ ;

$$ \sum (-1)^{n}\frac{x^{2n+1}}{(2n+1)!}=\sin x,|x|<+\infty ; $$

- $\sum (-1)^{n}\frac{x^{2n}}{(2n)!}=\cos x,|x|<+\infty $ ;

- $\sum (-1)^{n}\frac{x^{2n+1}}{2n+1}=\arctan x,|x|\le 1$ .

借助系数分拆、变量代换、逐项求导与逐项求积性质，将所求级数转换为上述基本求和公式中的级数。有时可以建立以和函数为未知函数的微分方程，通过解方程来得到和函数。

例13-35 求 $\sum \frac{(-1)^{n}n^{3}}{(n+1)!}x^{n}$ 的收敛区间与和函数。

分析 利用收敛半径公式求收敛区间,利用系数分拆求和函数。

解 $R=\lim _{n\to \infty }\frac{|a_{n}|}{|a_{n+1}|}=\lim _{n\to \infty }\frac{n^{3}}{(n+1)!}\cdot \frac{(n+2)!}{(n+1)^{3}}=+\infty $ ，收敛区间为 $(-\infty ,+\infty )$ 。又 $\frac{n^{3}}{(n+1)!}=\frac{(n+1)n(n-1)+(n+1)-1}{(n+1)!}$ 所以

$$ \begin{aligned} \sum \frac{(-1)^{n}n^{3}}{(n+1)!}x^{n}&=\sum \frac{(n+1)n(n-1)}{(n+1)!}(-x)^{n}+\sum \frac{n+1}{(n+1)!}(-x)^{n}-\sum \frac{1}{(n+1)!}(-x)^{n} \\ &=\sum \frac{1}{(n-2)!}(-x)^{n}+\sum \frac{1}{n!}(-x)^{n}+\frac{1}{x}\sum \frac{1}{(n+1)!}(-x)^{n+1}, \\ &=(x^{2}+1)e^{-x}+\frac{e^{-x}-1}{x}(x\ne 0), \end{aligned} $$

注意 $x=0$ 时，级数的和为零。所以和函数为

$$ S(x)={\begin{matrix} (x^{2}+1)e^{-x}+\frac{e^{-x}-1}{x}, & x\ne 0, \\ 0, & x=0. \end{matrix} $$

例13-36 求幂级数 $\sum \frac{1}{4n-3}x^{n}(x\ge 0)$ 的和函数。

分析 求 $\sum \frac{1}{4n-3}t^{4n-3}$ 的和函数, 作变量替换即可。

解 因为 $(\sum \frac{1}{4n-3}t^{4n-3})^{'}=\sum t^{4n-4}=\frac{1}{1-t^{4}}(|t|<1)$ , 所以

$$ \sum \frac{1}{4n-3}t^{4n-3}=\int \frac{1}{1-t^{4}}dt=\frac{1}{2}(\arctan t+\frac{1}{2}\ln \frac{1+t}{1-t})(|t|<1)。 $$

令 $t=\sqrt[4]{x}$ , 可得 $\sum \frac{1}{4n-3}x^{n}=\frac{1}{2}x^{\frac{3}{4}}(\arctan \sqrt[4]{x}+\frac{1}{2}\ln \frac{1+\sqrt[4]{x}}{1-\sqrt[4]{x}})(0\le x<1)$ 。

例13-37 求级数 $\sum (1+\frac{1}{2}+\cdots +\frac{1}{n})x^{n}$ 的收敛区间与和函数。

分析 利用系数分拆可求和函数,也可用级数乘积运算来求和函数。

解 $R=\lim _{n\to \infty }\frac{|a_{n}|}{|a_{n+1}|}=\lim _{n\to \infty }\frac{1}{1+\frac{1}{n+1}\cdot \frac{1}{a_{n}}}=1$ ，收敛区间为 $(-1,1)$ 。以下用两个

方法求和函数 $S(x)$ 。

方法一

$$ \begin{aligned} xS(x)&=\sum (1+\frac{1}{2}+\ldots +\frac{1}{n})x^{n+1} \\ &=\sum (1+\frac{1}{2}+\ldots +\frac{1}{n+1})x^{n+1}-\sum \frac{1}{n+1}x^{n+1} \\ &=S(x)-x-(-\ln (1-x)-x) \\ &=S(x)+\ln (1-x), \end{aligned} $$

所以 $S(x)=\frac{-\ln (1-x)}{1-x}(-1<x<1)$ 。

方法二 考虑级数 $\sum (1+\frac{1}{2}+\cdots +\frac{1}{n})x^{n}$ 为 $\sum x^{n}$ 与 $\sum \frac{1}{n}x^{n}$ 的柯西乘积，故和函数为 $\frac{-\ln (1-x)}{1-x}(-1<x<1)$ 。

例13-38 求级数 $\sum \frac{(2n)!!x^{2n+1}}{(2n+1)!!}$ 的和函数。

分析 利用逐项求导建立微分方程来求和函数。

解 容易求得级数的收敛半径为 1，收敛区间为 $(-1,1)$ 。设和函数为 $S(x)$ ，则

$$ \begin{aligned} S^{'}(x)&=1+\sum \frac{(2n)!!x^{2n}}{(2n-1)!!}=1+x\sum \frac{2n(2n-2)!!x^{2n-1}}{(2n-1)!!} \\ &=1+x(\sum \frac{(2n-2)!!x^{2n}}{(2n-1)!!})^{'} \\ &=1+x(xS(x))^{'}, \end{aligned} $$

即可建立方程 $(1-x^{2})S^{'}(x)-xS(x)=1,S(0)=0$ ，解得 $S(x)=\frac{\arcsin x}{\sqrt{1-x^{2}}}(-1<x<1)$ 。

[题型13-9] 利用幂级数求数项级数的和

策略 构造适当的幂级数, 求其和函数, 让数项级数的和成为幂级数在某收敛点的和函数值。一般地, 求 $\sum a_{n}$ , 可以直接构造幂级数 $\sum a_{n}x^{n}$ , 但为了求和函数简便, 选取恰当的幂级数是必要的。

例13-39 求下列数项级数的和：

- $\sum (-1)^{n}\frac{n^{2}-n+1}{2^{n}}$ ; (2) $\sum \frac{1}{(4n+1)(4n+3)}$ ; (3) $\sum \frac{(-1)^{n-1}n}{(2n-1)!}$ .

分析 按策略, 求 $\sum a_{n}$ 时, 首先可考虑直接构造幂级数 $\sum a_{n}x^{n}$ ; 但若和函数不易求, 则需构造适当的幂级数 $\sum b_{n}x^{n}$ , 这里系数 $b_{n}$ 应尽可能简单, 而数项级数 $\sum a_{n}$ 是幂级数 $\sum b_{n}x^{n}$ 在特殊点的取值。

解（1）构造幂级数 $\sum (n^{2}-n+1)x^{n}$ ，则其收敛区间为 $(-1,1)$ ，记其和函数为 $S(x)$ ，则

$$ \begin{aligned} S(x)&=\sum n(n-1)x^{n}+\sum x^{n}=x^{2}(\sum x^{n})^{''}+\sum x^{n} \\ &=x^{2}(\frac{1}{1-x})^{''}+\frac{1}{1-x}=\frac{2x^{2}}{(1-x)^{3}}+\frac{1}{1-x},-1<x<1, \end{aligned} $$

故数项级数的和为 $S(-\frac{1}{2})=\frac{32}{27}$ 。

- 因级数收敛,且可变为

$$ \frac{1}{2}\sum (\frac{1}{4n+1}-\frac{1}{4n+3})=\frac{1}{2}(1-\frac{1}{3}+\frac{1}{5}-\frac{1}{7}+\frac{1}{9}-\ldots ), $$

利用 $\sum \frac{(-1)^{n}}{2n+1}x^{2n+1}=\arctan x,-1\le x\le 1$ ，得数项级数的和为 $\frac{\pi }{8}$ 。

$$ \begin{aligned} (3)\sum \frac{(-1)^{n-1}n}{(2n-1)!}&=\frac{1}{2}\sum \frac{(-1)^{n-1}[(2n-1)+1]}{(2n-1)!} \\ &=\frac{1}{2}[\sum \frac{(-1)^{n-1}}{(2n-2)!}+\sum \frac{(-1)^{n-1}}{(2n-1)!}], \end{aligned} $$

而

$$ \sum \frac{(-1)^{n-1}}{(2n-2)!}=\sum \frac{(-1)^{n}}{(2n)!}=\sum \frac{(-1)^{n}x^{2n}}{(2n)!}|_{x=1}=cos1, $$

$$ \sum \frac{(-1)^{n-1}}{(2n-1)!}=\sum \frac{(-1)^{n-1}x^{2n-1}}{(2n-1)!}|_{x=1}=sin1, $$

所以数项级数的和为 $S=\frac{1}{2}(cos1+sin1)$ 。

例 13-40 求值: (1) $\frac{1+\frac{\pi ^{4}}{4!2^{4}}+\frac{\pi ^{8}}{8!2^{8}}+\frac{\pi ^{12}}{12!2^{12}}+\cdots }{\frac{1}{8}+\frac{\pi ^{4}}{6!2^{6}}+\frac{\pi ^{8}}{10!2^{10}}+\frac{\pi ^{12}}{14!2^{14}}+\cdots }$ ;

- $\frac{1+\frac{\pi ^{4}}{5!}+\frac{\pi ^{8}}{9!}+\frac{\pi ^{12}}{13!}+\cdots }{\frac{1}{6}+\frac{\pi ^{4}}{7!}+\frac{\pi ^{8}}{11!}+\frac{\pi ^{12}}{15!}+\cdots }$ 。

分析 利用 $\cos a=\sum (-1)^{n}\frac{a^{2n}}{(2n)!}=(1+\frac{a^{4}}{4!}+\frac{a^{8}}{8!}+\cdots )-(\frac{a^{2}}{2!}+\frac{a^{6}}{6!}+\frac{a^{10}}{10!}+\cdots )$ 和 $\sin a=\sum (-1)^{n}\frac{a^{2n+1}}{(2n+1)!}=(a+\frac{a^{5}}{5!}+\frac{a^{9}}{9!}+\cdots )-(\frac{a^{3}}{3!}+\frac{a^{7}}{7!}+\frac{a^{11}}{11!}+\cdots )$ ，抓住其特点来求值。

解 记所求分式的分子、分母分别为 S、T。

$$ \begin{aligned} 0&=\cos \frac{\pi }{2}=(1+\frac{\pi ^{4}}{2^{4}4!}+\frac{\pi ^{8}}{2^{8}8!}+\ldots )-(\frac{\pi ^{2}}{2^{2}2!}+\frac{\pi ^{6}}{2^{6}6!}+\frac{\pi ^{10}}{2^{10}10!}+\ldots ) \\ &=S-\pi ^{2}T, \end{aligned} $$

所以 $\frac{S}{T}=\pi ^{2}$ 。

$$ 0=\sin \pi =(\pi +\frac{\pi ^{5}}{5!}+\frac{\pi ^{9}}{9!}+\ldots )-(\frac{\pi ^{3}}{3!}+\frac{\pi ^{7}}{7!}+\frac{\pi ^{11}}{11!}+\ldots )=\pi S-\pi ^{3}T, $$

所以 $\frac{S}{T}=\pi ^{2}$ 。

例13-41 令 $a_{n}=\frac{1}{4n+1}+\frac{1}{4n+3}-\frac{1}{2n+2}$ ，求级数 $\sum a_{n}$ 的和。

分析 利用 $\sum (-1)^{n-1}\frac{x^{n}}{n}=\ln (1+x),-1<x\le 1$ ，可得 $1-\frac{1}{2}+\frac{1}{3}-$

$\frac{1}{4}+\cdots =ln2$ ，对 $a_{n}$ 作变形，将 $\sum a_{n}$ 与 $\sum (-1)^{n-1}\frac{1}{n}$ 联系起来。

解 因为 $a_{n}=(\frac{1}{4n+1}-\frac{1}{4n+2}+\frac{1}{4n+3}-\frac{1}{4n+4})+(\frac{1}{4n+2}-\frac{1}{4n+4}),$ 所以 $\sum a_{n}=\sum (\frac{1}{4n+1}-\frac{1}{4n+2}+\frac{1}{4n+3}-\frac{1}{4n+4})+\frac{1}{2}\sum (\frac{1}{2n+1}-\frac{1}{2n+2})$ $=ln2+\frac{1}{2}ln2=\frac{3}{2}ln2.$

例 13-42 设银行存款的年利率为 r，并依年复利计算。某基金会希望通过存款 A 万元实现第一年提取 1 万元，第二年提取 4 万元，\ldots ，第 n 年提取 $n^{2}$ 万元，并能按此规律一直提取下去，问 A 至少应为多少万元？

分析 若第一年末提取 $a_{1}$ 万元，则应存入的金额为 $A_{1}=a_{1}\cdot \frac{1}{1+r}$ 万元；若第二年末提取 $a_{2}$ 万元，则应存入的金额为 $A_{2}=a_{2}\cdot \frac{1}{(1+r)^{2}}$ 万元；\ldots ；若第 n 年末提取 $a_{n}$ 万元，则应存入的金额为 $A_{n}=a_{n}\cdot \frac{1}{(1+r)^{n}}$ 万元。因此， $A=\sum A_{n}=\sum \frac{a_{n}}{(1+r)^{n}}$ 。

解 按分析可得 $A=\sum \frac{n^{2}}{(1+r)^{n}}$ 。欲求此数项级数的和，设 $S(x)=\sum n^{2}x^{n}$ ， $x\in (-1,1)$ 。因为

$$ \begin{aligned} S(x)&=\sum (n+1)nx^{n}-\sum nx^{n}=x(\sum x^{n+1})^{''}-x(\sum x^{n})^{'} \\ &=x(\frac{1}{1-x}-1-x)^{''}-x(\frac{1}{1-x}-1)^{'}=\frac{x(1+x)}{(1-x)^{3}},x\in (-1,1), \\ &A=\frac{(1+r)(2+r)}{r^{3}}. \end{aligned} $$

故

[题型13-10] 利用级数讨论反常积分的敛散并求积分

策略 常见方法: (1) 将积分 $\int f(x) dx$ 与 $\sum \int f(x) dx$ 联系 $(b_{0}=0,b_{n}$ 单调增加趋于无穷大), 计算或估计积分 $a_{n}=\int f(x) dx$ , 研究级数 $\sum a_{n}$ 的敛散性, 并计算反常积分; (2) 将被积函数展开为幂级数, 再用幂级数的逐项积分性质计算积分。

例13-43 试证明反常积分 $\int \frac{\sin x}{x}dx$ 收敛，但非绝对收敛。

分析 用反常积分的比较判别法考虑 $\int \frac{\sin x}{x}dx$ 的敛散性，并用级数处理 $\int \frac{\sin x}{x}dx$ 的绝对收敛性。

证明 用分部积分法有 $\int \frac{\sin x}{x}dx=\frac{-\cos x}{x}|_{1}^{b}-\int \frac{\cos x}{x^{2}}dx$ 。由 $|\frac{\cos x}{x^{2}}|\le \frac{1}{x^{2}}$ 及$\int \frac{1}{x^{2}}dx$ 收敛，知 $\int \frac{\cos x}{x^{2}}dx$ 收敛。又 $\frac{\cos b}{b}\to 0(b\to +\infty )$ ，所以 $\int \frac{\sin x}{x}dx$ 收敛，即 $\int \frac{\sin x}{x}dx$ 收敛。

考虑 $\int \frac{|\sin x|}{x}dx$ 的收敛性，只需弄清级数 $\sum \int \frac{|\sin x|}{x}dx$ 的敛散性即可。因 $a_{k}=\int \frac{|\sin x|}{x}dx\ge \frac{1}{k\pi }\int |\sin x|dx=\frac{2}{k\pi }$ ，由比较判别法知 $\sum \int \frac{|\sin x|}{x}dx$ 发散，故 $\int \frac{\sin x}{x}dx$ 非绝对收敛。

例13-44 讨论反常积分 $\int \frac{1}{1+x^{2p}\sin ^{2}x}dx(p>0)$ 的敛散性。

分析 将积分与级数 $\sum \int f(x) dx$ 关联。

证明 记

$$ a_{n}=\int \frac{1}{1+x^{2p}\sin ^{2}x}dx。 $$

当 $p>1$ 时，有

$$ \begin{aligned} &a_{n}<\int \frac{1}{1+(n\pi )^{2p}\sin ^{2}x}dx=\int \frac{1}{1+(n\pi )^{2p}\sin ^{2}x}dx(因被积函数以\pi 为周期) \\ & =2\int \frac{1}{1+(n\pi )^{2p}\sin ^{2}x}dx=2\int \frac{dtanx}{1+[(n\pi )^{2p}+1]\tan ^{2}x} \\ & =\frac{2}{\sqrt{(n\pi )^{2p}+1}}\arctan (\sqrt{(n\pi )^{2p}+1}\tan x)|_{0}^{\frac{\pi }{2}}=\frac{\pi }{\sqrt{(n\pi )^{2p}+1}}\sim \frac{\pi ^{1-p}}{n^{p}}; \end{aligned} $$

当 $0<p\le 1$ 时，有

$$ a_{n}>\int \frac{1}{1+[(n+1)\pi ]^{2p}\sin ^{2}x}dx=\frac{\pi }{\sqrt{(n+1)^{2p}\pi ^{2p}+1}}\sim \frac{\pi ^{1-p}}{n^{p}}。 $$

由比较判别法知级数 $\sum \int \frac{1}{1+x^{2p}\sin ^{2}x}dx$ 当且仅当 $p>1$ 时收敛，从而反常积分 $\int \frac{1}{1+x^{2p}\sin ^{2}x}dx$ 也是仅当 $p>1$ 时收敛。

例13-45 计算 $\int e^{-2x}|\sin x|dx$ 。

分析 将积分与级数 $\sum \int f(x) dx$ 关联。

证明 记 $a_{n}=\int e^{-2x}|\sin x|dx$ ，令 $x=n\pi +t$ ，有 $a_{n}=e^{-2n\pi }\int e^{-2t}\sin tdt.$ 再分部积分可得 $a_{n}=\frac{1+e^{-2\pi }}{5}e^{-2n\pi }$ ，此时 $\sum a_{n}$ 为收敛的等比级数，且和为 $a_{n}=\frac{1+e^{-2\pi }}{5}\frac{1}{1-e^{-2\pi }}=\frac{1}{5}\frac{e^{2\pi }+1}{e^{2\pi }-1}$ 。故反常积分也收敛到 $\frac{1}{5}\frac{e^{2\pi }+1}{e^{2\pi }-1}$ 。

例13-46 已知 $\sum \frac{1}{n^{2}}=\frac{\pi ^{2}}{6},\sum \frac{(-1)^{n-1}}{n^{2}}=\frac{\pi ^{2}}{12}$ , 求: (1) $\int \frac{x}{1+e^{x}}dx$ ;

$$ \int \frac{dx}{x^{3}(e^{\pi /x}-1)}. $$

分析 利用 $\int e^{-kx}dx=\frac{1}{k}(k>0)$ ，将被积函数展开成级数 $\sum a_{n}e^{-nx}$ ，在其收敛域内逐项积分。

解

$$ \begin{aligned} \int \frac{x}{1+e^{x}}dx&=-\int xdln(1+e^{-x}) \\ &=-xln(1+e^{-x})|_{0}^{+\infty }+\int \ln (1+e^{-x})dx \\ &=\int \ln (1+e^{-x})dx=\int \sum \frac{(-1)^{n-1}}{n}e^{-nx}dx \\ &=\sum \frac{(-1)^{n-1}}{n}\int e^{-nx}dx=\sum \frac{(-1)^{n-1}}{n^{2}}=\frac{\pi ^{2}}{12}. \end{aligned} $$

- 令 $t=\frac{\pi }{x}$ , 则

$$ \begin{aligned} \int \frac{dx}{x^{3}(e^{\pi /x}-1)}&=\frac{1}{\pi ^{2}}\int \frac{tdt}{e^{t}-1}=\frac{1}{\pi ^{2}}\int tdln(1-e^{-t}) \\ &=\frac{1}{\pi ^{2}}[tln(1-e^{-t})|_{0}^{+\infty }-\int \ln (1-e^{-t})dt] \\ &=\frac{-1}{\pi ^{2}}\int \ln (1-e^{-t})dt=\frac{1}{\pi ^{2}}\int \sum \frac{1}{n}e^{-nt}dt \\ &=\frac{1}{\pi ^{2}}\sum \frac{1}{n}\int e^{-nx}dx=\frac{1}{\pi ^{2}}\sum \frac{1}{n^{2}}=\frac{1}{6}. \end{aligned} $$

例13-47 设 $f(x)=\sum \frac{x^{n}}{n^{2}}(0\le x\le 1)$ , (1) 证明 $f(x)+f(1-x)+\ln xln(1-x)=\frac{\pi ^{2}}{6}$ ; (2) 求 $I=\int \frac{1}{2-x}\ln \frac{1}{x}dx$ 。

分析 常值问题证明只需验证导数为零即可。积分计算需将被积函数展开为在积分区间上收敛的级数。

证明 (1) 令等式的左边为 $F(x)$ , 则

$$ \begin{aligned} F^{'}(x)&=f^{'}(x)-f^{'}(1-x)+\frac{\ln (1-x)}{x}-\frac{\ln x}{1-x} \\ &=\sum \frac{x^{n-1}}{n}-\sum \frac{(1-x)^{n-1}}{n}+\frac{\ln (1-x)}{x}-\frac{\ln x}{1-x}, \end{aligned} $$

利用 $\sum \frac{x^{n}}{n}=-\ln (1-x)(0\le x<1),\sum \frac{(1-x)^{n}}{n}=-\ln x(0<x\le 1)$ , 得 $F^{'}(x)=0(0<x<1)$ , 所以 $F(x)=C(0<x<1)$ 。

又 $F(0^{+})=f(0)+f(1)+\lim _{x\to 0^{+}}\ln xln(1-x)=f(1)=\frac{\pi ^{2}}{6}$ 所以 $C=\frac{\pi ^{2}}{6}$

- 令 $2-x=t$ ，则

$$ \begin{aligned} I&=-\int \frac{\ln (2-t)}{t}dt=-\int \frac{1}{t}(ln2+\ln (1-\frac{t}{2}))dt \\ &=-\ln ^{2}2+\int \frac{1}{t}\sum \frac{1}{n}(\frac{t}{2})^{n}dt=-\ln ^{2}2+\sum \frac{1}{n^{2}}(1-\frac{1}{2^{n}}) \\ &=-\ln ^{2}2+\frac{\pi ^{2}}{6}-f(\frac{1}{2}). \end{aligned} $$

从所证的等式可得 $f(\frac{1}{2})=\frac{\pi ^{2}}{12}-\frac{1}{2}\ln ^{2}2$ ，所以 $I=\frac{\pi ^{2}}{12}-\frac{1}{2}\ln ^{2}2$ 。

[题型13-11] 综合题

例13-48 设正项级数 $\sum a_{n}$ 的部分和为 $S_{n}$ ，求级数 $\sum a_{n}e^{-S_{n}x}$ 的收敛域。

分析 依级数 $\sum a_{n}$ 收敛和发散两种情形来讨论 $\sum a_{n}e^{-S_{n}x}$ 的敛散，并确定收敛域。

解 若 $\sum a_{n}$ 收敛于 $S$ , 则由 $\lim _{n\to \infty }e^{-S_{n}x}=e^{-S_{x}}$ 及比较判别法知 $\sum a_{n}e^{-S_{n}x}$ 收敛, 此时收敛域为 $(-\infty ,+\infty )$ 。

若 $\sum a_{n}$ 发散到 $+\infty $ , 则当 $x\le 0$ 时, $a_{n}e^{-xS_{n}}\ge a_{n}$ , 由比较判别法知 $\sum a_{n}e^{-S_{n}x}$ 发散; 当 $x>0$ 时, $a_{n}e^{-xS_{n}}=\frac{a_{n}}{e^{xS_{n}}}\le \frac{2a_{n}}{x^{2}S_{n}^{2}}\le \frac{2(S_{n}-S_{n-1})}{x^{2}S_{n}S_{n-1}}=\frac{2}{x^{2}}(\frac{1}{S_{n-1}}-\frac{1}{S_{n}})$ (这里用到不等式 $e^{t}>\frac{t^{2}}{2}(t>0)$ ), 由 $\sum (\frac{1}{S_{n-1}}-\frac{1}{S_{n}})$ 收敛, 知 $\sum a_{n}e^{-S_{n}x}$ 收敛。综合即得 $\sum a_{n}$ 发散时, $\sum a_{n}e^{-S_{n}x}$ 的收敛域为 $(0,+\infty )$ 。

例 13-49 设 $a_{n}=1-\frac{1}{2}+\frac{1}{3}-\cdots +\frac{(-1)^{n-1}}{n}-ln2$ ，证明：级数 $\sum a_{n}$ 条件收敛，并求和。

分析 注意到 $\int x^{k-1}dx=\frac{1}{k},\int \frac{1}{1+x}dx=ln2$ ，可将级数的通项变形。

证明 $a_{n}=1-\frac{1}{2}+\frac{1}{3}-\ldots +\frac{(-1)^{n-1}}{n}-ln2=\int \sum (-1)^{k-1}x^{k-1}dx-\int \frac{1}{1+x}dx$ $=(-1)^{n-1}\int \frac{x^{n}}{1+x}dx,$

因积分 $\int \frac{x^{n}}{1+x}dx=\frac{1}{1+\xi }\int x^{n}dx=\frac{1}{1+\xi }\frac{1}{n+1}\to 0(n\to \infty )$ ，且是单调减少的，故级

数 $\sum a_{n}$ 是莱布尼兹型的，收敛且为条件收敛。

$$ \sum a_{n}=\sum (-1)^{n-1}\int \frac{x^{n}}{1+x}dx=\int \sum (-1)^{n-1}\frac{x^{n}}{1+x}dx=\int \frac{xdx}{(1+x)^{2}}=ln2-\frac{1}{2}。 $$

例13-50 证明：当 $p\ge 1$ 时， $\sum \frac{1}{(n+1)\sqrt[p]{n}}<p$ 。

分析 利用微分中值公式给出不等式,将通项放大为一个差式。

证明 设级数通项为 $u_{n}$ ，则 $u_{n}=n^{1-\frac{1}{p}}(\frac{1}{n}-\frac{1}{n+1})=n^{\frac{p-1}{p}}((\frac{1}{\sqrt[p]{n}})^{p}-(\frac{1}{\sqrt[p]{n+1}})^{p})$ ，由微分中值公式 $b^{p}-a^{p}=p\xi ^{p-1}(b-a)$ ，得

$$ \begin{array}{l} u_{n}=pn^{\frac{p-1}{p}}\xi ^{p-1}(\frac{1}{\sqrt[p]{n}}-\frac{1}{\sqrt[p]{n+1}}) (\frac{1}{\sqrt[p]{n+1}}<\xi <\frac{1}{\sqrt[p]{n}}) \\ <p(\frac{1}{\sqrt[p]{n}}-\frac{1}{\sqrt[p]{n+1}}), \\ \sum u_{n}<p\sum (\frac{1}{\sqrt[p]{n}}-\frac{1}{\sqrt[p]{n+1}})=p. \end{array} $$

所以

例 13-51 求解方程 $(1-x^{2})y^{''}+2y=0$ ，其中 $y(0)=0,y^{'}(0)=1$ 。

分析 利用幂级数来解微分方程。

解 设 $y=\sum a_{n}x^{n}$ ，则初始条件 $y(0)=0,y^{'}(0)=1$ 对应 $a_{0}=0,a_{1}=1$ 。将幂级数逐项求导两次有 $y^{''}=\sum n(n-1)a_{n}x^{n-2}$ ，代入题中方程得

$$ (1-x^{2})\sum n(n-1)a_{n}x^{n-2}+2\sum a_{n}x^{n}=0, $$

即

$$ \sum n(n-1)a_{n}x^{n-2}-\sum n(n-1)a_{n}x^{n}+2\sum a_{n}x^{n}=0, $$

亦即

$$ \sum (n+2)(n+1)a_{n+2}x^{n}-\sum n(n-1)a_{n}x^{n}+2\sum a_{n}x^{n}=0, $$

或

$$ \sum \{(n+2)(n+1)a_{n+2}-n(n-1)a_{n}+2a_{n}\}x^{n}=0, $$

所以 $(n+2)(n+1)a_{n+2}-n(n-1)a_{n}+2a_{n}=0$ ，即 $a_{n+2}=\frac{n-2}{n+2}a_{n}$ 。

由 $a_{0}=0,a_{1}=1$ ，得 $a_{2}=a_{4}=a_{6}=\cdots a_{2n}=\cdots =0$ ，

$$ \begin{aligned} a_{2n+1}&=\frac{2n-3}{2n+1}a_{2n-1}=\frac{2n-3}{2n+1}\cdot \frac{2n-5}{2n-1}\cdot \frac{2n-7}{2n-3}\cdot \ldots \cdot \frac{3}{7}\cdot \frac{1}{5}\cdot \frac{-1}{3}a_{1} \\ &=\frac{-1}{(2n+1)(2n-1)}, \end{aligned} $$

因此 $y=-\sum \frac{1}{(2n-1)(2n+1)}x^{2n+1}(|x|<1)$ 为微分方程的解。

例13-52 设 $f(x)$ 在 $[-\pi ,\pi ]$ 上为连续的偶函数，且 $f(\frac{\pi }{2}+x)=-f(\frac{\pi }{2}-x)$ ，而 $f(x)=\frac{a_{0}}{2}+\sum a_{n}\cos nx$ ，证明： $a_{2n}=0$ 。

分析 利用偶函数展开的余弦级数的系数公式 $a_{n}=\frac{2}{\pi }\int f(x)\cos nxdx$ 进行积分计算。

证明 对 $a_{2n}=\frac{2}{\pi }\int f(x)cos2nxdx$ 作换元 $x=t+\frac{\pi }{2}$ ，有

$a_{2n}=\frac{2(-1)^{n}}{\pi }\int f(t+\frac{\pi }{2})cos2ntdt$ $=\frac{2(-1)^{n}}{\pi }[\int f(t+\frac{\pi }{2})cos2ntdt+\int f(t+\frac{\pi }{2})cos2ntdt]$ （第一个积分令 $t=-u$ ） $=\frac{2(-1)^{n}}{\pi }[\int f(-u+\frac{\pi }{2})cos2nudu+\int f(t+\frac{\pi }{2})cos2ntdt]$ （用题设条件） $=\frac{2(-1)^{n}}{\pi }[\int -f(u+\frac{\pi }{2})cos2nudu+\int f(t+\frac{\pi }{2})cos2ntdt]=0.$

例13-53 设函数 $f(x)$ 在区间 $[-\pi ,\pi ]$ 上可积， $a_{k},b_{k}$ 是 $f(x)$ 在区间 $[-\pi ,\pi ]$ 上以 $2\pi $ 为周期的傅里叶系数，试证明对任意自然数 $n$ ，有 $\frac{a_{0}^{2}}{2}+\sum (a_{k}^{2}+b_{k}^{2})\le \frac{1}{\pi }\int f^{2}(x)dx$ 。

分析 利用系数公式 $a_{n}=\frac{1}{\pi }\int f(x)\cos nxdx,b_{n}=\frac{1}{\pi }\int f(x)\sin nxdx$ 和三角函数系的特征来证明不等式。当 $m\ne n$ 时， $\int \cos mx\cdot \cos nxdx=\int \sin mx\cdot \sin nxdx=0$ ，当 $n\ne 0$ 时， $\int \cos ^{2}nxdx=\int \sin ^{2}nxdx=\pi $ ，而 $\int \cos mx\cdot \sin nxdx=0$ 。

证明 因为 $f(x)=\frac{a_{0}}{2}+\sum (a_{n}\cos nx+b_{n}\sin nx)$ (连续点处成立)，记 $S_{n}=\frac{a_{0}}{2}+\sum (a_{k}\cos kx+b_{k}\sin kx)$ ，则有 $\int (f(x)-S_{n})^{2}dx\ge 0$ ，即

$$ \int f^{2}(x)dx-2\int S_{n}f(x)dx+\int S_{n}^{2}dx\ge 0, $$

利用三角函数系的特征可得 $\frac{1}{\pi }\int S_{n}^{2}dx=\frac{a_{0}^{2}}{2}+\sum (a_{k}^{2}+b_{k}^{2})$ ，又由系数公式可得 $\frac{1}{\pi }\int f(x)S_{n}dx=\frac{a_{0}^{2}}{2}+\sum (a_{k}^{2}+b_{k}^{2})$ ，故得不等式。

13.3 精选备赛练习

13.1 求下列级数的和：

- $\sum \arctan \frac{1}{n^{2}+n+1}$ ; (2) $\sum \arctan \frac{1}{2n^{2}}$ .

13.2 求下列级数的和：

- $\sum \frac{n^{2}+3n+1}{(n+2)!}$ ; (2) $\sum \frac{n^{3}+6n^{2}+11n+5}{(n+3)!}$ ;

- $\sum \frac{n+2}{(n+2)!+(n+1)!+n!}$ 。

13.3 若 $a>1$ ，求级数 $\sum \frac{a^{2^{n}}}{(a+1)(a^{2}+1)\cdots (a^{2^{n}}+1)}$ 的和。

13.4 设 a, d, r 为正整数, $u_{n}=\frac{1}{(a+nd)(a+(n+1)d)\cdots (a+(n+r)d)}$ , 求级数 $\sum u_{n}$ 的和。

13.5 求级数 $\sum \ln \frac{n^{3}-1}{n^{3}+1}$ 的和。

13.6 求级数 $\sum \frac{1+\frac{1}{2}+\cdots +\frac{1}{n}}{\dot{n}(n+1)}$ 的和。

13.7 判别级数 $\sqrt{3}+\sqrt{3-\sqrt{6}}+\sqrt{3-\sqrt{6+\sqrt{6}}}+\sqrt{3-\sqrt{6+\sqrt{6+\sqrt{6}}}}+\cdots $ 的敛散性。

13.8 判别下列级数的敛散性： (1) $\sum \frac{1}{3\sqrt{3}\sqrt[3]{3}\cdots \sqrt[n]{3}}$ ; (2) $\sum \frac{1}{\ln n!}$ ; (3) $\sum \frac{1}{\alpha ^{\ln n}}(\alpha >0)$ ; (4) $\sum \frac{1}{(\ln (n+1))^{\ln (n+1)}}$ 。

13.9 讨论下列级数的敛散性：

- $\sum (-1)^{n}\tan \pi \sqrt{n^{2}+2}$ ; (2) $\sum \sin \pi \sqrt{n^{2}+1}$ .

13.10 设 $\sum ln[n(n+1)^{a}(n+2)^{b}]$ , 问 $a,b$ 取何值时该级数收敛。

13.11 讨论级数 $\sum \frac{1}{x_{n}^{2}}$ 的敛散性, 其中 $x_{n}$ 是方程 $x=\tan x$ 的正根按递增顺序编号而得的序列。

13.12 设 $\{na_{n}\}$ 收敛, 求证级数 $\sum n(a_{n}-a_{n-1})$ 收敛的充要条件是级数 $\sum a_{n}$ 收敛。

13.13 设 $\{u_{n}\}$ 是单调增加的正数数列，试证当 $\{u_{n}\}$ 有界时级数 $\sum (1-\frac{u_{n}}{u_{n+1}})$ 收敛。

- 14 设 $a_{1}=2,a_{n+1}=\frac{1}{2}(a_{n}+\frac{1}{a_{n}}),n=1,2,\cdots $ , 证明: (1) $\lim _{n\to \infty }a_{n}$ 存在; (2) 级数 $\sum (\frac{a_{n}}{a_{n+1}}-1)$ 收敛。

13.15 设 $F_{n}$ 为斐波那契数列， $F_{0}=1,F_{1}=1,F_{n}=F_{n-1}+F_{n-2},n>1$ 。（1）证明 $(\frac{3}{2})^{n-1}\le F_{n}\le 2^{n-1}$ ；（2）级数 $\sum \frac{1}{F_{n}}$ 收敛，级数 $\sum \frac{1}{\ln F_{n}}$ 发散。

13.16 设数列 $\{a_{n}\}$ 单调减少，且 $\lim _{n\to \infty }a_{n}=0$ ，试证 $\sum (-1)^{n}\frac{a_{1}+a_{2}+\cdots +a_{n}}{n}$ 收敛。

13.17 设数列 $\{S_{n}\}$ 满足 $2S_{n+1}=S_{n}+\sqrt{S_{n}^{2}+u_{n}},u_{n}>0,S_{1}=1$ ，证明级数 $\sum u_{n}$ 收敛的充要条件是数列 $\{S_{n}\}$ 收敛。

13.18 判断级数 $\sum u_{n}$ 的敛散性, 已知 $u_{1}=2$ , 其一般项 $u_{n}$ 与部分和 $S_{n}$ 有如下关系: $2S_{n}^{2}=2u_{n}S_{n}-u_{n}(n>2)$ 。

13.19 （1）构造一正项级数，可用根值法审敛而不能用比值法审敛；（2）构造二级数 $\sum u_{n}$ 和 $\sum v_{n}$ ，使得 $\lim _{n\to \infty }\frac{u_{n}}{v_{n}}=l,0<|l|<+\infty $ ，但二级数敛散性不同。

13.20 两个正项级数 $\sum u_{n},\sum v_{n}$ ，满足 $\frac{u_{n}}{u_{n+1}}\ge \frac{v_{n}}{v_{n+1}}(n=1,2,\cdots )$ ，讨论两个级数敛散性之间的关系。

13.21 设 $f(x)$ 在 $x=0$ 的邻域内有一阶连续导数，且 $\lim _{n\to \infty }\frac{f(x)}{x}=a>0$ ，证明 $\sum (-1)^{n}f(\frac{1}{n})$ 条件收敛。

13.22 设偶函数 $f(x)$ 的二阶导数 $f^{''}(x)$ 在 $x=0$ 的邻域内连续，且 $f(0)=1$ ， $f^{''}(0)=2$ ，证明 $\sum [f(\frac{1}{n})-1]$ 绝对收敛。

13.23 若正项级数 $\sum a_{n}$ 收敛, 且 $\{a_{n}\}$ 单调减少, 证明: $\sum n(a_{n}-a_{n+1})$ 收敛。

13.24 设 $f(x)$ 是在 $(-\infty ,+\infty )$ 内的可微函数，且 $|f^{'}(x)|<mf(x)$ ，其中

0 < m < 1，任取实数 $a_{0}$ ，定义 $a_{n}=\ln f(a_{n-1}),n=1,2,\cdots $ ，证明： $\sum (a_{n}-a_{n+1})$ 绝对收敛。

13.25 设 $\sum a_{n}$ 与 $\sum b_{n}$ 为正项级数，试证明：(1) 若 $\lim _{n\to \infty }(\frac{a_{n}}{a_{n+1}b_{n}}-\frac{1}{b_{n+1}})>0$ ，则 $\sum a_{n}$ 收敛；(2) 若 $\lim _{n\to \infty }(\frac{a_{n}}{a_{n+1}b_{n}}-\frac{1}{b_{n+1}})<0$ ，且 $\sum b_{n}$ 发散，则 $\sum a_{n}$ 发散。

13.26 设级数的部分和为 $S_{n}=\sum \frac{1}{k}-\ln n$ ，判断该级数的敛散性。

13.27 设 $\sum a_{n}$ 收敛, 试证明 $\lim _{n\to \infty }\frac{1}{n}\sum ka_{k}=0$ 。

13.28 设 $a_{n}=\frac{(-1)^{n}}{\sqrt{n}}$ ，定义 $(\sum a_{n})^{2}=\sum c_{n}$ ，其中 $c_{n}=\sum a_{k}a_{n+1-k}$ ，证明 $\sum c_{n}$ 发散。

13.29 已知 $\sum \frac{1}{n^{2}}=\frac{\pi ^{2}}{6}$ , 求下列级数的和:

13.30 已知某级数的部分和为 $S_{n}=\frac{1}{2}+\frac{1}{2^{2}}+\frac{2}{2^{3}}+\frac{3}{2^{4}}+\frac{5}{2^{5}}+\frac{8}{2^{6}}+\frac{13}{2^{7}}+\cdots +\frac{a_{n-1}}{2^{n-1}}+\frac{a_{n}}{2^{n}}$ ，其中 $a_{n}=a_{n-1}+a_{n-2},n=3,4,5,\cdots $ 。(1) 证明该级数收敛；(2) 求此级数的和。

13.31 交错级数 $\sum \frac{(-1)^{n}}{n}$ 收敛于 $S$ ，记其部分和为 $S_{n}$ 。将该级数重排如下： $1+\frac{1}{3}-\frac{1}{2}+\frac{1}{5}+\frac{1}{7}-\frac{1}{4}+\frac{1}{9}+\frac{1}{11}-\frac{1}{6}+\cdots $ ，记其部分和为 $\sigma _{n}$ ，和为 $\sigma $ 。试证明：(1) $\sigma _{3n}=S_{4n}+\frac{1}{2}S_{2n}$ ，(2) $\sigma \ne S$ 。

13.32 设 $f(x)=x^{100}e^{x^{2}}$ ，则 $f^{(200)}(0)=?$

13.33 设 $m\ge 1$ 为正整数, $a_{n}$ 是 $(1+x)^{n+m}$ 中 $x^{n}$ 的系数, 求 $\sum \frac{1}{a_{n}}$ 。

13.34 求幂级数的和函数：

- $\sum \frac{1}{(4n)!}x^{4n}$ ; (2) $\sum \frac{(-1)^{n}}{(2n)!!}x^{2n}$ ; (3) $\sum \frac{x^{2n-1}}{1\cdot 3\cdot 5\cdot \cdots \cdot (2n-1)}$ ; (4) $\sum \frac{a(a+d)(a+2d)\cdots (a+(n-1)d)}{d(2d)\cdots (nd)}x^{n}$ 。

13.35 设 $a_{0}=1,a_{1}=-2,a_{2}=\frac{7}{2},a_{n+1}=-(1+\frac{1}{n+1})a_{n}(n\ge 2)$ 。证明当 $|x|<1$ 时幂级数 $\sum a_{n}x^{n}$ 收敛，并求其和函数 $S(x)$ 。

13.36 已知 $F_{n}$ 为斐波那契数列， $F_{0}=1,F_{1}=1,F_{n}=F_{n-1}+F_{n-2},n>1$ 。求级数 $\sum F_{n}x^{n}$ 的收敛半径与和函数。

13.37 证明： $\frac{\sum \frac{x^{2n-1}}{(2n-1)!!}}{\sum \frac{x^{2n}}{(2n)!!}}=\int e^{-\frac{t^{2}}{2}}dt$

13.38 求下列级数的和：

- $\sum \frac{\sin nx}{n!}$ ; (2) $\sum \frac{\cos nx}{n!}$ .

13.39 证明当 $|x|<1$ 时级数 $\sum x^{n}\sin n\alpha $ 与 $\sum x^{n}\cos n\alpha $ 收敛，并求其和。

13.40 设函数 $z(k)=\sum \frac{n^{k}}{n!}e^{-1}$ , (1) 求 $z(0),z(1),z(2)$ 之值; (2) 证明 $k$ 取正整数时, $z(k)$ 亦为正整数。

时， $z(k)$ 亦为正整数。 13.41 设 $f_{0}(x)=e^{x},f_{n+1}(x)=xf_{n}^{'}(x),n=0,1,2,\cdots $ ，证明 $\sum \frac{f_{n}(1)}{n!}=e^{e}$ 。

13.42 讨论反常积分 $\int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x} dx$ 的敛散性， $\alpha $ 为任意实数。

13.43 证明: $\int x^{x}dx=\sum \frac{(-1)^{n}}{(n+1)^{n+1}}$ 。

13.44 设 $a_{n}=1-\frac{1}{3}+\frac{1}{5}-\ldots +\frac{(-1)^{n}}{2n+1}-\frac{\pi }{4}$ ，证明：级数 $\sum a_{n}$ 条件收敛，并求和。

13.4 答案与提示

13.1 (1) $\frac{\pi }{4}$ ; (2) $\frac{\pi }{4}$ 。

13.2 (1) $\frac{3}{2}$ ; (2) $\frac{5}{3}$ ; (3) $1$ 。

13.3 1。

13.4 $\frac{1}{rd}\cdot \frac{1}{a(a+d)(a+2d)\cdots (a+(r-1)d)}$ 。

13.5 $\ln \frac{2}{3}$ 。

13.6 记 $b_{n}=\sum \frac{1}{k}$ ，部分和 $T_{n}=\sum (\frac{b_{k}}{k}-\frac{b_{k+1}}{k+1})+\sum \frac{b_{k+1}-b_{k}}{k+1}=\sum \frac{1}{k^{2}}-\frac{b_{n+1}}{n+1}\to \frac{\pi ^{2}}{6}$ 。

13.7 $v_{1}=\sqrt{6},v_{n+1}=\sqrt{6+v_{n}},\frac{u_{n+1}}{u_{n}}=\frac{\sqrt{3-v_{n}}}{\sqrt{3-v_{n-1}}}=\frac{1}{\sqrt{3+v_{n}}}\to \frac{1}{\sqrt{6}}<1$ ，级数收敛。

13.8 (1) 利用 $\ln (1+\frac{1}{n})<\frac{1}{n}$ 得 $1+\frac{1}{2}+\ldots +\frac{1}{n}>\ln (n+1)>\ln n$ ，通项 $a_{n}\le \frac{1}{3^{\ln n}}=\frac{1}{n^{3}}$ ，原级数收敛。

- $\frac{1}{\ln n!}>\frac{1}{nlnn}$ , 而级数 $\sum \frac{1}{nlnn}$ 发散, 原级数发散。

- $\frac{1}{\alpha ^{\ln n}}=\frac{1}{n^{\ln \alpha }},\alpha >e$ 时级数收敛； $1<\alpha \le e$ 时级数发散。

- $\frac{1}{(\ln (n+1))^{\ln (n+1)}}=\frac{1}{(n+1)^{\ln lnn(n+1)}}<\frac{1}{(n+1)^{2}}$ , 级数收敛。

13.9 （1）条件收敛；（2）条件收敛。

13.10 提示:用泰勒公式将通项变形, $a_{n}=(1+a+b)\ln n+(a+2b)\frac{1}{n}-\frac{1}{2}(a+4b)\frac{1}{n^{2}}+o(\frac{1}{n^{2}})$ 。当a=-2,b=1时级数收敛。

13.11 提示:说明根 $x_{n}$ 的范围在 $(n\pi -\pi /2,n\pi +\pi /2)$ 内,级数收敛。

13.12 提示: 考虑二级数的部分和 $S_{n}$ 与 $\sigma _{n}$ ，验证 $S_{n}=-\sigma _{n-1}-a_{0}+na_{n}$ 。

13.13 提示: $0\le a_{n}=\frac{u_{n+1}-u_{n}}{u_{n+1}}\le \frac{u_{n+1}-u_{n}}{u_{1}}$ , 验证级数 $\sum (u_{n+1}-u_{n})$ 收敛。

13.14 提示: $a_{n+1}\ge 1,a_{n+1}=\frac{1}{2}(a_{n}+\frac{1}{a_{n}})\le \frac{1}{2}(a_{n}+\frac{a_{n}^{2}}{a_{n}})=a_{n},\lim _{n\to \infty }a_{n}=1$ 。

- 15 提示: $F_{n}=F_{n-1}+F_{n-2}\le 2F_{n-1},F_{n}\le 2^{n-1}F_{1}=2^{n-1},F_{n}\ge F_{n-1}+\frac{1}{2}F_{n-1}=\frac{3}{2}F_{n-1}$ 。

13.16 提示: 记 $b_{n}=\frac{a_{1}+a_{2}+\cdots +a_{n}}{n}$ ，验证 $\{b_{n}\}$ 单调减少趋于零，用莱布尼兹判别法。

13.17 提示: $S_{n+1}(S_{n+1}-S_{n})=\frac{u_{n}}{4},S_{n}\ge 1$ , 利用不等式 $S_{n+1}-S_{n}\le \frac{u_{n}}{4}\le (S_{n+1}+S_{n})(S_{n+1}-S_{n})=S_{n+1}^{2}-S_{n}^{2}$ 。

13.18 提示: $S_{n}=\frac{S_{n-1}}{1+2S_{n-1}},S_{1}=1$ 。

13.19 (1) $\sum \frac{2+(-1)^{n}}{3^{n}}$ ; (2) $\sum ((-1)^{n}\frac{1}{\sqrt{n}}+\frac{1}{n})$ 与 $\sum (-1)^{n}\frac{1}{\sqrt{n}}$ 。

13.20 提示: $u_{m+k}\le \frac{u_{m}}{v_{m}}v_{m+k}$ , 由 $\sum v_{n}$ 收敛可得 $\sum u_{n}$ 收敛, 由 $\sum u_{n}$ 发散可得 $\sum v_{n}$ 发散。

13.21 提示: $f(0)=0,f^{'}(0)=a>0$ , 在零点的邻域内 $f^{'}(x)>0,f(\frac{1}{n})$ 单调减少, $f(\frac{1}{n})\sim \frac{1}{n}$ 。

13.22 提示: $f^{'}(0)=0$ , 由泰勒公式得 $f(\frac{1}{n})-1=\frac{1}{n^{2}}+o(\frac{1}{n^{2}})$ .

13.23 提示: 部分和 $S_{n}=\sum k(a_{k}-a_{k+1})=\sum a_{k}-(n+1)a_{n+1}$ ，由例 13-25 知 $(n+1)a_{n+1}\to 0$ 。

13.24 提示： $|a_{n}-a_{n+1}|=|\ln f(a_{n-1})-\ln f(a_{n})|=|\frac{f^{'}(\xi )}{f(\xi )}||a_{n-1}-a_{n}|\le m|a_{n-1}-a_{n}|\le \cdots \le m^{n-1}|a_{1}-a_{2}|$ 。

$$ \frac{a_{n}}{a_{n+1}b_{n}}-\frac{1}{b_{n+1}}>\delta $$

$$ \frac{a_{n}}{b_{n}}-\frac{a_{n+1}}{b_{n+1}}>\delta a_{n+1};(2)n\ge N $$

$$ \frac{a_{n}}{a_{n+1}b_{n}}-\frac{1}{b_{n+1}}<0 $$

$$ \frac{b_{n+1}}{b_{n}}<\frac{a_{n+1}}{a_{n}} $$

$$ \frac{b_{n+1}}{b_{N}}<\frac{a_{n+1}}{a_{N}}. $$

13.26 提示: $a_{n}=S_{n}-S_{n-1}=\frac{1}{n}+\ln (1-\frac{1}{n})=-\frac{1}{2n^{2}}+o(\frac{1}{n^{2}})$ , 级数收敛。

13.27 提示: $\sum ka_{k}=\sum k(S_{k}-S_{k-1})=-S_{1}-S_{2}-\cdots -S_{n-1}+nS_{n},\frac{1}{n}\sum ka_{k}=-\frac{S_{1}+S_{2}+\cdots +S_{n}}{n}+\frac{S_{n}}{n}+S_{n}\to -S+S=0$ 。

13.28 提示： $|c_{n}|=\sum \frac{1}{\sqrt{k}\sqrt{n+1-k}}>\sum \frac{1}{\sqrt{n}\sqrt{n}}=\sum \frac{1}{n}=1.$

13.29 提示：(1) $\sum \frac{1}{n^{2}(n+1)^{2}}=\sum (\frac{1}{n^{2}}+\frac{1}{(n+1)^{2}}-\frac{2}{n(n+1)})=\frac{\pi ^{2}}{3}-3;$ (2) $\frac{\pi ^{2}}{4}-\frac{39}{16}$ 。

13.30 提示:通项比值的极限为 $l=\frac{1+\sqrt{5}}{4}<1$ ，级数收敛。又 $u_{n}=\frac{a_{n}}{2^{n}}=\frac{a_{n-1}+a_{n-2}}{2^{n}}=\frac{1}{2}u_{n-1}+\frac{1}{4}u_{n-2},\sum u_{n}=\frac{1}{2}\sum u_{n-1}+\frac{1}{4}\sum u_{n-2}$ ，级数的和 S=2。

13.31 提示: $\sigma _{3n}=\sum (\frac{1}{4k-3}-\frac{1}{4k-2}+\frac{1}{4k-1}-\frac{1}{4k})+\sum (\frac{1}{4k-2}-\frac{1}{4k})$ 。

13.32 $\frac{200!}{50!}$ 。

13.33 提示: $\sum \frac{1}{a_{n}}=m!\sum \frac{1}{(n+m)(n+m-1)\cdots (n+1)}=\frac{m}{m-1}$ 。

13.34 (1) $\frac{e^{x}+e^{-x}}{4}+\frac{1}{2}\cos x$ ; (2) $\sum \frac{(-1)^{n}}{(2n)!!}x^{2n}=\sum \frac{1}{n!}(\frac{-x^{2}}{2})^{n}=e^{-\frac{x^{2}}{2}}$ ;

- $S^{'}(x)=1+\sum \frac{x^{2n-2}}{1\cdot 3\cdot 5\cdot \cdots \cdot (2n-3)}=1+xS(x),S(0)=0,S(x)=$ $e^{\frac{x^{2}}{2}}\int e^{-\frac{t^{2}}{2}}dt;$

- $\sum \frac{1}{n!}(-\frac{a}{d})(-\frac{a}{d}-1)\cdots (-\frac{a}{d}-(n-1))(-x)^{n}=(1-x)^{-a/d}-1(-1<x<1)$ 。

13.35 提示: $S(x)=1-2x+\frac{7}{2}x^{2}-\frac{7(4x^{3}+3x^{4})}{6(1+x)}(-1<x<1)$ 。

13.36 提示: $R=\frac{\sqrt{5}-1}{2},S(x)=\frac{x+x^{2}}{1-x-x^{2}}(-R<x<R)$ .

13.37 提示: 设分子、分母分别为 $S(x)$ 、 $T(x)$ ， $S(0)=0$ ， $T(0)=1$ ，则 $S^{'}(x)=xS(x)+1$ ， $T^{'}(x)=xT(x)$ ，解得 $S(x)=e^{\frac{x^{2}}{2}}\int e^{-\frac{t^{2}}{2}}dt$ ， $T(x)=e^{\frac{x^{2}}{2}}$ 。

13.38 提示: 利用 $e^{i\theta }=\cos \theta +isin\theta $ 。(1) $e^{\cos x}\sin sinx$ ; (2) $e^{\cos x}\cos sinx-1$ 。

$$ \frac{xsin\alpha }{(1-xcos\alpha )^{2}+x^{2}\sin ^{2}\alpha }与\frac{1-xcos\alpha }{(1-xcos\alpha )^{2}+x^{2}\sin ^{2}\alpha }-1。 $$

13.40 (1) $z(0)=1,z(1)=1,z(2)=2$ ; (2) $z(k)=e^{-1}\sum \frac{n^{k-1}}{(n-1)!}=e^{-1}\sum \frac{(n+1)^{k-1}}{n!}=e^{-1}\sum \frac{\sum C_{k-1}^{i}n^{i}}{n!}=\sum C_{k-1}^{i}z(i)$ .

13.41 提示： $f_{0}(x)=e^{x}=\sum \frac{x^{k}}{k!}, f_{n}(x)=\sum \frac{k^{n}x^{k}}{k!},$

所以 $\sum \frac{f_{n}(1)}{n!}=\sum \sum \frac{k^{n}}{k!}\frac{1}{n!}=\sum \sum \frac{k^{n}}{n!}\frac{1}{k!}=\sum \frac{e^{k}}{k!}=e^{e}$ 。

13.42 $\alpha >2$ 时收敛, $\alpha \le 2$ 时发散。

13.43 提示: $\int e^{xlnx}dx=\int \sum \frac{1}{n!}x^{n}\ln ^{n}xdx=\sum \frac{1}{n!}\int x^{n}\ln ^{n}xdx$ ，分部积分。

13.44 提示: $a_{n}=(-1)^{n}\int \frac{x^{2n+2}}{1+x^{2}}dx,\sum a_{n}=\int \sum (-1)^{n}\frac{x^{2n+2}}{1+x^{2}}dx=$ $\int \frac{x^{2}dx}{(1+x^{2})^{2}}=\frac{\pi }{8}+\frac{1}{4}$

# 首届全国大学生数学竞赛预赛试题及参考解答 (非数学类,2009)

试题

一、(每小题5分,共20分)填空题

- 计算 $\iint \frac{(x+y)\ln (1+\frac{y}{x})}{\sqrt{1-x-y}}dxdy=$ ____，其中区域 D 为直线 $x+y=1$ 与两坐标轴所围三角形区域。

- 设 $f(x)$ 是连续函数，满足 $f(x)=3x^{2}-\int f(x)dx-2$ ，则 $f(x)=$ ____。

- 曲面 $z=\frac{x^{2}}{2}+y^{2}-2$ 平行平面 $2x+2y-z=0$ 的切平面方程是 ____。

- 设函数 $y=y(x)$ 由方程 $xe^{f(y)}=e^{y}ln29$ 确定, 其中 $f$ 具有二阶导数, 且 $f^{'}\ne 1$ , 则 $\frac{d^{2}y}{dx^{2}}=$ ____。

二、(5 分)求极限 $\lim _{x\to 0}(\frac{e^{x}+e^{2x}+\cdots +e^{nx}}{n})^{\frac{e}{x}}$ ，其中 n 是给定的正整数。

三、(15分)设函数 $f(x)$ 连续， $g(x)=\int f(xt) dt$ ，且 $\lim _{x\to 0}\frac{f(x)}{x}=A,A$ 为常数，求 $g^{'}(x)$ 并讨论 $g^{'}(x)$ 在 $x=0$ 处的连续性。

四、(15 分)已知平面区域 $D=\{(x,y)|0\le x\le \pi ,0\le y\le \pi \}$ , $L$ 为 $D$ 的正向边界, 试证:

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\oint xe^{-\sin y}dy-ye^{\sin x}dx; $$

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx\ge \frac{5}{2}\pi ^{2}。 $$

五、(10 分)已知 $y_{1}=xe^{x}+e^{2x},y_{2}=xe^{x}+e^{-x},y_{3}=xe^{x}+e^{2x}-e^{-x}$ 是某二阶常系数线性非齐次微分方程的三个解，试求此微分方程。

六、(10 分)设抛物线 $y=ax^{2}+bx+2\ln c$ 过原点，当 $0\le x\le 1$ 时， $y\ge 0$ ，又已知该抛物线与 x 轴及直线 x=1 所围图形的面积为 $\frac{1}{3}$ 。试确定 a, b, c，使此图形绕 x 轴旋

转一周而成的旋转体的体积 $V$ 最小。

七、(15分)已知 $u_{n}(x)$ 满足 $u_{n}^{'}(x)=u_{n}(x)+x^{n-1}e^{x}$ （ $n$ 为正整数），且 $u_{n}(1)=\frac{e}{n}$ ，求函数项级数 $\sum u_{n}(x)$ 之和。

八、(10 分)求 $x\to 1^{-}$ 时，与 $\sum x^{n^{2}}$ 等价的无穷大量。

参考解答

一、解（1）令 $u=x+y,v=x$ ，则区域 $D$ 变为区域 $G:0\le u\le 1,0\le v\le u$ ，又 $|J|=1$ ，于是

$$ \begin{aligned} I&=\iint \frac{u(\ln u-\ln v)dudv}{\sqrt{1-u}}=\int \frac{u}{\sqrt{1-u}}du\int (\ln u-\ln v)dv \\ &=\int \frac{u}{\sqrt{1-u}}[ulnu-(vlnv-v)|_{0^{+}}^{u}]du=\int \frac{u^{2}}{\sqrt{1-u}}du=\frac{16}{15}. \end{aligned} $$

- 令 $\int f(x)dx=a$ ，则所给等式成为 $f(x)=3x^{2}-a-2$ ，两边积分得

$$ a=\int (3x^{2}-a-2)dx=[x^{3}-(a+2)]|_{0}^{2}=4-2a, $$

所以 $a=4/3$ ，故 $f(x)=3x^{2}-\frac{10}{3}$

- 设切点为 $P(x,y,z)$ , 则曲面在 $P$ 处的切平面的法矢量 $n=\{x,2y,-1\}$ 平行于 $\{2,2,-1\}$ , 故切点为 $(2,1,1)$ , 所以所求切平面方程为 $2x+2y-z=5$ 。

- 方程两边取对数, 得 $ln|x|+f(y)=y+\ln ln29$ , 两边对 $x$ 求导, 得

$$ \frac{1}{x}+f^{'}(y)y^{'}=y^{'}, $$

再对 $x$ 求导，得

$$ -\frac{1}{x^{2}}+f^{''}(y)(y^{'})^{2}+f^{'}(y)y^{''}=y^{''}, $$

将 $y^{'}=\frac{1}{x(1-f^{'}(y))}$ 代入上式，整理得

$$ y^{''}=-\frac{[1-f^{'}(y)]^{2}-f^{''}(y)}{x^{2}[1-f^{'}(y)]^{3}}。 $$

二、解 原式 $=\lim _{x\to 0}\exp \{\frac{e}{x}\ln (\frac{e^{x}+e^{2x}+\cdots +e^{nx}}{n})\}$ $=\exp \{\lim _{x\to 0}\frac{e(\ln (e^{x}+e^{2x}+\cdots +e^{nx})-\ln n)}{x}\},$

其中大括号内的极限是 $\frac{0}{0}$ 型未定式，由罗必达法则，有

$$ \lim_{x\to 0}\frac{e(\ln (e^{x}+e^{2x}+\cdots +e^{nx})-\ln n)}{x}=\lim_{x\to 0}\frac{e(e^{x}+2e^{x}+\cdots +ne^{nx})}{e^{x}+e^{2x}+\cdots +e^{nx}} $$

$$ =\frac{e(1+2+\cdots +n)}{n}=(\frac{n+1}{2})e, $$

于是原式 $=e^{(\frac{n+1}{2})e}$ 。

三、解 由题设，知 $f(0)=0,g(0)=0$ 。令 $u=xt$ ，得

$g(x)=\frac{\int f(u)du}{x} (x\ne 0), $ 从而 $g^{'}(x)=\frac{xf(x)-\int f(u)du}{x^{2}} (x\ne 0)$ 。

由导数定义有

$$ g^{'}(0)=\lim_{x\to 0}\frac{\int f(u)du}{x^{2}}=\lim_{x\to 0}\frac{f(x)}{2x}=\frac{A}{2}, $$

由于

$$ \begin{aligned} \lim_{x\to 0}g^{'}(x)&=\lim_{x\to 0}\frac{xf(x)-\int f(u)du}{x^{2}}=\lim_{x\to 0}\frac{f(x)}{x}-\lim_{x\to 0}\frac{\int f(u)du}{x^{2}} \\ &=A-\frac{A}{2}=\frac{A}{2}=g^{'}(0), \end{aligned} $$

从而知 $g^{'}(x)$ 在 x=0 处连续。

四、证明 方法一 由于区域 D 为一正方形, 可以直接用对坐标曲线积分的计算法计算。

- 左边 $=\int \pi e^{\sin y}dy-\int \pi e^{-\sin x}dx=\pi \int (e^{\sin x}+e^{-\sin x})dx,$

右边 $=\int \pi e^{-\sin y}dy-\int \pi e^{\sin x}dx=\pi \int (e^{\sin x}+e^{-\sin x})dx,$

所以

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\oint xe^{-\sin y}dy-ye^{\sin x}dx $$

- 由于 $e^{\sin x}+e^{-\sin x}\ge 2+\sin ^{2}x$ ，所以

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\pi \int (e^{\sin x}+e^{-\sin x})dx\ge \frac{5}{2}\pi ^{2}。 $$

方法二 （1）根据格林公式，将曲线积分化为区域 D 上的二重积分，

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\iint (e^{\sin y}+e^{-\sin x})d\delta , $$

$$ \oint xe^{-\sin y}dy-ye^{\sin x}dx=\iint (e^{-\sin y}+e^{\sin x})d\delta , $$

因为关于 $y=x$ 对称，所以 $\iint (e^{\sin y}+e^{-\sin x}) d\delta =\iint (e^{-\sin y}+e^{\sin x}) d\delta $ ，故

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\oint xe^{-\sin y}dy-ye^{\sin x}dx. $$

- 由 $e^{t}+e^{-t}=2\sum \frac{t^{2n}}{(2n)!}\ge 2+t^{2}$ ，得

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\iint (e^{\sin y}+e^{-\sin x})d\delta =\iint (e^{\sin x}+e^{-\sin x})d\delta \ge \frac{5}{2}\pi ^{2}。 $$

五、解 根据二阶线性非齐次微分方程解的结构的有关知识，由题设可知： $e^{2x}$ 与 $e^{-x}$ 是相应齐次方程两个线性无关的解，且 $xe^{x}$ 是非齐次的一个特解。因此可以用下述两种解法。

方法一 故此方程式 $y^{''}-y^{'}-2y=f(x)$ ，将 $y=xe^{x}$ 代入上式，得

$$ f(x)=(xe^{x})^{''}-(xe^{x})^{'}-2xe^{x}=2e^{x}+xe^{x}-e^{x}-xe^{x}-2xe^{x}=e^{x}-2xe^{x}, $$

因此所求方程为 $y^{''}-y^{'}-2y=e^{x}-2xe^{x}$ 。

方法二 故 $y=xe^{x}+c_{1}e^{2x}+c_{2}e^{-x}$ ，是所求方程的通解，由

$$ y^{'}=e^{x}+xe^{x}+2c_{1}e^{2x}-c_{2}e^{-x}, y^{''}=2e^{x}+xe^{x}+4c_{1}e^{2x}+c_{2}e^{-x}, $$

消去 $c_{1},c_{2}$ 得所求方程为 $y^{''}-y^{'}-2y=e^{x}-2xe^{x}$ 。

六、解 因抛物线过原点, 故 c=1 。由题设有

$$ \int (ax^{2}+bx)dx=\frac{a}{3}+\frac{b}{2}=\frac{1}{3}, 即 b=\frac{2}{3}(1-a), $$

而

令

$$ \begin{aligned} V&=\pi \int (ax^{2}+bx)^{2}dx=\pi (\frac{1}{5}a^{2}+\frac{1}{2}ab+\frac{1}{3}b^{2}) \\ &=\pi [\frac{1}{5}a^{2}+\frac{1}{3}a(1-a)+\frac{1}{3}\cdot \frac{4}{9}(1-a)^{2}]_{\circ } \\ &\frac{dv}{da}=\pi [\frac{2}{5}a+\frac{1}{3}-\frac{2}{3}a-\frac{8}{27}(1-a)]=0, \end{aligned} $$

得 $a=-\frac{5}{4}$ ，代入 $b$ 的表达式，得 $b=\frac{3}{2}$ 。所以 $y\ge 0$ ，又因

$$ \frac{d^{2}v}{da^{2}}|_{a=-\frac{5}{4}}=\pi (\frac{2}{5}-\frac{2}{3}+\frac{8}{27})=\frac{4}{135}\pi >0 $$

及实际情况，当 $a=-\frac{5}{4},b=\frac{3}{2},c=1$ 时，体积最小。

七、解 先解一阶常系数微分方程, 求出 $u_{n}(x)$ 的表达式, 然后再求 $\sum u_{n}(x)$ 的和。

由已知条件可知 $u_{n}^{'}(x)-u_{n}(x)=x^{n-1}e^{x}$ 是关于 $u_{n}(x)$ 的一个一阶常系数线性微分方程，故其通解为

$$ u_{n}(x)=e^{\int dx}(\int x^{n-1}e^{x}e^{-\int dx}dx+C)=e^{x}(\frac{x^{n}}{n}+C), $$

由条件 $u_{n}(1)=\frac{e}{n}$ ，得 $C=0$ ，故 $u_{n}(x)=\frac{x^{n}e^{x}}{n}$ ，从而

$$ \sum u_{n}(x)=\sum \frac{x^{n}e^{x}}{n}=e^{x}\sum \frac{x^{n}}{n}。 $$

因 $s(x)=\sum \frac{x^{n}}{n}$ , 其收敛域为 $[-1,1)$ 。当 $-1<x<1$ 时，有 $s^{'}(x)=\sum x^{n-1}=$

$\frac{1}{1-x}$ ，故

$$ s(x)=\int \frac{1}{1-t}dt=-\ln (1-x)。 $$

当 $x=-1$ 时， $\sum u_{n}(x)=-e^{-1}ln2$ 。

于是，当 $-1\le x<1$ 时，有 $\sum u_{n}(x)=-e^{x}\ln (1-x)$ 。

八、解 $\int x^{t^{2}}dt\le \sum x^{n^{2}}\le 1+\int x^{t^{2}}dt,$

$$ \int x^{t^{2}}dt=\int e^{-t^{2}\ln \frac{1}{x}}dt=\frac{1}{\sqrt{\ln \frac{1}{x}}}\int e^{-t^{2}}dt=\frac{1}{2}\sqrt{\frac{\pi }{\ln \frac{1}{x}}}\sim \frac{1}{2}\sqrt{\frac{\pi }{1-x}}. $$

# 首届全国大学生数学竞赛决赛试题及参考解答 (非数学类,2010)

试题

一、(每小题5分,共20分,要求写出重要步骤)计算下列各题。

- 求极限 $\lim _{n\to \infty }\sum (1+\frac{k}{n})\sin \frac{k\pi }{n^{2}}$ 。

- 计算 $\iint \frac{ax dy dz+(z+a)^{2} dx dy}{\sqrt{x^{2}+y^{2}+z^{2}}}$ ，其中 $\Sigma $ 为下半球面 $z=-\sqrt{a^{2}-y^{2}-x^{2}}$ 的上侧，a 为大于 0 的常数。

（3）现要设计一个容积为 V 的一个圆柱体的容器。已知上、下两底的材料费为单位面积 a 元，而侧面的材料费为单位面积 b 元。试给出最节省的设计方案，即高与上、下底的直径之比为何值时所需费用最少？

- 已知 $f(x)$ 在 $(\frac{1}{4},\frac{1}{2})$ 内满足 $f^{'}(x)=\frac{1}{\sin ^{3}x+\cos ^{3}x}$ ，求 $f(x)$ 。

二、(10 分)求下列极限

- $\lim _{n\to \infty }n[(1+\frac{1}{n})^{n}-e];$ (2) $\lim _{n\to \infty }(\frac{a^{\frac{1}{n}}+b^{\frac{1}{n}}+c^{\frac{1}{n}}}{3})^{n}$ ，其中 $a>0,b>0,c>0$ 。

三、(10分)设 $f(x)$ 在 $x=1$ 点附近有定义，且在 $x=1$ 点可导，并已知 $f(1)=0$ ， $f^{'}(1)=2$ 。求 $\lim _{x\to 0}\frac{f(\sin ^{2}x+\cos x)}{x^{2}+xtanx}$ 。

四、(10分)设 $f(x)$ 在 $[0,+\infty )$ 上连续，并且无穷积分 $\int f(x)dx$ 收敛。求 $\lim _{y\to +\infty }\frac{1}{y}\int xf(x)dx$ 。

五、(12分)设函数 $f(x)$ 在 $[0,1]$ 上连续，在 $(0,1)$ 内可微，且 $f(0)=f(1)=0$ ， $f(\frac{1}{2})=1$ 。证明：(1) 存在一个 $\xi \in (\frac{1}{2},1)$ ，使得 $f(\xi )=\xi $ ；(2) 存在一个 $\eta \in (0,\xi )$ ，使得 $f^{'}(\eta )=f(\eta )-\eta +1$ 。

六、(14 分) 设 n > 1 为整数， $F(x)=\int e^{-t}(1+\frac{t}{1!}+\frac{t^{2}}{2!}+\cdots +\frac{t^{n}}{n!})dt$ 。证明：方程 $F(x)=\frac{n}{2}$ 在 $(\frac{n}{2},n)$ 内至少有一个根。

七、(12 分)是否存在 $R^{1}$ 中的可微函数 $f(x)$ 使得

$$ f(f(x))=1+x^{2}+x^{4}-x^{3}-x^{5} $$

成立。若存在，请给出一个例子；若不存在，请给出证明。

八、(12分)设 $f(x)$ 在 $[0,\infty )$ 上一致连续，且对于固定的 $x\in [0,\infty )$ ，当自然数 $n$ $\to \infty $ 时 $f(x+n)\to 0$ 。证明：函数序列 $\{f(x+n):n=1,2,\cdots \}$ 在 $[0,1]$ 上一致收敛于0。

参考解答

一、解（1）记 $S_{n}=\sum (1+\frac{k}{n})\sin \frac{k\pi }{n^{2}}$ ，则

$$ \begin{aligned} S_{n}&=\sum (1+\frac{k}{n})(\frac{k\pi }{n^{2}}+o(\frac{1}{n^{2}}))=\frac{\pi }{n^{2}}\sum k+\frac{\pi }{n^{3}}\sum k^{2}+o(\frac{1}{n})\to \frac{\pi }{2}+\frac{\pi }{3} \\ &=\frac{5\pi }{6}(n\to \infty ). \end{aligned} $$

- 将 $\sum $ (或分片后) 投影到相应坐标平面上, 然后化为二重积分逐块计算。

$$ I_{1}=\frac{1}{a}\iint axdydz=-2\iint \sqrt{a^{2}-(y^{2}+z^{2})}dydz, $$

其中 $D_{yz}$ 为 $yOz$ 平面上的半圆 $y^{2}+z^{2}\le a^{2},z\le 0$ 。利用极坐标，得

$$ I_{1}=-2\int d\theta \int \sqrt{a^{2}-r^{2}}rdr=-\frac{2}{3}\pi a^{3}。 $$

同理

$$ I_{2}=\frac{1}{a}\iint (z+a)^{2}dxdy=\frac{1}{a}\iint [a-\sqrt{a^{2}-(x^{2}+y^{2})}]^{2}dxdy, $$

其中 $D_{xy}$ 为 $xOy$ 平面上的圆域 $x^{2}+y^{2}\le a^{2}$ 。利用极坐标，得

$$ I_{2}=\frac{1}{a}\int d\theta \int (2a^{2}-2a\sqrt{a^{2}-r^{2}}-r^{2})rdr=\frac{\pi }{6}a^{3}。 $$

因此， $I=I_{1}+I_{2}=-\frac{\pi }{2}a^{3}$ 。

- 设圆柱容器的高为 $h$ ，上、下底的半径为 $r$ ，则有 $\pi r^{2}h=V$ ，或 $h=\frac{V}{\pi r^{2}}$ 。所需费用为

$$ F(r)=2a\pi r^{2}+2b\pi rh=2a\pi r^{2}+\frac{2bV}{r}, 显然,F^{'}(r)=4a\pi r-\frac{2bV}{r^{2}}. $$

那么，费用最少意味着 $F^{'}(r)=0$ ，也即 $r^{3}=\frac{bV}{2a\pi }$ 。这时高与底的直径之比为 $\frac{h}{2r}=\frac{V}{2\pi r^{3}}=\frac{a}{b}$ 。

$$ \begin{aligned} &(4)由\sin ^{3}x+\cos ^{3}x=\frac{1}{\sqrt{2}}\cos (\frac{\pi }{4}-x)[1+2\sin ^{2}(\frac{\pi }{4}-x)],得 \\ &  I=\sqrt{2}\int \frac{dx}{\cos (\frac{\pi }{4}-x)[1+2\sin ^{2}(\frac{\pi }{4}-x)]} \\ &  \frac{令u=\frac{\pi }{4}-x}{-\sqrt{2}\int \frac{du}{\cos u(1+2\sin ^{2}u)}=-\sqrt{2}\int \frac{dsinu}{\cos ^{2}u(1+2\sin ^{2}u)}} \end{aligned} $$

$$ \begin{aligned} &\frac{令t=\sin u}{令}-\sqrt{2}\int \frac{dt}{(1-t^{2})(1+2t^{2})}=-\frac{\sqrt{2}}{3}[\int \frac{dt}{1-t^{2}}+\int \frac{2dt}{1+2t^{2}}] \\ &=-\frac{\sqrt{2}}{3}[\frac{1}{2}ln|\frac{1+t}{1-t}|+\sqrt{2}\arctan \sqrt{2}t]+C \end{aligned} $$

$$ =-\frac{\sqrt{2}}{6}ln|\frac{1+\sin (\frac{\pi }{4}-x)}{1-\sin (\frac{\pi }{4}-x)}|-\frac{2}{3}\arctan (\sqrt{2}\sin (\frac{\pi }{4}-x))+C_{\circ } $$

二、解 (1) $\lim _{n\to \infty }n[(1+\frac{1}{n})^{n}-e]=\lim _{n\to \infty }\frac{(1+\frac{1}{n})^{n}-e}{\frac{1}{n}}$ 。因为函数极限

$$ \begin{aligned} \lim_{x\to 0^{+}}\frac{(1+x)^{\frac{1}{x}}-e}{x}&=\lim_{x\to 0^{+}}\frac{e^{\frac{1}{x}\ln (1+x)}-e}{x}=e\lim_{x\to 0^{+}}\frac{e^{\frac{1}{x}\ln (1+x)-1}-1}{x}=e\lim_{x\to 0^{+}}\frac{\frac{\ln (1+x)}{x}-1}{x} \\ &=e\lim_{x\to 0^{+}}\frac{\ln (1+x)-x}{x^{2}}=-\frac{e}{2}, \end{aligned} $$

所以

$$ 原式 =-\frac{e}{2}。 $$

- $\lim _{n\to \infty }(\frac{a^{\frac{1}{n}}+b^{\frac{1}{n}}+c^{\frac{1}{n}}}{3})^{n}=e^{\lim _{n\to \infty }g(n)}$ ，其中

$$ \begin{aligned} g(n)&=\lim_{n\to \infty }nln\frac{a^{\frac{1}{n}}+b^{\frac{1}{n}}+c^{\frac{1}{n}}}{3}=\lim_{n\to \infty }[\ln (1+\frac{a^{\frac{1}{n}}+b^{\frac{1}{n}}+c^{\frac{1}{n}}-3}{3})]/\frac{1}{n} \\ &=\lim_{n\to \infty }\frac{\frac{a^{\frac{1}{n}}+b^{\frac{1}{n}}+c^{\frac{1}{n}}-3}{3}}{\frac{1}{n}}=\frac{1}{3}\lim_{n\to \infty }[\frac{a^{\frac{1}{n}}-1}{\frac{1}{n}}+\frac{b^{\frac{1}{n}}-1}{\frac{1}{n}}+\frac{c^{\frac{1}{n}}-1}{\frac{1}{n}}] \\ &=\frac{1}{3}(\ln a+\ln b+\ln c)=\frac{1}{3}(\ln abc), \end{aligned} $$

所以，原式 $=e^{n\to \infty }\lim _{n\to \infty }g(n)=\sqrt[3]{abc}$

三、解 条件 $f^{'}(1)=2$ ，意味着 $\lim _{h\to 1}\frac{f(h)-f(1)}{h-1}=2$ ，其中 $h$ 可以是任何趋于 1 的变量。因

而

$$ \begin{aligned} &\lim_{x\to 0}\frac{f(\sin ^{2}x+\cos x)}{x^{2}+xtanx}=\lim_{x\to 0}\frac{f(\sin ^{2}x+\cos x)-f(1)}{\sin ^{2}x+\cos x-1}\cdot \frac{\sin ^{2}x+\cos x-1}{x^{2}+xtanx} \\ &\lim_{x\to 0}\frac{f(\sin ^{2}x+\cos x)-f(1)}{\sin ^{2}x+\cos x-1}=f^{'}(1)=2, \lim_{x\to 0}\frac{\sin ^{2}x+\cos x-1}{x^{2}+xtanx}=\frac{1}{4}, \\ & \lim_{x\to 0}\frac{f(\sin ^{2}x+\cos x)}{x^{2}+xtanx}=\frac{1}{2}. \end{aligned} $$

所以

四、解 设 $\int f(x)dx=l$ ，并令 $F(x)=\int f(t)dt$ 。这时， $F^{'}(x)=f(x)$ ，并有

$\lim _{x\to +\infty }F(x)=l$ 。对于任意的 $y>0$ ，有

$$ \begin{aligned} \frac{1}{y}\int xf(x)dx&=\frac{1}{y}\int xdF(x)=\frac{1}{y}xF(x)|_{x=0}^{x=y}-\frac{1}{y}\int F(x)dx \\ &=F(y)-\frac{1}{y}\int F(x)dx, \end{aligned} $$

根据洛必达法则和变上限积分的求导公式,不难看出

因此，

$$ \begin{aligned} &\lim_{y\to +\infty }\frac{1}{y}\int F(x)dx=\lim_{y\to +\infty }F(y)=l, \\ &\lim_{y\to +\infty }\frac{1}{y}\int xf(x)dx=l-l=0. \end{aligned} $$

五、证明（1）令 $F(x)=f(x)-x$ ，则 $F(x)$ 在 $[0,1]$ 上连续，且有 $F(\frac{1}{2})=\frac{1}{2}>0$ ， $F(1)=-1<0$ ，所以，存在一个 $\xi \in (\frac{1}{2},1)$ ，使得 $F(\xi )=0$ ，即 $f(\xi )=\xi $ 。

- 令 $G(x)=e^{-x}[f(x)-x]$ , 那么 $G(0)=G(\xi )=0$ 。这样, 存在一个 $\eta \in (0,\xi )$ , 使得 $G^{'}(\eta )=0$ , 即 $G^{'}(\eta )=e^{-\eta }[f^{'}(\eta )-1]-e^{-\eta }[f(\eta )-\eta ]=0$ 。也即 $f^{'}(\eta )=f(\eta )-\eta +1$ 。证毕。

六、证明 因为 $e^{-t}(1+\frac{t}{1!}+\frac{t^{2}}{2!}+\cdots +\frac{t^{n}}{n!})<1, \forall t>0,$

故有

$$ F(\frac{n}{2})=\int e^{-t}(1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!})dt<\frac{n}{2}。 $$

下面只需证明 $F(n)>\frac{n}{2}$ 即可。我们有

$$ \begin{aligned} F(n)&=\int e^{-t}(1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!})dt=-\int (1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!})de^{-t} \\ &=1-e^{-n}(1+\frac{n}{1!}+\frac{n^{2}}{2!}+\ldots +\frac{n^{n}}{n!})+\int e^{-t}(1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n-1}}{(n-1)!})dt, \end{aligned} $$

由此推出

$$ \begin{aligned} F(n)&=\int e^{-t}(1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!})dt \\ &=1-e^{-n}(1+\frac{n}{1!}+\frac{n^{2}}{2!}+\ldots +\frac{n^{n}}{n!})+1-e^{-n}(1+\frac{n}{1!}+\frac{n^{2}}{2!}+\ldots +\frac{n^{n-1}}{(n-1)!}) \\ &+\ldots +1-e^{-n}(1+\frac{n}{1!})+1-e^{-n} \end{aligned} $$

记 $a_{i}=\frac{n^{i}}{i!}$ ，那么 $a_{0}=1<a_{1}<a_{2}<\cdots <a_{n}$ 。观察下面的方阵

$$ (\begin{matrix} a_{0} & 0 & \ldots  & 0 \\ a_{0} & a_{1} & \ldots  & 0 \\ \vdots  & \vdots  & \ddots  & 0 \\ a_{0} & a_{1} & \ldots  & a_{n} \end{matrix})+(\begin{matrix} a_{0} & a_{1} & \ldots  & a_{n} \\ 0 & a_{1} & \ldots  & a_{n} \\ \vdots  & \vdots  & \ddots  & \vdots  \\ 0 & 0 & 0 & a_{n} \end{matrix})=(\begin{matrix} 2a_{0} & a_{1} & \ldots  & a_{n} \\ a_{0} & 2a_{1} & \ldots  & a_{n} \\ \vdots  & \vdots  & \ddots  & \vdots  \\ a_{0} & a_{1} & \ldots  & 2a_{n} \end{matrix}) $$

整个矩阵的所有元素之和为

$$ (n+2)(1+a_{1}+a_{2}+\ldots +a_{n})=(n+2)(1+\frac{n}{1!}+\frac{n^{2}}{2!}+\ldots +\frac{n^{n}}{n!}) $$

基于上述观察,由①式我们便得到

$$ F(n)>n+1-\frac{(2+n)}{2}e^{-n}(1+\frac{n}{1!}+\frac{n^{2}}{2!}+\ldots +\frac{n^{n}}{n!})>n+1-\frac{n+2}{2}=\frac{n}{2}。证毕。 $$

七、解 不存在。

方法一 假设存在 $R^{1}$ 中的可微函数 $f(x)$ 使得

$$ f(f(x))=1+x^{2}+x^{4}-x^{3}-x^{5}。 $$

考虑方程 $f(f(x))=x$ ，即

$$ 1+x^{2}+x^{4}-x^{3}-x^{5}=x, 或 (x-1)(x^{4}+x^{2}+1)=0. $$

此方程有唯一实数根 $x=1$ ，即 $f(f(x))$ 有唯一不动点 $x=1$ 。

下面说明 $x=1$ 也是 $f(x)$ 的不动点。事实上，令 $f(1)=t$ ，则 $f(t)=f(f(1))=1,f(f(t))=f(1)=t$ ，因此 $t=1$ 。如所需。记 $g(x)=f(f(x))$ ，则一方面， $[g(x)]^{'}=[f(f(x))]^{'}\Rightarrow g^{'}(1)=(f^{'}(1))^{2}\ge 0$ ；另一方面， $g^{'}(x)=(1+x^{2}+x^{4}-x^{3}-x^{5})^{'}=2x+4x^{3}-3x^{2}-5x^{4}$ ，从而 $g^{'}(1)=-2$ 。矛盾。

所以，不存在 $R^{1}$ 中的可微函数 $f(x)$ 使得 $f(f(x))=1+x^{2}+x^{4}-x^{3}-x^{5}$ 。证毕。

方法二 满足条件的函数不存在。理由如下：

首先,不存在 $x_{k}\to +\infty $ , 使 $f(x_{k})$ 有界, 否则 $f(f(x_{k}))=1+x_{k}^{2}+x_{k}^{4}-x_{k}^{3}-x_{k}^{5}$ 有界, 矛盾。因此:

$\lim _{x\to +\infty }f(x)=\infty $ 。从而由连续函数的介值性有 $\lim _{x\to +\infty }f(x)=+\infty $ 或 $\lim _{x\to +\infty }f(x)=-\infty $ 。

若 $\lim _{x\to +\infty }f(x)=+\infty $ ，则 $\lim _{x\to +\infty }f(f(x))=\lim _{y\to +\infty }f(y)=-\infty $ ，矛盾。

若 $\lim _{x\to +\infty }f(x)=-\infty $ ，则 $\lim _{x\to +\infty }f(f(x))=\lim _{y\to -\infty }f(y)=+\infty $ ，矛盾。

所以，无论哪种情况都不可能。

八、证明 由于 $f(x)$ 在 $[0,+\infty )$ 上一致连续，故对于任意给定的 $\varepsilon >0$ ，存在一个 $\delta >0$ 使得

$$ |f(x_{1})-f(x_{2})|<\frac{\varepsilon }{2},只要|x_{1}-x_{2}|<\delta  (x_{1}\ge 0,x_{2}\ge 0) $$

取一个充分大的自然数 m，使得 $m>\delta ^{-1}$ ，并在 $[0,1]$ 中取 m 个点： $x_{1}=0<x_{2}<\cdots <x_{m}=1$ ，其中 $x_{j}=\frac{j}{m}(j=1,2,\cdots ,m)$ 。这样，对于每一个 j，

$$ |x_{j+1}-x_{j}|=\frac{1}{m}<\delta _{\circ } $$

又由于 $\lim _{n\to \infty }f(x+n)=0$ ，故对于每一个 $x_{j}$ ，存在一个 $N_{j}$ 使得

$$ |f(x_{j}+n)|<\frac{\varepsilon }{2},只要n>N_{j}, $$

这里的 $\varepsilon $ 是前面给定的。令 $N=\max \{N_{1},\cdots ,N_{m}\}$ ，那么

$$ |f(x_{j}+n)|<\frac{\varepsilon }{2},只要n>N, $$

其中 $j=1,2,\cdots ,m$ 。设 $x\in [0,1]$ 是任意一点，这时总有一个 $x_{j}$ 使得 $x\in [x_{j},x_{j+1}]$ 。由 $f(x)$ 在 $[0,+\infty )$ 上一致连续及 $|x-x_{j}|<\delta $ 可知，

$$ |f(x_{j}+n)-f(x+n)|<\frac{\varepsilon }{2}(\forall n=1,2,\ldots ) $$

另一方面,我们已经知道

$$ |f(x_{j}+n)|<\frac{\varepsilon }{2},只要n>N, $$

这样，由后面证得的两个式子就得到

$$ |f(x+n)|<\varepsilon , 只要 n>N,x\in [0,1]. $$

注意，N 的选取与点 x 无关，这就证实了函数序列 $\{f(x+n):n=1,2,\cdots \}$ 在 $[0,1]$ 上一致收敛于 0。

# 第二届中国大学生数学竞赛预赛试题及参考解答 (非数学类,2010)

# 试题

一、(每小题5分,共25分,要求写出重要步骤)计算下列各题。

- 设 $x_{n}=(1+a)(1+a^{2})\cdots (1+a^{2^{n}})$ ，其中 $|a|<1$ ，求 $\lim _{n\to \infty }x_{n}$ 。

- 求 $\lim _{x\to \infty }e^{-x}(1+\frac{1}{x})^{x^{2}}$ 。

- 设 s > 0，求 $I_{n}=\int e^{-sx}x^{n}dx (n=1,2,\cdots )$ 。

- 设函数 $f(t)$ 有二阶连续的导数, $r=\sqrt{x^{2}+y^{2}}$ , $g(x,y)=f(\frac{1}{r})$ , 求 $\frac{\partial ^{2}g}{\partial x^{2}}+\frac{\partial ^{2}g}{\partial y^{2}}$ 。

- 求直线 $l_{1}:{\begin{array}{l} x-y=0, \\ z=0, \end{array}$ 与直线 $l_{2}:\frac{x-2}{4}=\frac{y-1}{-2}=\frac{z-3}{-1}$ 的距离。

二、(15分)设函数 $f(x)$ 在 $(-\infty ,+\infty )$ 上具有二阶导数，并且 $f^{''}(x)>0$ ， $\lim _{x\to +\infty }f^{'}(x)=\alpha >0$ ， $\lim _{x\to -\infty }f^{'}(x)=\beta <0$ ，且存在一点 $x_{0}$ ，使得 $f(x_{0})<0$ 。证明：方程 $f(x)=0$ 在 $(-\infty ,+\infty )$ 上恰有两个实根。

三、(15分)设函数 $y=f(x)$ 由参数方程 ${\begin{array}{l} x=2t+t^{2} \\ y=\psi (t) \end{array}(t>-1)$ 所确定，且 $\frac{d^{2}y}{dx^{2}}=\frac{3}{4(1+t)}$ ，其中 $\psi (t)$ 具有二阶导数，曲线 $y=\psi (t)$ 与 $y=\int e^{-u^{2}}du+\frac{3}{2e}$ 在 $t=1$ 处相切。求函数 $\psi (t)$ 。

四、(15 分) 设 $a_{n}>0,S_{n}=\sum a_{k}$ , 证明:

- 当 $\alpha >1$ 时, 级数 $\sum \frac{a_{n}}{S_{n}^{\alpha }}$ 收敛;

- 当 $\alpha \le 1$ ，且 $S_{n}\to \infty (n\to \infty )$ 时，级数 $\sum \frac{a_{n}}{S_{n}^{\alpha }}$ 发散。

五、(15分)设 $l$ 是过原点，方向为 $(\alpha ,\beta ,\gamma )$ （其中 $\alpha ^{2}+\beta ^{2}+\gamma ^{2}=1$ ）的直线，均匀椭球 $\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}\le 1$ （其中 $0<c<b<a$ ，密度为1）绕 $l$ 旋转。

- 求其转动惯量；(2) 求其转动惯量关于方向 $(\alpha ,\beta ,\gamma )$ 的最大值和最小值。

六、(15 分)设函数 $\varphi (x)$ 具有连续的导数, 在围绕原点的任意光滑的简单闭曲线 $C$ 上, 曲线积分 $\oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}$ 的值为常数。

- 设 L 为正向闭曲线 $(x-2)^{2}+y^{2}=1$ 。证明： $\oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}=0$ ;

- 求函数 $\varphi (x)$ ;

（3）设 $C$ 是围绕原点的光滑简单正向闭曲线，求 $\oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}$ 。

参考解答

一、解（1）将 $x_{n}$ 恒等变形，则

$$ \begin{aligned} x_{n}&=(1-a)(1+a)(1+a^{2})\ldots (1+a^{2^{n}})\frac{1}{1-a}=(1-a^{2})(1+a^{2})\ldots (1+a^{2^{n}})\frac{1}{1-a} \\ &=(1-a^{4})(1+a^{4})\ldots (1+a^{2^{n}})\frac{1}{1-a}=\frac{1-a^{2^{n+1}}}{1-a}, \end{aligned} $$

由于 $|a|<1$ ，可知 $\lim _{n\to \infty }a^{2^{n}}=0$ ，从而 $\lim _{n\to \infty }x_{n}=\frac{1}{1-a}$

$$ \begin{aligned} (2)\lim_{x\to \infty }e^{-x}(1+\frac{1}{x})^{x^{2}}&=\lim_{x\to \infty }[(1+\frac{1}{x})^{x}e^{-1}]^{x}=\exp (\lim_{x\to \infty }[\ln (1+\frac{1}{x})^{x}-1]x) \\ &=\exp (\lim_{x\to \infty }x[xln(1+\frac{1}{x})-1]) \\ &=\exp (\lim_{x\to \infty }x[x(\frac{1}{x}-\frac{1}{2x^{2}}+o(\frac{1}{x^{2}}))-1])=e^{-\frac{1}{2}}. \end{aligned} $$

- 因为 s>0 时， $\lim _{x\to +\infty }e^{-sx}x^{n}=0$ ，所以，

$$ I_{n}=-\frac{1}{s}\int x^{n}de^{-sx}=-\frac{1}{s}[x^{n}e^{-sx}|_{0}^{+\infty }-\int e^{-sx}dx^{n}]=\frac{n}{s}I_{n-1}, $$

由此得到， $I_{n}=\frac{n}{s}I_{n-1}=\frac{n}{s}\cdot \frac{n-1}{s}I_{n-2}=\cdots =\frac{n!}{s^{n}}I_{0}=\frac{n!}{s^{n+1}}$ 。

- 因为 $\frac{\partial r}{\partial x}=\frac{x}{r},\frac{\partial r}{\partial y}=\frac{y}{r}$ ，所以

$$ \frac{\partial g}{\partial x}=-\frac{x}{r^{3}}f^{'}(\frac{1}{r}), \frac{\partial ^{2}g}{\partial x^{2}}=\frac{x^{2}}{r^{6}}f^{''}(\frac{1}{r})+\frac{2x^{2}-y^{2}}{r^{5}}f^{'}(\frac{1}{r})。 $$

利用对称性，有 $\frac{\partial ^{2}g}{\partial x^{2}}+\frac{\partial ^{2}g}{\partial y^{2}}=\frac{1}{r^{4}}f^{''}(\frac{1}{r})+\frac{1}{r^{3}}f^{'}(\frac{1}{r})$ 。

- 直线 $l_{1}$ 的对称式方程为 $l_{1}:\frac{x}{1}=\frac{y}{1}=\frac{z}{0}$ 。记两直线的方向矢量分别为 $l_{1}=(1,1,0),l_{2}=(4,-2,-1)$ ；两直线上的定点分别为 $P_{1}(0,0,0)$ 和 $P_{2}(2,1,3),a=\vec{P_{1}P_{2}}=(2,1,3);l_{1}\times l_{2}=(-1,1,-6)$ 。由矢量的性质可知，两直线的距离

$$ d=|\frac{a\cdot (l_{1}\times l_{2})}{|l_{1}\times l_{2}|}|=\frac{|-2+1-18|}{\sqrt{1+1+36}}=\frac{19}{\sqrt{38}}=\sqrt{\frac{19}{2}}. $$

二、证明 方法一 由 $\lim _{x\to +\infty }f^{'}(x)=\alpha >0$ 知，必有一个充分大的 $a>x_{0}$ ，使得 $f^{'}(a)>0$ 。由 $f^{''}(x)>0$ 知， $y=f(x)$ 是凹函数，从而 $f(x)>f(a)+f^{'}(a)(x-a)(x$

$>a)$ 。

当 $x\to +\infty $ 时， $f(+\infty )+f^{'}(a)(x-a)\to +\infty $ 。故存在 $b>a$ ，使得

$$ f(b)>f(a)+f^{'}(a)(b-a)>0。 $$

同样，由 $\lim _{x\to -\infty }f^{'}(x)=\beta <0$ 知，必有 $c<x_{0}$ ，使得 $f^{'}(c)<0$ 。由 $f^{''}(x)>0$ 知， $y=f(x)$ 是凹函数，从而 $f(x)>f(c)+f^{'}(c)(x-c)(x<c)$ 。当 $x\to -\infty $ 时， $f(-\infty )+f^{'}(c)(x-c)\to +\infty $ 。故存在 $d<c$ ，使得

$$ f(d)>f(c)+f^{'}(c)(d-c)>0_{\circ } $$

在 $[x_{0},b]$ 和 $[d,x_{0}]$ 利用零点定理， $\exists x_{1}\in (x_{0},b),x_{2}\in (d,x_{0})$ 使得 $f(x_{1})=f(x_{2})=0$ 。

下面证明方程 $f(x)=0$ 在 $(-\infty ,+\infty )$ 上只有两个实根。

用反证法。假设方程 $f(x)=0$ 在 $(-\infty ,+\infty )$ 内有三个实根，不妨设为 $x_{1},x_{2},x_{3}$ ，且 $x_{1}<x_{2}<x_{3}$ 。对 $f(x)$ 在区间 $[x_{1},x_{2}]$ 和 $[x_{2},x_{3}]$ 上分别应用罗尔定理，则各至少存在一点 $\xi _{1}(x_{1}<\xi _{1}<x_{2})$ 和 $\xi _{2}(x_{2}<\xi _{2}<x_{3})$ ，使得 $f^{'}(\xi _{1})=f^{'}(\xi _{2})=0$ 。再将 $f^{'}(x)$ 在区间 $[\xi _{1},\xi _{2}]$ 上使用罗尔定理，则至少存在一点 $\eta (\xi _{1}<\eta <\xi _{2})$ ，使 $f^{''}(\eta )=0$ 。此与条件 $f^{''}(x)>0$ 矛盾。从而方程 $f(x)=0$ 在 $(-\infty ,+\infty )$ 上不能多于两个根。

方法二 先证方程 $f(x)=0$ 至少有两个实根。

由 $\lim _{x\to +\infty }f^{'}(x)=\alpha >0$ 知，必有一个充分大的 $a>x_{0}$ ，使得 $f^{'}(a)>0$ 。因 $f(x)$ 在 $(-\infty ,+\infty )$ 上具有二阶导数，故 $f^{'}(x)$ 及 $f^{''}(x)$ 在 $(-\infty ,+\infty )$ 上均连续。由拉格朗日中值定理，对于 $x>a$ 有

$$ \begin{aligned} &f(x)-[f(a)+f^{'}(a)(x-a)]=f(x)-f(a)-f^{'}(a)(x-a) \\ &=f^{'}(\xi )(x-a)-f^{'}(a)(x-a)=[f^{'}(\xi )-f^{'}(a)](x-a) \\ &=f^{4}(\eta )(\xi -a)(x-a). \end{aligned} $$

其中 $a<\xi <x,a<\eta <x$ 。注意到 $f^{''}(\eta )>0$ （因为 $f^{''}(x)>0$ ），则

$$ f(x)>f(a)+f^{'}(a)(x-a)(x>a)。 $$

又因为 $f^{'}(a)>0$ ，故存在 $b>a$ ，使得

$$ f(b)>f(a)+f^{'}(a)(b-a)>0。 $$

又已知 $f(x_{0})<0$ ，由连续函数的中值定理，至少存在一点 $x_{1}(x_{0}<x_{1}<b)$ 使得 $f(x_{1})=0$ ，即方程 $f(x)=0$ 在 $(x_{0},+\infty )$ 上至少有一个根 $x_{1}$ 。

同理可证方程 $f(x)=0$ 在 $(-\infty ,x_{0})$ 上至少有一个根 $x_{2}$ 。

下面证明方程 $f(x)=0$ 在 $(-\infty ,+\infty )$ 只有两个实根。（以下同方法一）

三、解 因为 $\frac{dy}{dx}=\frac{\psi ^{'}(t)}{2+2t},\frac{d^{2}y}{dx^{2}}=\frac{1}{2+2t}\frac{(2+2t)\psi ^{''}(t)-2\psi ^{'}(t)}{(2+2t)^{2}}=\frac{(1+t)\psi ^{''}(t)-\psi ^{'}(t)}{4(1+t)^{3}}$ , 由题设 $\frac{d^{2}y}{dx^{2}}=\frac{3}{4(1+t)}$ ，有 $\frac{(1+t)\psi ^{''}(t)-\psi ^{'}(t)}{4(1+t)^{3}}=\frac{3}{4(1+t)}$ ，从而 $(1+t)\psi ^{''}(t)-\psi ^{'}(t)=3(1+t)^{2}$ ，即 $\psi ^{''}(t)-\frac{1}{1+t}\psi ^{'}(t)=3(1+t)$ 。

设 $u=\psi ^{'}(t)$ ，则有 $u^{'}-\frac{1}{1+t}u=3(1+t)$ ，

$$ \begin{aligned} u&=e^{\int \frac{1}{1+t}dt}[\int 3(1+t)e^{-\int \frac{1}{1+t}dt}dt+C_{1}]=(1+t)[\int 3(1+t)(1+t)^{-1}dt+C_{1}] \\ &=(1+t)(3t+C_{1})。 \end{aligned} $$

由曲线 $y=\psi (t)$ 与 $y=\int e^{-u^{2}}du+\frac{3}{2e}$ 在 $t=1$ 处相切知 $\psi (1)=\frac{3}{2e},\psi ^{'}(1)=\frac{2}{e}$ 。所以 $u|_{t=1}=\psi ^{'}(1)=\frac{2}{e}$ ，知 $C_{1}=\frac{1}{e}-3$ 。

$$ \begin{aligned} \psi (t)&=\int (1+t)(3t+C_{1})dt=\int (3t^{2}+(3+C_{1})t+C_{1})dt \\ &=t^{3}+\frac{3+C_{1}}{2}t^{2}+C_{1}t+C_{2}, \end{aligned} $$

由 $\psi (1)=\frac{3}{2e}$ ，知 $C_{2}=2$ ，于是

$$ \psi (t)=t^{3}+\frac{1}{2e}t^{2}+(\frac{1}{e}-3)t+2 (t>-1)。 $$

四、证明 令 $f(x)=x^{1-\alpha },x\in [S_{n-1},S_{n}]$ 。将 $f(x)$ 在区间 $[S_{n-1},S_{n}]$ 上运用拉格朗日中值定理，存在 $\xi \in (S_{n-1},S_{n})$ ，使 $f(S_{n})-f(S_{n-1})=f^{'}(\xi )(S_{n}-S_{n-1})$ ，即 $S_{n}^{1-\alpha }-S_{n-1}^{1-\alpha }=(1-\alpha )\xi ^{-\alpha }a_{n}$ 。

- 当 $\alpha >1$ 时, $\frac{1}{S_{n-1}^{\alpha -1}}-\frac{1}{S_{n}^{\alpha -1}}=(\alpha -1)\frac{a_{n}}{\xi ^{\alpha }}\ge (\alpha -1)\frac{a_{n}}{S_{n}^{\alpha }}$ 。显然 $\{\frac{1}{S_{n-1}^{\alpha -1}}-\frac{1}{S_{n}^{\alpha -1}}\}$ 的前 $n$ 项和有界, 从而收敛, 所以级数 $\sum \frac{a_{n}}{S_{n}^{\alpha }}$ 收敛。

- 当 $\alpha =1$ 时, 因为 $a_{n}>0,S_{n}$ 单调递增, 所以

$$ \sum \frac{a_{k}}{S_{k}}\ge \frac{1}{S_{n+p}}\sum a_{k}=\frac{S_{n+p}-S_{n}}{S_{n+p}}=1-\frac{S_{n}}{S_{n+p}}。 $$

因为对任意 $n$ ，有 $S_{n}\to +\infty $ ，当 $p\in N$ 时， $\frac{S_{n}}{S_{n+p}}<\frac{1}{2}$ ，从而 $\sum \frac{a_{k}}{S_{k}}\ge \frac{1}{2}$ 。所以级数 $\sum \frac{a_{n}}{S_{n}^{\alpha }}$ 发散。

当 $\alpha <1$ 时， $\frac{a_{n}}{S_{n}^{\alpha }}\ge \frac{a_{n}}{S_{n}}$ 。由 $\sum \frac{a_{n}}{S_{n}}$ 发散及比较判别法知， $\sum \frac{a_{n}}{S_{n}^{\alpha }}$ 发散。

五、解（1）设旋转轴 $l$ 的方向矢量为 $l=(\alpha ,\beta ,\gamma )$ ，椭球内任意一点 $P(x,y,z)$ 的径矢量为 $r$ ，则点 $P$ 到旋转轴 $l$ 的距离的平方为

$$ d^{2}=r^{2}-(r\cdot l)^{2}=(1-\alpha ^{2})x^{2}+(1-\beta ^{2})y^{2}+(1-\gamma ^{2})z^{2}-2\alpha \beta xy-2\beta \gamma yz-2\alpha \gamma xz, $$

由积分区域的对称性可知

$$ \iiint (2\alpha \beta xy+2\beta \gamma yz+2\alpha \gamma xz)dxdydz=0, $$

其中

$$ \Omega =\{(x,y,z)|\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}\le 1\}, $$

$$ \iiint x^{2}dxdydz=\int x^{2}dx\iint dydz=\int x^{2}\cdot \pi bc(1-\frac{x^{2}}{a^{2}})dx=\frac{4a^{3}bc\pi }{15} $$

$$ (或\iiint x^{2}dxdydz=\int d\theta \int d\varphi \int a^{2}r^{2}\sin ^{2}\varphi \cos ^{2}\theta \cdot abcr^{2}\sin \varphi dr=\frac{4a^{3}bc\pi }{15}), $$

同理

$$ \iiint y^{2}dxdydz=\frac{4ab^{3}c\pi }{15}, \iiint z^{2}dxdydz=\frac{4abc^{3}\pi }{15}. $$

由转到惯量的定义

$$ J_{l}=\iiint d^{2}dxdydz=\frac{4abc\pi }{15}((1-\alpha ^{2})a^{2}+(1-\beta ^{2})b^{2}+(1-\gamma ^{2})c^{2}) $$

（2）考虑目标函数 $V(\alpha ,\beta ,\gamma )=(1-\alpha ^{2})a^{2}+(1-\beta ^{2})b^{2}+(1-\gamma ^{2})c^{2}$ 在约束 $\alpha ^{2}+\beta ^{2}+\gamma ^{2}=1$ 下的条件极值。设拉格朗日函数为

$$ L(\alpha ,\beta ,\gamma ,\lambda )=(1-\alpha ^{2})a^{2}+(1-\beta ^{2})b^{2}+(1-\gamma ^{2})c^{2}+\lambda (\alpha ^{2}+\beta ^{2}+\gamma ^{2}-1), $$

令 $L_{\alpha }=2\alpha (\lambda -a^{2})=0,L_{\beta }=2\beta (\lambda -b^{2})=0,L_{\gamma }=2\gamma (\lambda -c^{2})=0,L_{\lambda }=\alpha ^{2}+$ $\beta ^{2}+\gamma ^{2}-1=0$ 。解得极值点为 $Q_{1}(\pm 1,0,0,a^{2}),Q_{2}(0,\pm 1,0,b^{2}),Q_{3}(0,0,\pm 1,c^{2})$ 。

比较可知，绕 z 轴（短轴）的转动惯量最大，为 $J_{max}=\frac{4abc\pi }{15}(a^{2}+b^{2})$ ；绕 x 轴（长轴）的转动惯量最小，为 $J_{min}=\frac{4abc\pi }{15}(b^{2}+c^{2})$ 。

六、解（1）设 $\oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}=I$ ，闭曲线 $L$ 由 $L_{i}(i=1,2)$ 组成。设 $L_{0}$ 为不经过原点的光滑曲线，使得 $L_{0}\cup L_{1}^{-}$ （其中 $L_{1}^{-}$ 为 $L_{1}$ 的反向曲线）和 $L_{0}\cup L_{2}$ 分别组成围绕原点的分段光滑闭曲线 $C_{i}(i=1,2)$ 。由曲线积分的性质和题设条件，有

$$ \begin{aligned} \oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}&=\int \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}+\int \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}} \\ &=\int \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}+\int \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}} \\ &-\int \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}-\int \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}} \\ &=\oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}+\oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}} \\ &=I-I=0. \end{aligned} $$

- 设 $P(x,y)=\frac{2xy}{x^{4}+y^{2}},Q(x,y)=\frac{\varphi (x)}{x^{4}+y^{2}}$ 。令 $\frac{\partial Q}{\partial x}=\frac{\partial P}{\partial y}$ ，即 $\frac{\varphi ^{'}(x)(x^{4}+y^{2})-4x^{3}\varphi (x)}{(x^{4}+y^{2})^{2}}=\frac{2x^{5}-2xy^{2}}{(x^{4}+y^{2})^{2}}$ ，解得

$\varphi (x)=-x^{2}$ 。（3）设 $D$ 为正向闭曲线 $C_{a}:x^{4}+y^{2}=1$ 所围区域，由(1)知

$$ \oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}=\oint \frac{2xydx-x^{2}dy}{x^{4}+y^{2}}, $$

利用格林公式和对称性,有

$$ \oint \frac{2xydx+\varphi (x)dy}{x^{4}+y^{2}}=\oint 2xydx-x^{2}dy=\iint (-4x)dxdy=0 $$

# 第二届全国大学生数学竞赛决赛试题及参考解答 (非数学类,2011)

试题

一、（每小题5分，共15分，要求写出重要步骤）计算下列各题。

$$ \lim _{x\to 0}(\frac{\sin x}{x})^{\frac{1}{1-\cos x}}; $$

$$ \lim _{n\to \infty }(\frac{1}{n+1}+\frac{1}{n+2}+\ldots +\frac{1}{n+n}); $$

- 已知 ${\begin{aligned} x&=\ln (1+e^{2t}), \\ y&=t-\arctan e^{t}, \end{aligned}$ 求 $\frac{d^{2}y}{dx^{2}}$ 。

二、(10 分) 求方程 $(2x+y-4)dx+(x+y-1)dy=0$ 的通解。

三、(15分)设函数 $f(x)$ 在 $x=0$ 的某邻域内有二阶连续导数，且 $f(0),f^{'}(0),f^{''}(0)$ 均不为零。证明：存在唯一一组实数 $k_{1},k_{2},k_{3}$ ，使得

$$ \lim_{h\to 0}\frac{k_{1}f(h)+k_{2}f(2h)+k_{3}f(3h)-f(0)}{h^{2}}=0。 $$

四、(17 分) 设 $\Sigma _{1}:\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}=1$ ，其中 $a>b>\sqrt{1+\sqrt{2}}c>0,\Sigma _{2}:z^{2}=x^{2}+y^{2},\Gamma $ 为 $\Sigma _{1}$ 和 $\Sigma _{2}$ 的交线。求椭球面 $\Sigma _{1}$ 在 $\Gamma $ 上各点的切平面到原点距离的最大值和最小值。

五、(16分)已知 $S$ 是空间曲线 ${\begin{array}{l} x^{2}+3y^{2}=1, \\ z=0 \end{array}$ 绕 $y$ 轴旋转形成的椭球面的上半部分 $(z\ge 0)$ (取上侧), $\pi $ 是 $S$ 在 $P(x,y,z)$ 点处的切平面, $\rho (x,y,z)$ 是原点到切平面 $\pi $ 的距离, $\lambda ,\mu ,\nu $ 表示 $S$ 的正法向的方向余弦。计算: (1) $\iint \frac{z}{\rho (x,y,z)}dS$ ; (2) $\iint z(\lambda x+3\mu y+\nu z)dS$ 。

六、(12分)设 $f(x)$ 是在 $(-\infty ,+\infty )$ 内的可微函数，且 $|f^{'}(x)|<mf(x)$ ，其中 0<m<1。任取实数 $a_{0}$ ，定义 $a_{n}=\ln f(a_{n-1}),n=1,2,\cdots $ 。证明： $\sum (a_{n}-a_{n-1})$ 绝对收敛。

七、(15 分) 是否存在区间 $[0,2]$ 上的连续可微函数 $f(x)$ ，满足 $f(0)=f(2)=1$ ， $|f^{'}(x)|\le 1$ ， $|\int f(x)dx|\le 1$ ？请说明理由。

参考解答

一、解（1）原式 $=\exp lim_{x\to 0}\frac{1}{1-\cos x}[\frac{\sin x}{x}-1]=\exp lim_{x\to 0}\frac{1}{1-\cos x}\frac{\sin x-x}{x}$

$$ =\exp \lim_{x\to 0}\frac{-\frac{1}{6}x^{3}}{\frac{1}{2}x^{3}}=e^{-\frac{1}{3}}(x-\sin x\sim \frac{1}{6}x^{3})。 $$

- 因为 $I=\lim _{n\to \infty }[\frac{1}{1+\frac{1}{n}}+\frac{1}{1+\frac{2}{n}}+\ldots +\frac{1}{1+\frac{n}{n}}]\frac{1}{n}=\lim _{n\to \infty }\sum \frac{1}{1+\frac{i}{n}}\frac{1}{n},$ 取 $\xi _{i}$

$=\frac{i}{n}$ ，得被积函数 $f(x)=\frac{1}{1+x}$ 积分区间[0,1]，于是

$$ I=\int \frac{1}{1+x}dx=\ln (1+x)|_{0}^{1}=ln2. $$

$$ \frac{dy}{dx}=\frac{1-\frac{e^{t}}{1+e^{2t}}}{\frac{2e^{2t}}{1+e^{2t}}}=\frac{1+e^{2t}-e^{t}}{2e^{2t}}=\frac{1}{2}[e^{-2t}+1-e^{-t}], $$

$$ \frac{d^{2}y}{dx^{2}}=\frac{d(\frac{dy}{dx})}{dx}=\frac{\frac{1}{2}[-2e^{-2t}+e^{-t}]}{\frac{2e^{2t}}{1+e^{2t}}}=\frac{1}{4}[-2e^{-4t}+e^{-3t}-2e^{-2t}+e^{-t}]。 $$

二、解 将所给方程改写为

$$ (2xdx+ydy)+(ydx+xdy)-(4dx+dy)=0, $$

即

$$ d(x^{2}+\frac{1}{2}y^{2})+d(xy)-d(4x+y)=0, $$

故所求通解为

$$ x^{2}+\frac{1}{2}y^{2}+xy-(4x+y)=C_{\circ } $$

三、解 因条件 $0=\lim _{h\to 0}[k_{1}f(h)+k_{2}f(2h)+k_{3}f(3h)-f(0)]=(k_{1}+k_{2}+k_{3}-1)f(0)$ ，而 $f(0)\ne 0$ ，所以 $k_{1}+k_{2}+k_{3}-1=0$ ；又

$$ \begin{aligned} 0&=\lim_{h\to 0}\frac{k_{1}f(h)+k_{2}f(2h)+k_{3}f(3h)-f(0)}{h} \\ &=\lim_{h\to 0}[k_{1}f^{'}(h)+2k_{2}f^{'}(2h)+3k_{3}f^{'}(3h)] \\ &=(k_{1}+2k_{2}+3k_{3})f^{'}(0), \end{aligned} $$

而 $f^{'}(0)\ne 0$ ，所以 $k_{1}+2k_{2}+3k_{3}=0$ ；再

$$ \begin{aligned} 0&=\lim_{h\to 0}\frac{k_{1}f(h)+k_{2}f(2h)+k_{3}f(3h)-f(0)}{h^{2}} \\ &=\lim_{h\to 0}\frac{k_{1}f^{'}(h)+2k_{2}f^{'}(2h)+3k_{3}f^{'}(3h)}{2h} \\ &=\frac{1}{2}\lim_{h\to 0}[k_{1}f^{''}(h)+4k_{2}f^{''}(2h)+9k_{3}f^{''}(3h)] \\ &=\frac{1}{2}[k_{1}+4k_{2}+9k_{3}]f^{''}(0), \end{aligned} $$

而 $f^{''}(0)\ne 0$ ，所以 $k_{1}+4k_{2}+9k_{3}=0$ 。

因此 $k_{1},k_{2},k_{3}$ 应满足线性方程组

$$ {\begin{array}{l} k_{1}+k_{2}+k_{3}-1=0, \\ k_{1}+2k_{2}+3k_{3}=0, \\ k_{1}+4k_{2}+9k_{3}=0, \end{array} $$

因其系数行列式 $∣\begin{matrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 4 & 9 \end{matrix}∣=2\ne 0$ ，所以存在唯一一组实数 $k_{1},k_{2},k_{3}$ ，使得

$$ \lim_{h\to 0}\frac{k_{1}f(h)+k_{2}f(2h)+k_{3}f(3h)-f(0)}{h^{2}}=0. $$

四、解 椭球面 $\Sigma _{1}$ 上任意一点 $P(x,y,z)$ 处的切平面方程是

$$ \frac{x}{a^{2}}(X-x)+\frac{y}{b^{2}}(Y-y)+\frac{z}{c^{2}}(Z-z)=0, $$

或

$$ \frac{x}{a^{2}}X+\frac{y}{b^{2}}Y+\frac{z}{c^{2}}Z=1(P(x,y,z)\in \Sigma _{1}), $$

于是它到原点的距离

$$ d(x,y,z)=1/\sqrt{(x^{2}/a^{4})+(y^{2}/b^{4})+(z^{2}/c^{4})}。 $$

作拉格朗日函数

$$ F(x,y,z,\lambda ,\mu )=\frac{x^{2}}{a^{4}}+\frac{y^{2}}{b^{4}}+\frac{z^{2}}{c^{4}}+\lambda (\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}-1)+\mu (x^{2}+y^{2}-z^{2}), $$

令

![](wj_v2/rId82.jpg)

$$ (F_{x}=2(\frac{1}{a^{4}}+\frac{\lambda }{a^{2}}+\mu )x=0, $$

$$ F_{y}=2(\frac{1}{b^{4}}+\frac{\lambda }{b^{2}}+\mu )y=0, $$

$$ F_{z}=2(\frac{1}{c^{4}}+\frac{\lambda }{c^{2}}-\mu )z=0, $$

$$ F_{\lambda }=\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}-1=0, $$

$$ |F_{\mu }=x^{2}+y^{2}-z^{2}=0, $$

由式 ① 得 $x=0$ ，代入式 ②、③ 得 $y=\pm z=\pm \frac{bc}{\sqrt{b^{2}+c^{2}}}$ ；同理，由式 ② 得 $y=0$ ，代入式 ①、③ 得 $x=\pm z=\pm \frac{ac}{\sqrt{a^{2}+c^{2}}}$ ，且

$$ \frac{x^{2}}{a^{4}}+\frac{y^{2}}{b^{4}}+\frac{z^{2}}{c^{4}}|_{(0,\frac{bc}{\sqrt{b^{2}+c^{2}}},\pm \frac{bc}{\sqrt{b^{2}+c^{2}}})}=\frac{b^{4}+c^{4}}{b^{2}c^{2}(b^{2}+c^{2})}, $$

$$ \frac{x^{2}}{a^{4}}+\frac{y^{2}}{b^{4}}+\frac{z^{2}}{c^{4}}|_{(\frac{ac}{\sqrt{a^{2}+c^{2}}},0,\pm \frac{ac}{\sqrt{a^{2}+c^{2}}})}=\frac{a^{4}+c^{4}}{a^{2}c^{2}(a^{2}+c^{2})}. $$

为比较以上两值的大小，设 $f(x)=\frac{x^{4}+c^{4}}{x^{2}c^{2}(x^{2}+c^{2})}(0<b<x<a)$ ，则

$$ \begin{aligned} f^{'}(x)&=\frac{2x(x^{4}-2c^{2}x^{2}-c^{4})}{x^{4}(x^{2}+c^{2})^{2}}=\frac{2x(x^{2}-c^{2})^{2}-2c^{4}}{x^{4}(x^{2}+c^{2})^{2}} \\ &=\frac{2x(x^{2}-c^{2}+\sqrt{2}c^{2})(x^{2}-c^{2}-\sqrt{2}c^{2})}{x^{4}(x^{2}+c^{2})^{2}}>0(利用x>b>\sqrt{1+\sqrt{2}}c) \end{aligned} $$

所以 $f(x)$ 在区间 $[b,a]$ 单调增，有 $f(a)>f(b)$ ，从而原问题的最大值为 $bc\sqrt{\frac{b^{2}+c^{2}}{b^{4}+c^{4}}}$ ，最小值为 $ac\sqrt{\frac{a^{2}+c^{2}}{a^{4}+c^{4}}}$ 。

五、解（1）由题设知， $S$ 的方程为 $x^{2}+3y^{2}+z^{2}=1(z\ge 0)$ 。设 $(X,Y,Z)$ 为切平面 $\pi $ 上任意一点，则 $\pi $ 的方程为 $xX+3yY+zZ=1$ ，从而由点到平面的距离公式以及 $P(x,y,z)\in S$ 得

$$ \rho (x,y,z)=(x^{2}+9y^{2}+z^{2})^{-\frac{1}{2}}=(1+6y^{2})^{-\frac{1}{2}}, $$

由 $S$ 为上半椭球面 $z=\sqrt{1-x^{2}-3y^{2}}$ 知

于是

$$ \begin{aligned} z_{x}&=-\frac{x}{\sqrt{1-x^{2}-3y^{2}}}, z_{y}=-\frac{3y}{\sqrt{1-x^{2}-3y^{2}}} \\ dS&=\sqrt{1+z_{x}^{2}+z_{y}^{2}}=\frac{\sqrt{1+6y^{2}}}{\sqrt{1-x^{2}-3y^{2}}}, \end{aligned} $$

又 $S$ 在 $xOy$ 平面上的投影为 $D_{xy}:x^{2}+3y^{2}\le 1$ , 故

$$ \begin{aligned} \iint \frac{z}{\rho (x,y,z)}dS&=\iint \sqrt{1-x^{2}-3y^{2}}\frac{1}{(1+6y^{2})^{-\frac{1}{2}}}\frac{\sqrt{1+6y^{2}}}{\sqrt{1-x^{2}-3y^{2}}}dxdy \\ &=\iint (1+6y^{2})dxdy=\frac{\sqrt{3}}{2}\pi , \\ &\iint dxdy=\pi \cdot 1\cdot \frac{1}{\sqrt{3}}=\frac{\pi }{\sqrt{3}}. \end{aligned} $$

其中，

令 ${\begin{aligned} x&=rcos\theta , \\ y&=\frac{1}{\sqrt{3}}rsin\theta , \end{aligned}$ 则

$$ \iint 6y^{2}dxdy=6\cdot \frac{1}{\sqrt{3}}\int \sin ^{2}\theta d\theta \int \frac{1}{3}r^{3}dr=\frac{1}{2\sqrt{3}}\int \frac{1-cos2\theta }{2}d\theta =\frac{\pi }{2\sqrt{3}}. $$

- 由于 S 取上侧, 故正法矢量

$$ \begin{aligned} &n=\{\frac{x}{\sqrt{x^{2}+(3y)^{2}+z^{2}}},\frac{3y}{\sqrt{x^{2}+(3y)^{2}+z^{2}}},\frac{z}{\sqrt{x^{2}+(3y)^{2}+z^{2}}}\}, \\ &所以\lambda =\frac{x}{\sqrt{x^{2}+(3y)^{2}+z^{2}}}, \mu =\frac{3y}{\sqrt{x^{2}+(3y)^{2}+z^{2}}}, \nu =\frac{z}{\sqrt{x^{2}+(3y)^{2}+z^{2}}}, \end{aligned} $$

$$ \iint z(\lambda x+3\mu y+\nu z)dS=\iint z\cdot \frac{x^{2}+9y^{2}+z^{2}}{\sqrt{x^{2}+9y^{2}+z^{2}}}dS=\iint \frac{z}{\rho (x,y,z)}dS=\frac{\sqrt{3}}{2}\pi 。 $$

六、证明

$$ \begin{aligned} |a_{n}-a_{n-1}|=|\ln f(a_{n-1})-\ln f(a_{n-2})| \\ &=|\frac{f^{'}(\xi )}{f(\xi )}(a_{n}-a_{n-1})|(\xi 介于a_{n},a_{n-1}之间) \\ &\le m|a_{n-1}-a_{n-2}|\le m^{2}|a_{n-2}-a_{n-3}| \\ &\le \ldots \le m^{n-1}|a_{1}-a_{0}|, \end{aligned} $$

而 $0<m<1$ ，从而 $\sum (a_{n}-a_{n-1})$ 绝对收敛。

七、解 不存在满足题设条件的函数。以下用反证法证明。

设 $f(x)$ 在区间 $[0,2]$ 上连续、可微，且满足 $f(0)=f(2)=1$ ， $|f^{'}(x)|\le 1$ ， $|\int f(x)dx|\le 1$ ，则对 $f(x)$ ，当 $x\in (0,1]$ 时，由拉格朗日中值定理，得

$$ \begin{aligned} &f(x)-f(0)=f^{'}(\xi _{1})x, 0<\xi _{1}<x,即 \\ &  f(x)=1+f^{'}(\xi _{1})x (x\in (0,1]), \end{aligned} $$

利用 $|f^{'}(x)|\le 1$ ，得 $f(x)\ge 1-x(x\in (0,1])$ ，由 $f(0)=1$ 知， $f(x)\ge 1-x$ 在 $[0,1]$ 上成立。同理当 $x\in [1,2)$ 时，有

$$ \begin{aligned} &f(2)-f(x)=f^{'}(\xi _{2})(2-x), x<\xi _{2}<2,即 \\ &  f(x)=1+f^{'}(\xi _{2})(x-2) (x\in [1,2)), \end{aligned} $$

利用 $|f^{'}(x)|\le 1$ ，得 $f(x)\ge 1+(x-2)=x-1$ （ $x\in [1,2)$ ），由 $f(2)=1$ 知， $f(x)\ge 1-x$ 在 $[1,2]$ 上成立。所以

$$ \begin{aligned} \int f(x)dx&=\int f(x)dx+\int f(x)dx\ge \int (1-x)dx+\int (x-1)dx \\ &=-\frac{1}{2}(1-x)^{2}|_{0}^{1}+\frac{1}{2}(x-1)^{2}|_{1}^{2}=1. \end{aligned} $$

这与 $f(x)$ 所满足的条件 $|\int f(x)dx|\le 1$ 矛盾。

# 第三届全国大学生数学竞赛预赛试题及参考解答 (非数学类,2011)

试题

一、（每题6分，共24分）计算题。

- $\lim _{x\to 0}\frac{(1+x)^{\frac{2}{x}}-e^{2}(1-\ln (1+x))}{x}$ 。

- 设 $a_{n}=\cos \frac{\theta }{2}\cdot \cos \frac{\theta }{2^{2}}\cdot \cdots \cdot \cos \frac{\theta }{2^{n}}$ ，求 $\lim _{n\to \infty }a_{n}$ 。

- 求 $\iint \sgn (xy-1) dx dy$ ，其中 $D=\{(x,y)|0\le x\le 2,0\le y\le 2\}$ 。

- 求幂级数 $\sum \frac{2n-1}{2^{n}}x^{2n-2}$ 的和函数，并求级数 $\sum \frac{2n-1}{2^{2n-1}}$ 的和。

二、（每题8分，共16分）设 $\{a_{n}\}_{n=0}^{\infty }$ 为数列， $a,\lambda $ 为有限数，求证：

- 如果 $\lim _{n\to \infty }a_{n}=a$ ，则 $\lim _{n\to \infty }\frac{a_{1}+a_{2}+\cdots +a_{n}}{n}=a;$

- 如果存在正整数 $p$ ，使得 $\lim _{n\to \infty }(a_{n+p}-a_{n})=\lambda $ ，则 $\lim _{n\to \infty }\frac{a_{n}}{n}=\frac{\lambda }{p}$ 。

三、(15分)设函数 $f(x)$ 在闭区间 $[-1,1]$ 上具有连续的三阶导数，且 $f(-1)=0,f(1)=1,f^{'}(0)=0$ 。求证：在开区间 $(-1,1)$ 内至少存在一点 $x_{0}$ ，使得 $f^{'''}(x_{0})=3$ 。

四、(15分)在平面上,有一条从点 $(a,0)$ 向右的射线,线密度为 $\rho $ 。在点 $(0,h)$ （其中h>0）处有一质量为m的质点。求射线对该质点的引力。

五、(15分)设 $z=z(x,y)$ 是由方程 $F(z+\frac{1}{x},z-\frac{1}{y})=0$ 确定的隐函数，且具有连续的二阶偏导数。求 $x^{2}\frac{\partial z}{\partial x}+y^{2}\frac{\partial z}{\partial y},x^{3}\frac{\partial ^{2}z}{\partial x^{2}}+xy(x+y)\frac{\partial ^{2}z}{\partial x\partial y}+y^{3}\frac{\partial ^{2}z}{\partial y^{2}}$

六、(15分)设函数 $f(x)$ 连续， $a,b,c$ 为常数， $\Sigma $ 是单位球面 $x^{2}+y^{2}+z^{2}=1$ 。记第一型曲面积分 $I=\iint f(ax+by+cz)dS$ 。求证： $I=2\pi \int f(\sqrt{a^{2}+b^{2}+c^{2}}u)du$ 。

参考解答

一、解（1）因为 $\frac{(1+x)^{\frac{2}{x}}-e^{2}(1-\ln (1+x))}{x}=\frac{e^{\frac{2}{x}\ln (1+x)}-e^{2}(1-\ln (1+x))}{x},$ $\lim _{x\to 0}\frac{e^{2}\ln (1+x)}{x}=e^{2}$ ，而

$$ \begin{aligned} \lim_{x\to 0}\frac{e^{\frac{2}{x}\ln (1+x)}-e^{2}}{x}&=e^{2}\lim_{x\to 0}\frac{e^{\frac{2}{x}\ln (1+x)-2}-1}{x}=e^{2}\lim_{x\to 0}\frac{\frac{2}{x}\ln (1+x)-2}{x} \\ &=2e^{2}\lim_{x\to 0}\frac{\ln (1+x)-x}{x^{2}}=2e^{2}\lim_{x\to 0}\frac{\frac{1}{1+x}-1}{2x}=-e^{2}, \\ \lim_{x\to 0}\frac{(1+x)^{\frac{2}{x}}-e^{2}(1-\ln (1+x))}{x}&=0. \end{aligned} $$

所以

- 若 $\theta =0$ ，则 $\lim _{n\to \infty }a_{n}=1$ 。

若 $\theta \ne 0$ ，则当 $n$ 充分大，使得 $2^{n}>|k|$ 时，

$$ \begin{aligned} a_{n}&=\cos \frac{\theta }{2}\cdot \cos \frac{\theta }{2^{2}}\cdot \ldots \cdot \cos \frac{\theta }{2^{n}}=\cos \frac{\theta }{2}\cdot \cos \frac{\theta }{2^{2}}\cdot \ldots \cdot \cos \frac{\theta }{2^{n}}\cdot \sin \frac{\theta }{2^{n}}\cdot \frac{1}{\sin \frac{\theta }{2^{n}}} \\ &=\cos \frac{\theta }{2}\cdot \cos \frac{\theta }{2^{2}}\cdot \ldots \cdot \cos \frac{\theta }{2^{n-1}}\cdot \frac{1}{2}\sin \frac{\theta }{2^{n-1}}\cdot \frac{1}{\sin \frac{\theta }{2^{n}}} \\ &=\cos \frac{\theta }{2}\cdot \cos \frac{\theta }{2^{2}}\cdot \ldots \cdot \cos \frac{\theta }{2^{n-2}}\cdot \frac{1}{2^{2}}\sin \frac{\theta }{2^{n-2}}\cdot \frac{1}{\sin \frac{\theta }{2^{n}}}=\frac{\sin \theta }{2^{n}\sin \frac{\theta }{2^{n}}} \end{aligned} $$

这时，

$$ \lim_{n\to \infty }a_{n}=\lim_{n\to \infty }\frac{\sin \theta }{2^{n}\sin \frac{\theta }{2^{n}}}=\frac{\sin \theta }{\theta }。 $$

$$ (3)设D_{1}=\{(x,y)|0\le x\le \frac{1}{2},0\le y\le 2\},D_{2}={(x,y)|\frac{1}{2}\le x\le 2, $$

$$ 0\le y\le \frac{1}{x}\},D_{3}=\{(x,y)|\frac{1}{2}\le x\le 2,\frac{1}{x}\le y\le 2\}, $$

$$ \begin{array}{l} \iint dxdy=1+\int \frac{dx}{x}=1+2ln2, \iint dxdy=3-2ln2, \\ \iint \sgn (xy-1)dxdy=\iint dxdy-\iint dxdy=2-4ln2. \end{array} $$

- 令 $S(x)=\sum \frac{2n-1}{2^{n}}x^{2n-2}$ , 则其定义区间为 $(-\sqrt{2},\sqrt{2})$ 。 $\forall x\in (-\sqrt{2},\sqrt{2})$ ，有

$$ \int S(t)dt=\sum \int \frac{2n-1}{2^{n}}t^{2n-2}dt=\sum \frac{x^{2n-1}}{2^{n}}=\frac{x}{2}\sum (\frac{x^{2}}{2})^{n-1}=\frac{x}{2-x^{2}}, $$

于是，

$$ S(x)=(\frac{x}{2-x^{2}})^{'}=\frac{2+x^{2}}{(2-x^{2})^{2}},x\in (-\sqrt{2},\sqrt{2}), $$

$$ \sum \frac{2n-1}{2^{2n-1}}=\sum \frac{2n-1}{2^{n}}(\frac{1}{\sqrt{2}})^{2n-2}=S(\frac{1}{\sqrt{2}})=\frac{10}{9}。 $$

二、证明 （1）由 $\lim _{n\to \infty }a_{n}=a,\exists M>0$ 使得 $|a_{n}|\le M$ ，且 $\forall \varepsilon >0,\exists N_{1}\in N,$

当 $n>\dot{N}_{1}$ 时， $|a_{n}-a|<\frac{\varepsilon }{2}$ 。

因为 $\exists N_{2}>N_{1}$ ，当 $n>N_{2}$ 时， $\frac{N_{1}(M+|a|)}{n}<\frac{\varepsilon }{2}$ ，于是

$$ |\frac{a_{1}+a_{2}+\cdots +a_{n}}{n}-a|\le \frac{N_{1}(M+|a|)}{n}\frac{\varepsilon }{2}+\frac{(n-N_{1})}{n}\frac{\varepsilon }{2}<\varepsilon , $$

所以

$$ \lim_{n\to \infty }\frac{a_{1}+a_{2}+\cdots +a_{n}}{n}=a_{\circ } $$

- 对于 $i=0,1,\cdots ,p-1$ ，令 $A_{n}^{(i)}=a_{(n+1)p+i}-a_{np+i}$ ，易知 $\{A_{n}^{(i)}\}$ 为 $\{a_{n+p}-a_{n}\}$ 的子列。

由 $\lim _{n\to \infty }(a_{n+p}-a_{n})=\lambda $ ，知 $\lim _{n\to \infty }A_{n}^{(i)}=\lambda $ ，从而 $\lim _{n\to \infty }\frac{A_{1}^{(i)}+A_{2}^{(i)}+\cdots +A_{n}^{(i)}}{n}=\lambda $ 。

而 $A_{1}^{(i)}+A_{2}^{(i)}+\ldots +A_{n}^{(i)}=a_{(n+1)p+i}-a_{p+i}$ ，所以 $\lim _{n\to \infty }\frac{a_{(n+1)p+i}-a_{p+i}}{n}=\lambda $

由 $\lim _{n\to \infty }\frac{a_{p+i}^{\cdot }}{n}=0$ ，知 $\lim _{n\to \infty }\frac{a_{(n+1)p+i}}{n}=\lambda $ 。

从而 $\lim _{n\to \infty }\frac{a_{(n+1)p+i}}{(n+1)p+i}=\lim _{n\to \infty }\frac{n}{(n+1)p+i}\cdot \frac{a_{(n+1)p+i}}{n}=\frac{\lambda }{p}$

$\forall m\in N,\exists n,p,i\in N(0\le i\le p-1)$ , 使得 $m=np+i$ , 且当 $m\to \infty $ 时, $n\to \infty $ 。所以

$$ \lim_{m\to \infty }\frac{a_{m}}{m}=\frac{\lambda }{p}。 $$

三、证明 由泰勒公式, 得

$f(x)=f(0)+\frac{1}{2!}f^{''}(0)x^{2}+\frac{1}{3!}f^{'''}(\eta )x^{3}, \eta $ 介于0与 $x$ 之间， $x\in [-1,1]$

在上式中分别取 $x=1$ 和 $x=-1$ ，得

$$ 1=f(1)=f(0)+\frac{1}{2!}f^{''}(0)+\frac{1}{3!}f^{'''}(\eta _{1}), 0<\eta _{1}<1, $$

$$ 0=f(-1)=f(0)+\frac{1}{2!}f^{''}(0)-\frac{1}{3!}f^{'''}(\eta _{2}), -1<\eta _{2}<0, $$

式 ① - ②, 得

$$ f^{'''}(\eta _{1})+f^{'''}(\eta _{2})=6_{\circ } $$

由于 $f^{'''}(x)$ 在闭区间 $[-1,1]$ 上连续，因此 $f^{'''}(x)$ 在闭区间 $[\eta _{2},\eta _{1}]$ 上有最大值 $M$ ，最小值 $m$ ，从而

$$ m\le \frac{1}{2}(f^{'''}(\eta _{1})+f^{'''}(\eta _{2}))\le M_{\circ } $$

再由连续函数的介值定理，至少存在一点 $x_{0}\in [\eta _{2},\eta _{1}]\subset (-1,1)$ ，使得

$$ f^{'''}(x_{0})=\frac{1}{2}(f^{'''}(\eta _{1})+f^{'''}(\eta _{2}))=3。 $$

四、解 在 x 轴的 x 处取一小段 dx，其质量是 $\rho dx$ ，到质点的距离为 $\sqrt{h^{2}+x^{2}}$ ，这一小段与质点的引力是 $dF=\frac{Gm\rho dx}{h^{2}+x^{2}}$ （其中 G 为引力常数）。这个引力在水平方向

的分量为 $dF_{x}=\frac{Gm\rho xdx}{(h^{2}+x^{2})^{3/2}}$ ，从而

$$ F_{x}=\int \frac{Gm\rho xdx}{(h^{2}+x^{2})^{3/2}}=\frac{Gm\rho }{2}\int \frac{d(x^{2})}{(h^{2}+x^{2})^{3/2}}=-Gm\rho (h^{2}+x^{2})^{-1/2}|_{a}^{+\infty }=\frac{Gm\rho }{\sqrt{h^{2}+a^{2}}}, $$

而 $dF$ 在竖直方向的分量为 $dF_{y}=\frac{Gm\rho hdx}{(h^{2}+x^{2})^{3/2}}$ ，故

$$ \begin{aligned} F_{y}&=\int \frac{Gm\rho hdx}{(h^{2}+x^{2})^{3/2}}=\int \frac{Gm\rho h^{2}\sec ^{2}tdt}{h^{3}\sec ^{3}t}=\frac{Gm\rho }{h}\int \cos tdt \\ &=\frac{Gm\rho }{h}(1-\sin \arctan \frac{a}{h}) \end{aligned} $$

所求引力矢量为 $F=(F_{x},F_{y})$ 。

五、解 因 $F_{x}=-\frac{1}{x^{2}}F_{1},F_{y}=\frac{1}{y^{2}}F_{2},F_{z}=F_{1}+F_{2}$ ，所以

$$ \frac{\partial z}{\partial x}=\frac{F_{1}}{x^{2}(F_{1}+F_{2})}, \frac{\partial z}{\partial y}=\frac{-F_{2}}{y^{2}(F_{1}+F_{2})}, $$

于是

$$ x^{2}\frac{\partial z}{\partial x}+y^{2}\frac{\partial z}{\partial y}=1, $$

上式两边再对 $x$ 求导，有 $x^{2}\frac{\partial ^{2}z}{\partial x^{2}}+y^{2}\frac{\partial ^{2}z}{\partial y\partial x}=-2x\frac{\partial z}{\partial x},$

①

再对 $y$ 求导：

$$ \dot{x}^{2}\frac{\partial ^{2}z}{\partial x\partial y}+y^{2}\frac{\partial ^{2}z}{\partial x^{2}}=-2y\frac{\partial z}{\partial y}, $$

① \times  x + ② \times  y, 得

$$ x^{3}\frac{\partial ^{2}z}{\partial x^{2}}+xy^{2}\frac{\partial ^{2}z}{\partial y\partial x}+x^{2}y\frac{\partial ^{2}z}{\partial x\partial y}+y^{3}\frac{\partial ^{2}z}{\partial x^{2}}=-2x^{2}\frac{\partial z}{\partial x}-2y^{2}\frac{\partial z}{\partial y}, $$

即

$$ x^{3}\frac{\partial ^{2}z}{\partial x^{2}}+xy(x+y)\frac{\partial ^{2}z}{\partial x\partial y}+y^{3}\frac{\partial ^{2}z}{\partial y^{2}}=-2。 $$

六、解 由 $\Sigma $ 的面积为 $4\pi $ 可知，当 $a,b,c$ 都为零时，等式成立。

当它们不全为零时,原点到平面 $ax+by+cz+d=0$ 的距离是

$$ \frac{|d|}{\sqrt{a^{2}+b^{2}+c^{2}}}。 $$

设平面 $P_{u}:u=\frac{ax+by+cz}{\sqrt{a^{2}+b^{2}+c^{2}}}$ , 其中 $u$ 固定, 则 $|u|$ 是原点到平面 $P_{u}$ 的距离, 从而 $-1\le u\le 1$ 。

两平面 $P_{u}$ 和 $P_{u+du}$ 截单位球 $\Sigma $ 的截下的部分上，被积函数取值为

$$ f(\sqrt{a^{2}+b^{2}+c^{2}}u)_{\circ } $$

这部分摊开可以看成一个细长条。这个细长条的长是 $2\pi \sqrt{1-u^{2}}$ ，宽是 $\frac{du}{\sqrt{1-u^{2}}}$ ，它的面积是 $2\pi du$ ，故得证。

# 第三届全国大学生数学竞赛决赛试题及参考解答 (非数学类,2012)

试题

一、（（每小题6分，共30分。）要求写出重要步骤）计算下列各题。

- $\lim _{x\to 0}\frac{\sin ^{2}x-x^{2}\cos ^{2}x}{x^{2}\sin ^{2}x}$ 。

- $\lim _{x\to +\infty }[(x^{3}+\frac{x}{2}-\tan \frac{1}{x})e^{\frac{1}{x}}-\sqrt{1+x^{6}}]$ 。

- 设函数 $f(x,y)$ 有二阶连续偏导数，满足 $f_{x}^{2}f_{yy}-2f_{x}f_{y}f_{xy}+f_{y}^{2}f_{xx}=0$ ，且 $f_{y}\ne 0,y=y(x,z)$ 是由方程 $z=f(x,y)$ 所确定的函数。求 $\frac{\partial ^{2}y}{\partial x^{2}}$ 。

- 求不定积分 $I=\int (1+x-\frac{1}{x})e^{x+\frac{1}{x}}dx$ 。

- 求曲面 $x^{2}+y^{2}=az$ 和 $z=2a-\sqrt{x^{2}+y^{2}}(a>0)$ 所围立体的表面积。

二、(13 分) 讨论 $\int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}dx$ 的敛散性, 其中 $\alpha $ 是一个实常数。

三、(13分)设 $f(x)$ 在 $(-\infty ,\infty )$ 上无穷次可微，并且满足：存在 $M>0$ ，使得 $|f^{(k)}(x)|\le M,\forall x\in (-\infty ,\infty )(k=1,2,\ldots )$ ，且 $f(\frac{1}{2^{n}})=0(n=1,2,\ldots )$ 。求证：在 $(-\infty ,\infty )$ 上， $f(x)\equiv 0$ 。

四、(16分,第1小题6分,第2小题10分)设D为椭圆形 $\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}\le 1(a>b>0)$ ，面密度为 $\rho $ 的均质薄板；l为通过椭圆焦点 $(-c,0)$ （其中 $c^{2}=a^{2}-b^{2}$ ）垂直于薄板的旋转轴。

- 求薄板 D 绕 l 旋转的转动惯量 J;

- 对于固定的转动惯量, 讨论椭圆薄板的面积是否有最大值和最小值。

五、(12分)设连续可微函数 $z=z(x,y)$ 由方程 $F(xz-y,x-yz)=0$ (其中 $F(u,v)$ 有连续的偏导数) 唯一确定， $L$ 为正向单位圆周。试求： $I=\oint (xz^{2}+2yz) dy-(2xz+yz^{2}) dx$ 。

六、(16 分, 第 1 小题 6 分, 第 2 小题 10 分)

- 求解微分方程 ${\begin{aligned} \frac{dy}{dx}-xy&=xe^{x^{2}}, \\ y(0)&=1. \end{aligned}$

- 如 $y=f(x)$ 为上述方程的解，证明： $\lim _{n\to \infty }\int \frac{n}{n^{2}x^{2}+1}f(x)dx=\frac{\pi }{2}$ .

参考解答

一、解（1）原式 $=\frac{1}{2}\lim _{x\to 0}\frac{(1-cos2x)-x^{2}(1+cos2x)}{x^{4}},$

利用泰勒公式，有

$$ \begin{aligned} (1-cos2x)-x^{2}(1+cos2x)&=1-[1-\frac{(2x)^{2}}{2}+\frac{(2x)^{4}}{4!}+o(x^{4})] \\ &-x^{2}(1+1-\frac{(2x)^{2}}{2}+o(x^{2})) \\ &=2x^{2}-\frac{16}{24}x^{4}-2x^{2}+2x^{4}+o(x^{4}), \end{aligned} $$

所以

原式 $=\frac{1}{2}\lim _{x\to 0}\frac{\frac{4}{3}x^{4}+o(x^{4})}{x^{4}}=\frac{2}{3}$ 。

- 令 $\frac{1}{x}=t$ ，则原式 $=\lim _{t\to 0^{+}}\frac{(2+t^{2}-2t^{3}\tan t)e^{t}-2\sqrt{1+t^{6}}}{2t^{3}}$ ，而

$$ \begin{aligned} &(2+t^{2}-2t^{3}\tan t)e^{t}-2\sqrt{1+t^{6}} \\ &=[2+t^{2}-2t^{3}(t+\frac{t^{3}}{3}+o(t^{3}))](1+t+\frac{t^{2}}{2}+\frac{t^{3}}{6}+o(t^{3})) \\ &-2[1+\frac{t^{6}}{2}+o(t^{6})] \\ &=2+2t+t^{2}+\frac{t^{3}}{3}+t^{2}+t^{3}-2+o(t^{3}) \\ &=2t+2t^{2}+\frac{4t^{3}}{3}+o(t^{3}). \end{aligned} $$

所以 原式 $=+\infty $ 。

注 $(\tan x)^{'}|_{x=0}=\sec ^{2}x|_{x=0}=1;(\tan x)^{''}|_{x=0}=2\sec ^{2}xtanx|_{x=0}=0,$

$$ (\tan x)^{'''}|_{x=0}=4\sec ^{2}xtan^{2}x+2\sec ^{4}x|_{x=0}=2, $$

所以

$$ \tan x=x+\frac{x^{3}}{3}+o(x^{3})。 $$

（3）由于 $y=y(x,z)$ 是由方程 $f(x,y)-z=0$ 所确定的，所以方程两边对 x 求导，得

$$ f_{x}+f_{y}\frac{\partial y}{\partial x}=0, $$

$$ f_{y}\ne 0\Rightarrow \frac{\partial y}{\partial x}=-\frac{f_{x}}{f_{y}}。 $$

① 式两边再对 $x$ 求导，有

$$ f_{xx}+f_{xy}\frac{\partial y}{\partial x}+(f_{yx}+f_{yy}\frac{\partial y}{\partial x})\frac{\partial y}{\partial x}+f_{y}\frac{\partial ^{2}y}{\partial x^{2}}=0, $$

注意到 $f_{xy}=f_{yx}$ ，并将 $\frac{\partial y}{\partial x}=-\frac{f_{x}}{f_{y}}$ 代入，有

$$ f_{xx}-\frac{2f_{x}f_{xy}}{f_{y}}+\frac{f_{yy}f_{x}^{2}}{f_{y}^{2}}+f_{y}\frac{\partial ^{2}y}{\partial x^{2}}=0, $$

于是

$$ \frac{\partial ^{2}y}{\partial x^{2}}=\frac{f_{y}^{2}f_{xx}-2f_{x}f_{y}f_{xy}+f_{x}^{2}f_{yy}}{f_{y}^{3}}。 $$

由 $f_{x}^{2}f_{yy}-2f_{x}f_{y}f_{xy}+f_{y}^{2}f_{xx}=0$ 得 $\frac{\partial ^{2}y}{\partial x^{2}}=0$ 。

- 因 $(1+x-\frac{1}{x})e^{x+\frac{1}{x}}=e^{x+\frac{1}{x}}+(x-\frac{1}{x})e^{x+\frac{1}{x}}=(xe^{x+\frac{1}{x}})^{'}$ 所以 原式 $=xe^{x+\frac{1}{x}}+C$ 。

- 围成立体的曲面 $S=S_{1}+S_{2}$ , 其中 $S_{1}:x^{2}+y^{2}=az;S_{2}:z=2a-\sqrt{x^{2}+y^{2}}$ , 联立 ${\begin{array}{l} x^{2}+y^{2}=az, \\ z=2a-\sqrt{x^{2}+y^{2}}, \end{array}$ 可解得 $z=a,z=4a$ (舍去), 于是, $S$ 在 $xOy$ 面上的投影区域为 $D_{xy}:x^{2}+y^{2}\le a^{2}$ 。所以, 所求曲面面积

$$ \begin{aligned} A&=\iint dS+\iint dS=\iint \sqrt{2}dxdy+\iint \frac{\sqrt{a^{2}+4(x^{2}+y^{2})}}{a}dxdy \\ &=\sqrt{2}\pi a+\frac{1}{a}\int d\theta \int r\sqrt{a^{2}+r^{2}}dr=\sqrt{2}\pi a+\frac{\pi }{4a}\cdot \frac{2}{3}(a^{2}+4r^{2})^{\frac{3}{2}}|_{0}^{a} \\ &=\sqrt{2}\pi a+\frac{\pi a^{2}}{6}[5\sqrt{5}-1]. \end{aligned} $$

二、证明 记 $I_{1}=\int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}dx,I_{2}=\int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}dx$ ，则原式 $=I_{1}+I_{2}$ 。

（1）设 $f(x)=\frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}$ ，因为当 $\alpha \ge 0$ 时， $f(x)$ 在 $[0,1]$ 上连续，所以可积，即收敛；当 $\alpha <0$ 时，由于 $\lim _{x\to 0^{+}}f(x)=0$ ，所以补充定义 $f(0)=0$ ，则 $f(x)$ 在 $[0,1]$ 上连续，所以收敛。于是 $\forall \alpha \in R,I_{1}$ 是收敛的。

- 记 $a_{n}=\int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}dx$ 。当 $\alpha >4$ 时，有

$a_{n}<\int \frac{(n+1)\pi }{\cos ^{2}x+(n\pi )^{\alpha }\sin ^{2}x}dx=\int \frac{(n+1)\pi }{\cos ^{2}x+(n\pi )^{\alpha }\sin ^{2}x}dx$ （因被积函数以 $\pi $ 为周期） $=2(n+1)\pi \int \frac{dx}{\cos ^{2}x+(n\pi )^{\alpha }\sin ^{2}x}=2(n+1)\pi \int \frac{dtanx}{1+(n\pi )^{\alpha }\tan ^{2}x}$ $=\frac{2(n+1)\pi }{\sqrt{(n\pi )^{\alpha }}}\arctan (\sqrt{(n\pi )^{\alpha }}\tan x)|_{0}^{\frac{\pi }{2}-0}=\frac{(n+1)\pi ^{2}}{\sqrt{(n\pi )^{\alpha }}}=O(\frac{1}{n^{\frac{\alpha }{2}-1}});$

当 $0<\alpha \le 4$ 时，有

$$ a_{n}>\int \frac{n\pi }{\cos ^{2}x+(n\pi +1)^{\alpha }\sin ^{2}x}dx=O(\frac{1}{n^{\frac{\alpha }{2}-1}})。 $$

当 $\alpha \le 0$ 时，有 $a_{n}>\int \frac{x}{\cos ^{2}x+\sin ^{2}x}dx=\int xdx$ 不趋于零。

由比较判别法知级数 $\sum \int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}dx$ ，当且仅当 $\alpha >4$ 时收敛，从而反常积分 $\int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}dx$ 也是当 $\alpha >4$ 时收敛。

综上所述，当 $\alpha >4$ 时， $\int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}dx$ 收敛； $\alpha \le 4$ 时， $\int \frac{x}{\cos ^{2}x+x^{\alpha }\sin ^{2}x}dx$ 发散。

三、证明 因 $f(x)$ 在 $(-\infty ,+\infty )$ 上可微，所以连续。令 $n\to +\infty $ ，由 $f(\frac{1}{2^{n}})=0(n=1,2,\cdots )$ 得 $f(0)=0$ 。于是

$$ f(\frac{1}{2})=f(\frac{1}{2^{2}})=\ldots =f(\frac{1}{2^{n}})=f(\frac{1}{2^{n+1}})=\ldots =f(0)=0, $$

由罗尔定理知，存在 $\xi _{1}^{(1)}\in (\frac{1}{2^{2}},\frac{1}{2})$ ，使得 $f^{'}(\xi _{1}^{(1)})=0$ 。类似地，存在 $\xi _{1}^{(n)}\in (\frac{1}{2^{n+1}},\frac{1}{2^{n}})(n=1,2,\cdots )$ ，使得 $f^{'}(\xi _{1}^{(n)})=0(n=1,2,\cdots )$ ，显然 $\lim _{n\to \infty }\xi _{1}^{(n)}=0$ 。

现假定存在 $\{\xi _{k}^{(n)}\}$ ，使得

$$ f^{(k)}(\xi _{k}^{(n)})=0(n=1,2,\ldots ) 且 \lim_{n\to \infty }\xi _{k}^{(n)}=0, $$

则由罗尔定理知，存在 $\xi _{k+1}^{(n)}\in (\xi _{k}^{(n+1)},\xi _{k}^{(n)})$ ，使得

$$ f^{(k+1)}(\xi _{k+1}^{(n)})=0(n=1,2,\ldots ), \lim_{n\to \infty }\xi _{k+1}^{(n)}=0。 $$

结合 $f(x)$ 在 $(-\infty ,+\infty )$ 上无穷可微，可得 $f^{(n)}(0)=0(n=1,2,\cdots )$ 。于是， $\forall x\in (-\infty ,+\infty )$ 以及 $n=1,2,\cdots $ ，函数 $f(x)$ 的 n 阶泰勒展开式为

$$ \begin{aligned} f(x)&=f(0)+f^{'}(0)x+\frac{1}{2!}f^{''}(0)x^{2}+\ldots +\frac{1}{n!}f^{(n)}(0)x^{n}+\frac{1}{(n+1)!}f^{(n+1)}(\xi )x^{n+1} \\ &=\frac{1}{(n+1)!}f^{(n+1)}(\xi )x^{n+1}, \end{aligned} $$

又 $|f^{(n+1)}(\xi )|\le M$ ，故 $|f(x)|\le \frac{M|x|^{n+1}}{(n+1)!}$ ，令 $n\to +\infty $ 得 $f(x)=0$ 。证毕。

四、解 (1) $J=\iint (x+c)^{2}\rho dxdy=\rho \iint x^{2}dxdy+\rho \pi abc^{2}$ （利用对称性）。

令 ${\begin{array}{l} x=arcos\theta , \\ y=brsin\theta , \end{array}$ 则

$$ J=\rho \int d\theta \int (arcos\theta )^{2}abrdr+\rho \pi abc^{2}=\rho a^{3}b\int \cos ^{2}\theta d\theta \int r^{3}dr+\rho \pi abc^{2} $$

$$ =\frac{\rho a^{3}b}{4}\int \cos ^{2}\theta d\theta +\rho \pi abc^{2}=\rho ab\pi (\frac{1}{4}a^{2}+c^{2})=\rho \pi (\frac{5}{4}a^{3}b-ab^{3})。 $$

- 椭圆 $\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}=1$ 的面积为 $\pi ab$ ，对固定的转动惯量，有 $\frac{5}{4}a^{3}b-ab^{3}=k$ 。构造函数

$$ L=ab+\lambda (\frac{5}{4}a^{3}b-ab^{3}-k), $$

令 ${\begin{array}{l} L_{a}=b+\lambda (\frac{15}{4}a^{2}b-b^{3})=0, \\ L_{b}=a+\lambda (\frac{5}{4}a^{3}-3ab^{2})=0, \end{array}$ 化简，得 ${\begin{array}{l} \lambda (\frac{15}{4}a^{2}-b^{2})=-1, \\ \lambda (\frac{5}{4}a^{2}-3b^{2})=-1, \end{array}$

于是， $\frac{15}{4}a^{2}-b^{2}=\frac{5}{4}a^{2}-3b^{2}$ ，即 $\frac{5}{2}a^{2}+2b^{2}=0$ ，由此可得 $a=b=0$ ，而条件是 $a>b>0$ ，所以，对于固定的转动惯量，椭圆薄板的面积不存在最大值与最小值。

五、解 利用格林公式,有

因

$$ \begin{aligned} I=\iint [2z^{2}+2(xz+y)z_{x}+2(yz+x)z_{y}]dxdy&(D:x^{2}+y^{2}\le 1) \\ F_{x}=zF_{1}+F_{2}, F_{y}=-F_{1}-zF_{2}, F_{z}=xF_{1}-yF_{2}, \\ z_{x}=-\frac{zF_{1}+F_{2}}{xF_{1}-yF_{2}}, z_{y}=-\frac{-F_{1}-zF_{2}}{xF_{1}-yF_{2}}. \end{aligned} $$

所以

从而

$$ \begin{aligned} 2(xz+y)z_{x}+2(yz+x)z_{y}&=-2(xz+y)\frac{zF_{1}+F_{2}}{xF_{1}-yF_{2}}-2(yz+x)\frac{-F_{1}-zF_{2}}{xF_{1}-yF_{2}} \\ &=-2z^{2}+2, \end{aligned} $$

于是

$$ \oint (xz^{2}+2yz)dy-(2xz+yz^{2})dx=2\iint dxdy=2\pi 。 $$

六、(1) 解 由一阶微分方程的通解公式, 得

$$ \begin{aligned} y&=e^{\int xdx}(\int xe^{x^{2}}e^{-\int xdx}dx+C)=e^{\frac{x^{2}}{2}}(\int xe^{x^{2}}e^{-\frac{x^{2}}{2}}+C) \\ &=e^{\frac{x^{2}}{2}}(\int xe^{\frac{x^{2}}{2}}+C)=e^{x^{2}}+Ce^{\frac{x^{2}}{2}}. \end{aligned} $$

由初始条件 $y(0)=1$ ，可推得 C=0。故所求特解为 $y=e^{x^{2}}$ 。

- 证明 因 $y(0)=1$ ，所以

$$ \int \frac{n}{n^{2}x^{2}+1}f(x)dx=\int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx+\int \frac{n}{n^{2}x^{2}+1}dx, $$

因.

$$ \int \frac{n}{n^{2}x^{2}+1}dx=\int \frac{d(nx)}{n^{2}x^{2}+1}=\arctan (nx)|_{0}^{1}=\arctan n, $$

所以

$$ \lim_{n\to \infty }\int \frac{n}{n^{2}x^{2}+1}dx=\frac{\pi }{2}。 $$

$$ \begin{aligned} \int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx&=\int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx \\ &+\int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx, \end{aligned} $$

因 $f(x)$ 在 $x=0$ 处连续，所以， $\forall \varepsilon >0$ ，当 $\delta >0$ 充分小时，在 $[0,\delta ]$ 上 $|f(x)-f(0)|<\frac{\varepsilon }{\pi }$ ，从而

$$ \begin{aligned} |\int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx|&\le \int \frac{n}{n^{2}x^{2}+1}|f(x)-f(0)|dx \\ &\le \frac{\varepsilon }{\pi }\int \frac{n}{n^{2}x^{2}+1}dx=\frac{\varepsilon }{\pi }\arctan n\delta \le \frac{\varepsilon }{\pi }\cdot \frac{\pi }{2}=\frac{\varepsilon }{2}, \end{aligned} $$

对于固定的 $\delta $ ，有

$$ |\int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx|\le \frac{1}{n}\int \frac{1}{x^{2}}[f(x)-f(0)]dx=\frac{1}{n}M_{0}。 $$

于是，当 $n>\frac{2M_{0}}{\varepsilon }$ 时， $|\int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx|<\frac{\varepsilon }{2}$ ，所以

$$ |\int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx|\le \frac{\varepsilon }{2}+\frac{\varepsilon }{2}=\varepsilon , $$

即

$$ \lim_{n\to \infty }\int \frac{n}{n^{2}x^{2}+1}[f(x)-f(0)]dx=0, $$

因此

![](wj_v2/rId95.jpg)

$$ \lim_{n\to \infty }\int \frac{n}{n^{2}x^{2}+1}f(x)dx=\frac{\pi }{2}。 $$

# 第四届全国大学生数学竞赛预赛试题及参考解答 (非数学类,2012)

试题

一、（共5小题，每小题6分，共30分，要求写出重要步骤）解答下列各题。

- 求极限 $\lim _{n\to \infty }(n!)^{\frac{1}{n^{2}}}$ 。

- 求通过直线 $L:{\begin{array}{l} 2x+y-3z+2=0, \\ 5x+5y-4z+3=0 \end{array}$ 的两个相互垂直的平面 $\pi _{1}$ 和 $\pi _{2}$ , 使其中一个平面过点 $(4,-3,1)$ 。

- 已知函数 $z=u(x,y)e^{ax+by}$ , 且 $\frac{\partial ^{2}u}{\partial x\partial y}=0$ , 确定常数 $a$ 和 $b$ , 使函数 $z=z(x,y)$ 满足方程 $\frac{\partial ^{2}z}{\partial x\partial y}-\frac{\partial z}{\partial x}-\frac{\partial z}{\partial y}+z=0$ 。

- 设函数 $u=u(x)$ 连续可微, $u(2)=1$ , 且 $\int (x+2y)u dx+(x+u^{3})u dy$ 在右半平面上与路径无关, 求 $u(x)$ 。

- 求极限 $\lim _{x\to +\infty }\sqrt[3]{x}\int \frac{\sin t}{\sqrt{t+\cos t}}dt$ 。

二、(10 分) 计算 $\int e^{-2x}|\sin x| dx$ 。

三、(10 分) 求方程 $x^{2}\sin \frac{1}{x}=2x-501$ 的近似解 (精确到 0.001)。

四、(12分)设函数 $y=f(x)$ 二阶可导，且 $f^{''}(x)>0,f(0)=0,f^{'}(0)=0$ ，求 $\lim _{x\to 0}\frac{x^{3}f(u)}{f(x)\sin ^{3}u}$ ，其中 $u$ 是曲线 $y=f(x)$ 上点 $P(x,f(x))$ 处的切线在 $x$ 轴上的截距。

五、(12 分) 求最小实数 $C$ ，使得满足 $\int |f(x)| dx=1$ 的连续函数 $f(x)$ 都有 $\int f(\sqrt{x}) dx\le C$ 。

六、(12分)设 $f(x)$ 为连续函数， $t>0$ 。区域 $\Omega $ 是由抛物面 $z=x^{2}+y^{2}$ 和球面 $x^{2}+y^{2}+z^{2}=t^{2}(t>0)$ 所围起来的部分。定义三重积分 $F(t)=\iiint f(x^{2}+y^{2}+z^{2}) dv$ 。求 $F(t)$ 的导数 $F^{'}(t)$ 。

七、(14 分) 设 $\sum a_{n}$ 与 $\sum b_{n}$ 为正项级数，

- 若 $\lim _{n\to \infty }(\frac{a_{n}}{a_{n+1}b_{n}}-\frac{1}{b_{n+1}})>0$ ，则 $\sum a_{n}$ 收敛；

- 若 $\lim _{n\to \infty }(\frac{a_{n}}{a_{n+1}b_{n}}-\frac{1}{b_{n+1}})<0$ ，且 $\sum b_{n}$ 发散，则 $\sum a_{n}$ 发散。

参考解答

一、解（1）因为 $(n!)^\{\backslash frac\{1\}\{n^2\}\} = \backslash mathrm\{e\}^\{n^\{\backslash frac\{1\}\{2\}\backslash ln (n!)\}$ ，而

$$ \frac{1}{n^{2}}\ln (n!)\le \frac{1}{n}(\frac{ln1}{1}+\frac{ln2}{2}+\ldots +\frac{\ln n}{n}), 且\lim_{n\to \infty }\frac{\ln n}{n}=0, $$

所以

$$ \lim_{n\to \infty }\frac{1}{n}(\frac{ln1}{1}+\frac{ln2}{2}+\ldots +\frac{\ln n}{n})=0, $$

即

$$ \lim_{n\to \infty }\frac{1}{n^{2}}\ln (n!)=0, 故 \lim_{n\to \infty }(n!)^{\frac{1}{n^{2}}}=1. $$

- 过直线 L 的平面束为

$$ \lambda (2x+y-3z+2)+\mu (5x+5y-4z+3)=0, $$

即

$$ (2\lambda +5\mu )x+(\lambda +5\mu )y-(3\lambda +4\mu )z+(2\lambda +3\mu )=0, $$

若平面 $\pi _{1}$ 过点(4，-3,1)，代入得 $\lambda +\mu =0$ ，即 $\mu =-\lambda $ ，从而 $\pi _{1}$ 的方程为

$$ 3x+4y-z+1=0, $$

若平面束中的平面 $\pi _{2}$ 与 $\pi _{1}$ 垂直，则

$$ 3\cdot (2\lambda +5\mu )+4\cdot (\lambda +5\mu )+1\cdot (3\lambda +4\mu )=0, $$

解得 $\lambda =-3\mu $ ，从而平面 $\pi _{2}$ 的方程为 $x-2y-5z+3=0$ 。

$$ \frac{\partial z}{\partial x}=e^{ax+by}[\frac{\partial u}{\partial x}+au(x+y)], \frac{\partial z}{\partial y}=e^{ax+by}[\frac{\partial u}{\partial y}+bu(x+y)], $$

$$ \frac{\partial ^{2}z}{\partial x\partial y}=e^{ax+by}[b\frac{\partial u}{\partial x}+a\frac{\partial u}{\partial y}+abu(x,y)]_{\circ } $$

$$ \frac{\partial ^{2}z}{\partial x\partial y}-\frac{\partial z}{\partial x}-\frac{\partial z}{\partial y}+z=e^{ax+by}[(b-1)\frac{\partial u}{\partial x}+(a-1)\frac{\partial u}{\partial y}+(ab-a-b+1)u(x,y)], $$

若使 $\frac{\partial ^{2}z}{\partial x\partial y}-\frac{\partial z}{\partial x}-\frac{\partial z}{\partial y}+z=0$ ，只有

$$ (b-1)\frac{\partial u}{\partial x}+(a-1)\frac{\partial u}{\partial y}+(ab-a-b+1)u(x,y)=0, 即 a=b=1_{\circ } $$

- 由 $\frac{\partial }{\partial x}(u[x+u^{3}])=\frac{\partial }{\partial y}((x+2y)u)$ , 得 $(x+4u^{3})u^{'}=u$ , 即 $\frac{dx}{du}-\frac{1}{u}x=4u^{2}$ 。

方程通解为

$$ x=e^{\ln u}(\int 4u^{2}e^{-\ln u}du+C)=u(\int 4udu+C)=u(2u^{2}+C)。 $$

由 $u(2)=1$ 得 $C=0$ ，故 $u=(\frac{x}{2})^{1/3}$

- 因为当 $x>1$ 时，

$$ |\sqrt[3]{x}\int \frac{\sin t}{\sqrt{t+\cos t}}dt|\le \sqrt[3]{x}\int \frac{dt}{\sqrt{t-1}}\le 2\sqrt[3]{x}(\sqrt{x}-\sqrt{x-1}) $$

$$ =2\frac{\sqrt[3]{x}}{\sqrt{x}+\sqrt{x-1}}\to 0(x\to \infty ), $$

所以

$$ \lim_{x\to \infty }\sqrt[3]{x}\int \frac{\sin t}{\sqrt{t+\cos t}}dt=0。 $$

二、解 由于

$$ \int e^{-2x}|\sin x|dx=\sum \int e^{-2x}|\sin x|dx=\sum \int (-1)^{k-1}e^{-2x}\sin xdx, $$

应用分部积分法,有

$$ \int (-1)^{k-1}e^{-2x}\sin xdx=\frac{1}{5}e^{-2k\pi }(1+e^{2\pi }), $$

所以

$$ \int e^{-2x}|\sin x|dx=\frac{1}{5}(1+e^{2\pi })\sum e^{-2k\pi }=\frac{1}{5}(1+e^{2\pi })\frac{e^{-2\pi }-e^{-2(n+1)\pi }}{1-e^{-2\pi }}。 $$

当 $n\pi \le x<(n+1)\pi $ 时

$$ \int e^{-2x}|\sin x|dx\le \int e^{-2x}|\sin x|dx<\int e^{-2x}|\sin x|dx, $$

令 $n\to \infty $ ，由夹挤法则，得

$$ \int e^{-2x}|\sin x|dx=\lim_{x\to \infty }\int e^{-2x}|\sin x|dx=\frac{1}{5}\frac{e^{2\pi }+1}{e^{2\pi }-1}. $$

注 如果最后不用夹挤法则，而用 $\int e^{-2x}|\sin x|dx=\lim _{n\to \infty }\int e^{-2x}|\sin x|dx=$ $\frac{1}{5}\frac{e^{2\pi }+1}{e^{2\pi }-1}$ ，需先说明 $\int e^{-2x}|\sin x|dx$ 收敛。

三、解 由泰勒公式 $\sin t=t-\frac{\sin (\theta t)}{2}t^{2}(0<\theta <1)$ ，令 $t=\frac{1}{x}$ ，得 $\sin \frac{1}{x}=\frac{1}{x}-\frac{\sin (\frac{\theta }{x})}{2x^{2}}$ ，代入原方程得

$$ x-\frac{1}{2}\sin (\frac{\theta }{x})=2x-501, 即 x=501-\frac{1}{2}\sin (\frac{\theta }{x}), $$

由此知 $x>500,0<\frac{\theta }{x}<\frac{1}{500}$ ,

$$ |x-501|=\frac{1}{2}|\sin (\frac{\theta }{x})|\le \frac{1}{2}\frac{\theta }{x}<\frac{1}{1000}=0.001, $$

所以， $x=501$ 即为满足题设条件的解。

四、解 曲线 $y=f(x)$ 在点 $P(x,f(x))$ 处的切线方程为

$$ Y-f(x)=f^{'}(x)(X-x), $$

令 $Y=0$ ，则有 $X=x-\frac{f(x)}{f^{'}(x)}$ ，由此 $u=x-\frac{f(x)}{f^{'}(x)}$ ，且有

$$ \lim_{x\to 0}u=\lim_{x\to 0}(x-\frac{f(x)}{f^{'}(x)})=-\lim_{x\to 0}\frac{\frac{f(x)-f(0)}{x}}{\frac{f^{'}(x)-f^{'}(0)}{x}}=\frac{f^{'}(0)}{f^{''}(0)}=0, $$

由 $f(x)$ 在 $x=0$ 处的二阶泰勒公式

$$ f(x)=f(0)+f^{'}(0)x+\frac{f^{''}(0)}{2}x^{2}+o(x^{2})=\frac{f^{''}(0)}{2}x^{2}+o(x^{2}), $$

得

$$ \begin{aligned} \lim_{x\to 0}\frac{u}{x}&=1-\lim_{x\to 0}\frac{f(x)}{xf^{'}(x)}=1-\lim_{x\to 0}\frac{\frac{f^{''}(0)}{2}x^{2}+o(x^{2})}{xf^{'}(x)} \\ &=1-\frac{1}{2}\lim_{x\to 0}\frac{f^{''}(0)+o(1)}{\underline{f^{'}(x)-f^{'}(0)}}=1-\frac{1}{2}\frac{f^{''}(0)}{f^{''}(0)}=\frac{1}{2}. \end{aligned} $$

所以

$$ \lim_{x\to 0}\frac{x^{3}f(u)}{f(x)\sin ^{3}u}=\lim_{x\to 0}\frac{x^{3}(\frac{f^{''}(0)}{2}u^{2}+o(u^{2}))}{u^{3}(\frac{f^{''}(0)}{2}x^{2}+o(x^{2}))}=\lim_{x\to 0}\frac{x}{u}=2。 $$

五、解 由于 $\int |f(\sqrt{x})|dx=\int |f(t)|2tdt\le 2\int |f(t)|dt=2,$

取 $f_{n}(x)=(n+1)x^{n}$ ，则 $\int |f_{n}(x)|dx=\int f_{n}(x)dx=1,$

而 $\int f_{n}(\sqrt{x})dx=2\int tf_{n}(t)dt=2\frac{n+1}{n+2}=2(1-\frac{1}{n+2})\to 2(n\to \infty ),$

$$ 小 $$

$$ C=2 $$

六、解方法一 记 $g=g(t)=\frac{\sqrt{1+4t^{2}}-1}{2}$ ，则 $\Omega $ 在 $xOy$ 平面上的投影为 $x^{2}+y^{2}\le g$ 。

在曲线 $S:{\begin{array}{l} x^{2}+y^{2}=z, \\ x^{2}+y^{2}+z^{2}=t^{2} \end{array}$ 上任取一点 $(x,y,z)$ ，则原点到该点的射线和 $z$ 轴的夹角为 $\theta _{t}=\arccos \frac{z}{t}=\arccos \frac{g}{t}$ 。取 $\Delta t>0$ ，则 $\theta _{t}>\theta _{t+\Delta t}$ 。对于固定的 $t>0$ ，考虑积分差 $F(t+\Delta t)-F(t)$ ，这是一个在厚度为 $\Delta t$ 的球壳上的积分。原点到球壳边缘上的点的射线和 $z$ 轴夹角在 $\theta _{t+\Delta t}$ 和 $\theta _{t}$ 之间。我们使用球坐标变换来做这个积分，由积分的连续性可知，存在 $\alpha =\alpha (\Delta t),\theta _{t+\Delta t}\le \alpha \le \theta _{t}$ ，使得

$$ F(t+\Delta t)-F(t)=\int d\varphi \int d\theta \int f(r^{2})r^{2}\sin \theta dr, $$

这样就有 $F(t+\Delta t)-F(t)=2\pi (1-\cos \alpha )\int f(r^{2})r^{2}dr$ 。而当 $\Delta t\to 0^{+}$ 时，

$$ \cos \alpha \to \cos \theta _{t}=\frac{g(t)}{t}, \frac{1}{\Delta t}\int f(r^{2})r^{2}dr\to t^{2}f(t^{2}). $$

故 $F(t)$ 的右导数为

$$ 2\pi (1-\frac{g(t)}{t})t^{2}f(t^{2})=\pi (2t+1-\sqrt{1+4t^{2}})tf(t^{2})。 $$

当 $\Delta t<0$ ，考虑 $F(t)-F(t+\Delta t)$ ，可以得到同样的左导数。因此

$$ F^{'}(t)=\pi (2t+1-\sqrt{1+4t^{2}})tf(t^{2})。 $$

方法二 令 ${\begin{array}{l} x=rcos\theta , \\ y=rsin\theta , \\ z=z, \end{array}$ 则 $\Omega :{\begin{array}{l} 0\le \theta \le 2\pi , \\ 0\le r\le a, \\ r^{2}\le z\le \sqrt{t^{2}-r^{2}}, \end{array}$ 其中 $a$ 满足 $a^{2}+a^{4}=t^{2}$ ,

$a=\frac{\sqrt{1+4t^{2}}-1}{2}$ , 故有

$$ F(t)=\int d\theta \int rdr\int f(r^{2}+z^{2})dz=2\pi \int r(\int f(r^{2}+z^{2})dz)dr $$

从而有

$$ F^{'}(t)=2\pi (a\int f(a^{2}+z^{2})dz\frac{da}{dt}+\int rf(r^{2}+t^{2}-r^{2})\frac{t}{\sqrt{t^{2}-r^{2}}}dr) $$

注意到 $\sqrt{t^{2}-a^{2}}=a^{2}$ ，第一个积分为0，得到

$$ F^{'}(t)=2\pi f(t^{2})t\int r\frac{1}{\sqrt{t^{2}-r^{2}}}dr=-\pi tf(t^{2})\int \frac{d(t^{2}-r^{2})}{\sqrt{t^{2}-r^{2}}}, $$

所以

$$ F^{'}(t)=2\pi tf(t^{2})(t-a^{2})=\pi tf(t^{2})(2t+1-\sqrt{1+4t^{2}})。 $$

七、证明 （1）设 $\lim _{n\to \infty }(\frac{a_{n}}{a_{n+1}b_{n}}-\frac{1}{b_{n+1}})=2\delta >\delta >0$ ，则存在 $N\in N$ ，对于任意的 $n\ge N$ ，有

$$ \frac{a_{n}}{a_{n+1}}\frac{1}{b_{n}}-\frac{1}{b_{n+1}}>\delta , \frac{a_{n}}{b_{n}}-\frac{a_{n+1}}{b_{n+1}}>\delta a_{n+1}, a_{n+1}<\frac{1}{\delta }(\frac{a_{n}}{b_{n}}-\frac{a_{n+1}}{b_{n+1}}), $$

$$ \sum a_{n+1}\le \frac{1}{\delta }\sum (\frac{a_{n}}{b_{n}}-\frac{a_{n+1}}{b_{n+1}})\le \frac{1}{\delta }(\frac{a_{N}}{b_{N}}-\frac{a_{m+1}}{b_{m+1}})\le \frac{1}{\delta }\frac{a_{N}}{b_{N}}, $$

因而 $\sum a_{n}$ 的部分和有上界, 从而 $\sum a_{n}$ 收敛。

- 若 $\lim _{n\to \infty }(\frac{a_{n}}{a_{n+1}}\frac{1}{b_{n}}-\frac{1}{b_{n+1}})<\delta <0$ ，则存在 $N\in N$ ，对于任意的 $n\ge N$ ，有

$$ \frac{a_{n}}{a_{n+1}}<\frac{b_{n}}{b_{n+1}}, $$

$$ a_{n+1}>\frac{b_{n+1}}{b_{n}}a_{n}>\ldots >\frac{b_{n+1}}{b_{n}}\frac{b_{n}}{b_{n-1}}\ldots \frac{b_{N+1}}{b_{N}}a_{N}=\frac{a_{N}}{b_{N}}b_{n+1}, $$

于是由 $\sum b_{n}$ 发散, 得到 $\sum a_{n}$ 发散。

# 第四届全国大学生数学竞赛决赛试题及参考解答 (非数学类,2013)

试题

一、(25 分) 简答下列各题。

- 计算 $\lim _{x\to 0^{+}}[\ln (xlna)\cdot \ln (\frac{\ln ax}{\ln \frac{x}{a}})](a>1)$ 。

- 设 $f(u,v)$ 具有连续偏导数，且满足 $f_{u}(u,v)+f_{v}(u,v)=uv$ ，求 $y(x)=e^{-2x}f(x,x)$ 所满足的一阶微分方程，并求其通解。

- 求在 $[0,+\infty )$ 上的可微函数 $f(x)$ , 使 $f(x)=e^{-u(x)}$ , 其中 $u=\int f(t) dt$ 。

- 计算不定积分 $\int xarctanxln(1+x^{2})dx$ 。

- 过直线 ${\begin{array}{l} 10x+2y-2z=27, \\ x+y-z=0 \end{array}$ 作曲面 $3x^{2}+y^{2}-z^{2}=27$ 的切平面，求此切平面的方程。

二、(15分)设曲面 $\Sigma :z^{2}=x^{2}+y^{2},1\le z\le 2$ ，其面密度内常数 $\rho $ 。求在原点处的质量为1的质点和 $\Sigma $ 之间的引力（记引力常数为 $G$ ）。

三、(15分) 设 $f(x)$ 在 $[1,+\infty )$ 上连续可导， $f^{'}(x)=\frac{1}{1+f^{2}(x)}\cdot [\sqrt{\frac{1}{x}}-\sqrt{\ln (1+\frac{1}{x})}]$ ，证明： $\lim _{x\to +\infty }f(x)$ 存在。

四、(15 分) 设函数 $f(x)$ 在 $[-2,2]$ 上二阶可导，且 $|f(x)|<1$ ，又 $f^{2}(0)+[f^{'}(0)]^{2}=4$ 。试证在 $(-2,2)$ 内至少存在一点 $\xi $ ，使得 $f(\xi )+f^{''}(\xi )=0$ 。

五、(15 分) 求二重积分 $I=\iint |x^{2}+y^{2}-x-y| dx dy$ 。

六、(15 分) 若对于任何收敛于零的序列 $\{x_{n}\}$ , 级数 $\sum a_{n}x_{n}$ 都是收敛的, 试证明级数 $\sum |a_{n}|$ 收敛。

参考解答

$$ \begin{aligned} 一、解&(1)\lim_{x\to 0^{+}}[\ln (xlna)\cdot \ln (\frac{\ln ax}{\ln \frac{x}{a}})]=\lim_{x\to 0^{+}}\ln (1+\frac{2\ln a}{\ln x-\ln a})^{\frac{\ln x-\ln a}{2\ln a}2\ln a\frac{\ln x+\ln (\ln a)}{\ln x-\ln a}} \\ &=\lim_{x\to 0^{+}}\ln e^{\ln a^{2}}=2\ln a. \end{aligned} $$

$$ y^{'}=-2e^{-2x}f(x,x)+e^{-2x}f_{u}(x,x)+e^{-2x}f_{v}(x,x)=-2y+x^{2}e^{-2x}, $$

因此，所求的一阶微分方程为

$$ y^{'}+2y=x^{2}e^{-2x}, $$

解得 $y=e^{-\int 2dx}(\int x^{2}e^{-2x}e^{\int 2dx}dx+C)=(\frac{x^{3}}{3}+C)e^{-2x}$ （ $C$ 为任意常数）。

- 由题意

$$ e^{-\int f(t)dt}=f(x), $$

即有

$$ \int f(t)dt=-\ln f(x), $$

两边求导可得

$$ f^{'}(x)=-f^{2}(x), 且 f(0)=e^{0}=1, $$

由此可求得

$$ f(x)=\frac{1}{x+1}。 $$

- 由于

$$ \int xln(1+x^{2})dx=\frac{1}{2}\int \ln (1+x^{2})d(1+x^{2})=\frac{1}{2}(1+x^{2})\ln (1+x^{2})-\frac{1}{2}x^{2}+C, $$

$$ \begin{aligned} 所以原式&=\int \arctan xd[\frac{1}{2}(1+x^{2})\ln (1+x^{2})-\frac{1}{2}x^{2}] \\ &=\frac{1}{2}[(1+x^{2})\ln (1+x^{2})-x^{2}]\arctan x-\frac{1}{2}\int [\ln (1+x^{2})-\frac{x^{2}}{1+x^{2}}]dx \\ &=\frac{1}{2}\arctan x[(1+x^{2})\ln (1+x^{2})-x^{2}-3]-\frac{x}{2}\ln (1+x^{2})+\frac{3}{2}x+C_{\circ } \end{aligned} $$

- 设 $F(x,y,z)=3x^{2}+y^{2}-z^{2}-27$ ，则曲面法矢量为

$$ n_{1}=\{F_{x},F_{y},F_{z}\}=2\{3x,y,-z\}, $$

过直线 ${\begin{array}{l} 10x+2y-2z=27, \\ x+y-z=0 \end{array}$ 的平面束方程为

即

$$ \begin{array}{l} 10x+2y-2z-27+\lambda (x+y-z)=0, \\ (10+\lambda )x+(2+\lambda )y-(2+\lambda )z-27=0, \end{array} $$

其法矢量为

$$ n_{2}=\{10+\lambda ,2+\lambda ,-(2+\lambda )\}, $$

设所求切点为 $P_{0}(x_{0},y_{0},z_{0})$ ，则

$$ {\begin{array}{l} \frac{10+\lambda }{3x_{0}}=\frac{2+\lambda }{y_{0}}=\frac{2+\lambda }{z_{0}}, \\ 3x_{0}^{2}+y_{0}^{2}-z_{0}^{2}=27, \\ (10+\lambda )x_{0}+(2+\lambda )y_{0}-(2+\lambda )z_{0}-27=0, \end{array} $$

解得 $x_{0}=3,y_{0}=1,z_{0}=1,\lambda =-1$ ，或 $x_{0}=-3,y_{0}=-17,z_{0}=-17,\lambda =-19$ ，所求切平面方程为

$$ 9x+y-z-27=0 或 9x+17y-17z+27=0. $$

二、解 设引力 $F=(F_{x},F_{y},F_{z})$ 。由对称性知 $F_{x}=0,F_{y}=0$ 。记 r =$\sqrt{x^{2}+y^{2}+z^{2}}$ , 从原点出发过点 $(x,y,z)$ 的射线与 $z$ 轴的夹角为 $\theta $ , 则有 $\cos \theta =\frac{z}{r}$ 。质点和面积微元 $dS$ 之间的引力为 $dF=G\frac{\rho dS}{r^{2}}$ , 而 $dF_{z}=G\frac{\rho dS}{r^{2}}\cos \theta =G\rho \frac{z}{r^{3}}dS$ , 从而

$$ F_{z}=\int G\rho \frac{z}{r^{3}}dS_{\circ } $$

在 $z$ 轴上的区间 $[1,2]$ 上取小区间 $[z,z+dz]$ ，相应于该小区间有

$$ dS=2\pi z\sqrt{2}dz=2\sqrt{2}\pi zdz_{\circ } $$

而 $r=\sqrt{2z^{2}}=\sqrt{2z}$ ，应有

$$ F_{z}=\int G\rho \frac{2\sqrt{2}\pi z^{2}}{2\sqrt{2}z^{3}}dz=G\rho \pi \int \frac{1}{z}dz=G\rho \pi ln2。 $$

三、证明 当 $t>0$ 时，对函数 $\ln (1+x)$ 在区间 $[0,t]$ 上用拉格朗日中值定理，有

$$ \ln (1+t)=\frac{t}{1+\xi }, 0<\xi <t_{\circ } $$

由此得

$$ \frac{t}{1+t}<\ln (1+t)<t, $$

取 $t=\frac{1}{x}$ ，有

$$ \frac{1}{1+x}<\ln (1+\frac{1}{x})<\frac{1}{x}, $$

所以，当 $x\ge 1$ 时，有 $f^{'}(x)>0$ ，即 $f(x)$ 在 $[1,+\infty )$ 上单调增加。又

$$ \begin{aligned} f^{'}(x)&\le \sqrt{\frac{1}{x}}-\sqrt{\ln (1+\frac{1}{x})}\le \sqrt{\frac{1}{x}}-\sqrt{\frac{1}{x+1}}=\frac{\sqrt{x+1}-\sqrt{x}}{\sqrt{x}\sqrt{x+1}} \\ &=\frac{1}{\sqrt{x(x+1)}(\sqrt{x+1}+\sqrt{x})}\le \frac{1}{2\sqrt{x^{3}}}, \end{aligned} $$

故

$\int f^{'}(t)dt\le \int \frac{1}{2\sqrt{t^{3}}}dt, $ 从而 $f(x)-f(1)\le 1-\frac{1}{\sqrt{x}}\le 1,$

即 $f(x)\le f(1)+1,f(x)$ 有上界。

由于 $f(x)$ 在 $[1,+\infty )$ 上单调增加且有上界，所以 $\lim _{x\to +\infty }f(x)$ 存在。

四、证明 在 $[-2,0]$ 与 $[0,2]$ 上分别对 $f(x)$ 应用拉格朗日中值定理，可知存在 $\xi _{1}\in (-2,0),\xi _{2}\in (0,2)$ ，使得

$$ f^{'}(\xi _{1})=\frac{f(0)-f(-2)}{2}, f^{'}(\xi _{2})=\frac{f(2)-f(0)}{2}. $$

由于 $|f(x)|<1$ ，所以 $|f^{'}(\xi _{1})|\le 1,|f^{'}(\xi _{2})|\le 1$ 。

设 $F(x)=f^{2}(x)+[f^{'}(x)]^{2}$ ，则

$$ |F(\xi _{1})|\le 2, |F(\xi _{2})|\le 2. $$

由于 $F(0)=f^{2}(0)+[f^{'}(0)]^{2}=4$ ，且 $F(x)$ 为 $[\xi _{1},\xi _{2}]$ 上的连续函数，应用闭区间上连续函数的最大值定理， $F(x)$ 在 $[\xi _{1},\xi _{2}]$ 上必定能够取得最大值，设为 $M$ 。则当 $\xi $ 为

$F(x)$ 的最大值点时， $M=F(\xi )\ge 4$ ，由式①知 $\xi \in (\xi _{1},\xi _{2})$ 。

所以 $\xi $ 必是 $F(x)$ 的极大值点。注意到 $F(x)$ 可导，由极值的必要条件可知

$$ F^{'}(\xi )=2f^{'}(\xi )[f(\xi )+f^{''}(\xi )]=0。 $$

由于 $F(\xi )=f^{2}(\xi )+[f^{'}(\xi )]^{2}\ge 4,|f(\xi )|\le 1$ ，可知 $f^{'}(\xi )\ne 0$ 。由上式知 $f(\xi )+f^{''}(\xi )=0$ 。

五、解 由对称性,可以只考虑区域 $y\ge x$ ,由极坐标变换得

$$ I=2\int d\varphi \int |r-\sqrt{2}\sin (\varphi +\frac{\pi }{4})|r^{2}dr=2\int d\varphi \int |r-\sqrt{2}\cos \varphi |r^{2}dr, $$

后一个积分里， $(\varphi ,r)$ 所在的区域为矩形 $D:0\le \varphi \le \pi ,0\le r\le 1$ 。把 $D$ 分解为 $D_{1}\cup D_{2}$ ，其中

$$ D_{1}:0\le \varphi \le \frac{\pi }{2},0\le r\le 1,D_{2}:\frac{\pi }{2}\le \varphi \le \pi ,0\le r\le 1. $$

又记 $D_{3}:\frac{\pi }{4}\le \varphi \le \frac{\pi }{2},\sqrt{2}\cos \varphi \le r\le 1$ ，这里 $D_{3}$ 是 $D_{1}$ 的子集，且记

$$ I_{i}=\iint d\varphi dr|r-\sqrt{2}\cos \varphi |r^{2}(i=1,2,3), $$

则

$$ I=2(I_{1}+I_{2})。 $$

注意到 $(r-\sqrt{2}\cos \varphi )r^{2}$ 在 $D_{1}\setminus D_{3},D_{2},D_{3}$ 的符号分别为负，正，正。则

$$ I_{3}=\int d\varphi \int (r-\sqrt{2}\cos \varphi )r^{2}dr=\frac{3\pi }{32}+\frac{1}{4}-\frac{\sqrt{2}}{3}, $$

$$ I_{1}=\iint (\sqrt{2}\cos \varphi -r)r^{2}d\varphi dr+2I_{3}=\frac{\sqrt{2}}{3}-\frac{\pi }{8}+2I_{3}=\frac{\pi }{16}+\frac{1}{2}-\frac{\sqrt{2}}{3}, $$

$$ I_{2}=\iint (r-\sqrt{2}\cos \varphi )r^{2}d\varphi dr=\frac{\pi }{8}+\frac{\sqrt{2}}{3}, $$

所以就有

$$ I=2(I_{1}+I_{2})=1+\frac{3\pi }{8}。 $$

六、证明 用反证法。若 $\sum |a_{n}|$ 发散，必有 $\sum |a_{n}|=\infty $ ，则存在自然数 $m_{1}<m_{2}<\ldots <m_{k}<\ldots $ ，使得

$$ \sum |a_{i}|\ge 1, \sum |a_{i}|\ge k(k=2,3,\ldots )。 $$

取 $x_{i}=\frac{1}{k}\sgn a_{i}(m_{k-1}\le i\le m_{k})$ ，则

$$ \sum a_{i}x_{i}=\sum \frac{|a_{i}|}{k}\ge 1。 $$

由此可知，存在数列 $\{x_{n}\}\to 0(n\to \infty )$ ，使得 $\sum a_{n}x_{n}$ 发散，矛盾。所以 $\sum |a_{n}|$ 收敛。

# 第五届全国大学生数学竞赛预赛试题及参考解答 (非数学类,2013)

试题

一、（共4小题，每小题6分，共24分）解答下列各题。

- 求极限 $\lim _{n\to \infty }(1+\sin \pi \sqrt{1+4n^{2}})^{n}$ 。

- 证明广义积分 $\int \frac{\sin x}{x}dx$ 不是绝对收敛的。

- 设函数 $y=y(x)$ 由 $x^{3}+3x^{2}y-2y^{3}=2$ 确定，求 $y(x)$ 的极值。

（4）过曲线 $y=\sqrt[3]{x}(x\ge 0)$ 上的点 A 作切线，使该切线与曲线及 x 轴所围成的平面图形的面积为 $\frac{3}{4}$ ，求点 A 的坐标。

二、(12 分) 计算定积分 $I=\int \frac{xsinx\cdot \arctan e^{x}}{1+\cos ^{2}x}dx$ 。

三、(12分)设 $f(x)$ 在 $x=0$ 处存在二阶导数 $f^{''}(0)$ ，且 $\lim _{x\to 0}\frac{f(x)}{x}=0$ 。证明：级数 $\sum |f(\frac{1}{n})|$ 收敛。

四、(10分) 设 $|f(x)|\le \pi ,f^{'}(x)\ge m>0(a\le x\le b)$ ，证明： $|\int \sin f(x)dx|\le \frac{2}{m}$ 。

五、(14 分) 设 $\Sigma $ 是一个光滑封闭曲面, 方向朝外。给定第二型曲面积分

$$ I=\iint (x^{3}-x)dydz+(2y^{3}-y)dzdx+(3z^{3}-z)dxdy. $$

试确定曲面 $\Sigma $ ，使得积分 I 的值最小，并求该最小值。

六、(14分) 设 $I_{a}(r)=\int \frac{y dx-x dy}{(x^{2}+y^{2})^{a}}$ ，其中 $a$ 为常数，曲线 $C$ 为椭圆 $x^{2}+xy+y^{2}=r^{2}$ ，取正向。求极限 $\lim _{r\to +\infty }I_{a}(r)$ 。

七、(14 分) 判断级数 $\sum \frac{1+\frac{1}{2}+\cdots +\frac{1}{n}}{(n+1)(n+2)}$ 的敛散性, 若收敛, 求其和。

参考解答

一、(1) 解 因为 $\sin (\pi \sqrt{1+4n^{2}})=\sin (\pi \sqrt{1+4n^{2}}-2n\pi )$ $=\sin \frac{\pi ^{2}}{2n\pi +\pi \sqrt{1+4n^{2}}}$ ,

所以

$$ \begin{aligned} 原式&=\lim_{n\to \infty }(1+\sin \frac{\pi }{2n+\sqrt{1+4n^{2}}})^{n}=exp[\lim_{n\to \infty }nln(1+\sin \frac{\pi }{2n+\sqrt{1+4n^{2}}})] \\ &=\exp (\lim_{n\to \infty }nsin\frac{\pi }{2n+\sqrt{1+4n^{2}}})=\exp (\lim_{n\to \infty }\frac{\pi n}{2n+\sqrt{1+4n^{2}}})=e^{\frac{\pi }{4}}. \end{aligned} $$

- 证明 记 $a_{n}=\int \frac{|\sin x|}{x}dx$ ，只要证明 $\sum a_{n}^{-}$ 发散。因为

$$ a_{n}\ge \frac{1}{(n+1)\pi }\int |\sin x|dx=\frac{1}{(n+1)\pi }\int \sin xdx=\frac{2}{(n+1)\pi }, $$

而 $\sum \frac{2}{(n+1)\pi }$ 发散, 故 $\sum a_{n}$ 发散。

- 解 方程两边对 x 求导, 得

$$ 3x^{2}+6xy+3x^{2}y^{'}-6y^{2}y^{'}=0, $$

故 $y^{'}=\frac{x(x+2y)}{2y^{2}-x^{2}}$ ，令 $y^{'}=0$ ，得 $x(x+2y)=0\Rightarrow x=0$ 或 $x=-2y$ 。将 $x=0$ 和 $x=-2y$ 代入所给方程，得

${\begin{array}{l} x=0, \\ y=-1 \end{array}$ 和 ${\begin{array}{l} x=-2, \\ y=1. \end{array}$ 又 $y^{''}=\frac{(2y^{2}-x^{2})(2x+2xy^{'}+2y)+(x^{2}+2xy)(4yy^{'}-2x)}{(2y^{2}-x^{2})^{2}}|_{\begin{array}{l} x=0 \\ y=-1 \\ y^{'}=0 \end{array}}=-1<0,$ $y^{''}|_{\begin{array}{l} x=-2 \\ y=1 \\ y^{'}=0 \end{array}}=1>0.$

故 $y(0)=-1$ 为极大值， $y(-2)=1$ 为极小值。

- 解 设切点 A 的坐标为 $(t,\sqrt[3]{t})$ ，曲线过点 A 的切线方程为

![](wj_v2/rId111.jpg)

$$ y-\sqrt[3]{t}=\frac{1}{3\sqrt[3]{t^{2}}}(x-t), $$

令 $y=0$ ，由上式可得切线与 $x$ 轴交点

附图1

的横坐标 $x_{0}=-2t$ （见附图1）。所以平面图形的面积 $S=△Ax_{0}t$ 的面积一曲边梯形OtA的面积

$$ S=\frac{1}{2}\sqrt[3]{t}\cdot 3t-\int \sqrt[3]{x}dx=\frac{3}{4}t\sqrt[3]{t}=\frac{3}{4}\Rightarrow t=1, $$

故 A 的坐标为 $(1,1)$ 。

二、解

$$ \begin{aligned} I&=\int \frac{xsinx\cdot \arctan e^{x}}{1+\cos ^{2}x}dx+\int \frac{xsinx\cdot \arctan e^{x}}{1+\cos ^{2}x}dx \\ &=\int \frac{xsinx\cdot \arctan e^{-x}}{1+\cos ^{2}x}dx+\int \frac{xsinx\cdot \arctan e^{x}}{1+\cos ^{2}x}dx \end{aligned} $$

$$ \begin{array}{l} =\int (\arctan e^{x}+\arctan e^{-x})\frac{xsinx}{1+\cos ^{2}x}dx=\frac{\pi }{2}\int \frac{xsinx}{1+\cos ^{2}x}dx \\ =(\frac{\pi }{2})^{2}\int \frac{\sin x}{1+\cos ^{2}x}dx=-(\frac{\pi }{2})^{2}\arctan (\cos x)|_{0}^{\pi }=\frac{\pi ^{3}}{8}. \end{array} $$

三、证明 由于 $f(x)$ 在 $x=0$ 处连续，且 $\lim _{x\to 0}\frac{f(x)}{x}=0$ ，所以

$$ f(0)=\lim_{x\to 0}f(x)=\lim_{x\to 0}\frac{f(x)}{x}\cdot x=0, $$

$$ f^{'}(0)=\lim_{x\to 0}\frac{f(x)-f(0)}{x-0}=0。 $$

应用洛必达法则，

$$ \lim_{x\to 0}\frac{f(x)}{x^{2}}=\lim_{x\to 0}\frac{f^{'}(x)}{2x}=\lim_{x\to 0}\frac{f^{'}(x)-f^{'}(0)}{2(x-0)}=\frac{1}{2}f^{''}(0)。 $$

所以

$$ \lim_{n\to 0}\frac{|f(\frac{1}{n})|}{\frac{1}{n^{2}}}=\frac{1}{2}|f^{''}(0)|。 $$

由于级数 $\sum \frac{1}{n^{2}}$ 收敛, 从而 $\sum |f(\frac{1}{n})|$ 收敛。

四、证明 因为 $f^{'}(x)\ge m>0(a\le x\le b)$ ，所以 $f(x)$ 在 $[a,b]$ 上严格单调增加，从而有反函数。设 $A=f(a),B=f(b),\varphi $ 是 $f$ 的反函数，则

$$ 0<\varphi ^{'}(y)=\frac{1}{f^{'}(x)}\le \frac{1}{m}, $$

又 $|f(x)|\le \pi $ ，则 $-\pi \le A<B\le \pi $ ，所以

$$ |\int \sin f(x)dx|=^{x=\varphi (y)}|\int \varphi ^{'}(y)\sin ydy|\le \int \frac{1}{m}\sin ydy=\frac{2}{m}. $$

五、解 记 $\Sigma $ 围成的立体为 $V$ ，由高斯公式，有

$$ I=\iiint (3x^{2}+6y^{2}+9z^{2}-3)dv=3\iiint (x^{2}+2y^{2}+3z^{2}-1)dxdydz。 $$

为了使得 $I$ 达到最小，就要求 $V$ 是使得 $x^{2}+2y^{2}+3z^{2}-1\le 0$ 的最大空间区域，即

$$ V=\{(x,y,z)|x^{2}+2y^{2}+3z^{2}\le 1\}. $$

所以 V 是一个椭球, $\Sigma $ 是椭球 V 的表面时, 积分 I 最小。

为求该最小值，作变换 ${\begin{array}{l} x=u, \\ y=v/\sqrt{2}, \\ z=w/\sqrt{3}, \end{array}$ 则 $\frac{\partial (x,y,z)}{\partial (u,v,w)}=\frac{1}{\sqrt{6}}$ ，有

$$ I=\frac{3}{\sqrt{6}}\iiint (u^{2}+v^{2}+w^{2}-1)dudvdw_{\circ } $$

使用球坐标变换,有

$$ I=\frac{3}{\sqrt{6}}\int d\varphi \int d\theta \int (r^{2}-1)r^{2}\sin \theta dr=-\frac{4\sqrt{6}}{15}\pi 。 $$

六、解 作变换 ${\begin{array}{l} x=(u-v)/\sqrt{2}, \\ y=(u+v)/\sqrt{2}, \end{array}$ 曲线 $C$ 变为 $uOv$ 平面上的 $\Gamma :\frac{3}{2}u^{2}+\frac{1}{2}v^{2}=r^{2}$ ，也是取正向，且有

$$ x^{2}+y^{2}=u^{2}+v^{2}, ydx-xdy=vdu-udv, I_{a}(r)=\int \frac{vdu-udv}{(u^{2}+v^{2})^{a}}. $$

作变换 ${\begin{aligned} u&=\sqrt{\frac{2}{3}}rcos\theta , \\ v&=\sqrt{2}rsin\theta , \end{aligned}$ 则有 $vdu-udv=-\frac{2}{\sqrt{3}}r^{2}d\theta ,$ 所以

$$ I_{a}(r)=\frac{2}{\sqrt{3}}r^{2(1-a)}\int \frac{d\theta }{(\frac{2}{3}\cos ^{2}\theta +2\sin ^{2}\theta )^{a}}=-\frac{2}{\sqrt{3}}r^{2(1-a)}J_{a}, $$

其中

$$ J_{a}=\int \frac{d\theta }{(\frac{2}{3}\cos ^{2}\theta +2\sin ^{2}\theta )^{a}}, 0<J_{a}<+\infty 。 $$

因此，当 $a>1$ 和 $a=1$ 时，所求极限分别为0和 $+\infty $ 。当 $a=1$ 时，因

$$ J_{1}=\int \frac{d\theta }{\frac{2}{3}\cos ^{2}\theta +2\sin ^{2}\theta }=4\int \frac{d(\tan \theta )}{\frac{2}{3}+2\tan ^{2}\theta }=2\int \frac{dt}{\frac{1}{3}+t^{2}}=\sqrt{3}\pi , $$

所以

$$ I_{1}(r)=-\frac{2}{\sqrt{3}}J_{1}=-2\pi 。 $$

故所求极限为

$$ \lim_{r\to +\infty }I_{a}(r)={\begin{matrix} 0, & a>1, \\ -\infty , & a<1, \\ -2\pi , & a=1. \end{matrix} $$

七、解（1）记 $a_{n}=1+\frac{1}{2}+\ldots +\frac{1}{n},u_{n}=\frac{a_{n}}{(n+1)(n+2)},n=1,2,\ldots $ 因为 $n$ 充分大时

$$ 0<a_{n}=1+\frac{1}{2}+\ldots +\frac{1}{n}<1+\int \frac{1}{x}dx=1+\ln n<\sqrt{n}, $$

所以 $u_{n}\le \frac{\sqrt{n}}{(n+1)(n+2)}<\frac{1}{n^{3/2}}$ ，而 $\sum \frac{1}{n^{3/2}}$ 收敛，所以 $\sum u_{n}$ 收敛。

$$ a_{k}=1+\frac{1}{2}+\ldots +\frac{1}{k}(k=1,2,\ldots ) $$

$$ S_{n}=\sum \frac{1+\frac{1}{2}+\cdots +\frac{1}{k}}{(k+1)(k+2)}=\sum \frac{a_{k}}{(k+1)(k+2)}=\sum (\frac{a_{k}}{k+1}-\frac{a_{k}}{k+2}) $$

$$ \begin{array}{l} =(\frac{a_{1}}{2}-\frac{a_{1}}{3})+(\frac{a_{2}}{3}-\frac{a_{2}}{4})+\ldots +(\frac{a_{n-1}}{n}-\frac{a_{n-1}}{n+1})+(\frac{a_{n}}{n+1}-\frac{a_{n}}{n+2}) \\ =\frac{1}{2}a_{1}+\frac{1}{3}(a_{2}-a_{1})+\frac{1}{4}(a_{3}-a_{2})+\ldots +\frac{1}{n+1}(a_{n}-a_{n-1})-\frac{1}{n+2}a_{n} \\ =(\frac{1}{1\cdot 2}+\frac{1}{2\cdot 3}+\frac{1}{3\cdot 4}+\ldots +\frac{1}{n\cdot (n-1)})-\frac{1}{n+2}a_{n} \\ =1-\frac{1}{n+1}-\frac{1}{n+2}a_{n}. \end{array} $$

因为 $0<a_{n}<1+\ln n$ ，所以 $0<\frac{a_{n}}{n+2}<\frac{1+\ln n}{n+2}$ ，且 $\lim _{n\to \infty }\frac{1+\ln n}{n+2}=0$ 。所以 $\lim _{n\to \infty }\frac{a_{n}}{n+2}=0$ 。于是 $S=\lim _{n\to \infty }S_{n}=1-0-0=1$ 。证毕。

# 第五届全国大学生数学竞赛决赛试题及参考解答 (非数学类,2014)

试题

一、（本题共28分，每小题7分）解答下列各题。

- 计算积分 $\int x\int \frac{\sin ^{2}t}{t^{2}}dtdx$ 。

- 设 $f(x)$ 是 $[0,1]$ 上的连续函数，且满足 $\int f(x) dx=1$ ，求一个这样的函数 $f(x)$ 使得积分 $I=\int (1+x^{2})f^{2}(x) dx$ 取得最小值。

- 设 $F(x,y,z)$ 和 $G(x,y,z)$ 有连续偏导数， $\frac{\partial (F,G)}{\partial (x,z)}\ne 0$ ，曲线 $\Gamma :{\begin{array}{l} F(x,y,z)=0, \\ G(x,y,z)=0 \end{array}$ 过点 $P_{0}(x_{0},y_{0},z_{0})$ 。记 $\Gamma $ 在 $xOy$ 平面上的投影曲线为 $S$ 。求 $S$ 上过点 $(x_{0},y_{0})$ 的切线方程。

（4）设矩阵 $A=(\begin{matrix} 1 & 2 & 1 \\ 3 & 4 & a \\ 1 & 2 & 2 \end{matrix})$ ，其中 a 为常数，矩阵 B 满足关系式 AB = A - B + E， 其中 E 是单位矩阵且 $B\ne E$ 。若秩 $rank(A+B)=3$ ，试求常数 a 的值。

二、(12分) 设 $f\in C^{4}(-\infty ,+\infty ),f(x+h)=f(x)+f^{'}(x)h+\frac{1}{2}f^{''}(x+\theta h)h^{2}$ , 其中 $\theta $ 是与 $x,h$ 无关的常数, 证明 $f$ 是不超过三次的多项式。

三、(12分) 设当 $x>-1$ 时, 可微函数 $f(x)$ 满足条件 $f^{'}(x)+f(x)-\frac{1}{x+1}\int f(t)dt=0$ , 且 $f(0)=1$ , 试证: 当 $x\ge 0$ 时, 有 $e^{-x}\le f(x)\le 1$ 成立。

四、(10分) 设 $D=\{(x,y)|0\le x\le 1,0\le y\le 1\}$ , $I=\iint f(x,y)dxdy$ , 其中函数 $f(x,y)$ 在 $D$ 上有连续二阶偏导数。若对任意 $x,y$ 有 $f(0,y)=f(x,0)=0$ , 且 $\frac{\partial ^{2}f}{\partial x\partial y}\le A$ 。证明 $I\le \frac{A}{4}$ 。

五、(12分)设函数 $f(x)$ 连续可导， $P=Q=R=f((x^{2}+y^{2})z)$ ，有向曲面 $\Sigma _{t}$ 是圆柱体 $x^{2}+y^{2}\le t^{2},0\le z\le 1$ 的表面，方向朝外。记第二型曲面积分 $I_{t}=\iint P dy dz+Q dz dx+R dx dy$ 。求极限 $\lim _{t\to 0^{+}}\frac{I_{t}}{t^{4}}$ 。

六、(12分)设 $A,B$ 为两个 $n$ 阶正定矩阵，求证AB正定的充要条件是 $AB=BA$ 。

求极限。

七、(12分)假设 $\sum a_{n}x^{n}$ 的收敛半径为 $1,\lim _{n\to \infty }na_{n}=0$ ，且 $\lim _{x\to 1^{-}}\sum a_{n}x^{n}=A$ 。证明： $\sum a_{n}$ 收敛，且 $\sum a_{n}=A$ 。

参考解答

$$ \begin{aligned} 一、(1)解&方法一 原式=\int \frac{\sin ^{2}t}{t^{2}}dt\int xdx=\frac{1}{2}\int \sin ^{2}tdt=2\int \sin ^{2}tdt \\ &  =2\cdot \frac{1}{2}\cdot \frac{\pi }{2}=\frac{\pi }{2}. \end{aligned} $$

方法二 令 $f(x)=\int \frac{\sin ^{2}t}{t^{2}} dt$ ，则 $f^{'}(x)=-\frac{\sin ^{2}x}{x^{2}}$ 且 $f(2\pi )=0$ 。

$$ \begin{aligned} 原式&=\int xf(x)dx=\frac{1}{2}x^{2}f(x)|_{0}^{2\pi }-\frac{1}{2}\int x^{2}f^{'}(x)dx=\frac{1}{2}\int x^{2}\frac{\sin ^{2}x}{x^{2}}dx \\ &=\frac{1}{2}\int \sin ^{2}xdx=\frac{\pi }{2}. \end{aligned} $$

$$ \begin{aligned} (2)解&I=\int f(x)dx=\int f(x)\frac{\sqrt{1+x^{2}}}{\sqrt{1+x^{2}}}dx \\ &\le (\int (1+x^{2})f^{2}(x)dx)^{1/2}(\int \frac{1}{1+x^{2}}dx)^{1/2} \\ &=(\int (1+x^{2})f^{2}(x)dx)^{1/2}(\frac{\pi }{4})^{1/2}, \end{aligned} $$

$\int (1+x^{2})f^{2}(x)dx\ge \frac{4}{\pi }$ 取 $f(x)=\frac{4}{\pi (1+x^{2})}$ 即可。

- 解 由两方程定义的曲面在 $P_{0}(x_{0},y_{0},z_{0})$ 的切面分别为

$$ F_{x}(P_{0})(x-x_{0})+F_{y}(P_{0})(y-y_{0})+F_{z}(P_{0})(z-z_{0})=0, $$

$$ G_{x}(P_{0})(x-x_{0})+G_{y}(P_{0})(y-y_{0})+G_{z}(P_{0})(z-z_{0})=0。 $$

上述两切面的交线就是 $\Gamma $ 在 $P_{0}$ 点的切线，该切线在 $xOy$ 面上的投影就是 $S$ 过 $(x_{0},y_{0})$ 的切线。消去 $z-z_{0}$ ，得到

$$ (F_{x}G_{z}-G_{x}F_{z})_{P_{0}}(x-x_{0})+(F_{y}G_{z}-G_{y}F_{z})_{P_{0}}(y-y_{0})=0, $$

这里 $x-x_{0}$ 的系数是 $\frac{\partial (F,G)}{\partial (x,z)}\ne 0$ ，故上式是一条直线的方程，就是所要求的切线。

- 解 由关系式 $AB=A-B+E\Rightarrow (A+E)(B-E)=0\Rightarrow rank(A+B)\le rank(A+E)+rank(B-E)\le 3$ 。

因为 $rank(A+B)=3$ ，所以 $rank(A+E)+rank(B-E)=3$

又 $rank(A+E)\ge 2$ ，考虑到 $B$ 非单位，所以 $rank(B-E)\ge 1$ ，只有 $rank(A+E)$

$=2$ 。

$A+E=(\begin{matrix} 2 & 2 & 1 \\ 3 & 5 & a \\ 1 & 2 & 3 \end{matrix})\to (\begin{matrix} 0 & -2 & -5 \\ 0 & -1 & a-9 \\ 1 & 2 & 3 \end{matrix})\to (\begin{matrix} 0 & 0 & 13-2a \\ 0 & -1 & a-9 \\ 1 & 2 & 3 \end{matrix})$ , 从而 $a=\frac{13}{2}$ 。

二、证明 由泰勒公式，有

$$ f(x+h)=f(x)+f^{'}(x)h+\frac{1}{2}f^{''}(x)h^{2}+\frac{1}{6}f^{'''}(x)h^{3}+\frac{1}{24}f^{(4)}(\eta )h^{4}, $$

$$ f^{''}(x+\theta h)=f^{''}(x)+f^{'''}(x)\theta h+\frac{1}{2}f^{(4)}(\eta )\theta ^{2}h^{2}, $$

其中 $\xi $ 介于 $x$ 与 $x+h$ 之间， $\eta $ 介于 $x$ 与 $x+\theta h$ 之间，由式①、②与已知条件

$$ f(x+h)=f(x)+f^{'}(x)h+\frac{1}{2}f^{''}(x+\theta h)h^{2}, $$

可得

$$ 4(1-3\theta )f^{'''}(x)=[6f^{(4)}(\eta )\theta ^{2}-f^{(4)}(\xi )]h_{\circ } $$

当 $\theta \ne \frac{1}{3}$ 时，令 $h\to 0$ 得 $f^{'''}(x)=0$ ，此时 $f$ 是不超过二次的多项式。

当 $\theta =\frac{1}{3}$ 时，有 $\frac{2}{3}f^{(4)}(\eta )=f^{(4)}(\xi )$ 。

令 $h\to 0$ ，注意到 $\xi \to x,\eta \to x$ ，有 $f^{(4)}(x)=0$ ，从而 $f$ 是不超过三次的多项式。

三、证明 由题设知 $f^{'}(0)=-1$ ，所给方程可变形为

$$ (x+1)f^{'}(x)+(x+1)f(x)-\int f(t)dt=0, $$

两端对 $x$ 求导并整理得

$$ (x+1)f^{''}(x)+(x+2)f^{'}(x)=0, $$

这是一个可降价的二阶微分方程,可分离变量求得

$$ f^{'}(x)=\frac{Ce^{-x}}{1+x}。 $$

由 $f^{'}(0)=-1$ 得 $C=-1,f^{'}(x)=-\frac{e^{-x}}{1+x}<0$ ，可见 $f(x)$ 单调减少。而 $f(0)=1$ ，所以当 $x\ge 0$ 时， $f(x)\le 1$ 。

对 $f^{'}(t)=-\frac{e^{-t}}{1+t}<0$ 在 $[0,x]$ 上进行积分得

$$ f(x)=f(0)-\int \frac{e^{-t}}{1+t}dt\ge 1-\int e^{-t}dt=e^{-x}. $$

四、证明 $I=\int dy\int f(x,y)dx=-\int dy\int f(x,y)d(1-x)$ 。对固定 $y$ ， $(1-x)f(x,y)|_{x=0}^{x=1}=0$ ，由分部积分法可得

$$ \int f(x,y)d(1-x)=-\int (1-x)\frac{\partial f(x,y)}{\partial x}dx. $$

调换积分次序后可得 $I=\int (1-x)dx\int \frac{\partial f(x,y)}{\partial x}dy.$

因为 $f(x,0)=0$ ，所以 $\frac{\partial f(x,0)}{\partial x}=0$ ，从而 $(1-y)\frac{\partial f(x,y)}{\partial x}|_{y=0}^{y=1}=0$ 。再由分部积分法得

$$ \int \frac{\partial f(x,y)}{\partial x}dy=-\int \frac{\partial f(x,y)}{\partial y}d(1-y)=\int (1-y)\frac{\partial ^{2}f}{\partial x\partial y}dy, $$

$$ I=\int (1-x)dx\int (1-y)\frac{\partial ^{2}f}{\partial x\partial y}dy=\iint (1-x)(1-y)\frac{\partial ^{2}f}{\partial x\partial y}dxdy。 $$

因为 $\frac{\partial ^{2}f}{\partial x\partial y}\le A$ ，且 $(1-x)(1-y)$ 在 $D$ 上非负，故 $I\le A\iint (1-x)(1-y)dxdy=\frac{A}{4}$

五、解 由高斯公式，有

$$ \begin{aligned} I_{t}&=\iiint (\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z})dxdydz \\ &=\iiint (2xz+2yz+x^{2}+y^{2})f^{'}((x^{2}+y^{2})z)dxdydz, \end{aligned} $$

由对称性，有 $\iiint (2xz+2yz)f^{'}(x^{2}+y^{2})z) dx dy dz=0$

$$ \begin{aligned} I_{t}&=\iiint (x^{2}+y^{2})f^{'}((x^{2}+y^{2})z)dxdydz=\int [\int d\theta \int f^{'}(r^{2}z)r^{3}dr]dz \\ &=2\pi \int [\int f^{'}(r^{2}z)r^{3}dr]dz, \end{aligned} $$

$$ \begin{aligned} \lim_{t\to 0^{+}}\frac{I_{t}}{t^{4}}&=\lim_{t\to 0^{+}}\frac{2\pi \int [\int f^{'}(r^{2}z)r^{3}dr]dz}{t^{4}}=\lim_{t\to 0^{+}}\frac{2\pi \int f^{'}(t^{2}z)t^{3}dz}{4t^{3}} \\ &=\lim_{t\to 0^{+}}\frac{\pi }{2}\int f^{'}(t^{2}z)dz=\frac{\pi }{2}f^{'}(0). \end{aligned} $$

六、证明 必要性 设 AB 为两个 n 阶正定矩阵，从而为对称矩阵，即 $(AB)^{T}=AB$ 。又 $A^{T}=A,B^{T}=B$ ，所以 $(AB)^{T}=B^{T}A^{T}=BA$ ，于是 AB = BA。

充分性 因为 AB = BA，则 $(AB)^{T}=B^{T}A^{T}=BA=AB$ ，所以 AB 为实对称矩阵。因为 A, B 为正定矩阵，存在可逆阵 P, Q，使

$$ A=P^{T}P, B=Q^{T}Q, 于是 AB=P^{T}PQ^{T}Q。 $$

所以 $(P^{T})^{-1}ABP^{T}=PQ^{T}QP^{T}=(QP^{T})^{T}(QP^{T})$ ，即 $(P^{T})^{-1}ABP^{T}$ 是正定矩阵。

因此矩阵 $(P^{T})^{-1}ABP^{T}$ 的特征值全为正实数，而 $AB$ 相似于 $(P^{T})^{-1}ABP^{T}$ ，所以 $AB$ 的特征值全为正实数。故 $AB$ 为正定矩阵。

七、证明 由 $\lim _{n\to \infty }na_{n}=0$ ，知 $\lim _{n\to \infty }\frac{\sum k|a_{k}|}{n}=0$ ，故对于任意 $\varepsilon >0$ ，存在 $N_{1}$ ，使得当 $n>N_{1}$ 时，有

$$ 0\le \frac{\sum k|a_{k}|}{n}<\frac{\varepsilon }{3}, n|a_{n}|<\frac{\varepsilon }{3}。 $$

又因为 $\lim _{x\to 1^{-}}\sum a_{n}x^{n}=A$ ，所以存在 $\delta >0$ ，当 $1-\delta <x<1$ 时， $|\sum a_{n}x^{n}-A|<\frac{\varepsilon }{3}$ 取 $N_{2}$ ，当 $n>N_{2}$ 时， $\frac{1}{n}<\delta $ ，从而 $1-\delta <1-\frac{1}{n}$ ，取 $x=1-\frac{1}{n}$ ，则

$$ |\sum a_{n}(1-\frac{1}{n})^{n}-A|<\frac{\varepsilon }{3}。 $$

取 $N=\{N_{1},N_{2}\}$ , 当 $n>N$ 时

$$ \begin{aligned} |\sum a_{n}-A|&=|\sum a_{k}-\sum a_{k}x^{k}-\sum a_{k}x^{k}+\sum a_{k}x^{k}-A| \\ &\le |\sum a_{k}(1-x^{k})|+|\sum a_{k}x^{k}|+|\sum a_{k}x^{k}-A|, \end{aligned} $$

取 $x=1-\frac{1}{n}$ ，则

$$ |\sum a_{k}(1-x^{k})|=|\sum a_{k}(1-x)(1+x+x^{2}+\ldots +x^{k-1})| $$

$$ \le \sum |a_{k}|(1-x)k=\frac{\sum k|a_{k}|}{n}<\frac{\varepsilon }{3}, $$

$$ |\sum a_{k}x^{k}|\le \frac{1}{n}\sum k|a_{k}|x^{k}<\frac{\varepsilon }{3n}\sum x^{k}\le \frac{\varepsilon }{3n}\frac{1}{1-x}=\frac{\varepsilon }{3n\cdot \frac{1}{n}}=\frac{\varepsilon }{3}; $$

又因为 $|\sum a_{k}x^{k}-A|<\frac{\varepsilon }{3}$ , 则 $|\sum a_{n}-A|<3\cdot \frac{\varepsilon }{3}=\varepsilon $ 。证毕。

![](wj_v2/rId121.jpg)
