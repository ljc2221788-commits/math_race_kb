chars=11601 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=2/11
\$\$ \\begin{array}{l} I = - \\oint\_ {C} \\frac {y \\mathrm{d} x - x \\mathrm{d} y}{3 x \^ {2} - 2 x y + 3 y \^ {2}} = \\int\_ {0} \^ {2 \\pi} - \\frac {\\mathrm{d} \\theta}{3 - \\sin 2 \\theta} = - \\int\_ {0} \^ {2 \\pi} \\frac {\\mathrm{d} \\theta}{2 + (\\cos \\theta - \\sin \\theta) \^ {2}} \\\\ = - \\int\_ {0} \^ {2 \\pi} \\frac {\\mathrm{d} \\theta}{2 + 2 \\sin\^ {2} \\left(\\theta - \\frac {\\pi}{4}\\right)} \\xlongequal {\\tan \\theta = t} - 2 \\int\_ {0} \^ {+ \\infty} \\frac {\\mathrm{d} t}{1 + 2 t \^ {2}} = - \\frac {\\sqrt {2}}{2} \\pi \\end{array} \$\$

方法2 在曲线 $L$ 内作闭曲线 $C:3x^{2} - 2xy + 3y^{2} = a(a > 0)$ ，方向为顺时针方向。则

$I = - \oint_{C}^{}\frac{ydx - xdy}{3x^{2} - 2xy + 3y^{2}} = - \oint_{C}^{}\frac{ydx - xdy}{a} = - \frac{2}{a}\iint_{D}^{}dxdy$ （ $D$ 为曲线 $C$ 围成的区域）.

由于二次型 $3x^{2} - 2xy + 3y^{2}$ 的矩阵为 $\begin{pmatrix}
3 & - 1 \\
 - 1 & 3
\end{pmatrix}$ ，其特征值为2与4，所以曲线 $C$ 是椭圆，其标准形为： $2{\widetilde{x}}^{2} + 4{\widetilde{y}}^{2} = a$ ，面积为

$$\iint_{D}^{}dxdy = \pi\frac{\sqrt{a}}{\sqrt{2}} \cdot \frac{\sqrt{a}}{2} = \frac{\sqrt{2}}{4}a\pi$$

所以

$$I = - \frac{2}{a} \cdot \frac{\sqrt{2}}{4}a\pi = - \frac{\sqrt{2}}{2}\pi$$

评注 辅助曲线 $C$ （挖掉奇点）的选取与曲线积分值无关，但对积分的难易程度却有很大的影响，计算中要根据被积函数的特点选取适当的曲线，使积分容易计算.

例5 计算曲线积分 $\oint_{L}^{}\frac{u\, dv - v\, du}{u^{2} + v^{2}}$ ，其中 $u = ax + by,v = cx + dy(ad - bc \neq 0)$ ， $L$ 为 $xy$ 平面上环绕坐标原点的简单闭曲线，取逆时针方向.

分析 将 $u = ax + by,v = cx + dy$ 代入积分式，考察曲线积分是否与路径无关. 若是，在 $L$ 内作椭圆 $\Gamma:(ax + by)^{2} + (cx + dy)^{2} = \rho^{2}$ ，曲线积分会更容易计算.

解 将 $u = ax + by,v = cx + dy$ 代入积分得

$$\text{原式} = (ad - bc)\oint_{L}^{}\frac{xdy - ydx}{(ax + by)^{2} + (cx + dy)^{2}}$$

记 $P = \frac{- y}{(ax + by)^{2} + (cx + dy)^{2}},Q = \frac{x}{(ax + by)^{2} + (cx + dy)^{2}}$ ，则

$$\frac{\partial Q}{\partial x} = \frac{(b^{2} + d^{2})y^{2} - (a^{2} + c^{2})x^{2}}{\lbrack(ax + by)^{2} + (cx + dy)^{2}\rbrack^{2}} = \frac{\partial P}{\partial y}$$

由于 $(u,v) = (0,0) \Leftrightarrow (x,y) = (0,0)$ ，所以在 $(x,y) \neq (0,0)$ 的区域上，曲线积分与线路无关.在简单闭曲线 $L$ 内部取椭圆 $\Gamma:(ax + by)^{2} + (cx + dy)^{2} = \rho^{2}$ （逆时针方向）， $\rho > 0$ 充分小．则

$$\begin{aligned}
\text{原式} & = (ad - bc)\oint_{\Gamma}^{}\frac{xdy - ydx}{(ax + by)^{2} + (cx + dy)^{2}} \\
 & = (ad - bc)\frac{1}{\rho^{2}}\oint_{\Gamma}^{}xdy - ydx = (ad - bc)\frac{1}{\rho^{2}}\iint_{D}^{}2dxdy
\end{aligned}$$

这里 D 为椭圆 $\Gamma$ 包围的区域. 对上式右边的二重积分作换元变换, 令 $u = ax + by$ , $v = cx + dy$ , 则

$$J = \frac{\partial(x,y)}{\partial(u,v)} = \frac{1}{\frac{\partial(u,v)}{\partial(x,y)}} = \frac{1}{ad - bc}$$

于是

$$\begin{aligned}
\text{原式} & = \frac{ad - bc}{\rho^{2}} \cdot \iint_{D_{1}}^{}2|J|dudv\quad(D_{1}\text{为圆域}u^{2} + v^{2} \leq \rho^{2}) \\
 & = \frac{ad - bc}{\rho^{2}}\frac{2}{|ad - bc|} \cdot \pi\rho^{2} = \pm 2\pi
\end{aligned}$$

这里 $\pm$ 的选取是当 ad-bc \> 0 时取正号，当 ad-bc \< 0 时取负号.

例6 设 $L$ 是围绕原点的正向光滑闭曲线，计算下列曲线积分， $\oint_{L}^{}P\, dx + Q\, dy$ ，其中 $P = \frac{e^{x}}{x^{2} + y^{2}}(x\sin y - y\cos y),Q = \frac{e^{x}}{x^{2} + y^{2}}(x\cos y + y\sin y)$ .

分析 易验证当 $(x,y) \neq (0,0)$ 时有 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ ，根据函数 $P,Q$ 的特点在 $L$ 内作圆挖掉原点再利用格林公式计算较好.

解 当 $(x,y) \neq (0,0)$ 时，有

$$\frac{\partial P}{\partial y} = \frac{e^{x}(x\cos y - \cos y + y\sin y)\left( x^{2} + y^{2} \right) - 2ye^{x}(x\sin y - y\cos y)}{\left( x^{2} + y^{2} \right)^{2}} = \frac{\partial Q}{\partial x},$$

在曲线 L 内作圆 $C_{r}$ ： $x = r\cos\theta,y = r\sin\theta$ （沿顺时针方向），于是对于充分小的 r，总有

$$F(r) = \oint_{L}^{}Pdx + Qdy = - \oint_{C_{r}}^{}Pdx + Qdy,$$

这表明 $F(r)$ 是常数. 于是

$$\begin{matrix}
F(r) = \int_{0}^{2\pi}e^{r\cos\theta}\{ - \lbrack\cos\theta \cdot \sin(r\sin\theta) - \sin\theta \cdot \cos(r\sin\theta)\rbrack\sin\theta \\
 + \lbrack\cos\theta \cdot \cos(r\sin\theta) + \sin\theta \cdot \sin(r\sin\theta)\rbrack\cos\theta\} d\theta
\end{matrix}$$

由于被积函数是连续的，从而这个含参数 $r$ 的积分 $F(r)$ 也连续. 于是

$$\lim_{r \rightarrow 0}F(r) = F(0) = \int_{0}^{2\pi}(\sin^{2}\theta + \cos^{2}\theta)d\theta = 2\pi$$

评注 这里利用含参变量积分的连续性得到 $\lim_{r \rightarrow 0}F(r) = F(0)$ ，否则直接计算 $F(r)$ 对应的积分是很困难的。关于含参变量积分的连续性，有以下结论：

定理 设区域 $D:\lbrack a,b\rbrack \times \lbrack c,d\rbrack$ ，若函数 $f(x,y)$ 在区域 $D$ 上连续，则含参变量积分 $F(y) = \int_{a}^{b}f(x,y)\, dx$ 在 $\lbrack c,d\rbrack$ 上连续。即对 $\forall y_{0} \in \lbrack c,d\rbrack$ ，有 $\lim_{y \rightarrow y_{0}}F(y) = F(y_{0}) = \int_{a}^{b}f(x,y_{0})\, dx$ 。

例 7 设 L 是不经过点 $(2,0)$ , $( - 2,0)$ 的分段光滑的简单闭曲线，试就 L 的不同情形计算曲线积分

$$I = \oint_{L}^{}\left\lbrack \frac{y}{(2 - x)^{2} + y^{2}} + \frac{y}{(2 + x)^{2} + y^{2}} \right\rbrack dx + \left\lbrack \frac{2 - x}{(2 - x)^{2} + y^{2}} - \frac{2 + x}{(2 + x)^{2} + y^{2}} \right\rbrack dy$$

L 取正向.

分析 点 $(2,0)$ , $( - 2,0)$ 是被积函数的两个奇点，重新组合积分表达式，使每个积分式只有一个奇点，再

判别是否有 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ ，分别对点(2,0),(-2,0)在 $L$ 所围区域内、外等情况计算出曲线积分.

解

$$I = \oint_{L}^{}\frac{ydx}{(2 - x)^{2} + y^{2}} + \frac{2 - x}{(2 - x)^{2} + y^{2}}dy + \oint_{L}^{}\frac{ydx}{(2 + x)^{2} + y^{2}} - \frac{(2 + x)dy}{(2 + x)^{2} + y^{2}} = I_{1} + I_{2}$$

不难验证：对 $I_{1}$ 有

$$\frac{\partial}{\partial y}\left\lbrack \frac{y}{(2 - x)^{2} + y^{2}} \right\rbrack = \frac{\partial}{\partial x}\left\lbrack \frac{2 - x}{(2 - x)^{2} + y^{2}} \right\rbrack = \frac{(2 - x)^{2} - y^{2}}{\left\lbrack (2 - x)^{2} + y^{2} \right\rbrack^{2}}$$

对 $I_{2}$ 有

$$\frac{\partial}{\partial y}\left\lbrack \frac{y}{(2 + x)^{2} + y^{2}} \right\rbrack = \frac{\partial}{\partial x}\left\lbrack \frac{- (2 + x)}{(2 + x)^{2} + y^{2}} \right\rbrack = \frac{(2 + x)^{2} - y^{2}}{\lbrack(2 + x)^{2} + y^{2}\rbrack^{2}}$$

即它们都分别满足 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}.$

以下就 L 的情况讨论:

（1）当点 $(2,0)$ ， $( - 2,0)$ 均在闭曲线L所围区域的外部时， $I_{1} = 0 = I_{2}$ ，从而I=0.

(2) 当点 $(2,0),( - 2,0)$ 同在 $L$ 所围区域的内部时, 则分别作以这两个点为圆心, 以 $\varepsilon_{1},\varepsilon_{2}$ 为半径的圆 $C_{1},C_{2}$ (方向为顺时针方向), 使它们也都在区域内部, 记 $C_{i}$ 所围区域为 $D_{i}(i = 1,2)$ , 于是

$$I_{1} = \oint_{L}^{}\frac{ydx + (2 - x)dy}{(x - 2)^{2} + y^{2}} = - \oint_{C_{1}}^{}\frac{ydx + (2 - x)dy}{\varepsilon_{1}^{2}} = - \frac{2}{\varepsilon_{1}^{2}}\iint_{D_{1}}^{}dxdy = - 2\pi$$

同理 $I_{2} = - 2\pi$ ，所以 $I = - 4\pi$

（3）当点 $(2,0)$ ， $( - 2,0)$ 有一个在L所围区域的内部，一个在外部时，综合（1），（2）得 $I = - 2\pi$ .

评注 将积分表达式重新组合，使每个积分式只有一个奇点，其目的是便于对积分路径 $L$ 的情况作出讨论，如果 $L$ 是一条确定的曲线，就没必要对积分表达式作这样的处理.

例8 设 $Q(x,y)$ 在 $xOy$ 平面具有一阶连续偏导数，曲线积分 $\int_{L}^{}2xydx + Q(x,y)dy$ 与路径无关，并且对任意的 $t$ ，恒有 $\int_{(0,0)}^{(t,1)}2xydx + Q(x,y)dy = \int_{(0,0)}^{(1,t)}2xydx + Q(x,y)dy$ 。求 $Q(x,y)$ 。

分析 由曲线积分与路径无关的条件 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ ，容易求出 $Q(x,y) = x^{2} + \varphi(y)$ ，再代入所给等式作积分就可求得 $\varphi(y)$ .

解 由曲线积分与路径无关的条件得 $\frac{\partial Q}{\partial x} = \frac{\partial}{\partial y}(2xy) = 2x,$ 对 $x$ 积分得 $Q(x,y) = x^{2} + \varphi(y)$ ，下面用两种方法求 $\varphi(y)$ .

方法 1 选择平行于坐标轴的折线段（如图 6.3 所示），分别计算曲线积分

$$\begin{matrix}
\int_{(0,0)}^{(t,1)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy \\
 = \int_{(0,0)}^{(t,0)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy + \int_{(t,0)}^{(t,1)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy \\
 = 0 + \int_{0}^{1}\lbrack t^{2} + \varphi(y)\rbrack dy = t^{2} + \int_{0}^{1}\varphi(y)dy
\end{matrix}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId44.jpg){width="4.333333333333333in" height="3.486111111111111in"}

图6.3

由已知条件有

$$\begin{aligned}
 & \int_{(0,0)}^{(1,t)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy = \int_{(0,0)}^{(1,0)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy + \int_{(1,0)}^{(1,t)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy \\
 & \quad\quad = 0 + \int_{0}^{t}\lbrack 1 + \varphi(y)\rbrack dy = t + \int_{0}^{t}\varphi(y)dy \\
 & \text{条件有} \\
 & \quad\quad t^{2} + \int_{0}^{1}\varphi(y)dy = t + \int_{0}^{t}\varphi(y)dy
\end{aligned}$$

两端关于 $t$ 求导得

$$2t = 1 + \varphi(t),\quad\varphi(t) = 2t - 1$$

于是

$$Q(x,y) = x^{2} + \varphi(y) = x^{2} + 2y - 1$$

方法2

$$\begin{matrix}
2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy = 2xydx + x^{2}dy + \varphi(y)dy \\
 = d(x^{2}y) + d\left( \int_{0}^{y}\varphi(u)du \right) = d\left\lbrack x^{2}y + \int_{0}^{y}\varphi(u)du \right\rbrack
\end{matrix}$$

因曲线积分与路径无关，由已知条件得

$$\left. \ \left( x^{2}y + \int_{0}^{y}\varphi(u)du \right) \right|_{(0,0)}^{(t,1)} = \left. \ \left( x^{2}y + \int_{0}^{y}\varphi(u)du \right) \right|_{(0,0)}^{(1,t)}$$

即

两端关于 $t$ 求导得

$$t^{2} + \int_{0}^{1}\varphi(u)du = t + \int_{0}^{t}\varphi(u)du$$

$$2t = 1 + \varphi(t),\quad\varphi(t) = 2t - 1$$

因此

$$Q(x,y) = x^{2} + \varphi(y) = x^{2} + 2y - 1$$

评注 本题在求 $u(x,y)$ 时，利用了积分上限函数求原函数；并且利用了由于定积分是常数，故 $\left( \int_{0}^{1}\varphi(u)du \right)' = 0.$

例 9 设函数 $\varphi(y)$ 具有连续导数，在围绕原点的任意分段光滑简单闭曲线 L 上，曲线积分

$$\oint_{L}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}}$$

的值恒为同一常数.

（1）证明：对右半平面 x \> 0 内的任意分段光滑简单闭曲线 C，有 $\oint_{C}^{}\frac{\varphi(y)\, dx + 2xy\, dy}{2x^{2} + y^{4}} = 0$ ;

(2) 求函数 $\varphi(y)$ 的表达式.

分析 由于右半平面 $x > 0$ 内的任一有向简单闭曲线均可通过添加辅助线化为两条包围原点的有

向简单闭曲线的差（如图6.4所示），从而结论（1）是显然的；再由结论（1）可知在右半平面内曲线积分与路径无关，由此可求得函数 $\varphi(y)$ 的表达式.

证明 （1）如图所示，设 C 是右半平面 x \> 0 内的任一分段光滑简单闭曲线，在 C 上任取两点 M 与 N，过 M 与 N 作围绕原点的曲线 $\widehat{MQN}$ ，从而得到两条围绕原点的闭曲线 $\widehat{MQNRM}$ 与 $\widehat{MQNPM}$ ，根据题设可知

$$\oint_{MQNRM}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}} = \oint_{MQNPM}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId47.jpg){width="4.527777777777778in" height="4.902777777777778in"}

所以

$$\oint_{C}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}} = \oint_{\widehat{NRM}}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}} + \oint_{\widehat{MPN}}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}}$$

图6.4

$$\begin{matrix}
 = \oint_{\widehat{NRM + MQN}}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}} - \oint_{\widehat{NPM + MQN}}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}} \\
 = \oint_{\widehat{MQNRM}}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}} - \oint_{\widehat{MQNPM}}^{}\frac{\varphi(y)dx + 2xydy}{2x^{2} + y^{4}} = 0
\end{matrix}$$

解（2）设 $P = \frac{\varphi(y)}{2x^{2} + y^{4}}$ ， $Q = \frac{2xy}{2x^{2} + y^{4}}$ ， $P$ ， $Q$ 在单连通区域 $x > 0$ 内具有一阶连续偏导数，由（1）知，曲线积分 $\int_{C}^{}\frac{\varphi(y)\, dx + 2xy\, dy}{2x^{2} + y^{4}}$ 与积分路径无关，所以 $x > 0$ 时，总有 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ .

$$\frac{\partial Q}{\partial x} = \frac{- 4x^{2}y + 2y^{5}}{\left( 2x^{2} + y^{4} \right)^{2}}$$

$$\frac{\partial P}{\partial y} = \frac{2x^{2}\varphi'(y) + \varphi'(y)y^{4} - 4\varphi(y)y^{3}}{\left( 2x^{2} + y^{4} \right)^{2}}$$

比较①、②两式的右端，得

$$\left\{ \begin{matrix}
\varphi'(y) = - 2y \\
\varphi'(y)y^{4} - 4\varphi(y)y^{3} = 2y^{5}
\end{matrix} \right.\ $$

④

由③得 $\varphi(y) = - y^{2} + C$ ，将 $\varphi(y)$ 代入④得 $2y^{5} - 4Cy^{3} = 2y^{5}$ ，所以 C = 0，从而 $\varphi(y) = - y^{2}$ .

评注 本题证明的关键在于通过添加辅助线找到右半平面内的有向简单闭曲线与包围原点的有向简单闭曲线的关系，从而将右半平面内闭曲线上的积分转化为围绕原点的两闭曲线上积分的差，使问题得到解决.

例 10 已知平面区域 $D = \{(x,y) \mid 0 \leq x \leq \pi,0 \leq y \leq \pi\}$ ，L 为 D 的正向边界，试证：

(1) $\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx = \oint_{L}^{}xe^{- \sin y}dy - ye^{\sin x}dx$ ;

(2) $\oint_{L}^{}xe^{\sin y}\, dy - ye^{- \sin x}\, dx \geq \frac{5}{2}\pi^{2}$ .

分析 利用格林公式将曲线积分化为二重积分，第（1）小题只需证明等式两边对应的二重积分相等；第（2）小题只需利用二重积分的不等式性质，关键是要对被积函数作适当的缩小。对第（1）小题也可以直接计算等式两边的曲线积分，得到相同的定积分；对定积分作估值得到（2）的证明。

证明 （1）方法 1 根据格林公式，得

$$\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx = \iint_{D}^{}\left( e^{\sin y} + e^{- \sin x} \right)d\sigma$$

$$\oint_{L}^{}xe^{- \sin y}dy - ye^{\sin x}dx = \iint_{D}^{}\left( e^{- \sin y} + e^{\sin x} \right)d\sigma$$

$D$ 关于 $y = x$ 对称，有

故

$$\begin{matrix}
\iint_{D}^{}(e^{\sin y} + e^{- \sin x})d\sigma = \iint_{D}^{}(e^{- \sin y} + e^{\sin x})d\sigma \\
\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx = \oint_{L}^{}xe^{- \sin y}dy - ye^{\sin x}dx
\end{matrix}$$