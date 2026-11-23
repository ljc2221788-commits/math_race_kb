之处.

*45. 答 可以做到.

设圆桌的圆心摆放的位置在坐标原点,初始的摆放位置如图(答题45图),其中A,B,C,D构成正方形的四个顶点,它们是四条腿的位置.问题化为能否以原点为中心转动圆桌

使得四条腿同时着地. 设正方形转动 $\theta $ 角后 $A,C$ 两点与地面距离之和为 $f(\theta ),B,D$ 两点与地面距离之和为 $g(\theta )$ . 由实际问题考虑可假定 $f(\theta )$ 与 $g(\theta )$ 在 $[0,\frac{\pi }{2}]$ 上都是连续的. 在任何情况下, 至少有三条腿同时着地. 因此总有 $f(\theta )=0$ 或 $g(\theta )=0$ , 即 $f(\theta )g(\theta )=0$ . 令 $F(\theta )=f(\theta )-g(\theta )$ , 则 $F(\theta )$ 也是连续的. 若存在 $\theta _{0}\in [0,\frac{\pi }{2}]$ 使得 $F(\theta _{0})=0$ , 则可推出 $f(\theta _{0})=g(\theta _{0})=0$ . 这表明此时四条腿同时着地.

![](jj_v2/rId9.jpg)

答题45图

因 $f(\frac{\pi }{2})=g(0),g(\frac{\pi }{2})=f(0)$ ，则有 $F(0)=-F(\frac{\pi }{2})$ . 由连续函数的零点定理易知存在 $\theta _{0}\in [0,\frac{\pi }{2}]$ 使得 $F(\theta _{0})=0$ .

*46. 答 都可以做到.

- 以桌子被指定的边为 $y$ 轴建立坐标系, 见答题46图(a). 假定饼所占的区域 $D$ 为凸区域①, 它的面积是 $A$ , 它在 $x$ 轴上的投影为区间 $[a,b]$ . 则所切的一刀表现为垂直于 $x$ 轴的直线, 设它与 $x$ 轴的交点坐标为 $x$ . 这一刀将 $D$ 分为两个部分, 左边部分的面积为 $A(x)$ . 可假定 $A(x)$ 是区间 $[a,b]$ 上的连续函数. 则 $A(x)$ 在 $[a,b]$ 上的严格增加, 且 $A(a)=0,A(b)=A>0$ . 由介值定理可知存在唯一的点 $\hat{x}\in (a,b)$ , 使得 $A(\hat{x})=\frac{A}{2}$ . 由此可知, 存在唯一的切割方法将这张饼切为面积相等的两部分.

- 设两张饼分别为 $A_{1},A_{2}$ , 并假定它们都是凸区域. 如答题 46 图 (b) 所示, 过原点作数轴 $l_{\theta }$ , 它的倾角为 $\theta $ . 则由 (1) 中的结论, 分别存在唯一的两条直线 $l_{1},l_{2}$ , 它们都垂直于 $l_{\theta }$ , 并分别将 $A_{1},A_{2}$ 分为面积相等的两部分, $l_{1},l_{2}$ 与数轴 $l_{\theta }$ 的交点坐标分别为 $c_{1},c_{2}$ . 令 $d(\theta )=c_{1}-c_{2}(0\le \theta \le \pi )$ . 由实际问题可假定 $d(\theta )$ 是关于旋转角 $\theta $ 的连续函数. 如果有某个 $\theta _{0}$ 使得 $d(\theta _{0})=0$ , 就表明 $l_{1},l_{2}$ 重合为一条直线. 沿此直线切割就可同时把两张饼切成面积相等的两部分.

![](jj_v2/rId12.jpg)

![](jj_v2/rId15.jpg)

答题46图

若 $d(0)=0$ ，则结论成立.若 $d(0)\ne 0$ ，不妨设 $d(0)<0$ .按照 $l_{\theta }$ 的指向，这表明 $c_{1}$ 在 $c_{2}$ 的左边，则当 $\theta =\pi $ 时， $c_{1}$ 在 $c_{2}$ 的右边，从而 $d(\pi )>0.$ 由连续函数的零点定理可知存在 $\theta _{0}\in $ $(0,\pi )$ 使得 $d(\theta _{0})=0.$ 从而结论成立.

*47. 证 用 $a_{k},b_{b},c_{k},d_{k}$ 分别表示向径 $\vec{OA}_{k},\vec{OB}_{k},\vec{OC}_{k},\vec{OD}_{k}$ , 则

$$ a_{k+1}=\frac{a_{k}+b_{k}}{2}, b_{k+1}=\frac{b_{k}+c_{k}}{2}, c_{k+1}=\frac{c_{k}+d_{k}}{2}, d_{k+1}=\frac{d_{k}+a_{k}}{2}. $$

$A_{k+1},B_{k+1}$ 两个点之间的距离

$$ \begin{aligned} |a_{k+1}-b_{k+1}|&=\frac{1}{2}|a_{k}-c_{k}|=\frac{1}{4}|a_{k-1}+b_{k-1}-c_{k-1}-d_{k-1}| \\ &\le \frac{1}{4}(|a_{k-1}-d_{k-1}|+|b_{k-1}-c_{k-1}|). \end{aligned} $$

同理有

$$ \begin{array}{l} |b_{k+1}-c_{k+1}|\le \frac{1}{4}(|b_{k-1}-a_{k-1}|+|c_{k-1}-d_{k-1}|), \\ |c_{k+1}-d_{k+1}|\le \frac{1}{4}(|c_{k-1}-b_{k-1}|+|d_{k-1}-a_{k-1}|), \\ |d_{k+1}-a_{k+1}|\le \frac{1}{4}(|d_{k-1}-c_{k-1}|+|a_{k-1}-b_{k-1}|). \end{array} $$

用 $S_{k}$ 表示连线 $A_{k}B_{k}C_{k}D_{k}A_{k}$ 的总长度，并将上述四个不等式相加得到 $S_{k+1}\le \frac{1}{2}S_{k-1}$

这表明 $A_{k}B_{k}C_{k}D_{k}A_{k}$ 的总长度 $S_{k}$ 趋于零，从而各个边的长度趋于零，并且任何两点间的距离都趋于零. 又有

$$ a_{k+1}+b_{k+1}+c_{k+1}+d_{k+1}=a_{k}+b_{k}+c_{k}+d_{k}=\ldots =a_{1}+b_{1}+c_{1}+d_{1}=W. $$

因此

$$ a_{k}=W-(b_{k}+c_{k}+d_{k})=\frac{1}{4}[W+(a_{k}-b_{k})+(a_{k}-d_{k})+(a_{k}-c_{k})]. $$

于是 $\lim _{k\to \infty }a_{k}=\frac{W}{4}$ . 同理

$$ \lim_{k\to \infty }b_{k}=\frac{W}{4}, \lim_{k\to \infty }c_{k}=\frac{W}{4}, \lim_{k\to \infty }d_{k}=\frac{W}{4}. $$

这表明所述点列收敛于向径 $\frac{W}{4}$ 所对应的点.

微 分 学

2.1 导数与微分

  - 答 $y^{'}=x^{x}(1+\ln x)$ .

利用对数求导法. 首先 $\ln y=xlnx$ ，两边对 $x$ 求导得到， $\frac{y^{'}}{y}=\ln x+1$ ，解得 $y^{'}=x^{x}(\ln x+1)$ .

或者 $y^{'}=(e^{xlnx})^{'}=e^{xlnx}(xlnx)^{'}=x^{x}(\ln x+1)$ .

- 答 $y^{'}=(\frac{x}{1+x})^{x}(\ln \frac{x}{1+x}+\frac{1}{1+x}).$

利用对数求导法. 首先 $\ln y=x[\ln x-\ln (1+x)]$ ，两边对 $x$ 求导得到

$$ \frac{y^{'}}{y}=[\ln x-\ln (1+x)]+x(\frac{1}{x}-\frac{1}{1+x})=\ln \frac{x}{1+x}+\frac{1}{1+x}, $$

解得

$$ y^{'}=(\frac{x}{1+x})^{x}(\ln \frac{x}{1+x}+\frac{1}{1+x}). $$

或者 $y^{'}=(e^{x(\ln x-\ln (1+x))})^{'}=e^{x(\ln x-\ln (1+x))}[x(\ln x-\ln (1+x))]^{'}=(\frac{x}{1+x})^{x}(\ln \frac{x}{1+x}+\frac{1}{1+x}).$

- 答 $y^{'}=\frac{1}{2}\sqrt{xsinx\cdot \sqrt{1-e^{x}}}[\frac{1}{x}+\cot x-\frac{e^{x}}{2(1-e^{x})}]$ .

利用对数求导法. 首先 $\ln y=\frac{1}{2}(\ln x+\ln \sin x)+\frac{1}{4}\ln (1-e^{x})$ , 两边对 $x$ 求导得到

$$ \frac{y^{'}}{y}=\frac{1}{2}(\frac{1}{x}+\cot x)-\frac{1}{4}\frac{e^{x}}{1-e^{x}}, $$

解得

$$ y^{'}=\frac{1}{2}\sqrt{xsinx\cdot \sqrt{1-e^{x}}}[\frac{1}{x}+\cot x-\frac{e^{x}}{2(1-e^{x})}]. $$

- 答 $y^{'}=a^{x}\ln a+ax^{a-1}+x^{x}(1+\ln x).$

$$ \begin{aligned} y^{'}&=(a^{x})^{'}+(x^{a})^{'}+(x^{x})^{'}+(a^{a})^{'}=a^{x}\ln a+ax^{a-1}+x^{x}(1+\ln x)+0 \\ &=a^{x}\ln a+ax^{a-1}+x^{x}(1+\ln x). \end{aligned} $$

  - 答 $\frac{\partial u}{\partial x}=\frac{z}{y}(\frac{x}{y})^{z-1},\frac{\partial u}{\partial y}=-\frac{zx}{y^{2}}(\frac{x}{y})^{z-1},\frac{\partial u}{\partial z}=(\frac{x}{y})^{z}\ln \frac{x}{y}$ .

- 答 $\frac{\partial u}{\partial x}=y^{z}x^{y^{z}-1},\frac{\partial u}{\partial y}=x^{y^{z}}zy^{z-1}\ln x,\frac{\partial u}{\partial z}=y^{z}x^{y^{z}}\ln x\cdot \ln y.$

- 答 $\frac{\partial z}{\partial x}=(3x+2y-1)^{2x+3y}[3\cdot \frac{2x+3y}{3x+2y-1}+2\cdot \ln (3x+2y-1)]$ ,

$$ \frac{\partial z}{\partial y}=(3x+2y-1)^{2x+3y}[2\cdot \frac{2x+3y}{3x+2y-1}+3\cdot \ln (3x+2y-1)]. $$

将函数 $z=(3x+2y-1)^{2x+3y}$ 取对数得到 $\ln z=(2x+3y)\ln (3x+2y-1)$ ，分别对 $x,y$ 求偏导数得到

$$ \frac{1}{z}\frac{\partial z}{\partial x}=2\ln (3x+2y-1)+3\cdot \frac{2x+3y}{3x+2y-1}, $$

$$ \frac{1}{z}\frac{\partial z}{\partial y}=3\ln (3x+2y-1)+2\cdot \frac{2x+3y}{3x+2y-1}. $$

因此

$$ \frac{\partial z}{\partial x}=(3x+2y-1)^{2x+3y}[3\cdot \frac{2x+3y}{3x+2y-1}+2\cdot \ln (3x+2y-1)], $$

$$ \frac{\partial z}{\partial y}=(3x+2y-1)^{2x+3y}[2\cdot \frac{2x+3y}{3x+2y-1}+3\cdot \ln (3x+2y-1)]. $$

- 答 $\frac{\partial z}{\partial x}=\frac{2xy}{y^{2}+x^{4}},\frac{\partial z}{\partial y}=-\frac{x^{2}}{y^{2}+x^{4}}$ .

$$ \frac{\partial z}{\partial x}=\frac{1}{1+(\frac{x^{2}}{y})^{2}}\cdot \frac{2x}{y}=\frac{2xy}{y^{2}+x^{4}}, \frac{\partial z}{\partial y}=\frac{1}{1+(\frac{x^{2}}{y})^{2}}\cdot (-\frac{x^{2}}{y^{2}})=-\frac{x^{2}}{y^{2}+x^{4}}. $$

  - 答 $-f^{'}(x_{0})$ .

利用导数的定义,将原式变形得到

$$ \lim_{h\to 0}\frac{f(x_{0}-h)-f(x_{0})}{h}=-\lim_{h\to 0}\frac{f(x_{0}+(-h))-f(x_{0})}{-h}=-f^{'}(x_{0}). $$

- 答 $3f^{'}(x_{0})$ .

同(1)得到 $\lim _{h\to 0}\frac{f(x_{0}+3h)-f(x_{0})}{h}=3\lim _{h\to 0}\frac{f(x_{0}+3h)-f(x_{0})}{3h}=3f^{'}(x_{0})$ .

- 答 $2f^{'}(x_{0})$ .

同(1)得到 $\lim _{h\to 0}\frac{f(x_{0}+h)-f(x_{0}-h)}{h}=\lim _{h\to 0}[\frac{f(x_{0}+h)-f(x_{0})}{h}+\frac{f(x_{0}-h)-f(x_{0})}{-h}]=2f^{'}(x_{0}).$

- 答 $-\frac{1}{f^{'}(x_{0})}.$

同(1)得到 $\lim _{x\to 0}\frac{x}{f(x_{0})-f(x_{0}+x)}=-\lim _{h\to 0}\frac{1}{f(x_{0}+x)-f(x_{0})}=-\frac{1}{f^{'}(x_{0})}.$

- 答 $\frac{\partial z}{\partial x}|_{(0,1)}=1,\frac{\partial z}{\partial y}|_{(0,1)}=-1.$

首先 $f(0,1)=0,f(0,y)=\frac{-(y-1)}{1+\sin (y-1)},f(x,1)=\frac{x}{1+\sin x}$ . 因此

$$ \frac{\partial z}{\partial y}|_{(0,1)}=\lim_{y\to 1}\frac{f(0,y)-f(0,1)}{y-1}=\lim_{y\to 1}\frac{-1}{1+\sin (y-1)}=-1, $$

$$ \frac{\partial z}{\partial x}|_{(0,1)}=\lim_{x\to 0}\frac{f(x,1)-f(0,1)}{x}=\lim_{x\to 0}\frac{1}{1+\sin x}=1. $$

- 证 对任意一点 $x$ ，有 $|\frac{f(x+\Delta x)-f(x)}{\Delta x}|\le |\Delta x|^{a-1}$ ，故 $\lim _{\Delta x\to 0}|\frac{f(x+\Delta x)-f(x)}{\Delta x}|=0$ ，因此 $f^{'}(x)=\lim _{\Delta x\to 0}\frac{f(x+\Delta x)-f(x)}{\Delta x}=0.$

这表明 $f^{'}(x)=0$ ，因此 $f(x)$ 是一个常数。

- 证 (必要性) 设 $f(x,y)$ 在点 $(0,0)$ 处可微，则 $f_{x}^{'}(0,0),f_{y}^{'}(0,0)$ 都存在。由于

$$ f_{x}^{'}(0,0)=\lim_{x\to 0}\frac{f(x,0)-f(0,0)}{x}=\lim_{x\to 0}\frac{|x|\varphi (x,0)}{x}, $$

且

$$ \lim_{x\to 0^{+}}\frac{|x|\varphi (x,0)}{x}=\varphi (0,0), \lim_{x\to 0^{-}}\frac{|x|\varphi (x,0)}{x}=-\varphi (0,0), $$

故此 $\varphi (0,0)=0.$

(充分性)若 $\varphi (0,0)=0$ ，易知 $f_{x}^{'}(0,0)=f_{y}^{'}(0,0)=0$ 。因

$$ \frac{f(x,y)-f(0,0)-f_{x}^{'}(0,0)x-f_{y}^{'}(0,0)y}{\sqrt{x^{2}+y^{2}}}=\frac{|x-y|\varphi (x,y)}{\sqrt{x^{2}+y^{2}}}, $$

而

$$ \frac{|x-y|}{\sqrt{x^{2}+y^{2}}}\le \frac{|x|}{\sqrt{x^{2}+y^{2}}}+\frac{|y|}{\sqrt{x^{2}+y^{2}}}\le 2, $$

所以 $\lim _{\begin{array}{l} x\to 0 \\ y\to 0 \end{array}}\frac{|x-y|\varphi (x,y)}{\sqrt{x^{2}+y^{2}}}=0.$ 由定义可知 $f(x,y)$ 在点(0,0)处可微.

- 答 $\frac{1}{(\sqrt{1+nx^{2}})^{3}}$ .

首先利用数学归纳法证明 $f_{n}(x)=\frac{x}{\sqrt{1+nx^{2}}}$ ，进而 $f_{n}^{'}(x)=\frac{1}{(\sqrt{1+nx^{2}})^{3}}$ 。

- 答 $\frac{\partial w}{\partial x}=2xf_{1}^{'}+ye^{xy}f_{2}^{'}$ , $\frac{\partial w}{\partial y}=-2yf_{1}^{'}+xe^{xy}f_{2}^{'}$ .

记 $u=x^{2}-y^{2},v=e^{xy}$ ，利用多元复合函数求导的链式法则，有

$$ \frac{\partial w}{\partial x}=\frac{\partial f}{\partial u}\cdot \frac{\partial u}{\partial x}+\frac{\partial f}{\partial v}\cdot \frac{\partial v}{\partial x}=2xf_{1}^{'}+ye^{xy}f_{2}^{'}, $$

以及

$$ \frac{\partial w}{\partial y}=\frac{\partial f}{\partial u}\cdot \frac{\partial u}{\partial y}+\frac{\partial f}{\partial v}\cdot \frac{\partial v}{\partial y}=-2yf_{1}^{'}+xe^{xy}f_{2}^{'}. $$

- 答 $z=\phi (x)+\varphi (y)$ , 其中 $\phi (x),\varphi (y)$ 可导.

因为 $\frac{\partial ^{2}z}{\partial x\partial y}=\frac{\partial }{\partial y}(\frac{\partial z}{\partial x})$ ，所以由 $\frac{\partial ^{2}z}{\partial x\partial y}=0$ 可以推出 $\frac{\partial z}{\partial x}=h(x)$ ，进而 $z=\phi (x)+\varphi (y)$ ，其中 $\phi (x),\varphi (y)$ 都是可导函数。

- 答 $z=\varphi (x^{2}+y^{2})$

作变量代换 $u=x,v=x^{2}+y^{2}$ ，则

$$ \frac{\partial z}{\partial x}=\frac{\partial z}{\partial u}\cdot \frac{\partial u}{\partial x}+\frac{\partial z}{\partial v}\cdot \frac{\partial v}{\partial x}=\frac{\partial z}{\partial u}+2x\frac{\partial z}{\partial v}, \frac{\partial z}{\partial y}=\frac{\partial z}{\partial u}\cdot \frac{\partial u}{\partial y}+\frac{\partial z}{\partial v}\cdot \frac{\partial v}{\partial y}=2y\frac{\partial z}{\partial v}. $$

代入偏微分方程 $y\frac{\partial z}{\partial x}-x\frac{\partial z}{\partial y}=0$ 并化简得到 $\frac{\partial z}{\partial u}=0$ ，因此 $z=\varphi (v)=\varphi (x^{2}+y^{2})$ ，其中 $\varphi $ 为可导函数.

- 证 (必要性) 假设 $z=f(\frac{x}{y})$ , 令 $u=\frac{x}{y}$ , 则

$$ \frac{\partial z}{\partial x}=f^{'}(u)\frac{1}{y}, \frac{\partial z}{\partial y}=f^{'}(u)(-\frac{x}{y^{2}}). $$

因此

$$ x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}=xf^{'}(u)\frac{1}{y}+yf^{'}(u)(-\frac{x}{y^{2}})=0. $$

(充分性)假设 $x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}=0$ ，令 $u=\frac{x}{y},v=y$ ，则函数 $z=z(x,y)$ 变为 $z=z(uv,v)=f(u,v)$ ，由复合函数微分法得

$$ \frac{\partial z}{\partial x}=f_{u}^{'}\cdot \frac{1}{y}+f_{v}^{'}\cdot 0, \frac{\partial z}{\partial y}=f_{u}^{'}\cdot (-\frac{x}{y^{2}})+f_{v}^{'}\cdot 1. $$

分别代入 $x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}=0$ ，得

$$ \frac{x}{y}f_{u}^{'}-\frac{x}{y}f_{u}^{'}+yf_{v}^{'}=0, $$

即 $f_{v}^{'}=0$ ，这说明 $f$ 只是 $u$ 的函数，即 $z=f(u)$ 或 $z=f(\frac{x}{y})$

  - 答 $2^{20}e^{2x}(x^{2}+20x+95)$ .

记 $u(x)=x^{2},v(x)=e^{2x}$ ，则有 $u^{'}=2x,u^{''}=2,u^{(n)}=0(n\ge 3)$ ，以及 $v^{(n)}=2^{n}e^{2x}(n\ge 0)$ . 由高阶导数的莱布尼茨公式得到

$$ \begin{aligned} y^{(20)}&=(uv)^{(20)}=\sum C_{20}^{i}u^{(i)}v^{(20-i)}=u^{(0)}v^{(20)}+C_{20}^{1}u^{(1)}v^{(19)}+C_{20}^{2}u^{(2)}v^{(18)} \\ &=x^{2}\cdot 2^{20}e^{2x}+20\cdot 2x\cdot 2^{19}e^{2x}+190\cdot 2\cdot 2^{18}e^{2x}=2^{20}e^{2x}(x^{2}+20x+95). \end{aligned} $$

- 答 $(x^{2}+x-380)\cos x+(40x+20)\sin x.$

记 $u(x)=x^{2}+x,v(x)=\cos x$ ，则有 $u^{'}=2x+1,u^{''}=2,u^{(n)}=0(n\ge 3)$ ，以及 $v^{(n)}=$

$$ \cos (x+n\cdot \frac{\pi }{2})(n\ge 0). $$

由高阶导数的莱布尼茨公式得到

$$ \begin{aligned} y^{(20)}&=\sum C_{20}^{i}u^{(i)}v^{(20-i)}=u^{(0)}v^{(20)}+C_{20}^{1}u^{(1)}v^{(19)}+C_{20}^{2}u^{(2)}v^{(18)} \\ &=(x^{2}+x)\cos (x+20\cdot \frac{\pi }{2})+20(2x+1)\cos (x+19\cdot \frac{\pi }{2})+190\cdot 2\cos (x+18\cdot \frac{\pi }{2}) \\ &=(x^{2}+x-380)\cos x+(40x+20)\sin x. \end{aligned} $$

13. (1) 答 0.

由于 $f(x)=x^{4}\tan x$ 是奇函数，因此 $f$ 的2002阶导数一定是奇函数，于是 $f^{(2002)}(0)=0.$

(2) 答 0.

由于 $f(x)=x^{3}\tan x$ 是偶函数，因此 $f$ 的2001阶导数一定是奇函数，于是 $f^{(2001)}(0)=0.$

注 本题利用了导函数的如下性质：奇函数的导数是偶函数，偶函数的导数是奇函数。因此，偶函数的奇数阶导数一定是奇函数；奇函数的偶数阶导数一定是奇函数。而奇函数在 $x=0$ 处的值一定是0。

- 答 $f^{(100)}(0)=-9900\times 97!$ .

方法 1 利用莱布尼茨公式

$$ f^{(100)}(x)=x^{2}[\ln (1+x)]^{(100)}+100[\ln (1+x)]^{(99)}\cdot (2x)+\frac{100\times 99}{2}[\ln (1+x)]^{(98)}\cdot 2. $$

又 $[\ln (1+x)]^{(n)}=(-1)^{n-1}\frac{(n-1)!}{(1+x)^{n}}$ ，故

$$ [\ln (1+x)]^{(98)}=(-1)^{98-1}\frac{97!}{(1+x)^{98}}=-\frac{97!}{(1+x)^{98}}. $$

所以 $f^{(100)}(0)=-9900\times 97!$ .

方法 2 利用泰勒公式

$$ f(x)=x^{3}-\frac{x^{4}}{2}+\frac{x^{5}}{3}-\ldots -\frac{x^{100}}{98}+o(x^{100}), $$

故 $\frac{1}{100!}f^{(100)}(0)=-\frac{1}{98},f^{(100)}(0)=-9900\times 97!$ .

  - 答 $y^{(n)}=\frac{3}{4}\sin (x+n\cdot \frac{\pi }{2})-\frac{3^{n}}{4}\sin (3x+n\cdot \frac{\pi }{2}).$

利用三角恒等式 $sin3x=3\sin x-4\sin ^{3}x$ ，可以得到 $y=\frac{3}{4}\sin x-\frac{1}{4}sin3x$ ，于是由基本公

式有

$$ y^{(n)}=\frac{3}{4}\sin (x+n\cdot \frac{\pi }{2})-\frac{3^{n}}{4}\sin (3x+n\cdot \frac{\pi }{2}). $$

- 答 $y^{(n)}=(-1)^{n}n![\frac{3}{(x-2)^{n+1}}-\frac{2}{(x-1)^{n+1}}]$ .

首先把 $y$ 转化为部分分式 $y=\frac{3}{x-2}-\frac{2}{x-1}$ ，利用基本公式得到

$$ y^{(n)}=(-1)^{n}n![\frac{3}{(x-2)^{n+1}}-\frac{2}{(x-1)^{n+1}}]. $$

- 答 $y^{(n)}=(-1)^{n}n![\frac{3}{(x-1)^{n+1}}+\frac{2}{(x-2)^{n+1}}+\frac{1}{(x-3)^{n+1}}]$ .

首先把 $y$ 转化为部分分式 $y=\frac{3}{x-1}+\frac{2}{x-2}+\frac{1}{x-3}$ ，利用基本公式得到

$$ y^{(n)}=(-1)^{n}n![\frac{3}{(x-1)^{n+1}}+\frac{2}{(x-2)^{n+1}}+\frac{1}{(x-3)^{n+1}}]. $$

- 答 $y^{(n)}=(-1)^{n-1}n![\frac{1}{(x+2)^{n}}+\frac{1}{(x+3)^{n}}]$ .

$y=\ln (x^{2}+5x+6)=ln|x+2|+ln|x+3|$ ，因此

$$ y^{(n)}=(-1)^{n-1}\frac{n!}{(x+2)^{n}}+(-1)^{n-1}\frac{n!}{(x+3)^{n}}=(-1)^{n-1}n![\frac{1}{(x+2)^{n}}+\frac{1}{(x+3)^{n}}]. $$

- 答 当 $n$ 为偶数时 $y^{(n)}(0)=0$ ; 当 $n$ 为奇数时 $y^{(n)}(0)=[(n-2)!!]^{2}$ .

把函数 $y=\arcsin x$ 对 $x$ 求导，得到 $\sqrt{1-x^{2}}y^{'}=1$ . 再对 $x$ 求导得到

$$ \sqrt{1-x^{2}}y^{''}+\frac{-2x}{2\sqrt{1-x^{2}}}y^{'}=0, $$

化简得到 $(1-x^{2})y^{''}-xy^{'}=0$ 利用莱布尼茨公式，把 $(1-x^{2})y^{''}-xy^{'}=0$ 两端对 $x$ 求 $n$ 阶导数得到

$$ (1-x^{2})y^{(n+2)}-(2n+1)xy^{(n+1)}-n^{2}y^{(n)}=0. $$

令 $x=0$ 代入得到 $y^{(n+2)}(0)=n^{2}y^{(n)}(0)$ . 又容易计算出 $y^{(0)}(0)=0,y^{(1)}(0)=1$ . 解这个递推关系式得到：当 $n$ 为偶数时 $y^{(n)}(0)=0$ ；当 $n$ 为奇数时 $y^{(n)}(0)=[(n-2)!!]^{2}$ .

- 证 显然 $f(0)=0$ ，于是有

$$ f^{'}(0)=\lim_{x\to 0}\frac{f(x)-f(0)}{x}=\lim_{x\to 0}\frac{f(x)}{x}=a_{1}+2a_{2}+\ldots +na_{n}. $$

从条件有 $|\frac{f(x)}{x}|\le |\frac{\sin x}{x}|$ ，令 $x\to 0$ 取极限得到 $|a_{1}+2a_{2}+\cdots +na_{n}|\le 1$ .

- 证 当 $x\ne 0$ 时, $g^{'}(x)=\frac{xf^{'}(x)-f(x)}{x^{2}}$ , 这时 $g^{'}$ 显然是连续的.

在点 $x=0$ ，利用洛必达法则得到

$$ g^{'}(0)=\lim_{x\to 0}\frac{g(x)-g(0)}{x-0}=\lim_{x\to 0}\frac{f(x)-xf^{'}(0)}{x^{2}}=\lim_{x\to 0}\frac{f^{'}(x)-f^{'}(0)}{2x}=\frac{1}{2}f^{''}(0). $$

另一方面

$$ \lim_{x\to 0}g^{'}(x)=\lim_{x\to 0}\frac{xf^{'}(x)-f(x)}{x^{2}}=\lim_{x\to 0}\frac{xf^{''}(x)+f^{'}(x)-f^{'}(x)}{2x}=\frac{1}{2}f^{''}(0). $$

故 $g^{'}(x)$ 在点 $x=0$ 连续.

综上函数 g 有一阶连续导数.

- 证 由于反函数的导数等于直接函数导数的倒数,有 $\frac{dx}{dy}=\frac{1}{y}$ ,由链式法则有

$$ \frac{d^{2}x}{dy^{2}}=-\frac{y^{''}}{y^{'2}}\cdot \frac{1}{y^{'}}=-\frac{y^{''}}{y^{'3}}=1. $$

- 证 设 $P(x)=(x-a)^{k}Q(x)$ , 这里 $Q(a)\ne 0$ . 那么

$$ P^{'}(x)=(x-a)^{k-1}[kQ(x)+(x-a)Q^{'}(x)]. $$

记 $h(x)=kQ(x)+(x-a)Q^{'}(x)$ ，那么 $P^{'}(x)=(x-a)^{k-1}h(x)$ ，且 $h(a)=kQ(a)\ne 0$ 。由上面的定义知道 $x-a$ 为 $P^{'}(x)$ 的 $k-1$ 重因式。

  - 答 $\frac{\partial ^{2}u}{\partial x^{2}}=2f^{'}(x^{2}+y^{2}+z^{2})+4x^{2}f^{''}(x^{2}+y^{2}+z^{2})$ .

由 $u=f(x^{2}+y^{2}+z^{2})$ ，利用链式法则有

$$ \frac{\partial u}{\partial x}=2xf^{'}(x^{2}+y^{2}+z^{2}), $$

及

$$ \frac{\partial ^{2}u}{\partial x^{2}}=2f^{'}(x^{2}+y^{2}+z^{2})+4x^{2}f^{''}(x^{2}+y^{2}+z^{2}). $$

- 答 $\frac{\partial ^{2}u}{\partial x\partial y}=f_{2}^{'}+f_{11}^{''}+(x+y)f_{12}^{''}+xyf_{22}^{''}.$

由 $u=f(x+y,xy)$ ，则 $\frac{\partial u}{\partial x}=f_{1}^{'}+yf_{2}^{'}$ ，进而有

$$ \frac{\partial ^{2}u}{\partial x\partial y}=f_{11}^{''}+xf_{12}^{''}+f_{2}^{'}+y(f_{21}^{''}+xf_{22}^{''})=f_{2}^{'}+f_{11}^{''}+(x+y)f_{12}^{''}+xyf_{22}^{''}. $$

- 答 $\frac{\partial u}{\partial x}=f_{1}^{'}+yf_{2}^{'}+yzf_{3}^{'},\frac{\partial u}{\partial y}=xf_{2}^{'}+xzf_{3}^{'},\frac{\partial ^{2}u}{\partial x\partial y}=f_{2}^{'}+zf_{3}^{'}+x(f_{12}^{'}+zf_{13}^{'})+xyf_{22}^{''}+2xyzf_{23}^{''}+xyz^{2}f_{33}^{''}.$

由 $u=f(x,xy,xyz)$ ，得到 $\frac{\partial u}{\partial x}=f_{1}^{'}+yf_{2}^{'}+yzf_{3}^{'}$ ， $\frac{\partial u}{\partial y}=xf_{2}^{'}+xzf_{3}^{'}$ ，注意 $\frac{\partial ^{2}u}{\partial x\partial y}=\frac{\partial ^{2}u}{\partial y\partial x}$ ，进一步有

$$ \begin{aligned} \frac{\partial ^{2}u}{\partial x\partial y}=\frac{\partial }{\partial y}(\frac{\partial u}{\partial x})&=(xf_{12}^{''}+xzf_{13}^{''})+[f_{2}^{'}+y(xf_{22}^{''}+xzf_{23}^{''})] \\ &+[zf_{3}^{'}+yz(xf_{23}^{''}+xzf_{33}^{''})] \\ &=f_{2}^{'}+zf_{3}^{'}+x(f_{12}^{''}+zf_{13}^{''})+xyf_{22}^{''}+2xyzf_{23}^{''}+xyz^{2}f_{33}^{''}. \end{aligned} $$

- 答 $f(x,y)=1+xy+y^{2}$ .

由条件 $\frac{\partial ^{2}f}{\partial y^{2}}=2$ ，可以计算出 $\frac{\partial f}{\partial y}=2y+h(x)$ ，继而又有

$$ f(x,y)=y^{2}+h(x)y+g(x), $$

其中 $h(x),g(x)$ 是两个一元函数。由条件 $f(x,0)=1$ 得到 $g(x)=1$ ，由条件 $f_{y}(x,0)=x$ 得到 $h(x)=x$ ，因此 $f(x,y)=1+xy+y^{2}$ 。

- 答 $f_{y}^{'}(x,x^{2})=-\frac{1}{2}$ .

对 $f(x,x^{2})=1$ 应用链式法则，有 $\frac{d}{dx}f(x,x^{2})=f_{x}^{'}(x,x^{2})+2xf_{y}^{'}(x,x^{2})=0.$ 又 $f_{x}^{'}(x,x^{2})=x$ ，则有

$$ x[1+2f_{y}^{'}(x,x^{2})]=0. $$

因此，当 $x\ne 0$ 时， $f_{y}^{'}(x,x^{2})=-\frac{1}{2}$ . 再由 $f_{y}^{'}$ 的连续性知道，对任意的 $x$ 总有

$$ f_{y}^{'}(x,x^{2})=-\frac{1}{2}. $$

- 答 $a=-2$ .

假定二阶偏导数连续，计算一、二阶偏导数得到

$$ \frac{\partial z}{\partial x}=\frac{\partial z}{\partial u}\frac{\partial u}{\partial x}+\frac{\partial z}{\partial v}\frac{\partial v}{\partial x}=\frac{\partial z}{\partial u}+\frac{\partial z}{\partial v}, $$

$$ \frac{\partial z}{\partial y}=\frac{\partial z}{\partial u}\frac{\partial u}{\partial y}+\frac{\partial z}{\partial v}\frac{\partial v}{\partial y}=\frac{\partial z}{\partial u}\cdot \frac{a}{2\sqrt{y}}+\frac{\partial z}{\partial v}\cdot \frac{1}{\sqrt{y}}=\frac{1}{\sqrt{y}}(\frac{a}{2}\cdot \frac{\partial z}{\partial u}+\frac{\partial z}{\partial v}), $$

$$ \frac{\partial ^{2}z}{\partial x^{2}}=\frac{\partial }{\partial x}(\frac{\partial z}{\partial u})+\frac{\partial }{\partial x}(\frac{\partial z}{\partial v})=\frac{\partial ^{2}z}{\partial u^{2}}+2\frac{\partial ^{2}z}{\partial u\partial v}+\frac{\partial ^{2}z}{\partial v^{2}}, $$

$$ \frac{\partial ^{2}z}{\partial y^{2}}=-\frac{1}{2}y^{-\frac{3}{2}}(\frac{a}{2}\cdot \frac{\partial z}{\partial u}+\frac{\partial z}{\partial v})+\frac{1}{\sqrt{y}}(\frac{\partial ^{2}z}{\partial u^{2}}\cdot \frac{a^{2}}{4\sqrt{y}}+\frac{\partial ^{2}z}{\partial u\partial v}\cdot \frac{a}{\sqrt{y}}+\frac{\partial ^{2}z}{\partial v^{2}}\cdot \frac{1}{\sqrt{y}}). $$

代入方程 $\frac{\partial ^{2}z}{\partial x^{2}}-y\frac{\partial ^{2}z}{\partial y^{2}}-\frac{1}{2}\cdot \frac{\partial z}{\partial y}=0$ ，得到

$$ \frac{\partial ^{2}z}{\partial x^{2}}-y\frac{\partial ^{2}z}{\partial y^{2}}-\frac{1}{2}\cdot \frac{\partial z}{\partial y}=(1-\frac{a^{2}}{4})\frac{\partial ^{2}z}{\partial u^{2}}+(2-a)\frac{\partial ^{2}z}{\partial u\partial v}=0, $$

于是有

$$ {\begin{array}{l} 1-\frac{a^{2}}{4}=0, \\ 2-a\ne 0. \end{array} $$

所以 $a=-2$

由于 $\frac{\partial ^{2}z}{\partial u\partial v}=0$ 的通解为 $z=f(u)+g(v),f,g$ 是可微函数，故原方程的通解为

$$ z=f(x-2\sqrt{y})+g(x+2\sqrt{y}). $$

- 答 $\frac{du}{dx}=f_{1}^{'}+f_{2}^{'}\cos x-\frac{2x\phi _{1}^{'}+\phi _{2}^{'}\cos x}{\phi _{3}^{'}}f_{3}^{'}$ .

将 $y=\sin x$ 代入 $u=f(x,y,z),\phi (x^{2},y,z)=0$ ，得到

$$ u=f(x,\sin x,z),\phi (x^{2},\sin x,z)=0. $$

显然方程 $\phi (x^{2},\sin x,z)=0$ 确定了 $z$ 是 $x$ 的隐含数 $z=z(x)$ ，所以

$$ \frac{du}{dx}=[f(x,\sin x,z)]_{x}^{'}=f_{1}^{'}+f_{2}^{'}\cos x+f_{3}^{'}z_{x}^{'}. $$

又由

$$ [\phi (x^{2},\sin x,z)]_{x}^{'}=\phi _{1}^{'}2x+\phi _{2}^{'}\cos x+\phi _{3}^{'}z_{x}^{'}=0, $$

得到

$$ \frac{du}{dx}=f_{1}^{'}+f_{2}^{'}\cos x-\frac{2x\phi _{1}^{'}+\phi _{2}^{'}\cos x}{\phi _{3}^{'}}f_{3}^{'}. $$

- 答 $x\frac{\partial ^{2}u}{\partial ^{2}x}+y\frac{\partial ^{2}u}{\partial x\partial y}=0.$

令 $v=\frac{x}{y},w=\frac{y}{x}$ ，则 $u=yf(v)+xg(w)$ . 于是

$$ \frac{\partial u}{\partial x}=f^{'}(v)+g(w)-\frac{y}{x}g^{'}(w), $$

$$ \frac{\partial ^{2}u}{\partial x^{2}}=\frac{1}{y}f^{''}(v)+\frac{y^{2}}{x^{3}}g^{''}(w), \frac{\partial ^{2}u}{\partial x\partial y}=-\frac{x}{y^{2}}f^{''}(v)-\frac{y}{x^{2}}g^{''}(w), $$

故 $x\frac{\partial ^{2}u}{\partial ^{2}x}+y\frac{\partial ^{2}u}{\partial x\partial y}=0.$

- 答 $\frac{dy}{dx}=\frac{\sin t}{1-\cos t},\frac{d^{2}y}{dx^{2}}=\frac{1}{a(1-\cos t)^{2}},\frac{d^{3}y}{dx^{3}}=\frac{-2\sin t}{a^{2}(1-\cos t)^{4}}$ .

由参数方程可以得到 ${\begin{aligned} \frac{dx}{dt}&=a(1-\cos t), \\ \frac{dy}{dt}&=asint, \end{aligned}$ 利用参数方程导数的计算公式得到

$$     \backslash frac \{\backslash mathrm\{d\} y\}\{\backslash mathrm\{d\} x\} = \backslash left. \backslash frac \{\backslash mathrm\{d\} y\}\{\backslash mathrm\{d\} t\} \backslash right/ \backslash frac \{\backslash mathrm\{d\} x\}\{\backslash mathrm\{d\} t\} = \backslash frac \{\backslash sin t\}\{1 - \backslash cos t\}.     $$

用同样的方法可以得到 $y$ 对 $x$ 的二阶、三阶导数如下：

$$ \frac{d^{2}y}{dx^{2}}=\frac{d}{dx}(\frac{dy}{dx})=\frac{d}{dt}(\frac{dy}{dx})/\frac{dx}{dt}=\frac{1}{a(1-\cos t)^{2}} $$

及

$$ \frac{d^{3}y}{dx^{3}}=\frac{d}{dx}(\frac{d^{2}y}{dx^{2}})=\frac{d}{dt}(\frac{d^{2}y}{dx^{2}})/\frac{dx}{dt}=\frac{-2\sin t}{a^{2}(1-\cos t)^{4}}. $$

- 答 $\frac{dy}{dx}=\frac{x+my}{mx-y}=\frac{1+mtan\theta }{m-\tan \theta }$ .

把极坐标与直角坐标的关系 ${\begin{array}{l} x=rcos\theta , \\ y=rsin\theta  \end{array}$ 代入极坐标方程 $r=ae^{m\theta }$ ，并取对数得到 $\frac{1}{2}\ln (x^{2}+y^{2})=marctan\frac{y}{x}+\ln a$

利用隐函数微分法对 $x$ 求导得到

$$ \frac{1}{2}\cdot \frac{2x+2yy_{x}^{'}}{x^{2}+y^{2}}=m\cdot \frac{1}{1+(\frac{y}{x})^{2}}\cdot \frac{xy_{x}^{'}-y}{x^{2}}, $$

求出 $y_{x}^{'}$ 得到 $\frac{dy}{dx}=\frac{x+my}{mx-y}=\frac{1+mtan\theta }{m-\tan \theta }$ .

- 答 $\frac{dy}{dx}=\frac{y(xlny-y)}{x(ylnx-x)}.$

使用对数求导法. 方程 $x^{y}=y^{x}$ 两端同时取对数得到 $ylnx=xlny$ ，再对 $x$ 求导得到

$$ y^{'}\ln x+\frac{y}{x}=\ln y+x\cdot \frac{y^{'}}{y}, $$

化简有 $\frac{dy}{dx}=\frac{y(xlny-y)}{x(ylnx-x)}.$

- 答 $\frac{\partial z}{\partial x}=\frac{z}{x(z-1)},\frac{\partial z}{\partial y}=\frac{z}{y(z-1)},\frac{\partial x}{\partial z}=\frac{x(z-1)}{z}$ .

解法1 利用隐函数求导公式.

记 $F(x,y,z)=e^{z}-xyz$ ，则 $F_{x}=-yz,F_{y}=-xz,F_{z}=e^{z}-xy.$ 由 $e^{z}-xy=xy(z-1)$ 可得

$$ \frac{\partial z}{\partial x}=-\frac{F_{x}}{F_{z}}=-\frac{-yz}{e^{z}-xy}=\frac{z}{x(z-1)}, $$

$$ \frac{\partial z}{\partial y}=-\frac{F_{y}}{F_{z}}=-\frac{-xz}{e^{z}-xy}=\frac{z}{y(z-1)}, $$

$$ \frac{\partial x}{\partial z}=-\frac{F_{z}}{F_{x}}=-\frac{e^{z}-xy}{-yz}=\frac{x(z-1)}{z}. $$

解法2 利用微分法. 方程 $e^{z}-xyz=0$ 两端同时微分得到

$$ e^{z}dz-xydz-yzdx-xzdy=0. $$

于是

$$ dz=\frac{yz}{e^{z}-xy}dx+\frac{xz}{e^{z}-xy}dy=\frac{z}{x(z-1)}dx+\frac{z}{y(z-1)}dy, $$

这说明 $\frac{\partial z}{\partial x}=\frac{z}{x(z-1)},\frac{\partial z}{\partial y}=\frac{z}{y(z-1)}$ . 同理得到 $\frac{\partial x}{\partial z}=\frac{x(z-1)}{z}$ .

31. 答 1.

方程 $2\sin (x+2y-3z)=x+2y-3z$ 两端同时求微分得到

$$ 2\cos (x+2y-3z)\cdot (dx+2dy-3dz)=dx+2dy-3dz, $$

化简得到

$$ [2\cos (x+2y-3z)-1]\cdot (dx+2dy-3dz)=0, $$

于是

$$ dz=\frac{1}{3}dx+\frac{2}{3}dy, \frac{\partial z}{\partial x}+\frac{\partial z}{\partial y}=\frac{1}{3}+\frac{2}{3}=1. $$

- 答 $a\frac{\partial z}{\partial x}+b\frac{\partial z}{\partial y}=c.$

解法1 方程 $\Phi (cx-az,cy-bz)=0$ 两端对 $x$ 求偏导数得到

$$ \Phi _{1}^{'}\cdot (c-a\frac{\partial z}{\partial x})+\Phi _{2}^{'}\cdot (-b\frac{\partial z}{\partial x})=0, $$

解得 $\frac{\partial z}{\partial x}=\frac{c\Phi _{1}^{'}}{a\Phi _{1}^{'}+b\Phi _{2}^{'}}.$

同理可以求出 $\frac{\partial z}{\partial y}=\frac{c\Phi _{2}^{'}}{a\Phi _{1}^{'}+b\Phi _{2}^{'}}$ 因此

$$ a\frac{\partial z}{\partial x}+b\frac{\partial z}{\partial y}=a\cdot \frac{c\Phi _{1}^{'}}{a\Phi _{1}^{'}+b\Phi _{2}^{'}}+b\cdot \frac{c\Phi _{2}^{'}}{a\Phi _{1}^{'}+b\Phi _{2}^{'}}=c. $$

解法2 方程 $\Phi (cx-az,cy-bz)=0$ 两端同时微分得到

$$ \Phi _{1}^{'}\cdot (cdx-adz)+\Phi _{2}^{'}\cdot (cdy-bdz)=0, $$

将 $z$ 的微分 $dz$ 解出得

$$ dz=\frac{c\Phi _{1}^{'}}{a\Phi _{1}^{'}+b\Phi _{2}^{'}}dx+\frac{c\Phi _{2}^{'}}{a\Phi _{1}^{'}+b\Phi _{2}^{'}}dy, $$

这样就可以得到

$$ \frac{\partial z}{\partial x}=\frac{c\Phi _{1}^{'}}{a\Phi _{1}^{'}+b\Phi _{2}^{'}}, \frac{\partial z}{\partial y}=\frac{c\Phi _{2}^{'}}{a\Phi _{1}^{'}+b\Phi _{2}^{'}}. $$

因此， $a\frac{\partial z}{\partial x}+b\frac{\partial z}{\partial y}=c.$

解法3 记 $F(x,y,z)=\Phi (cx-az,cy-bz)$ ，则

$$ F_{x}=c\Phi _{1}^{'}, F_{y}=x\Phi _{2}^{'}, F_{z}=-a\Phi _{1}^{'}-b\Phi _{2}^{'}, $$

因此 $a\frac{\partial z}{\partial x}+b\frac{\partial z}{\partial y}=a(-\frac{F_{x}}{F_{z}})+b(-\frac{F_{y}}{F_{z}})=\frac{-ac\Phi _{1}^{'}-bc\Phi _{2}^{'}}{-a\Phi _{1}^{'}-b\Phi _{2}^{'}}=c.$

- 证 由 $f(x,y)$ 的定义可以看到 $f(x,0)=0,f(0,y)=0$ . 由偏导数的定义

$$ f_{x}^{'}(0,0)=\lim_{\Delta x\to 0}\frac{f(\Delta x,0)-f(0,0)}{\Delta x}=0 $$

以及

$$ f_{y}^{'}(0,0)=\lim_{\Delta x\to 0}\frac{f(0,\Delta y)-f(0,0)}{\Delta y}=0. $$

这样就有 $f(x,y)$ 在点 $(0,0)$ 的两个偏导数都是存在的. 当点 $(x,y)$ 沿直线 $y=x$ 趋向于原点 $(0,0)$ 时有

$$ \lim_{\begin{array}{l} x\to 0 \\ y\to 0 \\ y=x \end{array}}f(x,y)=\lim_{\begin{array}{l} x\to 0 \\ y\to 0 \\ y=x \end{array}}\frac{xy}{x^{2}+y^{2}}=\frac{1}{2}, $$

这表明 $f(x,y)$ 在原点不连续.

- 证 因为函数 $xysin\frac{1}{\sqrt{x^{2}+y^{2}}}$ 是初等函数，且定义域为 $(x,y)\ne (0,0),f(x,y)$ 在定义域内一定偏导数存在且

$$ \frac{\partial f}{\partial x}=ysin\frac{1}{\sqrt{x^{2}+y^{2}}}-\frac{x^{2}y}{\sqrt{(x^{2}+y^{2})^{3}}}\cos \frac{1}{\sqrt{x^{2}+y^{2}}}, $$

$$ \frac{\partial f}{\partial y}=xsin\frac{1}{\sqrt{x^{2}+y^{2}}}-\frac{xy^{2}}{\sqrt{(x^{2}+y^{2})^{3}}}\cos \frac{1}{\sqrt{x^{2}+y^{2}}}. $$

在原点处，容易得到 $f_{x}^{'}(0,0)=0,f_{y}^{'}(0,0)=0$ 。因此，偏导数处处存在。

由于 $\lim _{\begin{array}{l} x\to 0 \\ y\to 0 \end{array}}\sin \frac{1}{\sqrt{x^{2}+y^{2}}}=0$ ，但是极限 $\lim _{\begin{array}{l} x\to 0 \\ y\to 0 \end{array}}\frac{x^{2}y}{\sqrt{(x^{2}+y^{2})^{3}}}\cos \frac{1}{\sqrt{x^{2}+y^{2}}}$ 不存在，因此 $\frac{\partial f}{\partial x}$ 在原点不连续。同理， $\frac{\partial f}{\partial y}$ 在原点也不连续。

由上面结果有

$$ f(\Delta x,\Delta y)-f(0,0)=\Delta x\Delta ysin\frac{1}{\sqrt{(\Delta x)^{2}+(\Delta y)^{2}}}. $$

但是 $f_{x}^{'}(0,0)\Delta x+f_{y}^{'}(0,0)\Delta y=0$ 。由微分的定义可以知道，只要 $f(\Delta x,\Delta y)-f(0,0)=\Delta x\Delta ysin\frac{1}{\sqrt{(\Delta x)^{2}+(\Delta y)^{2}}}$ 是 $\sqrt{(\Delta x)^{2}+(\Delta y)^{2}}$ 的高阶无穷小，那么 $f(x,y)$ 就在原点可微。下面证明 $\Delta x\Delta ysin\frac{1}{\sqrt{(\Delta x)^{2}+(\Delta y)^{2}}}=o(\sqrt{(\Delta x)^{2}+(\Delta y)^{2}})$ 。利用显然的不等关系 $\frac{|\Delta x|}{\sqrt{(\Delta x)^{2}+(\Delta y)^{2}}}\le 1$ ，有 $\lim _{\begin{array}{l} \Delta x\to 0 \\ \Delta y\to 0 \end{array}}\frac{\Delta x\Delta y}{\sqrt{(\Delta x)^{2}+(\Delta y)^{2}}}\sin \frac{1}{\sqrt{(\Delta x)^{2}+(\Delta y)^{2}}}=0$ ，即证。

  - 答 $dz=yx^{y-1}dx+x^{y}\ln xdy$ .

把函数 $z$ 化为指数形式 $z=e^{ylnx}$ ，微分得到

$$ dz=e^{ylnx}d(ylnx)=x^{y}(\ln xdy+\frac{y}{x}dx)=yx^{y-1}dx+x^{y}\ln xdy. $$

- 答 $du=\frac{3dx-2dy+dz}{3x-2y+z}.$

直接微分 $u=\ln (3x-2y+z)$ 得到 $du=\frac{3dx-2dy+dz}{2x-2y+z}$ .

  - 答 $dz=\frac{(y^{2}-x^{2})dx-2xydy}{(x^{2}+y^{2})^{2}+x^{2}}$ .

直接微分得到

$$ \begin{aligned} dz&=d(\arctan \frac{x}{x^{2}+y^{2}})=\frac{1}{1+(\frac{x}{x^{2}+y^{2}})^{2}}d(\frac{x}{x^{2}+y^{2}}) \\ &=\frac{1}{1+(\frac{x}{x^{2}+y^{2}})^{2}}\cdot \frac{(x^{2}+y^{2})dx-xd(x^{2}+y^{2})}{(x^{2}+y^{2})^{2}} \\ &=\frac{1}{1+(\frac{x}{x^{2}+y^{2}})^{2}}\cdot \frac{(x^{2}+y^{2})dx-x(2xdx+2ydy)}{(x^{2}+y^{2})^{2}} \\ &=\frac{(y^{2}-x^{2})dx-2xydy}{(x^{2}+y^{2})^{2}+x^{2}}. \end{aligned} $$

- 答 $du=\frac{u^{2}dx+u^{2}dy-z^{2}dz}{u^{2}-2(x+y)u}$ .

将方程 $u^{3}-3(x+y)u^{2}+z^{3}=0$ 两端同时微分得到

$$ 3u^{2}du-6(x+y)udu-3u^{2}(dx+dy)+3z^{2}dz=0, $$

解出 $du$ 得

$$ du=\frac{u^{2}dx+u^{2}dy-z^{2}dz}{u^{2}-2(x+y)u}. $$

- 答 $dz=\frac{yzdx+xzdy}{xy(z-1)}.$

将方程 $e^{z}-xyz=0$ 两端同时微分得到

$$ e^{z}dz-(xydz+yzdx+xzdy)=0, $$

解出 $dz$ 得

$$ dz=\frac{yzdx+xzdy}{e^{z}-xy}=\frac{yzdx+xzdy}{xy(z-1)}. $$

  - 答 $\frac{1}{3}(x^{3}+y^{3}+z^{3})-2xyz+c.$

原表达式变形为

$$ \begin{aligned} du&=(x^{2}-2yz)dx+(y^{2}-2xz)dy+(z^{2}-2xy)dz \\ &=x^{2}dx+y^{2}dy+z^{2}dz-2(yzdx+zxdy+xydz) \\ &=d(\frac{x^{3}}{3})+d(\frac{y^{3}}{3})+d(\frac{z^{3}}{3})-2d(xyz)=d(\frac{1}{3}(x^{3}+y^{3}+z^{3})-2xyz). \end{aligned} $$

所以，原函数为 $u=\frac{1}{3}(x^{3}+y^{3}+z^{3})-2xyz+c.$

- 答 $u=x-\frac{x}{y}+\frac{xy}{z}+c.$

原表达式变形为

$$ \begin{aligned} &du=(1-\frac{1}{y}+\frac{y}{z})dx+(\frac{x}{z}+\frac{x}{y^{2}})dy-\frac{xy}{z^{2}}dz \\ & =dx-\frac{ydx-xdy}{y^{2}}+\frac{yzdx+xzdy-xydz}{z^{2}}=dx-\frac{ydx-xdy}{y^{2}}+\frac{zd(xy)-(xy)dz}{z^{2}} \\ & =dx-d(\frac{x}{y})+d(\frac{xy}{z})=d(x-\frac{x}{y}+\frac{xy}{z}), \end{aligned} $$

所以原函数为 $u=x-\frac{x}{y}+\frac{xy}{z}+c.$

2.2 中值定理与不等式

- 证 构造辅助函数

$$ g(x)=(x^{2}-a^{2})[f(b)-f(a)]-(b^{2}-a^{2})[f(x)-f(a)]. $$

由条件显然 $g(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 内可导，并且 $g(a)=g(b)=0$ 。应用罗尔定理，至少存在一点 $\xi \in (a,b)$ 使得 $g^{'}(\xi )=0$ ，即

$$ 2\xi [f(b)-f(a)]-(b^{2}-a^{2})f^{'}(\xi )=0. $$

- 证 构造辅助函数 $F(x)=f(x)g^{'}(x)-f^{'}(x)g(x)$ ，由条件可以知道 $F(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 内可导，并且 $F(a)=F(b)=0$ . 由罗尔定理，至少存在一点 $\xi \in (a,b)$ ，满足 $F^{'}(\xi )=0$ ，即

$$ f(\xi )g^{''}(\xi )-f^{''}(\xi )g(\xi )=0, $$

变形就是 $\frac{f(\xi )}{g(\xi )}=\frac{f^{''}(\xi )}{g^{''}(\xi )}$ .

- 证 构造辅助函数 $F(x)=(x-b)^{a}f(x),F(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上可导，且 $F(a)=F(b)=0$ ，由罗尔定理知道存在 $\xi \in (a,b)$ 使得

$$ F^{'}(\xi )=a(\xi -b)^{a-1}f(\xi )+(\xi -b)^{a}f^{'}(\xi )=0, $$

移项变形即得 $f(\xi )=\frac{b-\xi }{a}f^{'}(\xi )$ .

- 证 由于 $g(x)$ 在 $[a,b]$ 上连续，因此存在原函数 $G(x)$ ，即 $G^{'}(x)=g(x)$ .

构造辅助函数 $F(x)=e^{-G(x)}f(x)$ ，则 $F(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 内可导，且 $F(a)=F(b)=0$ 。由罗尔定理，存在 $\xi \in (a,b)$ 使得

$$ F^{'}(\xi )=e^{-G(\xi )}f^{'}(\xi )-g(\xi )e^{-G(\xi )}f(\xi )=0, $$

化简即得 $f^{'}(\xi )=g(\xi )f(\xi )$ .

- 证 由条件知道 $f(x)$ 在 $[0,1]$ 上一定是连续的，因此一定存在一点 $c\in (0,1)$ 使得 $f(c)=\frac{1}{2}$ . 在 $[0,c],[c,1]$ 上分别使用拉格朗日中值定理，一定存在 $x_{1}\in (0,c),x_{2}\in (c,1)$ 使得

$$ f(c)-f(0)=cf^{'}(x_{1}), f(1)-f(c)=(1-c)f^{'}(x_{2}). $$

简单计算可以得到 $\frac{1}{f^{'}(x_{1})}+\frac{1}{f^{'}(x_{2})}=2.$

6. 证 构造辅助函数

$$ f(x)=a_{1}\sin x+\frac{a_{2}}{3}sin3x+\ldots +\frac{a_{n}}{2n-1}\sin (2n-1)x. $$

容易验证 $f(0)=f(\frac{\pi }{2})=0$ ，另外

$$ f^{'}(x)=a_{1}\cos x+a_{2}cos3x+\ldots +a_{n}\cos (2n-1)x. $$

对 $f(x)$ 应用罗尔定理得到 $a_{1}\cos x+a_{2}cos3x+\cdots +a_{n}\cos (2n-1)x=0$ 在 $(0,\frac{\pi }{2})$ 上至少有一个实根.

- 证 构造辅助函数 $f(x)=ax^{4}+bx^{3}+cx^{2}-(a+b+c)x,x\in [0,1]$ ，显然 $f(x)$ 在[0,1]上连续，在(0,1)内可导，并且 $f(0)=f(1)=0$ ，由罗尔定理知道至少存在一个 $\xi \in (0,1)$ ，使得 $f^{'}(\xi )=0$ ，即 $4a\xi ^{3}+3b\xi ^{2}+2c\xi -(a+b+c)=0$ ，得结论。

- 证 设 $x=c$ 是曲线 $y=f(x)$ 与 $y=-x^{2}+Bx+C$ 在 $(a,b)$ 内的交点横坐标，作辅助函数 $F(x)=f(x)+x^{2}-Bx-C,$

显然 $F(x)$ 在 $[a,b]$ 上连续且具有二阶导数。简单计算知道 $F(a)=F(b)=F(c)=0$ ，在 $[a,c]$ ， $[c,b]$ 上对 $F(x)$ 应用罗尔定理得到，存在 $\xi _{1}\in (a,c),\xi _{2}\in (c,b)$ 使得 $F^{'}(\xi _{1})=F^{'}(\xi _{2})=0$ ，在区间 $[\xi _{1},\xi _{2}]$ 上再使用罗尔定理得到存在 $\xi \in (a,b)$ 使得 $F^{''}(\xi )=0$ ，由于 $F^{''}(x)=f^{''}(x)+2$ ，这样就有 $f^{''}(\xi )=-2$ 。

- 证 构造辅助函数 $F(x)=e^{x}f(x)$ ，则 $F(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 内可导，且 $F(a)=e^{a},F(b)=e^{b}$ . 在区间 $[a,b]$ 分别对函数 $F(x)$ 与 $e^{x}$ 使用拉格朗日中值定理得到

$$ \frac{e^{b}-e^{a}}{b-a}=\frac{F(b)-F(a)}{b-a}=F^{'}(\eta )=e^{\eta }[f(\eta )+f^{'}(\eta )] $$

及

$$ \frac{e^{b}-e^{a}}{b-a}=e^{\xi }, $$

其中 $\xi ,\eta \in (a,b)$ . 两个等式比较得到 $e^{\eta }[f(\eta )+f^{'}(\eta )]=e^{\xi }$ .

- 证 首先应用罗尔定理可以知道 $f^{'}(x)$ 在(0,1)内至少有一个零点 $\eta $ . 构造辅助函数

$$ F(x)=(x-1)^{2}f^{'}(x), $$

显然 $F(x)$ 在 $[\eta ,1]$ 上连续，在 $(\eta ,1)$ 内可导，并且 $F(\eta )=F(1)=0$ 。由罗尔定理，存在一点 $\xi \in (\eta ,1)$ ，使得

$$ F^{'}(\xi )=2(\xi -1)f^{'}(\xi )+(\xi -1)^{2}f^{''}(\xi )=0, $$

证化简即得 $2f^{'}(\xi )+(\xi -1)f^{''}(\xi )=0$ .

- 证 (用反证法) 设 $f(x)$ 在区间 $I$ 上可导, 假设 $x_{0}\in I$ 是 $f^{'}(x)$ 的第一类间断点. 不妨设右极限

$$ \lim_{x\to x_{0}^{+}}f^{'}(x)=A\ne f^{'}(x_{0}). $$

由导数的定义可知 $\lim _{x\to x_{0}^{+}}\frac{f(x)-f(x_{0})}{x-x_{0}}=f^{'}(x_{0})$ . 另一方面由拉格朗日中值定理, 存在 $\xi $ 介于 $x$ 与 $x_{0}$ 之间使得

$$ f(x)-f(x_{0})=f^{'}(\xi )(x-x_{0}). $$

于是

$$ \lim_{x\to x_{0}^{+}}\frac{f(x)-f(x_{0})}{x-x_{0}}=\lim_{\xi \to x_{0}^{+}}f^{'}(\xi )=A\ne f^{'}(x_{0}), $$

这两个式子是矛盾的，因此 $x_{0}$ 不是 $f^{'}(x)$ 的第一类间断点.

  - 答 $\frac{2}{\pi }$ .

由拉格朗日中值定理得到

$$ x^{2}\ln \frac{\arctan (x+1)}{\arctan x}=x^{2}[\ln \arctan (x+1)-\ln \arctan x]=x^{2}\cdot \frac{1}{\arctan \xi }\cdot \frac{1}{1+\xi ^{2}}, $$

其中 $x<\xi <x+1$ ，因此

$$ \lim_{x\to +\infty }x^{2}\ln \frac{\arctan (x+1)}{\arctan x}=\lim_{x\to +\infty }x^{2}\cdot \frac{1}{\arctan \xi }\cdot \frac{1}{1+\xi ^{2}}=\frac{2}{\pi }. $$

- 答 1.

对函数 $\tan t$ 在区间 $[\sin x,\tan x](0<x<\frac{\pi }{2})$ 上应用拉格朗日中值定理，得存在 $\xi \in (\sin x,\tan x)$ ，使得

$$ \frac{\tan (\tan x)-\tan (\sin x)}{\tan x-\sin x}=\sec ^{2}\xi . $$

又显然有 $\lim _{x\to 0^{+}}\xi =0$ ，因此

$$ \lim_{x\to 0^{+}}\frac{\tan (\tan x)-\tan (\sin x)}{\tan x-\sin x}=\lim_{x\to 0^{+}}\sec ^{2}\xi =1. $$

- 证作函数 $y=2^{x}-x^{2}-1$ ，那么

$$ y^{'}=2^{x}ln2-2x, y^{''}=2^{x}(ln2)^{2}-2, y^{'''}=2^{x}(ln2)^{3}>0. $$

如果 $y$ 有四个不同的零点, 那么反复使用罗尔定理可以得到 $y^{''}$ 至少有一个零点. 因此, $y$ 至多有三个不同的零点. 另一方面, $x=0,1$ 显然是 $y$ 的两个零点. 此外 $y(4)=-1,y(5)=6$ , 由零点存在定理, $y$ 在 $(4,5)$ 之间有一个零点. 从而函数至少有三个不同的零点. 综上, 方程 $2^{x}=x^{2}+1$ 有且仅有三个实根.

- 证 若 $x_{1}<x_{2}$ 是 $f(x)$ 的两个零点, 但是在它们之间没有 $g(x)$ 的零点, 那么考虑函数 $F(x)=\frac{f(x)}{g(x)}$ . 此时, $g(x_{1})g(x_{2})$ 都不为零, 否则与条件 $f^{'}(x)g(x)-f(x)g^{'}(x)\ne 0$ 矛盾. 因此 $F(x)$ 在 $[x_{1},x_{2}]$ 上连续且可导, 并且 $F(x_{1})=F(x_{2})=0$ , 由罗尔定理, 至少存在一点 $\xi \in (x_{1},x_{2})$ 使得

$$ F^{'}(\xi )=\frac{f^{'}(\xi )g(\xi )-f(\xi )g^{'}(\xi )}{g^{2}(\xi )}=0. $$

这又与已知条件 $f^{'}(x)g(x)-f(x)g^{'}(x)\ne 0$ 矛盾，因此，在 $f(x)$ 的两个零点之间至少有一个 $g(x)$ 的零点.

  - 答 原式 $=2x-2x^{2}+\frac{8}{3}x^{3}+o(x^{3})$ .

由泰勒公式的代换法，将展开式 $\ln (1+x)=x-\frac{x^{2}}{2}+\frac{x^{3}}{3}+o(x^{3})$ 中的 $x$ 换为 $2x$ ，则

$$ \ln (1+2x)=2x-2x^{2}+\frac{8}{3}x^{3}+o(x^{3}). $$

- 答 原式 $=1+x-\frac{1}{3}x^{3}+o(x^{3})$ .

由泰勒公式的乘法

$$ e^{x}\cos x=(1+x+\frac{1}{2}x^{2}+\frac{1}{6}x^{3}+o(x^{3}))(1-\frac{1}{2}x^{2}+o(x^{3}))=1+x-\frac{1}{3}x^{3}+o(x^{3}). $$

- 答 原式 $=1-\frac{1}{2}x-\frac{1}{8}x^{2}-\frac{1}{16}x^{3}+o(x^{3})$ .

由泰勒公式的除法 $\frac{\cos x}{\sqrt{1+x}}=\frac{1+0x-\frac{1}{2}x^{2}+0x^{3}+o(x^{3})}{1+\frac{1}{2}x-\frac{1}{8}x^{2}+\frac{1}{16}x^{3}+o(x^{3})}$ ，做长除法如下

$$ \begin{aligned} &1+\frac{1}{2}x-\frac{1}{8}x^{2}+\frac{1}{16}x^{3}+o(x^{3})\sqrt{(1+0\cdot x-\frac{1}{2}x^{2}+0\cdot x^{3}+o(x^{3})} \\ &\frac{1+\frac{1}{2}x-\frac{1}{8}x^{2}+\frac{1}{16}x^{3}+o(x^{3})}{-\frac{1}{2}x-\frac{3}{8}x^{2}-\frac{1}{16}x^{3}+o(x^{3})} \\ &\frac{-\frac{1}{2}x-\frac{1}{4}x^{2}+\frac{1}{16}x^{3}+o(x^{3})}{-\frac{1}{8}x^{2}-\frac{1}{8}x^{3}+o(x^{3})} \\ &\frac{-\frac{1}{8}x^{2}-\frac{1}{16}x^{3}+o(x^{3})}{-\frac{1}{16}x^{3}+o(x^{3})} \\ &\frac{-\frac{1}{16}x^{3}+o(x^{3})}{o(x^{3})} \end{aligned} $$

于是 $\frac{\cos x}{\sqrt{1+x}}=1-\frac{1}{2}x-\frac{1}{8}x^{2}-\frac{1}{16}x^{3}+o(x^{3})$ .

  - 答 $\frac{1}{6}$ .

$$ \begin{aligned} \lim_{x\to 0}\frac{x(e^{x}+1)-2(e^{x}-1)}{\sin ^{3}x}&=\lim_{x\to 0}\frac{x(1+x+\frac{x^{2}}{2}+o(x^{2})+1)-2(1+x+\frac{x^{2}}{2}+\frac{x^{3}}{6}+o(x^{3})-1)}{(x+o(x))^{3}} \\ &=\lim_{x\to 0}\frac{\frac{x^{3}}{6}+o(x^{3})}{x^{3}+o(x^{3})}=\frac{1}{6}. \end{aligned} $$

- 答 $\frac{1}{2}$ .

$$ \begin{aligned} &\lim_{x\to 0}[\frac{1}{\ln (1+x)}-\frac{1}{x}]=\lim_{x\to 0}\frac{x-\ln (1+x)}{xln(1+x)}=\lim_{x\to 0}\frac{x-(x-\frac{x^{2}}{2}+o(x^{2}))}{x(x+o(x))} \\ &  =\lim_{x\to 0}\frac{\frac{x^{2}}{2}+o(x^{2})}{x^{2}+o(x^{2})}=\frac{1}{2}. \end{aligned} $$

- 答 $\frac{1}{6}$ .

由麦克劳林公式得到

$$ \begin{aligned} \cos sinx&=1-\frac{1}{2}\sin ^{2}x+\frac{1}{24}\sin ^{4}x+o(\sin ^{4}x) \\ &=1-\frac{1}{2}(x-\frac{1}{6}x^{3}+o(x^{3}))^{2}+\frac{1}{24}(x+o(x))^{4}+o(x^{4}) \\ &=1-\frac{1}{2}x^{2}+\frac{5}{24}x^{4}+o(x^{4}), \end{aligned} $$

因此

$$ \lim_{x\to 0}\frac{\cos sinx-\cos x}{x^{4}}=\lim_{x\to 0}\frac{1-\frac{1}{2}x^{2}+\frac{5}{24}x^{4}+o(x^{4})-(1-\frac{1}{2}x^{2}+\frac{1}{24}x^{4}+o(x^{4}))}{x^{4}}=\frac{1}{6}. $$

或者

$$ \lim_{x\to 0}\frac{\cos sinx-\cos x}{x^{4}}=\lim_{x\to 0}(\frac{1-\frac{1}{2}\sin ^{2}x-\cos x}{x^{4}}+\frac{\frac{1}{24}\sin ^{4}x}{x^{4}}+\frac{o(\sin ^{4}x)}{x^{4}})=\frac{1}{8}+\frac{1}{24}=\frac{1}{6}. $$

- 答 $\frac{1}{6}$ .

$$ \begin{aligned} &(x^{3}-x^{2}+\frac{x}{2})e^{\frac{1}{x}}=(x^{3}-x^{2}+\frac{x}{2})(1+\frac{1}{x}+\frac{1}{2}\cdot \frac{1}{x^{2}}+\frac{1}{6}\cdot \frac{1}{x^{3}}+o(\frac{1}{x^{3}})) \\ &  =x^{3}+\frac{1}{6}+o(1), \end{aligned} $$

$$ \sqrt{x^{6}+1}=x^{3}(1+\frac{1}{x^{6}})^{\frac{1}{2}}=x^{3}(1+\frac{1}{2}\cdot \frac{1}{x^{6}}+o(\frac{1}{x^{6}}))=x^{3}+o(1), $$

其中 $o(1)$ 表示 $x\to \infty $ 时的无穷小. 因此

$$ \lim_{x\to +\infty }((x^{3}-x^{2}+\frac{x}{2})e^{\frac{1}{x}}-\sqrt{x^{6}+1})=\lim_{x\to +\infty }(x^{3}+\frac{1}{6}+o(1)-x^{3}+o(1))=\frac{1}{6}. $$

- 答 $-\frac{1}{972}$ .

$$ \sin ^{4}3x\sim 3^{4}x^{4},e^{x}=1+x+\frac{x^{2}}{2!}+\frac{x^{3}}{3!}+\frac{x^{4}}{4!}+o(x^{4}),\sin x=x-\frac{x^{3}}{3!}+o(x^{4}) $$

$$ \begin{aligned} &\sin (e^{x}-1)=(x+\frac{x^{2}}{2!}+\frac{x^{3}}{3!}+\frac{x^{4}}{4!})-\frac{1}{3!}(x+\frac{x^{2}}{2!}+\frac{x^{3}}{3!}+\frac{x^{4}}{4!})^{3}+o(x^{4}) \\ &  =(x+\frac{x^{2}}{2!}+\frac{x^{3}}{3!}+\frac{x^{4}}{4!})-\frac{1}{3!}(x^{3}+\frac{3}{2}x^{4})+o(x^{4}) \\ &  =x+\frac{x^{2}}{2}-\frac{5}{24}x^{4}+o(x^{4}), \end{aligned} $$

$$ e^{\sin x}-1=(x-\frac{x^{3}}{3!})+\frac{(x-\frac{x^{3}}{3!})^{2}}{2!}+\frac{(x-\frac{x^{3}}{3!})^{3}}{3!}+\frac{(x-\frac{x^{3}}{3!})^{4}}{4!}+o(x^{4}) $$

$$ \begin{array}{l} =(x-\frac{x^{3}}{3!})+(\frac{x^{2}}{2!}-\frac{x^{4}}{6})+\frac{x^{3}}{3!}+\frac{x^{4}}{4!}+o(x^{4}) \\ =x+\frac{x^{2}}{2}-\frac{3}{24}x^{4}+o(x^{4}). \end{array} $$

因此， $\lim _{x\to 0}\frac{\sin (e^{x}-1)-(e^{\sin x}-1)}{\sin ^{43}x}=\lim _{x\to 0}\frac{-\frac{1}{12}x^{4}+o(x^{4})}{81x^{4}}=-\frac{1}{972}.$

- 答 $\frac{1}{12}$ .

由于

$$ \begin{aligned} \ln (1+x)\ln (1-x)&=(x-\frac{1}{2}x^{2}+\frac{1}{3}x^{3}+o(x^{3}))(-x-\frac{1}{2}x^{2}-\frac{1}{3}x^{3}+o(x^{3})) \\ &=-x^{2}-\frac{5}{12}x^{4}+o(x^{4}), \end{aligned} $$

$$ \ln (1-x^{2})=-x^{2}-\frac{1}{2}x^{4}+o(x^{4}), $$

所以

$$ \lim_{x\to 0}\frac{\ln (1+x)\ln (1-x)-\ln (1-x^{2})}{x^{4}}=\lim_{x\to 0}\frac{\frac{1}{12}x^{4}+o(x^{4})}{x^{4}}=\frac{1}{12}. $$

  - 答 $\frac{1}{\sqrt{e}}$ .

利用泰勒公式. $\lim _{n\to \infty }\frac{(1+\frac{1}{n})^{n^{2}}}{e^{n}}=\lim _{n\to \infty }\frac{e^{n^{2}\ln (1+\frac{1}{n})}}{e^{n}}=\lim _{n\to \infty }\frac{e^{n^{2}[\frac{1}{n}-\frac{1}{2n^{2}}+o(\frac{1}{n^{2}})]}}{e^{n}}=\lim _{n\to \infty }e^{-\frac{1}{2}+o(1)}=\frac{1}{\sqrt{e}},$ 其中“ $o(1)$ ”表示 $n\to \infty $ 时为无穷小.

- 答 $2\pi .$

利用泰勒公式. $e=1+1+\frac{1}{2!}+\ldots +\frac{1}{(n+1)!}+\frac{e^{\theta }}{(n+2)!}$ ，其中 $0<\theta <1$ 因此

$2\pi en!=2k\pi +\frac{2\pi }{n+1}+o(\frac{1}{n})$ , 其中 $k$ 是正整数.

进一步有

$$ \lim_{n\to \infty }nsin(2\pi en!)=\lim_{n\to \infty }nsin(2k\pi +\frac{2\pi }{n+1}+o(\frac{1}{n}))=\lim_{n\to \infty }nsin(\frac{2\pi }{n+1}+o(\frac{1}{n}))=2\pi . $$

- 证 利用泰勒公式将 $f(0),f(1)$ 在点 $x=c$ 展开得到

$$ f(1)=f(c)+f^{'}(c)(1-c)+\frac{f^{''}(\xi )}{2}(1-c)^{2}, $$

$$ f(0)=f(c)+f^{'}(c)(0-c)+\frac{f^{''}(\eta )}{2}(0-c)^{2}, $$

其中 $\xi ,\eta \in (0,1)$ . 两式相减得到

$$ f(1)-f(0)=f^{'}(c)+\frac{f^{''}(\xi )}{2}(1-c)^{2}-\frac{f^{''}(\eta )}{2}c^{2}. $$

因此

$$ f^{'}(c)=f(1)-f(0)-\frac{f^{''}(\xi )}{2}(1-c)^{2}+\frac{f^{''}(\eta )}{2}c^{2}, $$

取绝对值得到

$$ |f^{'}(c)|\le |f(1)|+|f(0)|+\frac{|f^{''}(\xi )|}{2}(1-c)^{2}+\frac{|f^{''}(\eta )|}{2}c^{2}\le 2a+\frac{b}{2}[(1-c)^{2}+c^{2}]. $$

在 $[0,1]$ 上 $(1-c)^{2}+c^{2}=2c^{2}-2c+1=2(c-\frac{1}{2})^{2}+\frac{1}{2}\le 1.$ 这样就得到 $|f^{'}(c)|\le 2a+\frac{b}{2}$ .

- 证 利用泰勒公式把 $f(0),f(1)$ 在点 $x=\frac{1}{2}$ 处展开得到

$$ f(0)=f(\frac{1}{2})+f^{'}(\frac{1}{2})(0-\frac{1}{2})+\frac{1}{2}f^{''}(\frac{1}{2})(0-\frac{1}{2})^{2}+\frac{1}{6}f^{'''}(\xi _{1})(0-\frac{1}{2})^{3}, $$

$$ \xi _{1}\in (0,\frac{1}{2}); $$

$$ f(1)=f(\frac{1}{2})+f^{'}(\frac{1}{2})(1-\frac{1}{2})+\frac{1}{2}f^{''}(\frac{1}{2})(1-\frac{1}{2})^{2}+\frac{1}{6}f^{'''}(\xi _{2})(1-\frac{1}{2})^{3}, $$

$$ \xi _{2}\in (\frac{1}{2},1). $$

两式相减并注意到 $f(0)=1,f(1)=2,f^{'}(\frac{1}{2})=0$ ，就有 $f^{'''}(\xi _{1})+f^{'''}(\xi _{2})=48$ ，这表明至少存在一点 $\xi \in (0,1)$ ，使得 $|f^{'''}(\xi )|\ge 24$ .

- 证 设 $f(x)$ 在点 $x_{0}$ 取得最小值，即 $f(x_{0})=-1$ . 显然 $x_{0}$ 一定在区间 $[0,\frac{1}{2}]$ ， $[\frac{1}{2},1]$ 中的至少一个，不失一般性地设 $x_{0}\in [0,\frac{1}{2}]$ ，那么由泰勒公式得到

$$ f(0)=f(x_{0})+f^{'}(x_{0})(0-x_{0})+\frac{f^{''}(\xi )}{2}(0-x_{0})^{2}=-1+\frac{x_{0}^{2}}{2}f^{''}(\xi ), $$

其中 $\xi \in (0,\frac{1}{2})$ . 显然 $x_{0}^{2}\le \frac{1}{4}$ , 因此 $f^{''}(\xi )\ge 16$ .

- 证 设 $|f(c)|$ 是 $|f(x)|$ 的最大值, $a<c<b$ , 则 $f^{'}(c)=0$ . 在 $c$ 和 $a$ 点将 $f(x)$ 展开为泰勒公式, 对于 $a<x<c$ 有

$$ f(x)=f(c)+\frac{f^{''}(\xi _{1})}{2}(x-c)^{2}, $$

$$ f(x)=\frac{f^{''}(\xi _{2})}{2}(x-a)^{2}. $$

由 $(*)$ 式可得

$$ |f(x)-f(c)|\le \frac{M}{2}(x-c)^{2}. $$

由（**）式可得

$$ |f(x)|\le \frac{M}{2}(x-a)^{2}. $$

于是

$$ |f(c)|\le \frac{M}{2}[(x-a)^{2}+(x-c)^{2}]\le \frac{M}{4}(c-a)^{2}. $$

同理可得

$$ |f(c)|\le \frac{M}{4}(b-c)^{2}. $$

最后

$$ |f(c)|\le \min \{\frac{M}{4}(c-a)^{2},\frac{M}{4}(b-c)^{2}\}\le \frac{M}{16}(b-a)^{2}. $$

- 证 设在 $t$ 时刻质点 $M$ 距离点 $A$ 为 $f(t),0\le t\le T$ . 由条件知道 $f(0)=0,f(T)=S$ 且 $f^{'}(0)=f^{'}(T)=0$ .

利用泰勒公式把 $f(\frac{T}{2})$ 在 $t=0,T$ 分别展开有

$$ f(\frac{T}{2})=f(0)+\frac{T}{2}f^{'}(0)+\frac{T^{2}}{8}f^{''}(\xi )=\frac{T^{2}}{8}f^{''}(\xi ), $$

$$ f(\frac{T}{2})=f(T)-\frac{T}{2}f^{'}(T)+\frac{T^{2}}{8}f^{''}(\eta )=S+\frac{T^{2}}{8}f^{''}(\eta ), $$

其中 $\xi ,\eta \in (0,T)$ . 两式相减得到 $S=\frac{T^{2}}{8}[f^{''}(\xi )-f^{''}(\eta )]$ , 利用绝对值不等式得到

$$ |S|=\frac{T^{2}}{8}|f^{''}(\xi )-f^{''}(\eta )|\le \frac{T^{2}}{8}[|f^{''}(\xi )|+|f^{''}(\eta )|]\le \frac{T^{2}}{4}\max_{t\in [0,T]}\{|f^{''}(t)|\}, $$

这样就得到 $\max _{t\in [0,T]}\{|f^{''}(t)|\}\ge \frac{4S}{T^{2}}.$

- 证 由于 $p(x)$ 是 $n$ 次多项式, 所以 $p^{(k)}(x)=0,k>n$ . 若 $x>a$ , 将 $p(x)$ 在点 $x=a$ 展开得到

$$ p(x)=p(a)+p^{'}(a)(x-a)+\frac{p^{''}(a)}{2!}(x-a)^{2}+\ldots +\frac{p^{(n)}(a)}{n!}(x-a)^{n}, $$

由条件可以看到 $p(x)>0$ ，所以方程 $p(x)=0$ 的实根不超过 $a$ .

  - 证 方法 1 作函数 $f(x)=\ln (1+x),x\ge 0$ . 在闭区间 $[0,x]$ 上，对 $f(x)$ 应用拉格朗日定理得到

$$ \frac{\ln (1+x)}{x}=\frac{1}{1+\xi }<1, $$

其中 $0<\xi <x$ ，即有 $\ln (1+x)<x$ .

方法2 作函数 $f(x)=x-\ln (1+x),x\ge 0$ ，则当 $x>0$ 时， $f^{'}(x)=\frac{x}{1+x}>0$ ，这表明 $f(x)$ 在 $x>0$ 时是严格单调增加的，又 $f(0)=0$ ，因此 $f(x)=x-\ln (1+x)>0$ ，即 $\ln (1+x)<x$ .

- 证 方法1 在区间 $[0,x]$ 上考虑函数 $f(x)=e^{x}-1-x$ 与 $g(x)=x^{2}$ ，容易验证这两个函数及其导数都满足柯西中值定理的条件，并且 $f(0)=g(0)=f^{'}(0)=g^{'}(0)=0$ ，对它

们连续使用两次柯西中值定理得到

$$ \frac{f(x)}{g(x)}=\frac{f^{'}(\xi _{1})}{g^{'}(\xi _{1})}=\frac{f^{''}(\xi _{2})}{g^{''}(\xi _{2})}=\frac{e^{\xi _{2}}}{2}, $$

其中 $0<\xi _{2}<\xi _{1}<x$ 。显然， $e^{\xi _{2}}>1$ ，于是 $\frac{f(x)}{g(x)}>\frac{1}{2}$ ，即 $e^{x}>1+x+\frac{x^{2}}{2}$ 。

方法2 作函数 $f(x)=e^{x}-1-x-\frac{x^{2}}{2},x\ge 0$ ，则 $f^{'}(x)=e^{x}-1-x,f^{''}(x)=e^{x}-1$ . 当 $x>0$ 时，有 $f^{''}(x)>0$ ，所以 $f^{'}(x)$ 是严格单调增加的函数。又 $f^{'}(0)=0$ ，因此 $f^{'}(x)>0$ ，这又表明 $f(x)$ 也是单调增加的， $f(0)=0$ ，所以 $f(x)>0$ ，即 $e^{x}>1+x+\frac{x^{2}}{2}$ .

- 证作函数 $F(x)=e^{x}f(x)$ ，则 $F(x)$ 与 $f(x)$ 有相同的零点。因 $F^{'}(x)=e^{x}[f(x)+f^{'}(x)]>0$ ，这表明 $F(x)$ 是严格单调增加的，因此最多只有一个实根。即 $f(x)$ 也最多只有一个实根。

- 证 如果 $f(x)$ 的导数 $f^{'}(x)$ 在区间 $I$ 上的取值可正可负, 那么由导数的达布定理可以知道至少有一点导数为零, 与条件矛盾. 因此, 当 $f(x)$ 的导数 $f^{'}(x)$ 在区间 $I$ 上恒不为零时, 必有导数 $f^{'}(x)$ 保持同号, 这时 $f(x)$ 必然是严格单调的.

- 证 设 $y=\arctan x+\frac{1}{x}-\frac{\pi }{2}(x>0)$ ，则 $y^{'}=\frac{1}{1+x^{2}}-\frac{1}{x^{2}}=-\frac{1}{x^{2}(1+x^{2})}<0$ ，即在区间 $(0,+\infty )$ 上函数 $y$ 单调递减。又 $\lim _{x\to +\infty }y=\lim _{x\to +\infty }(\arctan x+\frac{1}{x}-\frac{\pi }{2})=0$ ，所以 $y=\arctan x+\frac{1}{x}-\frac{\pi }{2}>0(x>0)$ ，即 $\arctan x+\frac{1}{x}>\frac{\pi }{2}$ 。

- 证 该不等式等价于 $-\frac{1}{2}<\frac{\cos x-1}{x^{2}}<-\frac{1}{\pi }$ . 对函数 $\cos t$ 与 $t^{2}$ 在区间 $[0,x]$ 上使用柯西中值定理, 得到至少有一点 $\xi \in (0,x)$ , 使得 $\frac{\cos x-cos0}{x^{2}-0}=\frac{-\sin \xi }{2\xi }$ , 利用已知的不等式即得到结论.

- 证 在区间 $0\le x<\frac{\pi }{2}$ 上构造辅助函数 $f(x)=2\sin x+\tan x-3x$ ，则

$$ f^{'}(x)=2\cos x+\sec ^{2}x-3=\sec ^{2}x(2\cos ^{3}x-3\cos ^{2}x+1). $$

考虑函数 $g(x)=2\cos ^{3}x-3\cos ^{2}x+1,0\le x<\frac{\pi }{2}$ , 则在 $0<x<\frac{\pi }{2}$ 时

$$ g^{'}(x)=-6\cos ^{2}xsinx+6\cos xsinx=6\sin xcosx(1-\cos x)>0. $$

因此 $g(x)$ 在 $0\le x<\frac{\pi }{2}$ 上严格单调增加，又 $g(0)=0$ ，因此 $g(x)>0$ .

由这个结论可以得到在 $0\le x<\frac{\pi }{2}$ 时， $f^{'}(x)>0$ ，那么 $f(x)$ 也是严格单调增加的。又 $f(0)=0$ ，因此

$$ f(x)=2\sin x+\tan x-3x>0. $$

- 证 本题即证当 $0<x<1$ 时， $(1-x)e^{2x}-(1+x)<0$ 。作辅助函数 $f(x)=(1-x)e^{2x}-(1+x),x\in [0,1)$ ，于是有

$$ f^{'}(x)=-e^{2x}+2(1-x)e^{2x}-1=(1-2x)e^{2x}-1, $$

$$ f^{''}(x)=-2e^{2x}+2(1-2x)e^{2x}=-4xe^{2x}<0, $$

即 $f^{'}(x)$ 在区间 $(0,1)$ 内单调减少，而 $f^{'}(0)=0$ ，故当 $x>0$ 时， $f^{'}(x)<0$ 。因而 $f(x)$ 在区间 $(0,1)$ 内单调减少，即 $f(x)<f(0)=0$ ，于是有 $(1-x)e^{2x}-(1+x)<0$ ，即 $\frac{1-x}{1+x}<e^{-2x},x\in (0,1)$ .

- 证作辅助函数 $F(x)=f(x)-x$ ，则

$$ F^{'}(x)=f^{'}(x)-1, F^{''}(x)=f^{''}(x)\ge 0, $$

这表明 $F^{'}(x)$ 是单调增加的，条件 $\lim _{x\to 0}\frac{f(x)}{x}=1$ 蕴涵 $f(0)=0$ ，因此 $f^{'}(0)=1,F^{'}(0)=0.$ 于是有当 $x<0$ 时， $F^{'}(x)\le 0,F(x)$ 单调下降；当 $x>0$ 时， $F^{'}(x)\ge 0,F(x)$ 单调增加．也就是说 $x=0$ 是函数 $F(x)$ 的最小值点，又 $F(0)=0$ ，因此 $F(x)\ge 0$ ，即 $f(x)\ge x$

- 证 由于 $f(x)=\ln (1+x),f^{'}(x)=\frac{1}{1+x},f^{''}(x)=-\frac{1}{(1+x)^{2}}<0,f$ 在 $x>0$ 上是凸的，

$$ \begin{array}{l} \frac{(1+a)}{(1+a+b)}\ln (1+a)+\frac{(1+b)}{(1+a+b)}\ln (1+b)<\ln (1+\frac{(1+a)a}{(1+a+b)}+\frac{(1+b)b}{(1+a+b)}) \\ <\ln (1+\frac{(1+a+b)a}{1+a+b}+\frac{(1+a+b)b}{1+a+b})=\ln (1+a+b). \end{array} $$

从而结论成立.

- 证 考虑函数 $y=-\ln x,x>0$ ，则

$$ y^{'}=-\frac{1}{x},y^{''}=\frac{1}{x^{2}}>0. $$

这表明 $-\ln x$ 是凹函数，因此

$$ -\ln (sa+tb)\le s(-\ln a)+t(-\ln b), $$

化简即得 $a^{s}b^{t}\le as+tb$ .

34. 答 成立.

考虑函数 $f(t)=t+e^{t}$ ，则 $f^{'}(t)=1+e^{t}>0$ . 这说明 $f(t)$ 是严格单调增加的函数，于是 $x+e^{x}=y+e^{y}$ 蕴涵 $x=y$ ，这时当然有 $\sin x=\sin y$ .

- 证 方法1 令 $t=\frac{a-x}{a}$ , 则 $0\le t\le 1$ , 利用 $t$ 可以把原多项式化为

$$ \frac{1}{2}a^{6}t^{2}(2t^{4}-6t^{3}+5t^{2}-1). $$

记 $f(t)=2t^{4}-6t^{3}+5t^{2}-1$ ，则

$$ f^{'}(t)=8t^{3}-18t^{2}+10t=2t(4t-5)(t-1)>0, $$

所以 $f(t)$ 在 $0<t<1$ 上严格单调增加. 又 $f(1)=0$ , 所以 $f(t)$ 只取负值, 也就是说原结论

正确.

方法2 令 $t=\frac{a-x}{a}$ ，则 $0\le t\le 1$ ，利用 $t$ 可以把原多项式化为

$$ \frac{1}{2}a^{6}t^{2}(2t^{4}-6t^{3}+5t^{2}-1). $$

记 $f(t)=2t^{4}-6t^{3}+5t^{2}-1$ ，分解因式得到

$$ f(t)=(t-1)^{2}(t^{2}-2t-1)=(t-1)^{2}[(t-1)^{2}-2]<0, $$

因此，原多项式只取到负值.

2.3 导数应用

  - 答 渐近线方程为 $y=\frac{\pi }{2}x-1$ 及 $y=-\frac{\pi }{2}x-1$ .

$y=xarctanx$ 的定义域为实数轴，因此没有垂直渐近线。考虑斜渐近线，极限 $\lim _{x\to +\infty }\frac{y}{x}=$ $\lim _{x\to +\infty }\arctan x=\frac{\pi }{2}$ 及 $\lim _{x\to -\infty }\frac{y}{x}=-\frac{\pi }{2}$ ，利用洛必达法则有

$$ \begin{array}{l} \lim_{x\to +\infty }(y-\frac{\pi }{2}x)=\lim_{x\to +\infty }(xarctanx-\frac{\pi }{2}x)=-1, \\ \lim_{x\to -\infty }(y+\frac{\pi }{2}x)=-1. \end{array} $$

因此，曲线 $y=xarctanx$ 的两条渐近线方程为 $y=\frac{\pi }{2}x-1$ 及 $y=-\frac{\pi }{2}x-1$ .

- 答 垂直渐近线 x=0；斜渐近线 y=x.

$y=xe^{x^{-2}}$ 的定义域为 $x\ne 0$ . 先考虑垂直渐近线, 由于极限 $\lim _{x\to 0}xe^{x^{-2}}=\infty $ , 因此 $x=0$ 是一条垂直渐近线. 再考虑斜渐近线, 由极限

及

$$ \begin{aligned} &\lim_{x\to \infty }\frac{y}{x}=\lim_{x\to \infty }e^{x^{-2}}=1 \\ &\lim_{x\to \infty }(y-x)=\lim_{x\to \infty }x(e^{x^{-2}}-1)=0, \end{aligned} $$

知斜渐近线为 y = x.

- 证 微分曲线方程 $\sqrt{x}+\sqrt{y}=a$ 得到 $y^{'}=-\sqrt{\frac{y}{x}}$ ，曲线在点 $(s,t)$ 的切线方程为

$$ y-t=-\sqrt{\frac{t}{s}}(x-s), $$

其在 $x$ 轴与 $y$ 轴上的截距分别为 $s+\sqrt{st}$ 与 $t+\sqrt{st}$ ，注意到 $\sqrt{s}+\sqrt{t}=a$ ，因此截距之和为

$$ s+\sqrt{st}+t+\sqrt{st}=(\sqrt{s}+\sqrt{t})^{2}=a^{2}. $$

  - 答 切线方程为 $x-\frac{\pi }{2}+1=y-1=\frac{z-2\sqrt{2}}{\sqrt{2}}$ ；法平面方程为 $x+y+\sqrt{2}z=\frac{\pi }{2}+4$ . 对应于点 $(\frac{\pi }{2}-1,1,2\sqrt{2})$ 的参数 $t=\frac{\pi }{2}$ . 由曲线的参数方程可以知道曲线上任意一点的切向量为 $T=(1-\cos t,\sin t,2\cos \frac{t}{2})$ . 在点 $t=\frac{\pi }{2}$ 的切向量为 $(1,1,\sqrt{2})$ ，这样切线方程为

$$ x-\frac{\pi }{2}+1=y-1=\frac{z-2\sqrt{2}}{\sqrt{2}}; $$

法平面方程为

$$ (x-\frac{\pi }{2}+1)+(y-1)+\sqrt{2}(z-2\sqrt{2})=0, 即 x+y+\sqrt{2}z=\frac{\pi }{2}+4. $$

- 答 切线方程为 $x-1=\frac{y}{-2}=\frac{z-1}{-1}$ ，法平面方程 x-2y-z=0.

方法1 将曲线方程组

$$ {\begin{array}{l} x^{2}+y^{2}+z^{2}=2, \\ x^{2}+xy+y^{2}=1 \end{array} $$

微分得到

$$ {\begin{array}{l} xdx+ydy+zdz=0, \\ (2x+y)dx+(x+2y)dy=0. \end{array} $$

将点 $(1,0,1)$ 代入得到

$$ {\begin{array}{l} dx+dz=0, \\ 2dx+dy=0. \end{array} $$

可以解出 $dx:dy:dz=1:(-2):(-1)$ ，即曲线在点(1,0,1)的切向量为(1，-2，-1)，于是切线方程为

$$ x-1=\frac{y}{-2}=\frac{z-1}{-1}, $$

法线方程为

$$ (x-1)-2y-(z-1)=0, 即 x-2y-z=0. $$

方法2 在切点处，曲面 $x^{2}+y^{2}+z^{2}=2$ 的切平面为 $x+z-2=0$ ，曲面 $x^{2}+xy+y^{2}=1$ 的切平面为 $2x+y-2=0.$ 所求的切线为 ${\begin{array}{l} x+z-2=0, \\ 2x+y-2=0, \end{array}$ 即 $x-1=\frac{y}{-2}=\frac{z-1}{-1}$ .

于是得法线方程为 $(x-1)-2y-(z-1)=0$ ，即 $x-2y-z=0$

  - 答 切平面为 $x+2y=4$ ；法线方程为 $\frac{x-2}{1}=\frac{y-1}{2}=\frac{z}{0}$ .

记 $F(x,y,z)=e^{z}-z+xy-3$ ，则曲面 $F=0$ 在一点的法向量为 $N=(F_{x},F_{y},F_{z})$ ，简单

计算可以得到在点(2,1,0)处的法向量为 $N=(1,2,0)$ . 这样在点(2,1,0)处的切平面为

$$ (x-2)+2(y-1)=0, $$

即 $x+2y=4$ ；法线方程为

$$ \frac{x-2}{1}=\frac{y-1}{2}=\frac{z}{0}. $$

- 答 $x-y+2z=\pm \sqrt{\frac{11}{2}}.$

椭球面 $x^{2}+2y^{2}+z^{2}=1$ 上点 $(x,y,z)$ 处的法向量为 $N=(x,2y,z)$ ，平面 $x-y+2z=0$ 的法向量为 $(1,-1,2)$ ，若要椭球的切平面与已知平面平行，这只需

$$ \frac{x}{1}=\frac{2y}{-1}=\frac{z}{2}. $$

设 $x=2t,y=-t,z=4t$ ，代入椭球方程得到 $t=\pm \frac{1}{\sqrt{22}}$ ，这样可以得到椭球面上两个点 $\pm (\frac{2}{\sqrt{22}},-\frac{1}{\sqrt{22}},\frac{4}{\sqrt{22}})$ .

于是所求切平面方程为

$$ (x-\frac{2}{\sqrt{22}})-(y+\frac{1}{\sqrt{22}})+2(z-\frac{4}{\sqrt{22}})=0 $$

与

$$ (x-(-\frac{2}{\sqrt{22}}))-(y-\frac{1}{\sqrt{22}})+2(z-(-\frac{4}{\sqrt{22}}))=0. $$

即

$$ x-y+2z=\pm \sqrt{\frac{11}{2}}. $$

- 答点 $(-3,-1,3)$ ，法线方程为 $\frac{x+3}{1}=\frac{y+1}{3}=\frac{z-3}{1}$ .

平面 $x+3y+z+9=0$ 的法向量为(1,3,1)，曲面 $z=xy$ 上一点 $(x,y,z)$ 处的法向量为 $N=(y,x,-1)$ ，若要使得曲面的法线垂直于平面 $x+3y+z+9=0$ ，只需上面的两个法向量平行即可，即要求

$$ \frac{y}{1}=\frac{x}{3}=-1. $$

这样可以解出 $x=-3,y=-1$ ，这时 $z=3$ . 此时的法线方程为

$$ \frac{x+3}{1}=\frac{y+1}{3}=\frac{z-3}{1}. $$

所以在点 $(-3,-1,3)$ 的法线满足要求，此时法线方程为 $\frac{x+3}{1}=\frac{y+1}{3}=\frac{z-3}{1}$ .

- 答 两个切平面方程分别为 $6x+y+2z=5,10x+5y+6z=5$ .

令 $F(x,y,z)=2x^{2}-2y^{2}+2z-\frac{5}{8}$ ，则 $F_{x}^{'}=4x,F_{y}^{'}=-4y,F_{z}^{'}=2.$

设过直线 $L:{\begin{array}{l} 3x-2y-z=5 \\ x+y+z=0 \end{array}$ 与曲面 $2x^{2}-2y^{2}+2z=\frac{5}{8}$ 相切的切平面方程为

$$ 3x-2y-z-5+\lambda (x+y+z)=0, $$

即

$$ (3+\lambda )x+(\lambda -2)y+(\lambda -1)z-5=0. $$

其法向量为 $(3+\lambda ,\lambda -2,\lambda -1)$ 。设曲面与切平面的切点坐标为 $(x_{0},y_{0},z_{0})$ ，则有

$$ [\frac{3+\lambda }{4x_{0}}=\frac{\lambda -2}{-4y_{0}}=\frac{\lambda -1}{2}=t, $$

$$ (3+\lambda )x_{0}+(\lambda -2)y_{0}+(\lambda -1)z_{0}-5=0, $$

$$ 2x_{0}^{2}-2y_{0}^{2}+2z_{0}=\frac{5}{8}. $$

由(1)，(2)解得

$$ x_{0}=\frac{2+t}{2t}, y_{0}=-\frac{2t-1}{4t}, z_{0}=-\frac{15}{8t^{2}}. $$

代入(3)式,得到 $t^{2}-4t+3=0$ , 解之得 $t_{1}=1,t_{2}=3$ , 进而可求得 $\lambda _{1}=3,\lambda _{2}=7$ . 故所求切平面方程为

或

$$ \begin{aligned} 3x-2y-z-5+3(x+y+z)&=0, \\ 3x-2y-z-5+7(x+y+z)&=0, \end{aligned} $$

即 $6x+y+2z=5$ 或 $10x+5y+6z=5$ .

- 证 曲面 $F(lx-mz,ly-nz)=0$ 在点 $(x,y,z)$ 的法向量为 $N=(lF_{1},lF_{2},-mF_{1},-nF_{2})$ ，考虑方向 $\alpha =(m,n,l)$ ，则容易验证 $\alpha \cdot N=0$ ，因此曲面上各点的法线都垂直于以 $\alpha $ 为方向向量的直线，如 $\frac{x}{m}=\frac{y}{n}=\frac{z}{l}$ .

- 证 过椭球面 $\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}=1$ 上点 $(x_{0},y_{0},z_{0})$ 的法向量为 $(\frac{x_{0}}{a^{2}},\frac{y_{0}}{b^{2}},\frac{z_{0}}{c^{2}})$ ，因此过该点的切平面方程为

$$ \frac{x_{0}}{a^{2}}(x-x_{0})+\frac{y_{0}}{b^{2}}(y-y_{0})+\frac{z_{0}}{c^{2}}(z-z_{0})=0, $$

化简为

$$ \frac{x_{0}x}{a^{2}}+\frac{y_{0}y}{b^{2}}+\frac{z_{0}z}{c^{2}}=1. $$

由于点 $P(u,v,w)$ 在这个切平面上，因此

$$ \frac{x_{0}u}{a^{2}}+\frac{y_{0}v}{b^{2}}+\frac{z_{0}w}{c^{2}}=1. $$

因此所有可能的切点一定位于方程

$$ \frac{u}{a^{2}}x+\frac{v}{b^{2}}y+\frac{w}{c^{2}}z=1. $$

所表示的平面上.

8. 答 无极值.

首先 $\frac{\partial f}{\partial x}=-6xy+8x^{3},\frac{\partial f}{\partial y}=2y-3x^{2}$ ，令 $\frac{\partial f}{\partial x}=\frac{\partial f}{\partial y}=0$ 解出唯一的驻点(0,0). 由函数 $f$ 的定义可以看出在区域 $x^{2}<y<2x^{2}$ 内 $f<0$ ，在区域 $y<x^{2}$ 或者 $y>2x^{2}$ 内 $f>0$ ，在点(0,0)的任何邻域内， $f$ 既可以取到正值，也可以取到负值，因此点(0,0)不是极值点。这说明函数 $f$ 没有极值。

![](jj_v2/rId28.jpg)

9. 答 在(1,1)，(-1,-1)有相同的极小值-2.

首先 $\frac{\partial z}{\partial x}=4x^{3}-2x-2y,\frac{\partial z}{\partial y}=4y^{3}-2x-2y$ ，令 $\frac{\partial z}{\partial x}=0$ ， $\frac{\partial z}{\partial y}=0$ ，可以解出三组驻点为 $(0,0),(1,1),(-1,-1)$ 。另外

答题8图

$$ A=\frac{\partial ^{2}z}{\partial x^{2}}=12x^{2}-2, B=\frac{\partial ^{2}z}{\partial x\partial y}=-2, C=\frac{\partial ^{2}z}{\partial y^{2}}=12y^{2}-2. $$

在点 $(0,0)$ ，有

$$ A=-2, B=\frac{\partial ^{2}z}{\partial x\partial y}=-2, C=-2, AC-B^{2}=0. $$

考虑在原点附近两条直线 $y=\pm x$ 上函数的取值情况知道该点不是极值点.

在点(1,1)，有

$$ A=10, B=\frac{\partial ^{2}z}{\partial x\partial y}=-2, C=10, AC-B^{2}=96>0, $$

有极小值为-2；在点 $(-1,-1)$ ，

$$ A=10, B=\frac{\partial ^{2}z}{\partial x\partial y}=-2, C=10, AC-B^{2}=96>0, $$

有极小值为-2.

10. 答 在点 $x=0$ 有极小值-1.

方程 $x^{2}+2xy+y^{2}+2x+y=0$ 两边可以得到 $y^{'}=\frac{-2(x+y+1)}{2x+2y+1}$ , 令 $y^{'}=0$ 可以得到驻点满足条件 $x+y+1=0$ , 与方程联立可以解出驻点为 $x=0$ . $y$ 的二阶导数为 $y^{''}=\frac{2+2y^{'}}{(2x+2y+1)^{2}}$ , 因此 $y^{''}(0)=2>0$ , 所以 $y$ 在点 $x=0$ 有极小值 $-1$ .

11. 答 极小值.

利用泰勒公式有 $f(x)=f(0)+\frac{f^{''}(\xi )}{2}x^{2}$ ，由于 $\lim _{x\to 0}\frac{f^{''}(x)}{|x|}=1$ 故此在 $x=0$ 的某邻域内有 $f^{''}$ 恒为正，因此 $f(0)$ 为极小值.

12. 答 都是极小值.

- 由条件知道 $f^{'}(x_{0})=0$ ，代入方程得到 $f^{''}(x_{0})=\frac{1-e^{x_{0}}}{x_{0}}>0$ ，故为极小值点。

- 当 $x\ne 0$ 时, 方程变形为 $f^{''}(x)=\frac{1-e^{-x}}{x}-3[f^{'}(x)]^{2}$ , 由于 $f$ 具有二阶连续导数, 令 $x\to 0$ 取极限得到 $f^{''}(0)=\lim _{x\to 0}f^{''}(x)=1>0$ , 故为极小值点.

  - 答 $y_{max}=2,y_{min}=-10$ .

由 $y^{'}=5x^{4}-20x^{3}+15x^{2}=5x^{2}(x-1)(x-3)$ ，令 $y^{'}=0$ ，在 $[-1,2]$ 内解得 $x=0,1$ 。计算可知 $y(-1)=-10,y(0)=1,y(1)=2,y(2)=-7$ ，比较得到 $y_{max}=2,y_{min}=-10$ 。

- 答 $y_{max}=1$ .

方法1 由 $y^{'}=2\sec ^{2}x(1-\tan x)$ ，令 $y^{'}=0$ ，在 $[0,\frac{\pi }{2})$ 内解得 $x=\frac{\pi }{4}$ . 简单计算可知 $y(0)=0,y(\frac{\pi }{4})=1,\lim _{x\to \frac{\pi }{2}}y=-\infty $ ，因此 $y_{max}=1$ .

或 $x=\frac{\pi }{4}$ 是区间内 $[0,\frac{\pi }{2})$ 唯一的极大值点，从而是最大值点（见本节例题8的评注）.

方法2 令 $u=\tan x$ ，当 $x\in [0,\frac{\pi }{2})$ 时， $u\in [0,+\infty )$ 。显然函数 $y=2u-u^{2}$ 在 $u=1$ 处取得最大值1，对应的 $x=arctan1=\frac{\pi }{4}$ 。

14. 答 $\sqrt[3]{3}$ .

考虑函数 $f(x)=x^{\frac{1}{x}}$ ，则 $f^{'}(x)=x^{\frac{1}{x}}\cdot \frac{1-\ln x}{x^{2}}$ 。令 $f^{'}(x)=0$ 解得 x=e。当 0<x<e 时 $f^{'}>0,f(x)$ 单调增加；当 x>e 时 $f^{'}<0,f(x)$ 单调减少。这说明数列 $1,\sqrt[2]{2},\sqrt[3]{3},\cdots ,\sqrt[n]{n},\cdots $ 的最大值只能是 $\sqrt{2}$ 或者 $\sqrt[3]{3}$ ，比较这两个数知道 $\sqrt[3]{3}=\sqrt[6]{9}>\sqrt[6]{8}=\sqrt{2}$ 。所以最大项为第 3 项 $\sqrt[3]{3}$ 。

- 证 作辅助函数 $f(x)=e^{x}-ex$ ，则 $f^{'}(x)=e^{x}-e$ ，令 $f^{'}=0$ 则解得 $x=1$ ，而 $f^{''}(x)=e^{x}$ ，故 $f^{''}(1)=e>0$ ，于是 $f(1)=0$ 为函数 $f(x)$ 的最小值，因此 $f(x)=e^{x}-ex\ge 0$ .

16. 答 最大、最小值分别为 $z_{max}(-2,0)=z_{max}(0,2)=3,z_{min}(-1,1)=0$ .

首先 $\frac{\partial z}{\partial x}=2x+y+1,\frac{\partial z}{\partial y}=x+2y-1$ ，令 $\frac{\partial z}{\partial x}=0,\frac{\partial z}{\partial y}=0$ ，解得 $x=-1,y=1$ ，因此得到 $z(-1,1)=0$ .

由 $y=x+2,x=0,y=0$ 所围的有界闭区域 $\overline{D}$ 是由三点 $(0,0),(0,2),(-2,0)$ 构成的三角形区域. 考虑 $z$ 在 $\overline{D}$ 的边界上的取值.

在线段 $x=0,0\le y\le 2$ 上， $z|_{x=0}=y^{2}-y+1$ ，最大、最小值分别为 $z(0,2)=5$ ， $z(0,\frac{1}{2})=\frac{3}{4}$ .

在线段 $y=0,-2\le x\le 0$ 上， $z|_{y=0}=x^{2}+x+1$ ，最大、最小值分别为 $z(-2,0)=3$ ， $z(-\frac{1}{2},0)=\frac{3}{4}$ .

在线段 $y=x+2,-2\le x\le 0$ 上， $z|_{y=x+2}=3(x+1)^{2}$ ，最大、最小值分别为 $z(-2,0)=z(0,2)=3,z(-1,1)=0$ .

比较各个函数值可知函数在 $\overline{D}$ 上的最大、最小值分别为 $z_{max}(-2,0)=z_{max}(0,2)=3$ ， $z_{min}(-1,1)=0$ .

- 答 最值在边界上取到, 最大值 $u(\frac{1}{\sqrt{14}},\frac{2}{\sqrt{14}},\frac{3}{\sqrt{14}})=\sqrt{14}$ , 最小值 $u(-\frac{1}{\sqrt{14}},-\frac{2}{\sqrt{14}},-\frac{3}{\sqrt{14}})=-\sqrt{14}$ .

由于 $\frac{\partial u}{\partial x}=1,\frac{\partial u}{\partial y}=2,\frac{\partial u}{\partial z}=3$ ，因此 $u$ 没有驻点，其最值如果存在只能出现在定义区域的边界上。这样问题就转化为在 $x^{2}+y^{2}+z^{2}=1$ 条件下求 $u=x+2y+3z$ 的最值问题。由于 $x^{2}+y^{2}+z^{2}=1$ 是封闭的球面，只需求 $u$ 在其上的极值即可，并且这个极值一定是存在的。

构造拉格朗日乘数函数

则

$$ \begin{array}{l} L(x,y,z;\lambda )=x+2y+3z+\lambda (x^{2}+y^{2}+z^{2}-1), \\ {\begin{array}{l} \frac{\partial L}{\partial x}=2\lambda x+1=0, \\ \frac{\partial L}{\partial y}=2\lambda y+2=0, \\ \frac{\partial L}{\partial z}=2\lambda z+3=0, \\ \frac{\partial L}{\partial \lambda }=x^{2}+y^{2}+z^{2}-1=0. \end{array} \end{array} $$

显然 $\lambda \ne 0$ ，因此可以得到 $y=2x,z=3x$ ，代入第四个方程得到 $x=\pm \frac{1}{\sqrt{14}}$ 。简单计算得到

$$ u(\frac{1}{\sqrt{14}},\frac{2}{\sqrt{14}},\frac{3}{\sqrt{14}})=\sqrt{14}, u(-\frac{1}{\sqrt{14}},-\frac{2}{\sqrt{14}},-\frac{3}{\sqrt{14}})=-\sqrt{14}. $$

因此，最大值 $u(\frac{1}{\sqrt{14}},\frac{2}{\sqrt{14}},\frac{3}{\sqrt{14}})=\sqrt{14}$ ，最小值 $u(-\frac{1}{\sqrt{14}},-\frac{2}{\sqrt{14}},-\frac{3}{\sqrt{14}})=-\sqrt{14}$ .

- 证 先计算各个一、二阶偏导数得到

$$ \frac{\partial z}{\partial x}=-2x(x^{2}-y^{2}-1)e^{-x^{2}-y^{2}}, $$

$$ \frac{\partial z}{\partial y}=-2y(x^{2}-y^{2}+1)e^{-x^{2}-y^{2}}, $$

$$ \frac{\partial ^{2}z}{\partial x^{2}}=2(2x^{4}-2x^{2}y^{2}-5x^{2}+y^{2}+1)e^{-x^{2}-y^{2}}, $$

$$ \frac{\partial ^{2}z}{\partial x\partial y}=-4xy(x^{2}-y^{2})e^{-x^{2}-y^{2}}, $$

$$ \frac{\partial ^{2}z}{\partial y^{2}}=-2(2y^{4}-2x^{2}y^{2}-5y^{2}+x^{2}+1)e^{-x^{2}-y^{2}}. $$

令 $\frac{\partial f}{\partial x}=\frac{\partial f}{\partial y}=0$ ，则得到方程组

$$ {\begin{array}{l} x(x^{2}-y^{2}-1)=0, \\ y(x^{2}-y^{2}+1)=0. \end{array} $$

解这个方程组可以得到 5 个驻点 $(0,0)$ ， $(0,\pm 1)$ 以及 $(\pm 1,0)$ 。在点 $(0,0)$ ，简单计算可得

$$ A=\frac{\partial ^{2}z}{\partial x^{2}}|_{(0,0)}=2, B=\frac{\partial ^{2}z}{\partial x\partial y}|_{(0,0)}=0, C=\frac{\partial ^{2}z}{\partial y^{2}}|_{(0,0)}=-2, $$

此时 $AC-B^{2}=-4<0$ ，不是极值点。

在点 $(0,\pm 1)$ ，简单计算可得

$$ A=\frac{\partial ^{2}z}{\partial x^{2}}|_{(0,0)}=4e^{-1}, B=\frac{\partial ^{2}z}{\partial x\partial y}|_{(0,0)}=0, C=\frac{\partial ^{2}z}{\partial y^{2}}|_{(0,0)}=4e^{-1}, $$

此时 $AC-B^{2}=\frac{16}{e^{2}}>0$ ，是极小值点，极小值为 $-e^{-1}$

在点 $(\pm 1,0)$ ，简单计算可得

$$ A=\frac{\partial ^{2}z}{\partial x^{2}}|_{(0,0)}=-4e^{-1}, B=\frac{\partial ^{2}z}{\partial x\partial y}|_{(0,0)}=0, C=\frac{\partial ^{2}z}{\partial y^{2}}|_{(0,0)}=-4e^{-1}, $$

此时 $AC-B^{2}=\frac{16}{e^{2}}>0$ ，是极大值点，极大值为 $e^{-1}$

所给函数的定义域为 $R^{2}$ 。令 $x=rcos\theta ,y=rsin\theta $ ，则 $f(x,y)=(\cos ^{2}\theta -\sin ^{2}\theta )r^{2}e^{-r^{2}}$ 。因 $0\le |f(x,y)|\le 2r^{2}e^{-r^{2}}\to 0$ ，当 $r=\sqrt{x^{2}+y^{2}}\to +\infty $ 时，这表明 $\lim _{\begin{array}{l} x\to \infty  \\ y\to \infty  \end{array}}f(x,y)=0$ 。取充分大的 $R$ ，使得在 $\overline{D}:\sqrt{x^{2}+y^{2}}\le R$ 内含有函数的全部极值点，而在此之外有 $-e^{-1}<f(x,y)<e^{-1}$ 。则点（\pm 1,0）处函数取得在 $\overline{D}$ 上的最大值 $e^{-1}$ ，点(0, \pm 1)函数取得在 $\overline{D}$ 上的最小值 $-e^{-1}$ 。从而它们也是函数在定义域 $R^{2}$ 上的最大和最小值。

19. 答 最小值为 0；最大值为 1.

作变量代换 $x+y=s,x-y=t$ ，则 $z=\frac{s^{2}+3t^{2}}{4}$ ，而 $|x|+|y|\le 1$ 等价于 $|s|\le 1,|t|\le 1$ 可见 $z_{max}=1,z_{min}=0$ .

- 证 因为当 $t=0$ 时, $\frac{dx}{dt}\ne 0$ . 在 $t=0$ 的邻域 $y$ 作为 $x$ 的函数, 有

$$ \frac{dy}{dx}=\frac{dy}{dt}/\frac{dx}{dt}=\frac{4t^{3}+1}{3t^{2}-1}, \frac{d^{2}y}{dx^{2}}=\frac{6t(2t^{3}-2t-1)}{(3t^{2}-1)^{3}}. $$

因 $\frac{d^{2}y}{dx^{2}}|_{t=0}=0$ ，且 $\frac{d^{2}y}{dx^{2}}$ 在 $t=0$ 两侧附近变号，所以曲线在 $t=0$ 处有一个拐点.

速度的大小 $V$ 的平方为

$V^{2}=(\frac{dx}{dt})^{2}+(\frac{dy}{dt})^{2}=(3t^{2}-1)^{2}+(4t^{3}+1)^{2}=2-6t^{2}+8t^{3}+9t^{4}+16t^{6}.$ $\frac{dV^{2}}{dt}=-12t+24t^{2}+36t^{3}+96t^{5}, \frac{d^{2}V^{2}}{dt^{2}}=-12+48t+108t^{2}+480t^{4}.$ 由 $\frac{dV^{2}}{dt}|_{t=0}=0$ 及 $\frac{d^{2}V^{2}}{dt^{2}}|_{t=0}=-12<0$ ，可知 $V$ 在 $t=0$ 处有一个极大值.

- 答 $3\sqrt{3}|m|$ .

在抛物线上任何一点有形如 $(2mt^{2},2mt)$ 的坐标。设 $AB$ 是抛物线在点 $A$ 的法线弦， $A=(2mt^{2},2mt),B=(2ms^{2},2ms)$ 。 $AB$ 的斜率是 $\frac{1}{s+t}$ 。在 $A$ 的切线的斜率为 $\frac{1}{2t}$ ，因此 $s+t=-\frac{1}{2t}$ 。 $AB$ 的长 $L$ 由

$$ L^{2}=4m^{2}[(s^{2}-t^{2})^{2}+(s-t)^{2}]=4m^{2}(s-t)^{2}[(s+t)^{2}+1] $$

给出．用 $s=-t-\frac{1}{2t}$ 代入，得到 $L^{2}=\frac{m^{2}}{4}\cdot \frac{(4t^{2}+1)^{3}}{t^{4}}$ .

求使 L 最小的 t 的值，即使得 $\frac{4t^{2}+1}{t^{\frac{4}{3}}}=4t^{\frac{2}{3}}+t^{-\frac{4}{3}}$ 最小。由导数等于零得两个驻点 $t=\pm \frac{\sqrt{2}}{2}$ 。由实际问题考虑最小值存在，在驻点处，L 的值都为 $3\sqrt{3}|m|$ ，它就是所求的最小值。

- 答 圆筒的高与半径的比是 $2:\sqrt{5}$ .

令 r 是圆筒的半径, h 是它的高, 已知条件是

$$ S=2\pi rh+2\pi r\sqrt{h^{2}+r^{2}} $$

是常数, 解出 h 得到 $h=\frac{S^{2}-4\pi ^{2}r^{4}}{4\pi rS}$ . 浮标的体积是

$$ V=\pi r^{2}h+\frac{2}{3}\pi r^{2}h=\frac{5}{3}\pi r^{2}h, $$

![](jj_v2/rId38.jpg)

将 $h$ 代入 $V$ 的表达式得到

$$ V=\frac{5r}{12S}(S-4\pi ^{2}r^{4}). $$

答题22图

因为 $r$ 与 $V$ 一定是正的，且 $0<r<\sqrt{\frac{S}{2\pi }}$ .

求导数 $\frac{dV}{dr}=\frac{5S}{12}-\frac{100\pi ^{2}r^{4}}{12S}$ ，令它等于零得到唯一驻点 $r_{0}=\sqrt[4]{\frac{S^{2}}{20\pi ^{2}}}.$

由实际问题考虑， $V$ 存在最大值，且所求的驻点唯一．所以这时 $V$ 取到最大值，计算出相应的 $h_{0}=\frac{2\sqrt{5}}{5}r_{0}$ ，浮标的形状由 $h_{0}:r_{0}=2:\sqrt{5}$ 确定.

23.（1）证 设空间光滑闭曲线 $\Gamma $ 的参数方程为 $\Gamma :x=x(t),y=y(t),z=z(t)$ ，参数 $t$ 取值于区间 $I$ 。设点 $P(x_{0},y_{0},z_{0})$ 是 $\Gamma $ 上与点 $Q(\hat{x},\hat{y},\hat{z})$ 的最近(远)距离点，点 $P$ 对应的参数为 $t=t_{0}$ 。求最近(远)距离化为求

$$ \rho (t)=(x(t)-\hat{x})^{2}+(y(t)-\hat{y})^{2}+(z(t)-\hat{z})^{2} $$

的最小(大)值. 此时 $\rho (t)$ 可导, 且在 $t=t_{0}$ 时达到极小(大)值. 由取得极值的必要条件, 应有

$$ \rho ^{'}(t_{0})=2(x(t_{0})-\hat{x})x^{'}(t_{0})+2(y(t_{0})-\hat{y})y^{'}(t_{0})+2(z(t_{0})-\hat{z})z^{'}(t_{0})=0. $$

它表明两个向量的点积

$$ (x^{'}(t_{0}),y^{'}(t_{0}),z^{'}(t_{0}))\cdot (x_{0}-\hat{x},y_{0}-\hat{y},z_{0}-\hat{z})=0. $$

这说明曲线在点 $P$ 处的切向量 $(x^{'}(t_{0}),y^{'}(t_{0}),z^{'}(t_{0}))$ 与向量 $\vec{QP}=(x_{0}-\hat{x},y_{0}-\hat{y},z_{0}-\hat{z})$ 垂直。从几何意义上看，直线 $PQ$ 在点 $P$ 与 $\Gamma $ 垂直。

- 证 设光滑闭曲面 $\Sigma $ 由方程 $F(x,y,z)=0$ 确定. 点 $P(x_{0},y_{0},z_{0})$ 是 $\Sigma $ 上与点 $Q(\hat{x},\hat{y},\hat{z})$ 的最近(远)距离点. 则求最近(远)距离问题, 就是求在约束条件 $F(x,y,z)=0$ 下

$$ \rho (x,y,z)=(x-\hat{x})^{2}+(y-\hat{y})^{2}+(z-\hat{z})^{2} $$

的最小(大)值. 不妨设 $F_{z}(x_{0},y_{0},z_{0})\ne 0$ , 构造拉格朗日函数

$$ L=(x-\hat{x})^{2}+(y-\hat{y})^{2}+(z-\hat{z})^{2}+\lambda F(x,y,z). $$

则点 $P$ 的坐标必满足方程组

$$ {\begin{array}{l} 2(x_{0}-\hat{x})+\lambda F_{x}(x_{0},y_{0},z_{0})=0, \\ 2(y_{0}-\hat{y})+\lambda F_{y}(x_{0},y_{0},z_{0})=0, \\ 2(z_{0}-\hat{z})+\lambda F_{z}(x_{0},y_{0},z_{0})=0, \\ F(x_{0},y_{0},z_{0})=0. \end{array} $$

如果 $\lambda =0$ ，则有 $x_{0}=\overline{x},y_{0}=\overline{y},z_{0}=\overline{z}$ ，即点 $P$ 与点 $Q$ 重合。此时结论显然成立。

如果 $\lambda \ne 0$ ，则有

$$ \frac{x_{0}-\hat{x}}{z_{0}-\hat{z}}=\frac{F_{x}(x_{0},y_{0},z_{0})}{F_{z}(x_{0},y_{0},z_{0})}, \frac{y_{0}-\hat{y}}{z_{0}-\hat{z}}=\frac{F_{y}(x_{0},y_{0},z_{0})}{F_{z}(x_{0},y_{0},z_{0})}, $$

由此可推出

$$ \frac{\hat{x}-x_{0}}{F_{x}(x_{0},y_{0},z_{0})}=\frac{\hat{y}-y_{0}}{F_{y}(x_{0},y_{0},z_{0})}=\frac{\hat{z}-z_{0}}{F_{z}(x_{0},y_{0},z_{0})}, $$

即向量

$$ \vec{PQ}=(\hat{x}-x_{0},\hat{y}-y_{0},\hat{z}-z_{0}) $$

与 $\Sigma $ 在点 $P$ 处的法向量

$$ n=(F_{x}(x_{0},y_{0},z_{0}),F_{y}(x_{0},y_{0},z_{0}),F_{z}(x_{0},y_{0},z_{0})) $$

平行. 从几何意义上看, 直线 PQ 在点 P 与 $\Sigma $ 垂直.

- 证 此时, $P_{1}$ 是 $P_{2}$ 到曲线 $\Gamma _{1}$ 的最近(远)距离点, 则直线 $P_{1}P_{2}$ 垂直于 $\Gamma _{1}$ . 同理, 直线 $P_{1}P_{2}$ 垂直于 $L_{2}$ . 于是直线 $P_{1}P_{2}$ 是 $\Gamma _{1},\Gamma _{2}$ 的公垂线.

- 证 此时, $P_{1}$ 是点 $P_{2}$ 到曲面 $\Sigma _{1}$ 的最近(远)距离点, 则直线 $P_{1}P_{2}$ 垂直于 $\Sigma _{1}$ , 同理, 直线 $P_{1}P_{2}$ 垂直于 $\Sigma _{2}$ . 于是直线 $P_{1}P_{2}$ 是 $\Sigma _{1},\Sigma _{2}$ 的公垂线.

注 以上结论统称为最近(远)距离的垂线原理.

- 证 设平面 $\Pi $ 的方程为 $Ax+By+Cz+D=0$ ，光滑曲面 $\Sigma $ 的方程为 $F(x,y,z)=0$ ，点 $P(x_{0},y_{0},z_{0})$ 是 $\Sigma $ 到平面 $\Pi $ 的最近距离点。根据点到平面的距离公式，求曲面 $\Sigma $ 到 $\Pi $ 的最近距离就是在约束条件 $F(x,y,z)=0$ 下，求 $d=\frac{|Ax+By+Cz+D|}{\sqrt{A^{2}+B^{2}+C^{2}}}$ 的最小值。构造拉格朗日函数

$$ L=(Ax+By+Cz+D)^{2}+\lambda F(x,y,z). $$

则 $P$ 的坐标必满足方程组

$$ {\begin{array}{l} 2A(Ax_{0}+By_{0}+Cz_{0}+D)+\lambda F_{x}(x_{0},y_{0},z_{0})=0, \\ 2B(Ax_{0}+By_{0}+Cz_{0}+D)+\lambda F_{y}(x_{0},y_{0},z_{0})=0, \\ 2C(Ax_{0}+By_{0}+Cz_{0}+D)+\lambda F_{z}(x_{0},y_{0},z_{0})=0, \\ F(x_{0},y_{0},z_{0})=0. \end{array} $$

显然 $\lambda \ne 0$ ，否则可推出点 $P$ 在平面上，矛盾！由前两个方程可得

$$ \frac{A}{C}=\frac{F_{x}(x_{0},y_{0},z_{0})}{F_{z}(x_{0},y_{0},z_{0})}, \frac{B}{C}=\frac{F_{y}(x_{0},y_{0},z_{0})}{F_{z}(x_{0},y_{0},z_{0})}, $$

于是

$$ \frac{A}{F_{x}(x_{0},y_{0},z_{0})}=\frac{B}{F_{y}(x_{0},y_{0},z_{0})}=\frac{C}{F_{z}(x_{0},y_{0},z_{0})}. $$

这表明两个向量 $(A,B,C)//(F_{x}(x_{0},y_{0},z_{0}),F_{y}(x_{0},y_{0},z_{0}),F_{x}(x_{0},y_{0},z_{0}))$ ，即结论成立。

2.4 综合题

*1. 证 记 $\lambda =f^{'}(x_{0})$ , 由有限增量公式得到 $f(x_{0}+\Delta x)=f(x_{0})+\lambda \Delta x+o(\Delta x)$ , 于是有 $f(b_{n})=f(x_{0})+\lambda (b_{n}-x_{0})+o(b_{n}-x_{0})$ , $f(a_{n})=f(x_{0})+\lambda (a_{n}-x_{0})+o(a_{n}-x_{0})$ . 考虑

$$ \frac{o(b_{n}-x_{0})+o(a_{n}-x_{0})}{b_{n}-a_{n}}=\frac{o(b_{n}-x_{0})}{b_{n}-x_{0}}\cdot \frac{b_{n}-x_{0}}{b_{n}-a_{n}}+\frac{o(a_{n}-x_{0})}{a_{n}-x_{0}}\cdot \frac{a_{n}-x_{0}}{b_{n}-a_{n}}. $$

因 $\frac{b_{n}-x_{0}}{b_{n}-a_{n}},\frac{a_{n}-x_{0}}{b_{n}-a_{n}}$ 都有界，则 $\lim _{n\to \infty }\frac{o(b_{n}-x_{0})+o(a_{n}-x_{0})}{b_{n}-a_{n}}=0$ ，即

$$ o(b_{n}-x_{0})+o(a_{n}-x_{0})=o(b_{n}-a_{n}). $$

这时有

$$ f(b_{n})-f(a_{n})=\lambda (b_{n}-a_{n})+o(b_{n}-x_{0})+o(a_{n}-x_{0})=\lambda (b_{n}-a_{n})+o(b_{n}-a_{n}), $$

因此 $\lim _{n\to \infty }\frac{f(b_{n})-f(a_{n})}{b_{n}-a_{n}}=\lambda =f^{'}(x_{0}).$

- 答 $f(x)=ax^{2}+bx+c$ .

由 $u,v$ 的任意性可以看出

$$ \frac{f(u)-f(v)}{u-v}=\alpha f^{'}(u)+\beta f^{'}(v)=\alpha f^{'}(v)+\beta f^{'}(u), $$

从而得到 $(\alpha -\beta )(f^{'}(u)-f^{'}(v))=0$ ，因此 $\alpha =\beta =\frac{1}{2}$ 或者 $f^{'}$ 是一个常数。在后一种情况下， $f$ 是一个 $x$ 的一次函数。在前一种情况，即 $\alpha =\beta =\frac{1}{2}$ 时，条件化为 $\frac{f(u)-f(v)}{u-v}=\frac{1}{2}f^{'}(u)+\frac{1}{2}f^{'}(v)$ 。将此式中的 $u$ 看作变量， $v$ 看作常数，则 $f^{'}(u)=\frac{2[f(u)-f(v)]}{u-v}-f^{'}(v)$ ，由此容易看出 $f^{''}$ 是存在的，并且等式可以变形为

$$ 2(f(u)-f(v))=(f^{'}(u)+f^{'}(v))(u-v), $$

两端对 u 求导，并整理得到

$$ f^{'}(u)-f^{'}(v)=f^{''}(u)(u-v). $$

此式说明 $f^{''}$ 是存在的，两端继续对 $u$ 求导，得到 $f^{'''}(u)=0$ 。这说明 $f$ 是一个二次函数。

综上所述， $f$ 应该是一个不超过二次的有理函数，即 $f(x)=ax^{2}+bx+c.$

*3. 证 (必要性) 将齐次函数的定义式 $F(tx,ty)=t^{k}F(x,y)$ 中的 $t$ 看作变量，并对它求导得到

$$ xF_{1}^{'}(tx,ty)+yF_{2}^{'}(tx,ty)=kt^{k-1}F(x,y), $$

令 $t=1$ 就得到 $xF_{1}^{'}(x,y)+yF_{2}^{'}(x,y)=kF(x,y)$ .

(充分性)作辅助函数 $f(t)=\frac{F(tx,ty)}{t^{k}}$ ，则

$$ f^{'}(t)=\frac{txF_{1}^{'}(tx,ty)+tyF_{2}^{'}(tx,ty)-kF(tx,ty)}{t^{k+1}}=0, $$

这表明 $f(t)$ 是一个关于 $t$ 的常数，显然 $f(1)=F(x,y)$ ，因此 $F(tx,ty)=t^{k}F(x,y)$ ，即 $F(x,y)$ 是一个 $k$ 次齐次函数.

- 答 $u(x,y)=\frac{1}{16}(x^{2}+y^{2})^{2}+C_{1}\ln (x^{2}+y^{2})+C_{2}$ ，其中 $C_{1},C_{2}$ 是任意常数。

记 $r=\sqrt{x^{2}+y^{2}}$ ，则 $\frac{\partial r}{\partial x}=\frac{x}{r},\frac{\partial r}{\partial y}=\frac{y}{r}$ 。由链式法则得到

$$ \frac{\partial u}{\partial x}=\frac{df}{dr}\cdot \frac{\partial r}{\partial x}=\frac{x}{r}\cdot f^{'}(r), \frac{\partial u}{\partial y}=\frac{df}{dr}\cdot \frac{\partial r}{\partial y}=\frac{y}{r}\cdot f^{'}(r). $$

进一步可以计算出二阶偏导数

$$ \frac{\partial ^{2}u}{\partial x^{2}}=\frac{x^{2}}{r^{2}}\cdot f^{''}(r)+\frac{1}{r}\cdot f^{'}(r)-\frac{x^{2}}{r^{3}}\cdot f^{'}(r), $$

$$ \frac{\partial ^{2}u}{\partial y^{2}}=\frac{y^{2}}{r^{2}}\cdot f^{''}(r)+\frac{1}{r}\cdot f^{'}(r)-\frac{y^{2}}{r^{3}}\cdot f^{'}(r), $$

注意到条件 $\frac{\partial ^{2}u}{\partial x^{2}}+\frac{\partial ^{2}u}{\partial y^{2}}=x^{2}+y^{2}$ 得到 $f^{''}(r)+\frac{1}{r}\cdot f^{'}(r)=r^{2}$ 。最后这个方程等价于 $(rf^{'}(r))^{'}=$

$r^{3}$ ，于是 $f^{'}(r)=\frac{1}{4}r^{3}+\frac{c_{1}}{r}$ ，继续积分得到 $f(r)=\frac{1}{16}r^{4}+c_{1}\ln r+c_{2}$ ，因此

$$ u(x,y)=f(r)=\frac{1}{16}(x^{2}+y^{2})^{2}+C_{1}\ln (x^{2}+y^{2})+C_{2}, $$

其中 $C_{1}=\frac{c_{1}}{2},C_{2}=c_{2}$ 都是任意常数.

- 证 对于区域 $D$ 内的点 $(x_{0},y_{0}),x_{0}\ne 0,|x_{0}|<R$ ，做连接点 $(x_{0},y_{0})$ 与原点的曲线 $L:x=t,y=\frac{y_{0}}{x_{0}^{k}}t^{k},t\in [0,x_{0}]$ . 构造辅助函数 $F(t)=f(t,\frac{y_{0}}{x_{0}^{k}}t^{k})$ ，则

$F^{'}(t)=f_{1}^{'}(t,\frac{y_{0}}{x_{0}^{k}}t^{k})+\frac{y_{0}}{x_{0}^{k}}\cdot kt^{k-1}f_{2}^{'}(t,\frac{y_{0}}{x_{0}^{k}}t^{k})=\frac{1}{t}(tf_{1}^{'}(t,\frac{y_{0}}{x_{0}^{k}}t^{k})+k\cdot \frac{y_{0}}{x_{0}^{k}}t^{k}f_{2}^{'}(t,\frac{y_{0}}{x_{0}^{k}}t^{k}))=0,$ 这样就得到 $F(t)$ 在 $[0,x_{0}]$ 上是一个常数函数，从而 $f(x_{0},y_{0})=f(0,0)$ . 利用连续性可以知道在 $x=0$ 时，也有 $f(x,y)=f(0,0)$ .

- 答 $f(v)=\frac{1}{25}e^{5v}+C_{1}v+C_{2}$ ，其中 $C_{1},C_{2}$ 是任意常数.

记 $v=\ln r,r=\sqrt{x^{2}+y^{2}}$ ，则 $\frac{dv}{dr}=\frac{1}{r},\frac{\partial r}{\partial x}=\frac{x}{r},\frac{\partial r}{\partial y}=\frac{y}{r}$ . 由链式法则得到

$$ \frac{\partial u}{\partial x}=\frac{df}{dv}\cdot \frac{dv}{dr}\cdot \frac{\partial r}{\partial x}=\frac{x}{r^{2}}\cdot f^{'}(v), \frac{\partial u}{\partial y}=\frac{df}{dv}\cdot \frac{dv}{dr}\cdot \frac{\partial r}{\partial y}=\frac{y}{r^{2}}\cdot f^{'}(v). $$

进一步可以计算出二阶偏导数

$$ \frac{\partial ^{2}u}{\partial x^{2}}=\frac{x^{2}}{r^{4}}\cdot f^{''}(v)+\frac{1}{r^{2}}\cdot f^{'}(v)-\frac{2x^{2}}{r^{4}}\cdot f^{'}(v), $$

$$ \frac{\partial ^{2}u}{\partial y^{2}}=\frac{y^{2}}{r^{4}}\cdot f^{''}(v)+\frac{1}{r^{2}}\cdot f^{'}(v)-\frac{2y^{2}}{r^{4}}\cdot f^{'}(v). $$

代入条件 $\frac{\partial ^{2}u}{\partial x^{2}}+\frac{\partial ^{2}u}{\partial y^{2}}=(x^{2}+y^{2})^{\frac{3}{2}}$ 并化简，可以得到微分方程 $f^{''}(v)=e^{5v}$ ，解之得

$$ f(v)=\frac{1}{25}e^{5v}+C_{1}v+C_{2}, $$

其中 $C_{1},C_{2}$ 是任意常数.

- 答 $f(x)=x^{2}$ .

首先在关系式 $f(xy)=f(x)f(y)$ 中令 $x=y=1$ ，则得到 $f^{2}(1)=f(1)$ ，这样就有 $f(1)=0$ 或者 $f(1)=1$ 。如果 $f(1)=0$ ，那么就有 $f(x)=f(x)f(1)=0$ ，与 $f^{'}(1)=2$ 矛盾。因此只能有 $f(1)=1$ 。

另一方面，有 $f(xy)-f(x)=f(x)[f(y)-1]$ ，两端同时除以 $x(y-1)$ ，并令 $y\to 1$ ，则得到 $f^{'}(x)=\frac{2f(x)}{x}$ 利用分离变量法解这个一阶方程，并注意到 $f^{'}(1)=2$ ，可以得到 $f(x)=x^{2}$ .

- 答 $f(x)=x^{2}+x.$

首先在等式

$$ f(x+y)=f(x)+f(y)+2xy $$

中令 $x=y=0$ 得到 $f(0)=0$ . 对固定的 $x$ , 以及任意的 $y\ne 0$ 都有

$$ \frac{f(x+y)-f(x)}{y}=\frac{f(y)}{y}+2x, 即 \frac{f(x+y)-f(x)}{y}=\frac{f(y)-f(0)}{y-0}+2x. $$

令 $y\to 0$ ，由 $f^{'}(0)=1$ 则得到 $f^{'}(x)=2x+1$ . 解这个微分方程，并注意到 $f(0)=0$ ，就有 $f(x)=x^{2}+x$ .

- 答 $f(x)=\tan x$ .

在关系式 $f(x+y)=\frac{f(x)+f(y)}{1-f(x)f(y)}$ 中，令 $x=y=0$ 可以得到 $f(0)=0$ . 其次还有等式

$$ \frac{f(x+y)-f(x)}{y}=\frac{f(y)}{y}\cdot \frac{1+f^{2}(x)}{1-f(x)f(y)}, $$

令 $y\to 0$ 并注意到 $f$ 在原点的连续性, 可以得到微分方程 $f^{'}(x)=1+f^{2}(x)$ , 利用分离变量法解这个方程并注意到 $f(0)=0$ , 可以得到 $f(x)=\tan x$ .

- 答 $f(x)=xe^{x}$ .

在关系式 $f(a+b)=e^{a}f(b)+e^{b}f(a)$ 中，令 $a=b=0$ 得到 $f(0)=0$ 。又 $b\ne 0$ 时，有

$$ \frac{f(a+b)-f(a)}{b}=e^{a}\cdot \frac{f(b)}{b}+f(a)\cdot \frac{e^{b}-1}{b}, $$

令 $b\to 0$ 得到

$$ f^{'}(a)=\lim_{b\to 0}\frac{f(a+b)-f(a)}{b}=e^{a}\cdot \lim_{b\to 0}\frac{f(b)}{b}+f(a)\cdot \lim_{b\to 0}\frac{e^{b}-1}{b}=e^{a}+f(a). $$

解一阶微分方程

$$ f^{'}(x)=f(x)+e^{x} $$

得到 $f(x)=xe^{x}+ce^{x}$ ，又 $f(0)=0$ ，因此 $c=0$ ，问题的解为 $f(x)=xe^{x}$

*11. 答 $f(x)=\frac{x}{2}+f(0)$ .

记 $u=x+y,v=x-y$ ，作函数 $g(t)=f(t)-\frac{t}{2}$ ，则条件 $|f(x+y)-f(x-y)-y|\le y^{2}$ 可以转化为

$$ |g(u)-g(v)|\le \frac{(u-v)^{2}}{4}. $$

当 $u\ne v$ 时有 $|\frac{g(u)-g(v)}{u-v}|\le \frac{|u-v|}{4}$ , 令 $u\to v$ 得到 $\lim _{u\to v}|\frac{g(u)-g(v)}{u-v}|=0$ , 这也就意味着 $\lim _{u\to v}\frac{g(u)-g(v)}{u-v}=0$ , 即 $g(t)$ 在任意一点都是可导的, 且导数等于零, 因此 $g(t)$ 是一个常数. 由于 $g(0)=f(0)$ , 因此 $g(t)=f(0)$ , 于是 $f(x)=\frac{x}{2}+f(0)$ .

*12. 证 将 $z=x+y\varphi (z)$ 分别对 $x,y$ 求偏导后解出

$$ \frac{\partial z}{\partial x}=\frac{1}{1-y\varphi ^{'}(z)},\frac{\partial z}{\partial y}=\frac{\varphi (z)}{1-y\varphi ^{'}(z)}=\varphi (z)\frac{\partial z}{\partial x}. $$

于是

$$ \frac{\partial u}{\partial x}=f^{'}(z)\frac{\partial z}{\partial x}, \frac{\partial u}{\partial y}=f^{'}(z)\frac{\partial z}{\partial y}=f^{'}(z)\varphi (z)\frac{\partial z}{\partial x}=\varphi (z)\frac{\partial u}{\partial x}. $$

故此当 $n=1$ 时等式成立. 设 $\frac{\partial ^{n}u}{\partial y^{n}}=\frac{\partial ^{n-1}}{\partial x^{n-1}}\{[\varphi (z)]^{n}\frac{\partial u}{\partial x}\}$ . 对 $y$ 求导得

$$ \begin{aligned} \frac{\partial ^{n+1}u}{\partial y^{n+1}}&=\frac{\partial }{\partial y}\frac{\partial ^{n-1}}{\partial x^{n-1}}\{[\varphi (z)]^{n}\frac{\partial u}{\partial x}\}=\frac{\partial ^{n-1}}{\partial x^{n-1}}\frac{\partial }{\partial y}\{[\varphi (z)]^{n}\frac{\partial u}{\partial x}\} \\ &=\frac{\partial ^{n-1}}{\partial x^{n-1}}\{n[\varphi (z)]^{n-1}\varphi ^{'}(z)\frac{\partial z}{\partial y}\frac{\partial u}{\partial x}+[\varphi (z)]^{n}\frac{\partial ^{2}u}{\partial x\partial y}\} \\ &=\frac{\partial ^{n-1}}{\partial x^{n-1}}\{n[\varphi (z)]^{n-1}\varphi ^{'}(z)\frac{\partial z}{\partial x}\frac{\partial u}{\partial y}+[\varphi (z)]^{n}\frac{\partial ^{2}u}{\partial x\partial y}\} \\ &=\frac{\partial ^{n-1}}{\partial x^{n-1}}\frac{\partial }{\partial x}\{[\varphi (z)]^{n}\frac{\partial u}{\partial y}\} \\ &=\frac{\partial ^{n}}{\partial x^{n}}\{[\varphi (z)]^{n}\frac{\partial u}{\partial y}\} \\ &=\frac{\partial ^{n}}{\partial x^{n}}\{[\varphi (z)]^{n+1}\frac{\partial u}{\partial x}\}. \end{aligned} $$

由归纳法知对任意正整数 n 等式成立.

- 答 $f(0)=0,f^{'}(0)=0,f^{''}(0)=4,\lim _{x\to 0}(1+\frac{f(x)}{x})^{\frac{1}{x}}=e^{2}.$

因为

$$ e^{3}=\lim_{x\to 0}(1+x+\frac{f(x)}{x})^{\frac{1}{x}}=e^{\lim_{x\to 0}\frac{1}{x}\ln (1+x+\frac{f(x)}{x})}, $$

所以

$$ \lim_{x\to 0}\frac{1}{x}\ln (1+x+\frac{f(x)}{x})=3. $$

由无穷小比较, 可知

$$ \lim_{x\to 0}\ln (1+x+\frac{f(x)}{x})=0, $$

以及

$$ \lim_{x\to 0}\frac{x+\frac{f(x)}{x}}{x}=3. $$

从而 $1+\frac{f(x)}{x^{2}}=3+\alpha $ ，其中 $\lim _{x\to 0}\alpha =0$ ，即 $f(x)=2x^{2}+o(x^{2})$ 。由此可得 $f(0)=0,f^{'}(0)=0$ ， $f^{''}(0)=4$ 。并有

$$ \lim_{x\to 0}(1+\frac{f(x)}{x})^{\frac{1}{x}}=\lim_{x\to 0}(1+\frac{2x^{2}+o(x^{2})}{x})^{\frac{1}{x}}=e^{2}. $$

- 答 $f(0)=-1,f^{'}(0)=2.$

由条件 $\lim _{x\to 0}(\frac{\sin x}{x^{2}}+\frac{f(x)}{x})=2$ 得到

$$ \frac{\sin x}{x^{2}}+\frac{f(x)}{x}=2+o(1), x\to 0. $$

因此 $f(x)=2x-\frac{\sin x}{x}+o(x)$ . 由于 $f(x)$ 在点 $x=0$ 可导, 那么必然连续, 所以有

$$ f(0)=\lim_{x\to 0}f(x)=\lim_{x\to 0}(2x-\frac{\sin x}{x}+o(x))=-1. $$

另一方面，由导数的定义知道

$$ f^{'}(0)\lim_{x\to 0}\frac{f(x)-f(0)}{x}=\lim_{x\to 0}\frac{2x-\frac{\sin x}{x}+o(x)+1}{x}=\lim_{x\to 0}(2+\frac{x-\sin x}{x^{2}}+o(1))=2. $$

  - 答 $f^{'}(x)={\begin{matrix} \frac{[\varphi ^{'}(x)+\sin x]x-[\varphi (x)-\cos x]}{x^{2}}, & x\ne 0, \\ \frac{1}{2}[\varphi ^{''}(0)+1], & x=0; \end{matrix}$

欲使 $f(x)$ 在点 $x=0$ 处可导， $f(x)$ 在点 $x=0$ 处必须连续，于是有

$$ \lim_{x\to 0}f(x)=\lim_{x\to 0}\frac{\varphi (x)-\cos x}{x}=\lim_{x\to 0}\frac{\varphi ^{'}(x)+\sin x}{1}=\varphi ^{'}(0), $$

即当 $a=\varphi ^{'}(0)$ 时， $f(x)$ 在点 $x=0$ 处连续。当 $x\ne 0$ 时，

$$ f^{'}(x)=\frac{[\varphi ^{'}(x)+\sin x]x-[\varphi (x)-\cos x]}{x^{2}}; $$

当 $x=0$ 时，

故

$$ \begin{aligned} f^{'}(0)&=\lim_{x\to 0}\frac{f(x)-f(0)}{x-0}=\lim_{x\to 0}\frac{\frac{\varphi (x)-\cos x}{x}-\varphi ^{'}(0)}{x}=\lim_{x\to 0}\frac{\varphi (x)-\cos x-x\varphi ^{'}(0)}{x^{2}} \\ &=\lim_{x\to 0}\frac{\varphi ^{'}(x)+\sin x-\varphi ^{'}(0)}{2x}=\lim_{x\to 0}\frac{\varphi ^{''}(x)+\cos x}{2}=\frac{1}{2}[\varphi ^{''}(0)+1]. \\ f^{'}(x)&={\begin{matrix} \frac{[\varphi ^{'}(x)+\sin x]x-[\varphi (x)-\cos x]}{x^{2}}, & x\ne 0, \\ \frac{1}{2}[\varphi ^{''}(0)+1], & x=0. \end{matrix} \end{aligned} $$

- 答 连续.

因为

$$ \begin{aligned} \lim_{x\to 0}f^{'}(x)&=\lim_{x\to 0}\frac{[\varphi ^{'}(x)+\sin x]x-\varphi (x)+\cos x}{x^{2}} \\ &=\lim_{x\to 0}\frac{\varphi ^{'}(x)+\sin x+x[\varphi ^{'}(x)+\cos x]-\varphi ^{'}(x)-\sin x}{2x}, \\ &=\lim_{x\to 0}\frac{\varphi ^{''}(x)+\cos x}{2} \\ &=\frac{\varphi ^{''}(0)+1}{2}. \end{aligned} $$

所以， $f^{'}(x)$ 在点 $x=0$ 处连续.

- 答 $f(x,y)=e^{-x}\sin y.$

题设中的关于 $y$ 的微分方程 $\frac{f_{y}(0,y)}{f(0,y)}=\cot y$ ，则

$$ \ln f(0,y)=ln|\sin y|+c 或 f(0,y)=csiny. $$

由 $f(0,\frac{\pi }{2})=1$ 得 $c=1$ ，故 $f(0,y)=\sin y$ 。再解题设中关于 $x$ 的微分方程 $\frac{\partial f}{\partial x}=-f(x,y)$ ，则 $f(x,y)=c(y)e^{-x}$ 。根据 $f(0,y)=\sin y$ 得 $c(y)=\sin y$ 。故 $f(x,y)=e^{-x}\sin y$ 。

*17. 答 $u_{xx}^{''}(x,2x)=u_{yy}^{''}(x,2x)=-\frac{4}{3}x,u_{xy}^{''}(x,2x)=\frac{5}{3}x.$

令 $\xi =x-y,\eta =x+y$ ，则 $x=\frac{\eta +\xi }{2},y=\frac{\eta -\xi }{2}$ . 于是

$$ \frac{\partial u}{\partial x}=\frac{\partial u}{\partial \xi }\frac{\partial \xi }{\partial x}+\frac{\partial u}{\partial \eta }\frac{\partial \eta }{\partial x}=\frac{\partial u}{\partial \xi }+\frac{\partial u}{\partial \eta }, \frac{\partial u}{\partial y}=\frac{\partial u}{\partial \xi }\frac{\partial \xi }{\partial y}+\frac{\partial u}{\partial \eta }\frac{\partial \eta }{\partial y}=-\frac{\partial u}{\partial \xi }+\frac{\partial u}{\partial \eta }, $$

$$ \frac{\partial ^{2}u}{\partial x^{2}}=\frac{\partial ^{2}u}{\partial \xi ^{2}}+2\frac{\partial ^{2}u}{\partial \xi \partial \eta }+\frac{\partial ^{2}u}{\partial \eta ^{2}}, \frac{\partial ^{2}u}{\partial x^{2}}=\frac{\partial ^{2}u}{\partial \xi ^{2}}-2\frac{\partial ^{2}u}{\partial \xi \partial \eta }+\frac{\partial ^{2}u}{\partial \eta ^{2}}. $$

由条件 $\frac{\partial ^{2}u}{\partial x^{2}}-\frac{\partial ^{2}u}{\partial y^{2}}=0$ ，得到 $\frac{\partial ^{2}u}{\partial \xi \partial \eta }=0$ 。由于可得

$$ u=\varphi (\xi )+\psi (\eta )=\varphi (x-y)+\psi (x+y), $$

其中 $\varphi ,\psi $ 具有连续的二阶导数.

由于 $u(x,2x)=x,u_{x}^{'}(x,2x)=x^{2}$ ，有

$$ \begin{array}{l} \varphi (-x)+\psi (3x)=x, \\ u_{x}^{'}(x,2x)=\varphi ^{'}(-x)+\psi ^{'}(3x)=x^{2}, \end{array} $$

( * * )

对 $(*)$ 式求导可以得到

$$ -\varphi ^{'}(-x)+3\psi ^{'}(3x)=1. $$

联立方程（）、（*）可以解出 $\varphi ^{'}(-x)=\frac{3x^{2}-1}{4}$ ，即 $\varphi ^{'}(x)=\frac{3x^{2}-1}{4}$ ，解得

$$ \varphi (x)=\frac{x^{3}}{4}-\frac{x}{4}+C, \psi (3x)=\frac{x^{3}+3x}{4}-C, $$

以 $x$ 替换 $3x$ 得到

故

$$ \begin{aligned} &\psi (x)=\frac{x^{3}+27x}{108}-C. \\ &u(x,y)=\varphi (x-y)+\psi (x+y) \\ &  =\frac{(x-y)^{3}}{4}-\frac{x-y}{4}+C+\frac{(x+y)^{3}+27(x+y)}{108}-C \\ &  =\frac{1}{4}[(x-y)^{3}+(x-y)+(\frac{x+y}{3})^{3}+(x+y)]. \end{aligned} $$

计算可以得到

$$ u_{xx}^{''}(x,y)=\frac{1}{9}(14x-13y), u_{yy}^{''}(x,y)=\frac{1}{9}(14x-13y), $$

$$ u_{xy}^{''}(x,y)=\frac{1}{9}(-13x+14y). $$

因此

$$ u_{xx}^{''}(x,2x)=u_{yy}^{''}(x,2x)=-\frac{4}{3}x, u_{xy}^{''}(x,2x)=\frac{5}{3}x. $$

*18. 证 令 $F(\theta )=f(\cos \theta ,\sin \theta )$ ，则在区间 $[0,2\pi ]$ 上 $F(\theta )$ 可导，且 $F(0)=F(\frac{\pi }{2})=F(2\pi )$ ，由罗尔定理知至少存在两个不同的点 $\xi ,\eta \in (0,2\pi )$ ，使得 $F^{'}(\xi )=F^{'}(\eta )=0$ . 而 $F^{'}(\theta )=-\sin \theta f_{1}^{'}+\cos f_{2}^{'}$ ，将 $\xi ,\eta $ 代入即得所证.

19. 答 0.

方法1 由麦克劳林公式知道 $\frac{f^{(2006)}(0)}{2006!}$ 是函数 $f(x)=e^{x^{2}}\sin x$ 的麦克劳林展开式的 $x^{2006}$ 项的系数。但是，显然 $e^{x^{2}}$ 的麦克劳林展开式只含有 $x$ 的偶数次项，而 $\sin x$ 的麦克劳林展开式只含有 $x$ 的奇数次项，这样 $f(x)$ 的麦克劳林展开式只有 $x$ 的奇数次项，也就是所有偶数次项的系数全是零。所以 $f^{(2006)}(0)=0$ 。

方法2 由于 $f(x)$ 是奇函数，因此它的偶数阶导数一定也是奇函数，因此 $f^{(2006)}(x)$ 是奇函数，这说明 $f^{(2006)}(0)=0$

- 答 $f^{(2n)}(0)=(-1)^{n-1}2(2n-1)!(1+\frac{1}{3}+\cdots +\frac{1}{2n-1}),f^{(2n-1)}(0)=0,n\ge 1.$

方法1 利用 $\arctan x$ 的麦克劳林级数 $\arctan x=\sum (-1)^{n-1}\frac{x^{2n-1}}{2n-1}$ . 可以看到

$$ f(x)=(\arctan x)^{2}=(\sum (-1)^{n-1}\frac{x^{2n-1}}{2n-1})^{2}. $$

在 $(*)$ 式中，由于 $\arctan x$ 得幂级数展开式中只有 $x$ 的奇数次项，因此平方之后只有 $x$ 的偶数次项，也就是所有奇数次项的系数全部是零，因此 $f^{(2n-1)}(0)=0,n\ge 1$ 。利用柯西乘积计算 $f(x)$ 的麦克劳林展开式中 $x$ 的 $2n$ 次项的系数为

$$ \begin{aligned} &\sum (-1)^{k-1}\frac{1}{2k-1}\cdot (-1)^{n-k}\frac{1}{2(n-k+1)-1}=(-1)^{n-1}\sum \frac{1}{(2k-1)(2n-2k+1)} \\ &=(-1)^{n-1}\frac{1}{2n}\sum \frac{(2k-1)+(2n-2k+1)}{(2k-1)(2n-2k+1)}=(-1)^{n-1}\frac{1}{2n}\sum (\frac{1}{2k-1}+\frac{1}{2n-2k+1}) \\ &=(-1)^{n-1}\frac{1}{n}\sum \frac{1}{2k-1}. \\ &因此 \\ &f^{(2n)}(0)=(-1)^{n-1}2(2n-1)!(1+\frac{1}{3}+\ldots +\frac{1}{2n-1}), \\ &解出 \\ &f^{(2n)}(0)=(-1)^{n-1}2(2n-1)!(1+\frac{1}{3}+\ldots +\frac{1}{2n-1}). \end{aligned} $$

方法2 由2.1节例5，设 $y=\arctan x$ 。则当 $n$ 为偶数时， $y^{(n)}(0)=0$ ；当 $n$ 为奇数时， $y^{(n)}(0)=(-1)^{\frac{n-1}{2}}(n-1)!$ 。

再由高阶导数的莱布尼茨以式 $f^{(2n)}(x)=(y^{2})^{(2n)}=\sum C_{2n}^{k}y^{(k)}y^{(2n-k)}$ ，因两个整数 $k$ 与 $2n-k$ 同奇偶，则

$$ \begin{aligned} f^{(2n)}(0)&=(y^{2})^{(2n)}|_{x=0}=\sum C_{2n}^{2k+1}y^{(2k+1)}y^{(2n-2k-1)}|_{x=0} \\ &=\sum \frac{(2n)!}{(2k+1)!(2n-2k-1)!}\cdot (-1)^{k}(2k)!\cdot (-1)^{n-k-1}(2n-2k-2)! \\ &=(-1)^{n-1}(2n)!\sum \frac{1}{(2k+1)(2n-2k-1)} \\ &=(-1)^{n-1}(2n-1)!\sum (\frac{1}{(2k+1)}+\frac{1}{(2n-2k-1)}) \\ &=(-1)^{n-1}2(2n-1)!(1+\frac{1}{3}+\ldots +\frac{1}{2n-1}). \end{aligned} $$

因 $f^{(2n-1)}(x)$ 是奇函数，则 $f^{(2n-1)}(0)=0$

- 答 $S_{n}=\frac{1}{2^{n}}\cot \frac{x}{2^{n}}-\cot x.$

把恒等式 $\cos \frac{x}{2}\cos \frac{x}{2^{2}}\ldots \cos \frac{x}{2^{n}}=\frac{\sin x}{2^{n}\sin \frac{x}{2^{n}}}$ 两边取对数，有

$$ \ln \cos \frac{x}{2}+\ln \cos \frac{x}{2^{2}}+\ldots +\ln \cos \frac{x}{2^{n}}=\ln \sin x-\ln \sin \frac{x}{2^{n}}-nln2, $$

两边对 $x$ 求导并化简，得到

$$ \frac{1}{2}\tan \frac{x}{2}+\frac{1}{2^{2}}\tan \frac{x}{2^{2}}+\ldots +\frac{1}{2^{n}}\tan \frac{x}{2^{n}}=\frac{1}{2^{n}}\cot \frac{x}{2^{n}}-\cot x. $$

- 答 $\frac{1}{2}$ .

过点 $(x,f(x))$ 的曲线 $y=f(x)$ 的切线方程为： $Y-f(x)=f^{'}(x)(X-x)$ ，注意到 $f^{'}(0)=0,f^{''}(0)>0$ ，所以当 $x\ne 0$ 时， $f^{'}(x)\ne 0$ 。因此，此直线在 $x$ 轴上的截距为 $\mu =x-\frac{f(x)}{f^{'}(x)}$ 。且 $\lim _{x\to 0}\mu =\lim _{x\to 0}x-\lim _{x\to 0}\frac{f(x)}{f^{'}(x)}=0$ 。利用泰勒公式将 $f(x)$ 在 $x_{0}=0$ 点处展开，得到

$$ f(x)=f(0)+f^{'}(0)x+\frac{1}{2}f^{''}(\xi _{1})x^{2}=f^{''}(\xi _{1})x^{2}, $$

其中 $\xi _{1}$ 在0与 $x$ 之间. 类似地可得 $f(\mu )=\frac{1}{2}f^{''}(\xi _{2})\mu ^{2}$ , 其中 $\xi _{2}$ 在0与 $\mu $ 之间. 代入得

$$ \begin{aligned} \lim_{x\to 0}\frac{xf(\mu )}{\mu f(x)}&=\lim_{x\to 0}\frac{\frac{1}{2}xf^{''}(\xi _{2})\mu ^{2}}{\frac{1}{2}\mu f^{''}(\xi _{1})x^{2}}=\lim_{x\to 0}\frac{f^{''}(\xi _{2})}{f^{''}(\xi _{1})}\cdot \lim_{x\to 0}\frac{\mu }{x}=\lim_{x\to 0}\frac{x-\frac{f(x)}{f^{'}(x)}}{x}=\lim_{x\to 0}\frac{xf^{'}(x)-f(x)}{xf^{'}(x)} \\ &=\lim_{x\to 0}\frac{xf^{''}(x)}{f^{'}(x)+xf^{''}(x)}=\lim_{x\to 0}\frac{f^{''}(x)}{\frac{f^{'}(x)}{x}+f^{''}(x)}=\frac{f^{''}(0)}{f^{''}(0)+f^{''}(0)}=\frac{1}{2}. \end{aligned} $$

- 证 由积分中值定理知, 存在 $\eta \in [\frac{3}{4},1]$ , 使得

$$ f(\eta )=\frac{1}{1-\frac{3}{4}}\int f(x)dx=4\int f(x)dx=f(0). $$

又函数 $f(x)$ 在区间 $[0,\eta ]\subset [0,1]$ 上连续， $(0,\eta )$ 内可导，由罗尔定理知，至少存在一点 $\xi \in (0,\eta )\subset (0,1)$ ，使得 $f^{'}(\xi )=0$ 。

24.（1）证 在区间 $[\arctan a,\frac{\pi }{2}]$ 上定义函数

$$ F(x)={\begin{matrix} f(\tan x), & x\in [\arctan a,\frac{\pi }{2}), \\ f(a), & x=\frac{\pi }{2}. \end{matrix} $$

由条件可以得到 $F(x)$ 在 $[\arctan a,\frac{\pi }{2}]$ 上连续，在 $(\arctan a,\frac{\pi }{2})$ 内可导，且

$$ F(\arctan a)=F(\frac{\pi }{2})=f(a), $$

由罗尔定理, 至少存在一点 $\eta \in (\arctan a,\frac{\pi }{2})$ , 使得 $F^{'}(\eta )=0$ , 简单计算可以得到 $F^{'}(x)=f^{'}(\tan x)\sec ^{2}x$ , 由 $\sec x\ne 0$ , 因此 $f^{'}(\tan \eta )=0$ , 取 $\xi =\tan \eta $ , 则 $f^{'}(\xi )=0$ .

- 证 设 $\alpha =\arctan \alpha $ ，即 $a=\tan \alpha $ ，在区间 $[-\frac{\pi }{2},\alpha ]$ 上考虑函数

$$ F(x)={\begin{matrix} f(\tan x), & -x\in (-\frac{\pi }{2},a], \\ \lim_{x\to -\infty }f(x), & x=-\frac{\pi }{2}. \end{matrix} $$

由条件 $f(a)=\lim _{x\to -\infty }f(x)$ 可以得到 $F(-\frac{\pi }{2})=F(\alpha )$ ，并且 $F$ 在区间 $[-\frac{\pi }{2},\alpha ]$ 上连续，在开区间 $(-\frac{\pi }{2},\alpha )$ 内可导，由罗尔定理知道至少存在一点 $\eta $ ，使得

$$ F^{'}(\eta )=f^{'}(\tan \eta )\sec ^{2}\eta =0, $$

但是显然 $\sec \eta \ne 0$ ，取 $\xi =\tan \eta $ ，则有 $f^{'}(\xi )=0.$

- 证 在区间 $[-\frac{\pi }{2},\frac{\pi }{2}]$ 上考虑函数

$$ F(x)={\begin{matrix} f(\tan x), & -x\in (-\frac{\pi }{2},\frac{\pi }{2}), \\ \lim_{x\to \infty }f(x), & x=\pm \frac{\pi }{2}. \end{matrix} $$

由条件 $\lim _{x\to +\infty }f(x)=\lim _{x\to -\infty }f(x)$ 可以得到 $F(-\frac{\pi }{2})=F(\frac{\pi }{2})$ ，并且 $F$ 在区间 $[-\frac{\pi }{2},\frac{\pi }{2}]$ 上连续，在开区间 $(-\frac{\pi }{2},\frac{\pi }{2})$ 内可导，由罗尔定理知道至少存在一点 $\eta $ ，使得

$$ F^{'}(\eta )=f^{'}(\tan \eta )\sec ^{2}\eta =0, $$

但是显然 $\sec \eta \ne 0$ ，取 $\xi =\tan \eta $ ，则有 $f^{'}(\xi )=0$

- 证 构造辅助函数 $F(x)=f(x)-e^{-x}$ ，则 $F(x)$ 在 $[0,+\infty )$ 上连续可导且 $F(0)=0$ ，由于 $|f(x)|\le e^{-x}$ ，因此 $\lim _{x\to +\infty }f(x)=0$ ，这样就有 $\lim _{x\to +\infty }F(x)=0$ ，引用无穷区间上的罗尔定理就知道必然存在一点 $\xi $ 使得 $F^{'}(\xi )=0$ ，即 $f^{'}(\xi )=-e^{-\xi }$ .

- 证 容易看到 $\lim _{x\to 0}\frac{x}{1+x^{2}}=\lim _{x\to +\infty }\frac{x}{1+x^{2}}=0$ ，利用夹逼准则得到 $\lim _{x\to 0}f(x)=\lim _{x\to +\infty }f(x)=0.$ 构造辅助函数

$$ F(x)=f(x)-\frac{x}{1+x^{2}}, $$

可以看到 $F(x)$ 在 $[0,+\infty )$ 上连续且可导， $F(0)=0=\lim _{x\to +\infty }F(x)$ ，由无穷区间罗尔定理知道必然存在一点 $\xi $ ，使得 $F^{'}(\xi )=0$ ，即 $f^{'}(\xi )=\frac{1-\xi ^{2}}{(1+\xi ^{2})^{2}}$ .

*27. 证 利用介值定理选择 $0<\xi _{1}<\xi _{2}<\ldots <\xi _{n-1}<1$ 使得 $f(\xi _{i})=\lambda _{1}+\ldots +\lambda _{i},1\le i\le n-1$ . 分别在 $n$ 个区间 $[0,\xi _{1}],[\xi _{1},\xi _{2}],\ldots ,[\xi _{n-1},1]$ 上使用拉格朗日中值定理，得到

$$ \frac{f(\xi _{1})-f(0)}{\xi _{1}-0}=f^{'}(x_{1}), \frac{f(\xi _{2})-f(\xi _{1})}{\xi _{2}-\xi _{1}}=f^{'}(x_{2}), \ldots , \frac{f(1)-f(\xi _{n-1})}{1-\xi _{n-1}}=f^{'}(x_{n}), $$

其中 $x_{1},x_{2},\cdots ,x_{n}$ 分别依次在区间 $(0,\xi _{1}),(\xi _{1},\xi _{2}),\cdots ,(\xi _{n-1},1)$ 内。变形为

$$ \frac{\lambda _{1}}{f^{'}(x_{1})}=\xi _{1}, \frac{\lambda _{2}}{f^{'}(x_{2})}=\xi _{2}-\xi _{1}, \ldots , \frac{\lambda _{n}}{f^{'}(x_{n})}=1-\xi _{n-1}, $$

相加即得

$$ \frac{\lambda _{1}}{f^{'}(x_{1})}+\frac{\lambda _{2}}{f^{'}(x_{2})}+\ldots +\frac{\lambda _{n}}{f^{'}(x_{n})}=1. $$

*28. 证 构造辅助函数 $F(x)=[f(x)+f^{'}(x)+\ldots +f^{(n)}(x)]e^{-x}$ , $f(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 内可导，且 $F(a)=F(b)=0$ ，由罗尔定理，必存在 $\xi \in (a,b)$ 使得 $F^{'}(\xi )=0$ ，化简即 $f^{(n+1)}(\xi )=f(\xi )$ .

- 证 记 $Q(x)=(x^{2}-1)^{n}=(x-1)^{n}(x+1)^{n}$ ，则 $x=1$ 与 $x=-1$ 都是 $Q(x)$ 得 $n$ 重根， $Q(x)$ 的 $2n$ 个根都是实数。由 2.1 节的 20 题可以看出 $x=\pm 1$ 是 $Q(x)$ 的 $k(1\le k\le n-1)$ 阶导数的根。

由罗尔定理可以得到, $Q^{'}(x)$ 在区间 $(-1,1)$ 内至少有一个实根,于是 $Q^{'}(x)$ 在闭区间 $[-1,1]$ 上至少有三个不等实根,其中的两个根为 $x=\pm 1$ .对 $Q^{'}(x)$ 的两对相邻实根使用罗尔定理得到，在区间 $(-1,1)$ 内 $Q^{''}(x)$ 至少有两个不等实根，这样 $Q^{''}(x)$ 在区间 $[-1,1]$ 上至少有四个不等实根，其中的两个根为 $x=\pm 1$ 。依此类推， $Q^{(n-1)}(x)$ 在区间 $(-1,1)$ 内至少有 $n-1$ 个不等实根，这样在 $[-1,1]$ 上就至少有 $n+1$ 个不等实根，其中的两个根为 $x=\pm 1$ 。再次对 $Q^{(n-1)}(x)$ 的相邻实根使用罗尔定理，得到 $Q^{(n)}(x)$ 至少有 $n$ 个不等实根，且都在 $(-1,1)$ 内。又由于 $Q^{(n)}(x)$ 是一个 $n$ 次多项式，最多只有 $n$ 个根，所以 $Q^{(n)}(x)$ 有 $n$ 个实根且都在 $(-1,1)$ 内。

另外， $P_{n}(x)$ 与 $Q^{(n)}(x)$ 只相差一个常数因子，因此多项式 $P_{n}(x)=\frac{1}{2^{n}n!}\frac{d^{n}}{dx^{n}}(x^{2}-1)^{n}$ 的全部根都是实数，且均分布在 $(-1,1)$ 上.

*30. 方法1 利用结论：任何实系数非零多项式的虚根一定是成对出现的。设 $P(x)$ 有实零点，那么一定至少有两个，因为 $P(x)$ 的虚根不能有奇数个。显然它们都必须是负数，不妨设 $x_{1}<x_{2}<0$ 是 $P(x)$ 的两个根，构造辅助函数 $f(x)=P(x)e^{-x}$ ，那么 $f(x)$ 在 $[x_{1},x_{2}]$ 连续，在 $(x_{1},x_{2})$ 内可导，且 $f(x_{1})=f(x_{2})=0$ 。由罗尔定理在 $(x_{1},x_{2})$ 内至少存在一点 $\xi $ ，使得 $f^{'}(\xi )=-\frac{\xi ^{2n}}{(2n)!}e^{-\xi }=0$ ，但这显然是不可能的。故 $P(x)$ 无实零点。

方法2 显然 $P(x)$ 的实根只能是负数，因此只需要考虑多项式函数 $Q(t)=1-t+\frac{t^{2}}{2!}-\cdots +\frac{t^{2n}}{(2n)!}$ 在 $t>0$ 的根即可。考虑函数 $f(t)=Q(t)e^{t},t>0$ ，则

$$ f^{'}(t)=Q(t)e^{t}+Q^{'}(t)e^{t}=\frac{t^{2n}}{(2n)!}e^{t}>0. $$

这表明 $f(t)$ 是严格单调增加的函数，由 $f(0)=1$ ，因此 $f(t)>1$ ，进而 $Q(t)$ 不可能有实根.

方法3 设 $P_{n}(x)=1+x+\frac{x^{2}}{2!}+\ldots +\frac{x^{n}}{n!}$ ，用数学归纳法证明：当 $n$ 为奇数时，多项式 $P_{n}(x)$ 只有一个实根；当 $n$ 为偶数时，多项式 $P_{n}(x)$ 没有实根.

显然 $P_{0}(x)=1$ 与 $P_{2}(x)=1+x+\frac{x^{2}}{2}$ 都没有实根， $P_{1}(x)=1+x$ 有唯一的负实根.

设对 $2n$ 次以下多项式 $P_{k}(x)$ 结论都是对的，下面证明 $P_{2n+1}(x)$ 只有一个实根，而 $P_{2n+2}(x)$ 没有实根．由于奇数次多项式至少有一个实根，所以 $P_{2n+1}(x)$ 至少有一个实根．若 $P_{2n+1}(x)$ 有两个不等实根，那么根据罗尔定理得到 $P_{2n}(x)=P_{2n+1}^{'}(x)$ 至少有一个零点，与归纳假设矛盾．因此 $P_{2n+1}(x)$ 只有一个实根.

其次，对多项式 $P_{2n+2}(x)$ 显然有 $P_{2n+2}^{'}(x)=P_{2n+1}(x)$ ，由上知道 $P_{2n+2}(x)$ 应有唯一的驻点 $t$ ，这时 $P_{2n+2}^{'}(t)=P_{2n+1}(t)=0$ ，但是由归纳假设知 $P_{2n+2}^{''}(t)=P_{2n}(t)>0$ ，因此 $t$ 是 $P_{2n+2}(x)$ 的最小值点，而 $P_{2n+2}(t)=P_{2n+1}(t)+\frac{t^{2n}}{(2n)!}=\frac{t^{2n}}{(2n)!}>0$ 。因此 $P_{2n+2}(x)$ 的最小值是正的，也就是说它没有零点。

方法4 考虑 $e^{x}$ 的泰勒公式 $e^{x}=1+x+\frac{x^{2}}{2!}+\ldots +\frac{x^{2n}}{(2n)!}+\frac{e^{\xi }}{(2n+1)!}x^{2n+1}$ 反证法，若 $\hat{x}$ 是 $P(x)$ 的根，则必有 $\hat{x}<0$ ，于是 $e^{\overline{x}}=\frac{e^{\xi }}{(2n+1)!}\overline{x}^{2n+1}<0,$ 与 $e^{\overline{x}}>0$ 矛盾.

- 证 方法1 不妨假设 $f_{+}^{'}(a),f_{-}^{'}(b)$ 都是正的。由导数的定义可以看出，在点 $x=a$ 的右邻域内至少有一个点其值为正，同理，在点 $x=b$ 的右邻域内至少有一个点其值为负。那么由零点存在定理知道，必然存在 $c\in (a,b)$ 使得 $f(c)=0$ 。对函数 $f(x)$ 在区间 $[a,c],[c,b]$ 上使用罗尔定理，得到两点 $\xi _{1},\xi _{2}$ 使得 $f^{'}(\xi _{1})=f^{'}(\xi _{2})=0$ ，其中 $a<\xi _{1}<c<\xi _{2}<b$ 。在区间 $[\xi _{1},\xi _{2}]$ 上对 $f^{'}(x)$ 用罗尔定理得到，存在 $\eta $ 使得 $f^{''}(\eta )=0$ 。

方法2 仍然假设 $f_{+}^{'}(a),f_{-}^{'}(b)$ 都是正的。如果恒有 $f^{'}(x)\ge 0$ ，那么 $f(x)$ 将是单调增加的，由于 $f(b)=0$ ，那么只能有 $f(x)\equiv 0$ ，但是这与 $f_{+}^{'}(a)>0$ 矛盾。因此 $f^{'}(x)$ 一定要在某点 $x=c$ 取得负值，即 $f^{'}(c)<0$ 。由导数的达布定理，在 $[a,c],[c,b]$ 上分别存在一点 $\xi _{1}\in (a,c),\xi _{2}\in (c,b)$ 使得 $f^{'}(\xi _{1})=f^{'}(\xi _{2})=0$ 。在区间 $[\xi _{1},\xi _{2}]$ 上对 $f^{'}(x)$ 用罗尔定理得到，存在 $\eta $ 使得 $f^{''}(\eta )=0$ 。

方法3 由于 $f(x)$ 在 $[a,b]$ 上二阶可微，因此由泰勒公式，存在 $\xi ,\eta \in (a,b)$ 使得

$$ \begin{array}{l} f(b)=f(a)+f_{+}^{'}(a)(b-a)+\frac{f^{''}(\xi )}{2}(b-a)^{2} \\ f(a)=f(b)+f_{-}^{'}(b)(a-b)+\frac{f^{''}(\eta )}{2}(a-b)^{2}. \end{array} $$

以及

利用条件变形得到 $f^{''}(\xi )=\frac{2f_{+}^{'}(a)}{a-b},f^{''}(\eta )=\frac{2f_{-}^{'}(b)}{b-a}$ ，条件 $f_{+}^{'}(a)f_{-}^{'}(b)>0$ 蕴涵 $f_{+}^{'}(a)$ 与 $f_{-}^{'}(b)$ 同号，这将推出 $f^{''}(\xi )$ 与 $f^{''}(\eta )$ 必然是异号的。由导数的达布定理，方程 $f^{''}(x)=0$ 在 $(a,b)$ 内至少有一个零点。

- 证 利用行列式构造辅助函数

$$ \begin{aligned} g(t)&=|\begin{matrix} f(t) & t^{2} & t & 1 \\ f(x) & x^{2} & x & 1 \\ f(a) & a^{2} & a & 1 \\ f(b) & b^{2} & b & 1 \end{matrix}|, \\ g(a)&=g(b)=g(x)=0, \end{aligned} $$

则

由罗尔定理必然存在 $a<\alpha <x<\beta <b$ 使得 $g^{'}(\alpha )=g^{'}(\beta )=0$ 再用一次罗尔定理，必存在 $\alpha <\xi <\beta $ 使得 $g^{''}(\xi )=0$ . 按照第一行展开即得所求.

- 证 方法1 由条件 $f(x)$ 在闭区间 $[a,b]$ 上连续，在开区间 $(a,b)$ 内可导，在区间 $[a,c],[c,b]$ 上分别使用拉格朗日中值定理得到，存在两点 $x_{1}\in (a,c),x_{2}\in (c,b)$ ，使得

$$ f^{'}(x_{1})=\frac{f(c)-f(a)}{c-a}>0, f^{'}(x_{2})=\frac{f(b)-f(c)}{b-c}<0. $$

在闭区间 $[x_{1},x_{2}]$ 上考虑函数 $f^{'}(x)$ ，可见 $f^{'}(x)$ 在 $[x_{1},x_{2}]$ 上连续，在 $(x_{1},x_{2})$ 内可导，由拉

格朗日定理知道，至少存在一点 $\xi \in (x_{1},x_{2})\subset (a,b)$ ，使得 $f^{''}(\xi )=\frac{f^{'}(x_{2})-f^{'}(x_{1})}{x_{2}-x_{1}}<0$ .

方法2 利用泰勒公式. 由条件知道, $f(x)$ 在闭区间 $[a,b]$ 上一定连续, 且具有正的最大值, 设 $f(x)$ 在点 $x=x_{0}$ 取得正的最大值. 由泰勒公式知道, 一定存在一点 $\xi \in (x_{0},b)$ 使得

$$ f(b)=f(x_{0})+f^{'}(x_{0})(b-x_{0})+\frac{f^{''}(\xi )}{2}(b-x_{0})^{2}. $$

由费马引理 $f^{'}(x_{0})=0$ ，因此

$$ f^{''}(\xi )=\frac{2}{(b-x_{0})^{2}}(f(b)-f(x_{0}))=-\frac{2f(x_{0})}{(b-x_{0})^{2}}<0. $$

方法3 假设在 $(a,b)$ 内恒有 $f^{''}(x)\ge 0$ ，那么 $f^{'}(x)$ 必然是单调增加的。如果 $f^{'}(c)\ge 0$ ，那么 $f^{'}(x)$ 在区间 $[c,b]$ 上非负，因此 $f(x)$ 在 $[c,b]$ 上是单调增加的，与条件 $f(c)>0=f(b)$ 矛盾，于是只能有 $f^{'}(c)<0$ 。但这样就说明 $f^{'}(x)$ 在区间 $[a,c]$ 上恒为负的，因此 $f(x)$ 在区间 $[a,c]$ 上单调减少，与条件 $f(c)>0=f(a)$ 也矛盾。这表明假设错误，即必存在 $\xi \in (a,b)$ 使得 $f^{''}(\xi )<0$ 。

- 证 (右半部分)先将原来的不等式 $\frac{1}{e}-(1-\frac{1}{n})^{n}<\frac{1}{ne}$ 转化为等价的不等式

$$ \frac{1}{n}(\ln (1-\frac{1}{n})-1)<\ln (1-\frac{1}{n}). $$

引入辅助函数

$$ f(x)=(1-x)\ln (1-x)+x, $$

我们只需要证明在区间(0,1)内有 $f(x)>0$ 即可。在闭区间[0,1]上研究函数 $f(x)$ ，经过简单的计算可以得到 $f^{'}(x)=-\ln (1-x)$ ，显然在(0,1)内 $f^{'}(x)>0$ ，这说明 $f(x)$ 在(0,1)是严格单调上升的函数。又由于 $f(0)=0$ ，所以在(0,1)内 $f(x)>0$ 。

(左半部分)先将不等式 $\frac{1}{2ne}<\frac{1}{e}-(1-\frac{1}{n})^{n}$ 转化为等价不等式

$$ \ln (1-\frac{1}{n})<\frac{1}{n}(\ln (2-\frac{1}{n})-ln2-1). $$

引入辅助函数

$$ g(x)=xln(2-x)-(1+ln2)x-\ln (1-x), $$

只需要证明在(0,1)内 $g(x)>0$ 。在闭区间[0,1]上研究函数 $g(x)$ ，经过简单计算得到

$$ g^{'}(x)=\ln (2-x)-\frac{x}{2-x}-(1+ln2)+\frac{1}{1-x}=\ln (2-x)-\frac{2}{2-x}-ln2+\frac{1}{1-x}, $$

$$ g^{''}(x)=-\frac{1}{2-x}-\frac{2}{(2-x)^{2}}+\frac{1}{(1-x)^{2}}=\frac{x(x^{2}-4x+5)}{(2-x)^{2}(1-x)^{2}}. $$

在(0,1)内 $g^{''}(x)>0$ ，因此 $g^{'}(x)$ 是严格单调递增函数。而 $g^{'}(0)=0$ ，于是在(0,1)内 $g^{'}(x)>0$ 。由这个结果知道 $g(x)$ 在(0,1)内严格单调递增，又 $g(0)=0$ ，所以在(0,1)内 $g(x)>0$ 。

- 证 构造辅助函数 $f(x)=\cos xln(\sin x)-\sin xln(\cos x),0<x\le \frac{\pi }{4}$ ，则

$$ \begin{aligned} f^{'}(x)&=-\sin xln(\sin x)+\cos x\cdot \frac{\cos x}{\sin x}-\cos xln(\cos x)-\sin x\cdot \frac{-\sin x}{\cos x} \\ &=\frac{\cos ^{2}x}{\sin x}+\frac{\sin ^{2}x}{\cos x}-\cos xln(\cos x)-\sin xln(\sin x), \end{aligned} $$

由于显然的关系 $\ln (\sin x)<0$ 及 $\ln (\cos x)<0$ ，可以看出 $f^{'}(x)>0$ ，即 $f(x)$ 严格单调增加.又 $f(\frac{\pi }{4})=0$ ，因此在 $0<x<\frac{\pi }{4}$ 时， $f(x)<0$ ，即 $(\sin x)^{\cos x}<(\cos x)^{\sin x}$

*36. 证 首先

$$ [f^{''}(x)-2f^{'}(x)]-3[f^{'}(x)-2f(x)]\ge 0, $$

令 $g(x)=f^{'}(x)-2f(x)$ ，则 $g^{'}(x)-3g(x)\ge 0$ ，因此 $(g(x)e^{-3x})^{'}\ge 0$ ，所以

或者

$$ \begin{array}{l} g(x)e^{-3x}\ge g(0)=-2, \\ f^{'}(x)-2f(x)\ge -2e^{3x}. \end{array} $$

进一步有 $(f(x)e^{-2x})^{'}\ge -2e^{x}$ ，即 $(f(x)e^{-2x}+2e^{x})^{'}\ge 0$ ，所以

$$ f(x)e^{-2x}+2e^{x}\ge f(0)+2=3, $$

即 $f(x)\ge 3e^{2x}-2e^{3x}$

- 证作辅助函数 $f(x)=\ln (1+x)-x,x>0$ ，则

$$ f^{'}(x)=\frac{1}{1+x}-1=-\frac{x}{1+x}<0, $$

因此 $f(x)$ 在区间 $x>0$ 内严格单调下降。又 $f(0)=0$ ，故当 $x>0$ 时，总有 $f(x)<0$ ，即

$$ \ln (1+x)<x. $$

上面的结论说明当 $x_{1}>0$ 时，数列 $x_{n+1}=\ln (1+x_{n})$ 一定是严格单调下降的，且以零为下界。因此 $x_{n}$ 必然有极限，记该极限为 $t$ ，那么一定有 $t\ge 0$ 。在 $x_{n+1}=\ln (1+x_{n})$ 中令 $n\to +\infty $ ，则得到 $t=\ln (1+t)$ ，因此 $t=0$

用施笃兹定理计算下面极限

$$ \lim_{n\to \infty }nx_{n}=\lim_{n\to \infty }\frac{n}{\underline{1}_{x_{n}}}=\lim_{n\to \infty }\frac{n+1-n}{\underline{1}_{x_{n+1}}-\underline{1}_{x_{n}}}=\lim_{n\to \infty }\frac{x_{n+1}x_{n}}{x_{n}-x_{n+1}}=\lim_{n\to \infty }\frac{x_{n}\ln (1+x_{n})}{x_{n}-\ln (1+x_{n})}=2, $$

因此 $x_{n}\sim \frac{2}{n},n\to +\infty $ .

  - 证令

$$ G(x)=|\begin{matrix} 1 & 1 & \ldots  & 1 & 1 \\ x_{0} & x_{1} & \ldots  & x_{n-1} & x \\ x_{0}^{2} & x_{1}^{2} & \ldots  & x_{n-1}^{2} & x^{2} \\ \vdots  & \vdots  &  & \vdots  & \vdots  \\ x_{0}^{n-1} & x_{1}^{n-1} & \ldots  & x_{n-1}^{n-1} & x^{n-1} \\ g(x_{0}) & g(x_{1}) & \ldots  & g(x_{n-1}) & g(x) \end{matrix}|, $$

按照最后一列展开这个行列式可得

$$ G(x)=a_{0}+a_{1}x+a_{2}x^{2}+\ldots +a_{n-1}x^{n-1}+a_{n}g(x), $$

其中 $a_{n}=(-1)^{n+2}V(x_{1},x_{2},\cdots ,x_{n-1})\ne 0,V(x_{1},x_{2},\cdots ,x_{n-1})$ 是范德蒙行列式。于是 $G^{(n)}(x)=a_{n}g^{(n)}(x)\ne 0$ 。若有 $G(x_{n})=0$ ，则多次使用拉格朗日中值定理可以证明 $G^{(n)}(x)$ 在 $(a,b)$ 上至少有一个零点，矛盾。

- 证令

$$ F(x)=|\begin{matrix} 1 & 1 & \ldots  & 1 & 1 \\ x_{0} & x_{1} & \ldots  & x_{n-1} & x \\ x_{0}^{2} & x_{1}^{2} & \ldots  & x_{n-1}^{2} & x^{2} \\ \vdots  & \vdots  &  & \vdots  & \vdots  \\ x_{0}^{n-1} & x_{1}^{n-1} & \ldots  & x_{n-1}^{n-1} & x^{n-1} \\ f(x_{0}) & f(x_{1}) & \ldots  & f(x_{n-1}) & f(x) \end{matrix}|, $$

则 $F(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上有 n 阶导数，且 $F^{(n)}(x)=a_{n}f^{(n)}(x)$ ，其中 $a_{n}=(-1)^{n+2}$ $V(x_{1},x_{2},\cdots ,x_{n-1})\ne 0,V(x_{1},x_{2},\cdots ,x_{n-1})$ 是范德蒙行列式。再令

$$ \lambda =|\begin{matrix} 1 & 1 & \ldots  & 1 \\ x_{0} & x_{1} & \ldots  & x_{n} \\ x_{0}^{2} & x_{1}^{2} & \ldots  & x_{n}^{2} \\ \vdots  & \vdots  &  & \vdots  \\ x_{0}^{n-1} & x_{1}^{n-1} & \ldots  & x_{n}^{n-1} \\ f(x_{0}) & f(x_{1}) & \ldots  & f(x_{n}) \end{matrix}||\begin{matrix} 1 & 1 & \ldots  & 1 \\ x_{0} & x_{1} & \ldots  & x_{n} \\ x_{0}^{2} & x_{1}^{2} & \ldots  & x_{n}^{2} \\ \vdots  & \vdots  &  & \vdots  \\ x_{0}^{m-1} & x_{1}^{m-1} & \ldots  & x_{n}^{m-1} \\ g(x_{0}) & g(x_{1}) & \ldots  & g(x_{n}) \end{matrix}|, $$

则 $\lambda =F(x_{n})/G(x_{n})$ ，从而 $F(x_{n})-\lambda G(x_{n})=0.$ 令 $\varphi (x)=F(x)-\lambda G(x)$ ，则 $\varphi (x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上有 $n$ 阶导数．由行列式的性质可知

$$ \varphi (x_{0})=\varphi (x_{1})=\varphi (x_{2})=\ldots =\varphi (x_{n})=0. $$

多次使用罗尔定理可知存在 $\xi \in (a,b)$ 使得 $\varphi ^{(n)}(\xi )=0$ ，即 $F^{(n)}(\xi )-\lambda G^{(n)}(\xi )=0$ ，从而

$$ \lambda =\frac{F^{(n)}(\xi )}{G^{(n)}(\xi )}=\frac{f^{(n)}(\xi )}{g^{(n)}(\xi )}. $$

- 证 由于 $\sin y\le 1$ ，因此 $\frac{dy}{dx}=\sqrt{2-\sin y}\ge 1$ 。固定点 $x_{0}$ ，由拉格朗日中值定理知道，当 $x>x_{0}$ 时有

$$ f(x)=f(x_{0})+f^{'}(\xi )(x-x_{0})\ge f(x_{0})+(x-x_{0}), $$

因此 $\lim _{x\to +\infty }f(x)=+\infty .$

- 证 （存在性）作函数 $F(x)=f(x)-x$ ，则 $F(x)$ 在 $[0,1]$ 上连续，且 $F(0)\cdot F(1)=f(0)\cdot [f(1)-1]<0$ ，由零点存在定理， $F(x)$ 在 $(0,1)$ 内至少有一个根，即至少存在一点 $x_{0}$ 使得 $f(x_{0})=x_{0}$ .

(唯一性)若有两个不同的点 $x_{1}<x_{2}$ 同时满足 $f(x_{1})=x_{1},f(x_{2})=x_{2}$ , 那么由拉格朗日中值定理知道一定存在一点 $\xi \in (x_{1},x_{2})$ 使得 $f^{'}(\xi )=\frac{f(x_{2})-f(x_{1})}{x_{2}-x_{1}}=1$ ，与条件 $f^{'}(x)\ne 1$ 矛盾.

综上可知，在(0,1)上存在唯一的 $x_{0}$ 使得 $f(x_{0})=x_{0}$ .

- 证 由于当 $x>a$ 时, $f^{''}(x)\le 0$ , 因此 $f^{'}(x)$ 单调减, 从而 $f^{'}(x)\le f^{'}(a)<0$ , 于是又有 $f(x)$ 严格单调减. 再由 $f(a)>0$ 知, $f(x)$ 最多只有一个实根. 下面证明 $f(x)=0$ 必有一实根. 当 $x>a$ 时,

即

$$ \begin{aligned} f(x)-f(a)&=f^{'}(\xi )(x-a)\le f^{'}(a)(x-a), \\ f(x)&\le f(a)+f^{'}(a)(x-a), \end{aligned} $$

当 $x\to +\infty $ 时上式右端趋于 $-\infty $ ，因此当 $x$ 充分大时， $f(x)<0$ ，于是存在 $b>a$ ，使得 $f(b)<0$ ，由介值定理存在 $\eta (a<\eta <b)$ ，使得 $f(\eta )=0$ 。综上所述，知 $f(x)=0$ 在 $(a,+\infty )$ 有而且只有一个实根。

*42. 证 (1) 设点 $x_{0}$ 使得 $|f(x_{0})|=\max _{x\in [0,1]}\{|f(x)|\}$ , 则由拉格朗日中值定理得到存在 $\xi \in (0,1)$ 使得 $f(x_{0})=f^{'}(\xi )x_{0}$ , 这时

$$ |f(x_{0})|=|f^{'}(\xi )x_{0}|\le p|f(\xi )|\le p|f(x_{0})|, $$

由于 $0<p<1$ ，所以 $|f(x_{0})|=0$ ，因此 $f(x)\equiv 0$ .

- 首先证明在 $[0,+\infty )$ 上 $f(x)\equiv 0$ 。由(1)已证得在 $[0,1]$ 上 $f(x)\equiv 0$ 。如果在 $[n-1,n]$ 上 $f(x)\equiv 0,n$ 为正整数，那么在区间 $[n,n+1]$ 上，设点 $x_{0}$ 使得 $|f(x_{0})|=\max _{x\in [n,n+1]}\{|f(x)|\}$ ，则由拉格朗日中值定理得到存在 $\xi \in (n,n+1)$ 使得 $f(x_{0})=f^{'}(\xi )(x_{0}-n)$ ，这时

$$ |f(x_{0})|=|f^{'}(\xi )(x_{0}-n)|\le p|f(\xi )|\le p|f(x_{0})|, $$

由于 $0<p<1$ ，所以 $|f(x_{0})|=0$ ，因此在 $[n,n+1]$ 上 $f(x)\equiv 0$ 。由归纳法可见在 $[0,+\infty )$ 上 $f(x)\equiv 0$ 。同理可证明在 $(-\infty ,0]$ 上 $f(x)\equiv 0$ 。

*43. 证 首先证明在对每个非负整数 $n,f(x)$ 在 $[\frac{n}{2},\frac{n+1}{2}]$ 上恒等于零，这就得到在 $[0,+\infty )$ 上 $f(x)$ 恒等于零.

当 $n=0$ 时，设点 $x_{0}$ 使得 $|f(x_{0})|=\max _{x\in [0,\frac{1}{2}]}\{|f(x)|\}$ ，则由拉格朗日中值定理得到存在 $\xi \in (0,\frac{1}{2})$ 使得 $f(x_{0})=f^{'}(\xi )x_{0}$ ，这时

$$ |f(x_{0})|=|f^{'}(\xi )x_{0}|\le \frac{1}{2}|f(\xi )|\le \frac{1}{2}|f(x_{0})|, $$

所以 $|f(x_{0})|=0$ ，因此在 $[0,\frac{1}{2}]$ 上 $f(x)\equiv 0$ .

设 $f(x)$ 在 $[\frac{n}{2},\frac{n+1}{2}]$ 上恒等于零.那么在区间 $[\frac{n+1}{2},\frac{n+2}{2}]$ 上，设点 $x_{0}$ 使得 $|f(x_{0})|=$ $\max _{x\in [\frac{n+1}{2},\frac{n+2}{2}]}\{|f(x)|\}$ ，则由拉格朗日中值定理得到存在 $\xi \in (\frac{n+1}{2},\frac{n+2}{2})$ 使得 $f(x_{0})=$

$f^{'}(\xi )(x_{0}-\frac{n+1}{2})$ ，这时

$$ |f(x_{0})|=|f^{'}(\xi )(x_{0}-\frac{n+1}{2})|\le \frac{1}{2}|f(\xi )|\le \frac{1}{2}|f(x_{0})|, $$

所以 $|f(x_{0})|=0$ ，因此在 $[\frac{n+1}{2},\frac{n+2}{2}]$ 上 $f(x)\equiv 0.$

由归纳法可见在 $[0,+\infty )$ 上 $f(x)\equiv 0$ 同理可证明在 $(-\infty ,0]$ 上 $f(x)\equiv 0$ .

- 证 构造辅助函数 $F(x)=e^{-x}f(x),x\ge 0$ ，则 $F^{'}(x)=e^{-x}[f^{'}(x)-f(x)]\le 0$ ，所以 $F(x)$ 单调减少，又 $F(0)=0$ ，因此 $F(x)\le 0$ . 由条件显然有 $F(x)\ge 0$ ，于是 $F(x)\equiv 0$ ，进而 $f(x)\equiv 0$ .

*45. 证 由泰勒公式可知

$$ f(1)=f(0)+f^{'}(0)+\frac{f^{''}(0)}{2!}+\frac{f^{'''}(\xi _{1})}{3!}, $$

$$ f(-1)=f(0)-f^{'}(0)+\frac{f^{''}(0)}{2!}-\frac{f^{'''}(\xi _{2})}{3!}, $$

其中 $\xi _{1}\in (0,1),\xi _{2}\in (-1,0)$ .于是有

$$ f(1)-f(-1)=2f^{'}(0)+\frac{1}{6}[f^{'''}(\xi _{1})+f^{'''}(\xi _{2})]. $$

由导数的达布定理知道存在 $\xi \in (\xi _{1},\xi _{2})$ 使得 $f^{''}(\xi )=\frac{1}{2}(f^{'''}(\xi _{1})+f^{'''}(\xi _{2}))$ ，因此

$$ \frac{f^{'''}(\xi )}{6}=\frac{f(1)-f(-1)}{2}-f^{'}(0). $$

- 证 在 $x=0$ 与 $x=1$ 处分别将 $f(x)$ 展成一阶泰勒公式

$$ f(x)=f(0)+f^{'}(0)x+\frac{1}{2}f^{''}(\xi _{1})x^{2}=\frac{1}{2}f^{''}(\xi _{1})x^{2}, $$

$$ f(x)=f(1)+f^{'}(1)(x-1)+\frac{1}{2}f^{''}(\xi _{2})(x-1)^{2}=1+\frac{1}{2}f^{''}(\xi _{2})(x-1)^{2}, $$

其中 $\xi _{1}\in (0,1),\xi _{2}\in (0,1)$ ，上两式将 $x=\frac{1}{2}$ 代入再相减，得

$$ |f^{''}(\xi _{2})-f^{''}(\xi _{1})|=8. $$

因为 $|f^{''}(\xi _{2})-f^{''}(\xi _{1})|\le |f^{''}(\xi _{2})|+|f^{''}(\xi _{1})|\le 2|f^{''}(\xi )|,$

其中 $|f^{''}(\xi )|=\max \{|f^{''}(\xi _{1})|,|f^{''}(\xi _{2})|\},\xi \in (0,1)$ . 从而 $|f^{''}(\xi )|\ge 4$ .

- 证 对任意的 $x\in [a,+\infty )$ 及任意的 $h>0$ ，由泰勒公式有

$$ f(x+h)=f(x)+f^{'}(x)h+\frac{1}{2!}f^{''}(\xi )h^{2}, $$

其中 $\xi \in [h,x+h]$ ，即

$$ f^{'}(x)=\frac{1}{h}[f(x+h)-f(x)]-\frac{h}{2}f^{''}(\xi ), $$

故

$$ |f^{'}(x)|\le \frac{2M_{0}}{h}+\frac{h}{2}M_{2}, x\in [a,+\infty ),h>0. $$

记 $g(h)=\frac{2M_{0}}{h}+\frac{h}{2}M_{2}$ ，下面求其最小值．令导数 $g^{'}(h)=-\frac{2M_{0}}{h^{2}}+\frac{1}{2}M_{2}=0$ ，可以解得驻点为 $h_{0}=2\sqrt{\frac{M_{0}}{M_{2}}}$ ，而此时有 $g^{''}(h)=\frac{4M_{0}}{h^{3}}>0$ ，所以， $g(h)$ 在 $h_{0}=2\sqrt{\frac{M_{0}}{M_{2}}}$ 处得极小值 $g(h_{0})=$ $2\sqrt{M_{0}M_{2}}$ ，此极小值亦即最小值．故 $|f^{'}(x)|\le 2\sqrt{M_{0}M_{2}},x\in [a,+\infty )$

- 证 假设 $sin1$ 是有理数, $sin1=\frac{p}{q}$ , $p,q$ 是互素的正整数. 根据 $\sin x$ 的泰勒公式有 $\frac{p}{q}=1-\frac{1}{3!}+\frac{1}{5!}-\frac{1}{7!}+\cdots +\frac{(-1)^{n-1}}{(2n-1)!}+\frac{(-1)^{n}}{(2n+1)!}\cos \xi $ , 其中 $2n-1>q,\xi \in (0,1)$ . 由

$$ (2n-1)!\frac{p}{q}=(2n-1)![1-\frac{1}{3!}+\frac{1}{5!}-\frac{1}{7!}+\ldots +\frac{(-1)^{n-1}}{(2n-1)!}]+\frac{(-1)^{n}}{2n(2n+1)}\cos \xi , $$

知 $\frac{(-1)^{n}}{2n(2n+1)}\cos \xi $ 是整数，然而 $0<\cos \xi <1,2n>1$ ，故 $\frac{(-1)^{n}}{2n(2n+1)}\cos \xi $ 不可能是整数，矛盾。所以， $sin1$ 是整数。

- 证 方法1 作辅助函数 $G(x)=F(x)e^{-x},-\infty <x<+\infty $ ，则

$$ G^{'}(x)=F^{'}(x)e^{-x}-F(x)e^{-x}=-f(x)e^{-x}\le 0, $$

因此 $G(x)$ 单调下降. 又显然

所以

$$ \begin{aligned} &\lim_{x\to +\infty }G(x)=\lim_{x\to +\infty }F(x)e^{-x}=0, \\ &F(x)e^{-x}=G(x)\ge \lim_{x\to +\infty }G(x)=0, \end{aligned} $$

于是 $F(x)\ge 0$

方法2 由条件恒有 $f(x)\ge 0$ 知道 $f(x)$ 必然是首项系数为正的偶数次多项式，那么由 $F(x)$ 的定义可知 $F(x)$ 也是首项系数为正的偶数次多项式，因此 $F(x)$ 必然有最小值点，该点也一定是一个极值点，设为 $x_{0}$ ，那么 $F^{'}(x_{0})=0$ ，于是

$$ F(x_{0})=f(x_{0})+F^{'}(x_{0})=f(x_{0})\ge 0. $$

因此 $F(x)\ge 0$

*50. 答 极大值 0.

$f(x,y)=1-x-y+o(\sqrt{(x-1)^{2}+y^{2}})$ ，由全微分的定义知

$$ f(1,0)=0, f_{1}^{'}(1,0)=f_{2}^{'}(1,0)=-1, $$

$$ g_{x}^{'}=f_{1}^{'}\cdot e^{xy}y+f_{2}^{'}\cdot 2x, g_{y}^{'}=f_{1}^{'}\cdot e^{xy}x+f_{2}^{'}\cdot 2y, g_{x}^{'}(0,0)=0, g_{y}^{'}(0,0)=0, $$

$$ g_{xx}^{''}=(f_{11}^{''}\cdot e^{xy}y+f_{12}^{''}\cdot 2x)e^{xy}y+f_{1}^{'}\cdot e^{xy}y^{2}+(f_{21}^{''}\cdot e^{xy}y+f_{22}^{''}\cdot 2x)2x+2f_{2}^{'}, $$

$$ g_{xy}^{''}=(f_{11}^{''}\cdot e^{xy}x+f_{12}^{''}\cdot 2y)e^{xy}y+f_{1}^{'}\cdot (e^{xy}xy+e^{xy})+(f_{21}^{''}\cdot e^{xy}x+f_{22}^{''}\cdot 2y)2x, $$

$$ g_{yy}^{''}=(f_{11}^{''}\cdot e^{xy}x+f_{12}^{''}\cdot 2y)e^{xy}x+f_{1}^{'}\cdot e^{xy}x^{2}+(f_{21}^{''}\cdot e^{xy}x+f_{22}^{''}\cdot 2y)2y+2f_{2}^{'}, $$

$$ A=g_{xx}^{''}(0,0)=2f_{2}^{'}(1,0)=-2, B=g_{xy}^{''}(0,0)=f_{1}^{'}(1,0)=-1, $$

$$ C=g_{yy}^{''}(0,0)=2f_{2}^{'}(1,0)=-2. $$

因此， $AC-B^{2}=3>0$ ，且 $A<0$ ，故 $g(0,0)=f(1,0)=0$ 是极大值.

- 答 $f(x)=\sin x$ .

由条件

$$ \begin{aligned} &\lim_{n\to \infty }[\frac{f(x+\frac{1}{n})}{f(x)}]^{n}=\lim_{n\to \infty }[1+\frac{f(x+\frac{1}{n})-f(x)}{f(x)}]^{n} \\ &  =exp[\lim_{n\to \infty }\frac{f(x+\frac{1}{n})-f(x)}{\frac{1}{n}f(x)}]=\exp (\frac{f^{'}(x)}{f(x)}). \end{aligned} $$

于是 $\frac{f^{'}(x)}{f(x)}=\cot x$ ，解此微分方程得到

或

$$ \begin{array}{l} ln|f(x)|=ln|\sin x|+c, \\ f(x)=csinx. \end{array} $$

由 $f(\frac{\pi }{2})=1$ 得 $c=1$ ，故 $f(x)=\sin x.$

- 答 $f(x)=e^{\frac{1}{2}x^{2}+\frac{1}{2}\tan ^{2}x}$ ，在点 $x=0$ 取得极小值为 1.

由导数的定义可得

$$ \begin{aligned} \lim_{h\to 0}[\frac{f(x+hcos^{2}x)}{f(x)}]^{\frac{1}{h}}&=e_{h\to 0}^{\lim_{h\to 0}\frac{\ln f(x+hcos^{2}x)-\ln f(x)}{h}}=e_{h\to 0}^{\lim_{h\to 0}[\frac{\ln f(x+hcos^{2}x)-\ln f(x)}{hcos^{2}x}]\cos ^{2}x} \\ &=e^{[\ln f(x)]^{'}\cos ^{2}x}=e^{\frac{f^{'}(x)}{f(x)}\cos ^{2}x}. \end{aligned} $$

由条件得

$$ \frac{f^{'}(x)}{f(x)}\cos ^{2}x=xcos^{2}x+\tan x, $$

即

$$ \frac{f^{'}(x)}{f(x)}=x+\tan xsec^{2}x. $$

积分得

$$ ln|f(x)|=\frac{1}{2}x^{2}+\frac{1}{2}\tan ^{2}x+ln|C|, $$

即 $f(x)=Ce^{\frac{1}{2}x^{2}+\frac{1}{2}\tan ^{2}x}$ 由 $f(0)=1$ 得 $C=1$ ，故 $f(x)=e^{\frac{1}{2}x^{2}+\frac{1}{2}\tan ^{2}x}$

又 $f^{'}(x)=(x+\tan xsec^{2}x)e^{\frac{1}{2}x^{2}+\frac{1}{2}\tan ^{2}x}$ ，令 $f^{'}(x)=0$ 得到 $x=0$ 当 $x\in (-\frac{\pi }{2},0)$ 时， $f^{'}(x)<0$ ；当 $x\in (0,\frac{\pi }{2})$ 时， $f^{'}(x)>0$ ，所以 $x=0$ 时 $f(x)$ 取极小值 $f(0)=1$ 。

*53. 证 对于任意固定的 $c$ 值，令

$$ g(x)=f(x)-f^{'}(x)(x-c)+\frac{f^{''}(x)}{2}(x-c)^{2}, $$

那么

$$ g^{'}(x)=\frac{f^{'''}(x)}{2}(x-c)^{2}\ge 0. $$

当且仅当 $x=c$ 时等号成立.

对于任意的 y>0，

$$ \begin{aligned} &f(c+y)-f^{'}(c+y)y+\frac{f^{''}(c+y)}{2}y^{2}=g(c+y)>g(c-y) \\ &=f(c-y)+f^{'}(c-y)y+\frac{f^{''}(c-y)}{2}y^{2}>\frac{f^{''}(c-y)}{2}y^{2}, \end{aligned} $$

由中值定理存在 $\theta \in (c-y,c+y)$ ，满足

$$ f^{''}(c+y)-f^{''}(c-y)=2yf^{'''}(\theta )\le 2yf(\theta )<2yf(c+y). $$

从以上两个不等式得到

或者

$$ \begin{array}{l} f(c+y)-f^{'}(c+y)y+f(c+y)y^{3}>0 \\ \frac{1+y^{3}}{y}f(c+y)>f^{'}(c+y). \end{array} $$

当 $y=\frac{1}{\sqrt[3]{2}}$ 时上式的分式取得最小值 $\frac{3}{\sqrt[3]{4}}<2,y=1$ 时分式值为2. 由 $c$ 和 $y>0$ 的任意性，故对一切 $x$ 有 $f^{'}(x)<2f(x)$ .

- 证 作辅助函数 $f(x)=\csc ^{2}x-\frac{1}{x^{2}},0<x<\frac{\pi }{2}$ ，则

$$ \begin{aligned} f^{'}(x)&=2\csc x(-\csc xcotx)+\frac{2}{x^{3}}=2\cdot \frac{\sin ^{3}x-x^{3}\cos x}{x^{3}\sin ^{3}x} \\ &=2\cdot \frac{\cos x\cdot (\cos ^{-1}x\cdot \sin ^{3}x-x^{3})}{x^{3}\sin ^{3}x}. \end{aligned} $$

只需证明 $\cos ^{-1}x\cdot \sin ^{3}x>x^{3}$ ，令 $\varphi (x)=\sin xcos^{-\frac{1}{3}}x-x$ ，则

$$ \begin{aligned} \varphi ^{'}(x)&=\cos xcos^{-\frac{1}{3}}x+\frac{1}{3}\sin ^{2}xcos^{-\frac{4}{3}}x-1 \\ &=\frac{2}{3}\cos ^{\frac{2}{3}}x+\frac{1}{3}\cos ^{-\frac{4}{3}}x-1\ge \sqrt[3]{\cos ^{\frac{4}{3}}xcos^{-\frac{4}{3}}x}-1=0. \end{aligned} $$

所以 $\varphi (x)$ 单调增加且 $\varphi (0)=0$ ，故当 $0<x<\frac{\pi }{2}$ 时， $\varphi (x)>0$ 。于是 $f^{'}(x)>0$ ，因此 $f(x)$ 单调增加且 $f(\frac{\pi }{2})=1-\frac{4}{\pi ^{2}}$ 。所以，当 $0<x<\frac{\pi }{2}$ 时， $\csc ^{2}x\le \frac{1}{x^{2}}+1-\frac{4}{\pi ^{2}}$ 。

*55. 答 $\tan (\sin x)>\sin (\tan x)$ .

作辅助函数 $f(x)=\tan (\sin x)-\sin (\tan x)$ ，则

$$ f^{'}(x)=\sec ^{2}(\sin x)\cos x-\cos (\tan x)\sec ^{2}x=\frac{\cos ^{3}x-\cos (\tan x)\cos ^{2}(\sin x)}{\cos ^{2}(\sin x)\cos ^{2}x}. $$

当 $0<x<\arctan \frac{\pi }{2}$ 时， $0<\tan x<\frac{\pi }{2},0<\sin x<\frac{\pi }{2}$ ，由余弦函数在 $(0,\frac{\pi }{2})$ 上的凸性有

$$ \sqrt[3]{\cos (\tan x)\cos ^{2}(\sin x)}\le \frac{1}{3}[\cos (\tan x)+2\cos (\sin x)]\le \cos \frac{\tan x+2\sin x}{3}. $$

再作函数 $\varphi (x)=\tan x+2\sin x-3x$ ，则

$$ \varphi ^{'}(x)=\sec ^{2}x+2\cos x-3=\tan ^{2}x-4\sin ^{2}\frac{x}{2}>0. $$

于是 $\tan x+2\sin x>3x$ ，所以

$$ \cos \frac{\tan x+2\sin x}{3}<\cos x, $$

即

$$ \cos (\tan x)\cos ^{2}(\sin x)<\cos ^{3}x. $$

于是，当 $x\in (0,\arctan \frac{\pi }{2})$ 时 $f^{'}(x)>0$ 。又 $f(0)=0$ ，所以 $f(x)>0$ 。

当 $x\in [\arctan \frac{\pi }{2},\frac{\pi }{2})$ 时， $\sin (\arctan \frac{\pi }{2})<\sin x<1$ 。由于

$$ \sin (\arctan \frac{\pi }{2})=\frac{\tan (\arctan \frac{\pi }{2})}{\sqrt{1+\tan ^{2}(\arctan \frac{\pi }{2})}}=\frac{\frac{\pi }{2}}{\sqrt{1+\frac{\pi ^{2}}{4}}}=\frac{\pi }{\sqrt{4+\pi ^{2}}}>\frac{\pi }{4}, $$

故此 $\frac{\pi }{4}<\sin x<1$ ，于是 $1<\tan (\sin x)<tan1$ ，所以 $x\in [\arctan \frac{\pi }{2},\frac{\pi }{2})$ 时， $f(x)>0$ . 由上可得 $x\in (0,\frac{\pi }{2})$ 时， $\tan (\sin x)>\sin (\tan x)$ .

- 证 考虑函数 $y=-\ln \frac{\sin t}{t},0<t<\pi $ ，则

$$ y^{'}=-\cot t+\frac{1}{t}, y^{''}=\csc ^{2}t-\frac{1}{t^{2}}=(\frac{1}{\sin t}-\frac{1}{t})(\frac{1}{\sin t}+\frac{1}{t})>0. $$

这说明 $-\ln \frac{\sin t}{t}$ 是一个凹函数。于是对于任意一组正数 $0<x_{i}<\pi ,i=1,2,\cdots ,n$ ，总有 $-\ln \frac{\sin x}{x}\le \frac{1}{n}(-\ln \frac{\sin x_{1}}{x_{1}}-\ln \frac{\sin x_{2}}{x_{2}}-\cdots -\ln \frac{\sin x_{n}}{x_{n}}),$

其中 $x=\frac{x_{1}+x_{2}+\cdots +x_{n}}{n}$ ，变号并去掉对数符号得到

$$ \prod \frac{\sin x_{i}}{x_{i}}\le (\frac{\sin x}{x})^{n}. $$

- 答 (1) $(-\frac{a}{4})^{\frac{4}{3}}+a(-\frac{a}{4})^{\frac{1}{3}}+b=0$ ；(2) $(-\frac{a}{4})^{\frac{4}{3}}+a(-\frac{a}{4})^{\frac{1}{3}}+b>0.$

设 $y=x^{4}+ax+b,x\in (-\infty ,+\infty )$ ，求导得 $y^{'}=4x^{3}+a$ 。令 $y^{'}=0$ 得唯一驻点 $x=\sqrt[3]{-\frac{a}{4}}$ ，又 $y^{''}=12x^{2}\ge 0$ ，故当 $x=\sqrt[3]{-\frac{a}{4}}$ 时， $y$ 有最小值，且最小值为 $y|_{x}=\sqrt[3]{-\frac{a}{4}}=(-\frac{a}{4})^{\frac{4}{3}}+$

$$ a(-\frac{a}{4})^{\frac{1}{3}}+b. $$

又当 $x\to -\infty $ 时， $y\to +\infty $ ；当 $x\to +\infty $ 时， $y\to +\infty $ ，因此：

- 当且仅当 $(-\frac{a}{4})^{\frac{4}{3}}+a(-\frac{a}{4})^{\frac{1}{3}}+b=0$ 时，方程有唯一实根.

- 当 $(-\frac{a}{4})^{\frac{4}{3}}+a(-\frac{a}{4})^{\frac{1}{3}}+b>0$ 时，方程无实根.

- 证 从 $p^{'}(x)=3x^{2}+b$ 得到，当 $b>0$ 时， $p(x)$ 严格单调上升，没有驻点；当 $b\le 0$ 时， $p(x)$ 有驻点 $x=\pm \sqrt{\frac{-b}{3}}$ ，并且在这两个驻点的函数值分别为 $c+(1\mp \frac{1}{3})b\sqrt{\frac{-b}{3}}$ . 下面分成两种情况讨论.

情形1 $b>0$ 。由 $p(x)$ 的连续性以及 $\lim _{x\to +\infty }p(x)=+\infty ,\lim _{x\to -\infty }p(x)=-\infty $ ，知道 $p(x)$ 有唯一的实根。

情形2 $b\le 0$ . 当 $b<0$ 时, 由 $p^{'}(x)$ 的符号可以知道, $p(x)$ 在 $(-\infty ,-\sqrt{\frac{-b}{3}})$ , $(\sqrt{\frac{-b}{3}},+\infty )$ 内单调上升, 在 $(-\sqrt{\frac{-b}{3}},\sqrt{\frac{-b}{3}})$ 内单调下降. 因此 $p(x)$ 在驻点 $x=\pm \sqrt{\frac{-b}{3}}$ 分别取得极小值与极大值 $c\mp \frac{2}{3}b\sqrt{\frac{-b}{3}}$ . 在 $c+\frac{2}{3}b\sqrt{\frac{-b}{3}}<0<c-\frac{2}{3}b\sqrt{\frac{-b}{3}}$ (极小 $<0<$ 极大), 即 $27c^{2}+4b^{3}<0$ 时, $p(x)$ 有三个不等实根; 在 $c\mp \frac{2}{3}b\sqrt{\frac{-b}{3}}=0$ 之一成立时, 即 $27c^{2}+4b^{3}=0$ 时, $p(x)$ 有一个单根, 一个二重实根; 在 $c-\frac{2}{3}b\sqrt{\frac{-b}{3}}<0$ 或者 $c+\frac{2}{3}b\sqrt{\frac{-b}{3}}>0$ , 即 $27c^{2}+4b^{3}>0$ 时, $p(x)$ 有一个实根. 在 $b=0$ 时, $p(x)$ 严格单调上升, 若 $c\ne 0$ 则有一个实根; 若 $c=0$ 则有三个相等实根.

*59. 答 $12-8\sqrt{2}$ .

设 $0<a<b$ ，在区间 $a\le x\le b$ 上寻找使得函数

$$ f(x)=(\frac{x}{a}-1)^{2}+(\frac{b}{x}-1)^{2} $$

取极小值的 $x$ 。记 $\frac{x}{a}=z,\frac{b}{a}=c$ ，则

$$ f(x)=g(z)=(z-1)^{2}+(\frac{c}{z}-1)^{2}. $$

由 $g^{'}(z)=0$ 可得

$$ z^{4}-z^{3}+cz-c^{2}=(z^{2}-c)(z^{2}-z+c)=0. $$

这个方程有唯一的正根 $z=\sqrt{c}$ ，由于 $0<a<b,c>1,\sqrt{c}>1$ ，以及

$$ g(1)=g(c)=(c-1)^{2}=(\sqrt{c}-1)^{2}(\sqrt{c}+1)^{2}>2(\sqrt{c}-1)^{2}=g(\sqrt{c}). $$

因此 $g(z)$ 在 $z=c$ 处达到它在 $1\le z\le c$ 上的最小值。由此可知， $f(x)$ 在 $a\le x\le b$ 上的最小

值在

$$ x=a\sqrt{\frac{b}{a}}=\sqrt{ab} $$

处达到. 因此所给定的 $r,s,t$ 的函数的最小值在

$$ r=\sqrt{s}, t=\sqrt{4s}=2r $$

以及

$$ s=\sqrt{rt}=\sqrt{2}r $$

处达到. 由此可推得 $r=\sqrt{2},s=2,t=2\sqrt{2}$ , 于是所要找的最小值等于 $4(\sqrt{2}-1)^{2}=12-8\sqrt{2}$ .

- 答 在点 $(\frac{1}{2},-\frac{1}{2},0)$ .

函数 $f(x,y,z)$ 的方向导数的表达式为

$$ \frac{\partial f}{\partial l}=\frac{\partial f}{\partial x}\cos \alpha +\frac{\partial f}{\partial y}\cos \beta +\frac{\partial f}{\partial z}\cos \gamma , $$

其中 $\cos \alpha =\frac{1}{\sqrt{2}},\cos \beta =-\frac{1}{\sqrt{2}},\cos \gamma =0$ 为方向 $l$ 的方向余弦。因此 $\frac{\partial f}{\partial l}=\sqrt{2}(x-y)$ 。于是，按照题意，即求函数 $\sqrt{2}(x-y)$ 在条件 $2x^{2}+2y^{2}+z^{2}=1$ 下的最大值。

设 $F(x,y,z,\lambda )=\sqrt{2}(x-y)+\lambda (2x^{2}+2y^{2}+z^{2}-1)$ ，则由方程组

$$ {\begin{array}{l} \frac{\partial f}{\partial x}=\sqrt{2}+4\lambda x=0, \\ \frac{\partial f}{\partial y}=-\sqrt{2}+4\lambda y=0, \\ \frac{\partial f}{\partial z}=2\lambda z=0, \\ \frac{\partial f}{\partial \lambda }=2x^{2}+2y^{2}+z^{2}-1=0 \end{array} $$

得 $z=0$ 以及 $x=-y=\pm \frac{1}{2}$ ，即得驻点为 $M_{1}=(\frac{1}{2},-\frac{1}{2},0)$ 与 $M_{2}=(-\frac{1}{2},\frac{1}{2},0)$ 。因最大值必存在，故只需比较 $\frac{\partial f}{\partial l}|_{M_{1}}=\sqrt{2},\frac{\partial f}{\partial l}|_{M_{2}}=-\sqrt{2}$ 的大小。由此可知 $M_{1}=(\frac{1}{2},-\frac{1}{2},0)$ 为所求。

*61. 证 考虑函数 $g(x)=\arctan f(x)+x,x\in (a,b)$ ，则 $g^{'}(x)=\frac{f^{'}(x)}{1+f^{2}(x)}+1\ge 0$ ，因此 $g(x)$ 是单调增加的函数，于是 $\lim _{x\to a^{+}}g(x)\le \lim _{x\to b^{-}}g(x)$ ，即 $\frac{\pi }{2}+a\le -\frac{\pi }{2}+b$ ，移项得 $b-a\ge \pi $ .

取 $f(x)=\cot x,a=0,b=\pi $ ，则 $f(x)$ 满足问题条件，且 $b-a=\pi $ .

*62. 证 对分式表达式 $\frac{f(x)e^{\frac{x^{2}}{2}}}{e^{\frac{x^{2}}{2}}}$ 使用两次洛必达法则.

$$ \begin{aligned} \lim_{x\to +\infty }f(x)&=\lim_{x\to +\infty }\frac{f(x)e^{\frac{x^{2}}{2}}}{e^{\frac{x^{2}}{2}}}=\lim_{x\to +\infty }\frac{[f^{'}(x)+xf(x)]e^{\frac{x^{2}}{2}}}{xe^{\frac{x^{2}}{2}}} \\ &=\lim_{x\to +\infty }\frac{[f^{''}(x)+2xf^{'}(x)+(x^{2}+1)f(x)]e^{\frac{x^{2}}{2}}}{(x^{2}+1)e^{\frac{x^{2}}{2}}}=0. \end{aligned} $$

*63. 证 方程两端同乘 $f^{'}(x)$ ，则有 $f(x)f^{'}(x)+f^{'}(x)f^{''}(x)=-xg(x)[f^{'}(x)]^{2}$ 。因为 $x\ge 0$ 时， $f(x)f^{'}(x)+f^{'}(x)f^{''}(x)\le 0$ ，所以 $[f(x)]^{2}+[f^{'}(x)]^{2}$ 单调减少，下界为零，上界为 $[f(0)]^{2}+[f^{'}(0)]^{2}$ 。当 $x\le 0$ 时， $f(x)f^{'}(x)+f^{'}(x)f^{''}(x)\ge 0$ ，所以 $[f(x)]^{2}+[f^{'}(x)]^{2}$ 单调增加，有上界 $[f(0)]^{2}+[f^{'}(0)]^{2}$ ，下界为零。从而 $[f(x)]^{2}+[f^{'}(x)]^{2}$ 有界，这意味着 $|f(x)|$ 有界。

*64. 证 在条件 $|f(x)-f^{'}(x)|\le 1$ 中去掉绝对值得到不等式 $-1\le f^{'}(x)-f(x)\le 1$ , 乘上 $e^{-x}$ 有

$$ -e^{-x}\le e^{-x}f^{'}(x)-e^{-x}f(x)=(e^{-x}f(x))^{'}\le e^{-x}, $$

把 $(*)$ 式从 $t$ 到 $+\infty $ 积分得

$$ -\int e^{-x}dx\le \int (e^{-x}f(x))^{'}dx\le \int e^{-x}dx. $$

$f$ 有界，则 $\lim _{x\to +\infty }e^{-x}f(x)=0.$ （**）式即不等式

$$ -e^{-t}\le -e^{-t}f(t)\le e^{-t}, $$

化简得 $|f(x)|\le 1$ .

*65. 证 分别在闭区间 $[-2,0]$ 和 $[0,2]$ 上对函数 $f(x)$ 使用拉格朗日中值定理，则一定有 $\xi ,\eta $ 使得

$$ f^{'}(\xi )=\frac{f(0)-f(-2)}{2}, f^{'}(\eta )=\frac{f(2)-f(0)}{2}, $$

其中 $-2<\xi <0<\eta <2$ 。从（*）式可以得到

$$ |f^{'}(\xi )|\le \frac{|f(0)|+|f(-2)|}{2}\le 1, |f^{'}(\eta )|\le \frac{|f(2)|+|f(0)|}{2}\le 1. $$

构造函数 $F(x)=f^{2}(x)+f^{'2}(x)$ ，在区间 $[\xi ,\eta ]$ 上 $F(x)$ 连续且可导， $F(\xi )\le 2,F(\eta )\le 2$ ，但是 $F(0)=f^{2}(0)+f^{'2}(0)=4$

因此 $F(x)$ 在区间 $(\xi ,\eta )$ 上应有最大值点 $x=x_{0}$ ，且在该点有

$$ F^{'}(x_{0})=2f^{'}(x_{0})[f(x_{0})+f^{''}(x_{0})]=0. $$

由于 $F(x_{0})=f^{2}(x_{0})+f^{'}^{2}(x_{0})\ge F(0)=4$ ，因此 $f^{'}(x_{0})\ne 0$ ，这样就有 $f(x_{0})+f^{''}(x_{0})=0.$

*66. 证 两个方程都对 $y$ 微分, 得到

$$ f^{'}(x+y)=f(x)f^{'}(y)-g(x)g^{'}(y), g^{'}(x+y)=f(x)g^{'}(y)+g(x)f^{'}(y). $$

令 $y=0$ ，有

$$ f^{'}(x)=-g^{'}(0)g(x), $$

$$ g^{'}(x)=g^{'}(0)f(x). $$

将 $(*)$ 式两端乘以 $f(x)$ ，再将 $(**)$ 式代入可得

$$ 2f^{'}(x)f(x)+2g^{'}(x)g(x)=0, $$

这说明 $f^{2}(x)+g^{2}(x)=c$ 是一个常数，但不是零．由于等式

$$ f^{2}(x+y)+g^{2}(x+y)=[f^{2}(x)+g^{2}(x)][f^{2}(y)+g^{2}(y)], $$

因此， $c=c^{2}$ ，即 $c=1$ 所以 $f^{2}(x)+g^{2}(x)=1.$

积分学

3.1 不定积分

  - 答 $2\sqrt{x}-\frac{4}{3}x^{\frac{3}{2}}+\frac{2}{5}x^{\frac{5}{2}}+C.$

原式 $=\int (x^{-\frac{1}{2}}-2x^{\frac{1}{2}}+x^{\frac{3}{2}})dx=2\sqrt{x}-\frac{4}{3}x^{\frac{3}{2}}+\frac{2}{5}x^{\frac{5}{2}}+C.$

- 答 $\tan x-\cot x+C.$

原式 $=\int \frac{\sin ^{2}x+\cos ^{2}x}{\sin ^{2}xcos^{2}x}dx=\tan x-\cot x+C.$

- 答 $\frac{1}{2}e^{2x}-e^{x}+x+C.$

原式 $=\int \frac{(e^{x}+1)(e^{2x}-e^{x}+1)}{e^{x}+1}dx=\frac{1}{2}e^{2x}-e^{x}+x+C.$

- 答 $\frac{1}{2}\ln (1+x^{2})+C.$

原式 $=\frac{1}{2}\int \frac{1}{1+x^{2}}d(1+x^{2})=\frac{1}{2}\ln (1+x^{2})+C.$

- 答 $-\frac{1}{\arcsin x}+C.$

原式 $=\int \frac{darcsinx}{(\arcsin x)^{2}}=-\frac{1}{\arcsin x}+C.$

- 答 $\frac{1}{2}(\frac{f(x)}{f^{'}(x)})^{2}+C.$ 原式 $=\int (\frac{f(x)}{f^{'}(x)}-\frac{f^{2}(x)f^{''}(x)}{(f^{'}(x))^{3}})dx=\int \frac{f(x)}{f^{'}(x)}\cdot \frac{f^{'}(x)f^{'}(x)-f(x)f^{''}(x)}{(f^{'}(x))^{2}}dx$ $=\int \frac{f(x)}{f^{'}(x)}d(\frac{f(x)}{f^{'}(x)})=\frac{1}{2}(\frac{f(x)}{f^{'}(x)})^{2}+C.$

- 答 $\frac{1}{3}x^{3}-x+2\arctan x+C.$

$$ \begin{array}{l} =\int \frac{x^{4}+1}{x^{2}+1}dx=\int (x^{2}-1+\frac{2}{x^{2}+1})dx \\ =\int x^{2}dx-\int dx+2\int \frac{1}{x^{2}+1}dx=\frac{1}{3}x^{3}-x+2\arctan x+C. \end{array} $$

- 答 $2\arctan \sqrt{x}+C.$

原式 $=\int \frac{1}{\sqrt{x}(1+x)}dx=2\int \frac{1}{(1+(\sqrt{x})^{2})}d\sqrt{x}=2\arctan \sqrt{x}+C.$

- 答 $-\arcsin \frac{1}{|x|}+C.$

当 $x>0$ 时，有

$$ \int \frac{1}{x\sqrt{x^{2}-1}}dx=\int \frac{1}{x^{2}\sqrt{1-\frac{1}{x^{2}}}}dx=-\int \frac{1}{\sqrt{1-\frac{1}{x^{2}}}}d(\frac{1}{x})=-\arcsin \frac{1}{x}+C. $$

当 $x<0$ 时，有

$$ \int \frac{1}{x\sqrt{x^{2}-1}}dx=-\int \frac{1}{x^{2}\sqrt{1-\frac{1}{x^{2}}}}dx=\int \frac{1}{\sqrt{1-\frac{1}{x^{2}}}}d(\frac{1}{x})=\arcsin \frac{1}{x}+C. $$

综合上述：当 $x\ne 0$ 时， $\int \frac{1}{x\sqrt{x^{2}-1}}dx=-\arcsin \frac{1}{|x|}+C.$

- 答 $\tan x+\frac{2}{3}\tan ^{3}x+\frac{1}{5}\tan ^{5}x+C.$

$$ \begin{aligned} \int \sec ^{6}xdx&=\int (\sec ^{2}x)^{2}\sec ^{2}xdx=\int (1+\tan ^{2}x)^{2}d(\tan x) \\ &=\int (1+2\tan ^{2}x+\tan ^{4}x)d(\tan x) \\ &=\tan x+\frac{2}{3}\tan ^{3}x+\frac{1}{5}\tan ^{5}x+C. \end{aligned} $$

- 答 $xe^{x+\frac{1}{x}}+C.$

$$ \begin{array}{l} =\int e^{x+\frac{1}{x}}dx+\int x(1-\frac{1}{x^{2}})e^{x+\frac{1}{x}}dx=\int e^{x+\frac{1}{x}}dx+\int xd(e^{x+\frac{1}{x}}) \\ =\int e^{x+\frac{1}{x}}dx+xe^{x+\frac{1}{x}}-\int e^{x+\frac{1}{x}}dx=xe^{x+\frac{1}{x}}+C. \end{array} $$

  - 答 $\frac{1}{2}(\arcsin x-x\sqrt{1-x^{2}})+C.$

令 $x=\sin t$ ，则 $dx=\cos tdt$ ，于是

$$ \begin{aligned} 原式&=\int \sin ^{2}tdt=\int \frac{1-cos2t}{2}dt=\frac{1}{2}t-\frac{1}{4}sin2t+C \\ &=\frac{1}{2}(\arcsin x-x\sqrt{1-x^{2}})+C. \end{aligned} $$

- 答 $\frac{1}{2004}(x-1)^{2004}+\frac{1}{2003}(x-1)^{2003}+C.$

$$ \begin{array}{l} =\int (x-1+1)(x-1)^{2002}d(x-1)=\int [(x-1)^{2003}+(x-1)^{2002}]d(x-1) \\ =\frac{1}{2004}(x-1)^{2004}+\frac{1}{2003}(x-1)^{2003}+C. \end{array} $$

- 答 $\frac{x^{3}}{3}\arctan x-\frac{x^{2}}{6}+\frac{1}{6}\ln (1+x^{2})+C.$

原式 $=\frac{x^{3}}{3}\arctan x-\int \frac{x^{3}}{3}\frac{1}{1+x^{2}}dx=\frac{x^{3}}{3}\arctan x-\frac{1}{3}\int \frac{x^{3}+x-x}{1+x^{2}}dx$ $=\frac{x^{3}}{3}\arctan x-\frac{x^{2}}{6}+\frac{1}{6}\ln (1+x^{2})+C.$

  - 答 $ln|x|-ln|x-1|-\frac{1}{x-1}+C.$

原式 $=\int (\frac{1}{x}-\frac{1}{x-1}+\frac{1}{(x-1)^{2}})dx=ln|x|-ln|x-1|-\frac{1}{x-1}+C.$

- 答 $\frac{2}{5}ln|1+2x|-\frac{1}{5}\ln (1+x^{2})+\frac{1}{5}\arctan x+C.$

$$ =\int [\frac{\frac{4}{5}}{1+2x}+\frac{-\frac{2}{5}x+\frac{1}{5}}{1+x^{2}}]dx=\frac{2}{5}ln|1+2x|-\frac{1}{5}\ln (1+x^{2})+\frac{1}{5}\arctan x+C. $$

- 答 $\frac{1}{5}ln|\frac{x^{5}-5x}{x^{5}-5x+1}|+C.$

$$ \begin{aligned} 原式&=\int \frac{x^{4}-1}{x(x^{4}-5)(x^{5}-5x+1)}dx=\int \frac{x^{4}-1}{(x^{5}-5x)(x^{5}-5x+1)}dx \\ &=\int \frac{[(x^{5}-5x+1)-(x^{5}-5x)](x^{4}-1)}{(x^{5}-5x)(x^{5}-5x+1)}dx \\ &=\int (\frac{x^{4}-1}{x^{5}-5x}-\frac{x^{4}-1}{x^{5}-5x+1})dx \\ &=\frac{1}{5}ln|x^{5}-5x|-\frac{1}{5}ln|x^{5}-5x+1|+C \\ &=\frac{1}{5}ln|\frac{x^{5}-5x}{x^{5}-5x+1}|+C. \end{aligned} $$

- 答 $ln|x-1|+\frac{3}{2}\arctan x+\frac{x-2}{2(x^{2}+1)}+C.$

设

$$ \frac{x^{4}+x^{3}+3x^{2}-1}{(x^{2}+1)^{2}(x-1)}=\frac{A}{x-1}+\frac{Bx+C}{x^{2}+1}+\frac{Dx+E}{(x^{2}+1)^{2}}. $$

得恒等式 $x^{4}+x^{3}+3x^{2}-1=A(x^{2}+1)^{2}+(Bx+C)(x-1)(x^{2}+1)+(Dx+E)(x-1)$ . 令 $x=1$ ，得到 $A=1$ ；令 $x=i=\sqrt{-1}$ ，得到

$$ -3-i=(-D-E)+(E-D)i, $$

再令上式两端的实部和虚部分别相等, 得到 D=2 和 E=1; 比较 $x^{4}$ 的系数, 得到 B=1-A=0; 最后比较 $x^{3}$ 的系数, 得 C=1. 于是

$$ \begin{aligned} \int \frac{x^{4}+x^{3}+3x^{2}-1}{(x^{2}+1)^{2}(x-1)}dx&=\int (\frac{1}{x-1}+\frac{1}{x^{2}+1}+\frac{2x+1}{(x^{2}+1)^{2}})dx \\ &=ln|x-1|+\arctan x+\int \frac{d(x^{2}+1)}{(x^{2}+1)^{2}}+\int \frac{dx}{(x^{2}+1)^{2}} \\ &=ln|x-1|+\frac{3}{2}\arctan x+\frac{x-2}{2(x^{2}+1)}+C. \end{aligned} $$

  - 答 $ln|1+\tan \frac{x}{2}|+C$ .

用万能代换令 $u=\tan \frac{x}{2}$ ，则 $\cos x=\frac{1-u^{2}}{1+u^{2}},\sin x=\frac{2u}{1+u^{2}},dx=\frac{2}{1+u^{2}}du.$ 于是

$$ \int \frac{1}{1+\sin x+\cos x}dx=\int \frac{1}{1+u}du=ln|1+\tan \frac{x}{2}|+C. $$

- 答 $\frac{1}{4}\tan ^{2}\frac{x}{2}+\tan \frac{x}{2}+\frac{1}{2}ln|\tan \frac{x}{2}|+C.$

令 $t=\tan \frac{x}{2}$ ，则 $\sin x=\frac{2t}{1+t^{2}},\cos x=\frac{1-t^{2}}{1+t^{2}},dx=\frac{2}{1+t^{2}}dt$ ，于是

$$ \begin{aligned} \int \frac{1+\sin x}{\sin x(1+\cos x)}dx&=\int \frac{1+\frac{2t}{1+t^{2}}}{\frac{2t}{1+t^{2}}(1+\frac{1-t^{2}}{1+t^{2}})}\cdot \frac{2}{1+t^{2}}dt \\ &=\frac{1}{2}\int (t+2+\frac{1}{t})dt=\frac{1}{2}(\frac{t^{2}}{2}+2t+ln|t|)+C \\ &=\frac{1}{4}\tan ^{2}\frac{x}{2}+\tan \frac{x}{2}+\frac{1}{2}ln|\tan \frac{x}{2}|+C. \end{aligned} $$

评注 虽然上面所用的变换 $t=\tan \frac{x}{2}$ 对三角函数有理式的不定积分总是有效的，但并不意味在任何场合都是简便的.

- 答 $\frac{1}{ab}\arctan (\frac{a}{b}\tan x)+C.$

由于

$$ \int \frac{dx}{a^{2}\sin ^{2}x+b^{2}\cos ^{2}x}=\int \frac{\sec ^{2}x}{a^{2}\tan ^{2}x+b^{2}}dx, $$

令 $t=\tan x$ ，就有

$$ \begin{aligned} \int \frac{dx}{a^{2}\sin ^{2}x+b^{2}\cos ^{2}x}&=\int \frac{dt}{a^{2}t^{2}+b^{2}}=\frac{1}{a}\int \frac{d(at)}{(at)^{2}+b^{2}} \\ &=\frac{1}{ab}\arctan \frac{at}{b}+C=\frac{1}{ab}\arctan (\frac{a}{b}\tan x)+C. \end{aligned} $$

评注 通常当被积函数是关于 $\sin ^{2}x,\cos ^{2}x$ 及 $\sin xcosx$ 的有理式时，采用变换 $t=\tan x$ 往往比较简单.

- 答 $\frac{1}{2}ln|\frac{\cos x-1}{\cos x+1}|+\frac{1}{2+\cos x}+C.$

令 $t=\cos x$ ，则 $dt=-\sin xdx$ 于是

$$ \begin{array}{l} \dot{t}=-\int \frac{5+4t}{(2+t)^{2}(1-t^{2})}dt=-\int \frac{(2+t)^{2}+(1-t^{2})}{(2+t)^{2}(1-t^{2})}dt \\ =-\int \frac{1}{1-t^{2}}dt-\int \frac{1}{(2+t)^{2}}dt=\frac{1}{2}ln|\frac{t-1}{t+1}|+\frac{1}{2+t}+C \\ =\frac{1}{2}ln|\frac{\cos x-1}{\cos x+1}|+\frac{1}{2+\cos x}+C. \end{array} $$

评注 本题被积函数 $R(-\sin x,\cos x)=-R(\sin x,\cos x)$ ，令 $t=\cos x$

- 答 $\frac{1}{2}\sin x+\frac{1}{10}sin5x+C.$

$$ \begin{array}{l} =\frac{1}{2}\int [\cos (3-2)x+\cos (3+2)x]dx=\frac{1}{2}\int (\cos x+cos5x)dx \\ =\frac{1}{2}\int \cos xdx+\frac{1}{10}\int cos5xd(5x)=\frac{1}{2}\sin x+\frac{1}{10}sin5x+C. \end{array} $$

  - 答 $ln|\frac{\sqrt{x^{2}-1}+x-1}{\sqrt{x^{2}-1}-x+1}|-2\arctan \sqrt{\frac{x+1}{x-1}}+C.$

令 $t=\sqrt{\frac{x+1}{x-1}}$ ，则 $x=\frac{t^{2}+1}{t^{2}-1},dx=\frac{-4t}{(t^{2}-1)^{2}}dt.$ 于是

$$ \begin{aligned} &原式=-4\int \frac{t^{2}}{(t^{2}+1)(t^{2}-1)}dt=-2\int \frac{(t^{2}+1)+(t^{2}-1)}{(t^{2}+1)(t^{2}-1)}dt \\ &  =ln|\frac{t+1}{t-1}|-2\arctan t+C=ln|\frac{\sqrt{x^{2}-1}+x-1}{\sqrt{x^{2}-1}-x+1}|-2\arctan \sqrt{\frac{x+1}{x-1}}+C. \end{aligned} $$

评注 形如 $\int R(x,\sqrt[n]{\frac{ax+b}{cx+d}})dx$ 的不定积分 ( $ad-bc\ne 0,n\ge 2$ 的正整数). 对此, 令 $t=\sqrt[n]{\frac{ax+b}{cx+d}}$ , 就可以化为有理函数的不定积分.

- 答 $-\frac{3}{2}\sqrt[3]{\frac{x+1}{x-1}}+C.$

原式 $=\int \frac{1}{x^{2}-1}\sqrt[3]{\frac{x+1}{x-1}}dx.$

令 $t=\sqrt[3]{\frac{x+1}{x-1}}$ ，则 $x=1+\frac{2}{t^{3}-1},dx=-\frac{6t^{2}}{(t^{3}-1)^{2}}dt$ ，从而所求积分为

$$ \int \frac{1}{x^{2}-1}\sqrt[3]{\frac{x+1}{x-1}}dx=-\frac{3}{2}\int dt=-\frac{3}{2}t+C=-\frac{3}{2}\sqrt[3]{\frac{x+1}{x-1}}+C. $$

- 答 $2\sqrt{x+1}-3\sqrt[3]{x+1}+6\sqrt[6]{x+1}-6\ln (\sqrt[6]{x+1}+1)+C.$

被积函数出现两个根式 $\sqrt{x+1}$ 及 $\sqrt[3]{x+1}$ . 令 $t=\sqrt[6]{x+1}$ , 则 $x=t^{6}-1$ , $dx=6t^{5}dt$ . 于是原式 $=\int \frac{6t^{3}}{t+1}dt=2t^{3}-3t^{2}+6t-6\ln (t+1)+C$ $=2\sqrt{x+1}-3\sqrt[3]{x+1}+6\sqrt[6]{x+1}-6\ln (\sqrt[6]{x+1}+1)+C.$

评注 $\int R(x,\sqrt[n]{ax+b},\sqrt[m]{ax+b})dx$ 型不定积分 ( $a\ne 0,m\ge 2,n\ge 2$ 的正整数). 对此，令 $t=\sqrt[k]{ax+b}$ ，其中 $k$ 为 $m,n$ 的最小公倍数，就可以化为有理函数的不定积分.

3.2 定积分

- 答 (1) $4\pi $ ; (2) $\frac{13}{2}\pi $ ; (3) $\frac{3\pi }{16}$ ; (4) $\frac{3\pi }{8}$ ; (5) 0; (6) 0; (7) 0;

- 0; (9) 0; (10) ln2; (11) $\frac{\pi }{2}a^{2}$ ; (12) $\frac{1}{101}-\frac{1}{102}$ ; (13) 2; (14) $4-\pi $ .

  - 答 $\pi $ .

因为

$$ \begin{aligned} &\int \frac{dx}{\sqrt{(x-1)(3-x)}}=\lim_{\begin{array}{l} \varepsilon \to 0^{+} \\ \delta \to 0^{+} \end{array}}\int \frac{dx}{\sqrt{(x-1)(3-x)}}=\lim_{\begin{array}{l} \varepsilon \to 0^{+} \\ \delta \to 0^{+} \end{array}}\int \frac{dx}{\sqrt{1-(x-2)^{2}}} \\ &  =\lim_{\begin{array}{l} \varepsilon \to 0^{+} \\ \delta \to 0^{+} \end{array}}\arcsin (x-2)|_{1+\varepsilon }^{3-\delta } \\ &  =\lim_{\begin{array}{l} \varepsilon \to 0^{+} \\ \delta \to 0^{+} \end{array}}(\arcsin (1-\delta )-\arcsin (\varepsilon -1)) \\ &  =\frac{\pi }{2}+\frac{\pi }{2}=\pi . \end{aligned} $$

- 答 $\frac{\pi }{4e^{2}}$ .

这是无限区间的广义积分. 令 $y=x-1$ ，则

$$ \int \frac{dx}{e^{x+1}+e^{3-x}}=\frac{1}{e^{2}}\int \frac{dx}{e^{x-1}+e^{1-x}}=\frac{1}{e^{2}}\int \frac{dy}{e^{y}+e^{-y}}=\frac{1}{e^{2}}\int \frac{e^{y}dy}{e^{2y}+1}=\frac{1}{e^{2}}\arctan e^{y}+C. $$

因此

$$ \begin{aligned} \int \frac{dx}{e^{x+1}+e^{3-x}}&=\lim_{N\to \infty }\int \frac{dx}{e^{x+1}+e^{3-x}}=\lim_{N\to \infty }\frac{1}{e^{2}}(\arctan e^{N-1}-\arctan e^{0}) \\ &=\frac{1}{e^{2}}(\frac{\pi }{2}-\frac{\pi }{4})=\frac{\pi }{4e^{2}}. \end{aligned} $$

- 答 0.

由于 $\lim _{x\to +\infty }x^{\frac{3}{2}}\frac{\ln x}{1+x^{2}}=0,\lim _{x\to 0^{+}}x^{\frac{1}{2}}\frac{\ln x}{1+x^{2}}=0.$ 故 $\int \frac{\ln x}{1+x^{2}}dx$ 收敛.

$$     I \backslash xlongequal \{u = \backslash ln x\} \backslash int_ \{- \backslash \inf ty\} ^ \{+ \backslash \inf ty\} \backslash frac \{u e ^ \{u\}\}\{1 + e ^ \{2 u\}\} d u.     $$

令 $f(u)=\frac{ue^{u}}{1+e^{2u}}$ ，因 $f(-u)=\frac{(-u)e^{-u}}{1+e^{-2u}}=-\frac{ue^{u}}{1+e^{2u}}=-f(u)$ ，则 $f(u)$ 是奇函数。故 $I=0$ 。

- 答 $\frac{\pi \ln a}{2a}$ .

$$ I=\frac{1}{a}\int \frac{\ln \frac{x}{a}+\ln a}{1+(\frac{x}{a})^{2}}d(\frac{x}{a})=\frac{1}{a}\int \frac{\ln \frac{x}{a}}{1+(\frac{x}{a})^{2}}d(\frac{x}{a})+\frac{1}{a}\int \frac{\ln a}{1+(\frac{x}{a})^{2}}d(\frac{x}{a}) $$

$$ =0+\frac{\ln a}{a}\arctan \frac{x}{a}|_{0}^{+\infty }=\frac{\pi \ln a}{2a}. $$

- 答 $\frac{\pi }{4}$ .

记 $r=\sqrt{2}$ ，令 $x=\frac{\pi }{2}-u$ ，则有

$$ I=\int \frac{-du}{1+\cot ^{r}u}=\int \frac{\tan ^{r}udu}{\tan ^{r}u+1}. $$

因此

$$ 2I=\int \frac{1+\tan ^{r}x}{1+\tan ^{r}x}dx=\int dx=\frac{\pi }{2}, 即 I=\frac{\pi }{4}. $$

- 答 $\frac{(2n)!!}{(2n+1)!!}$

$$     J _ \{n\} \backslash xlongequal \{x = \backslash cos t\} \backslash int_ \{0\} ^ \{\backslash frac \{\backslash pi\}\{2\}\} \backslash \sin ^ \{2 n + 1\} t \backslash mathrm\{d\} t = \backslash frac \{2 n\}\{2 n + 1\} J _ \{n - 1\} = \backslash frac \{(2 n) ! !\}\{(2 n + 1) ! !\}.     $$

此处用到了本章内容要点中的递推公式 $I_{n}=\int \sin ^{n}\theta d\theta =\frac{n-1}{n}I_{n-2}$

- 答 $f(x)=\frac{1}{2}\sin x+\frac{xcosx}{2}.$

在等式两端求导得

$$ f^{'}(x)=\cos x-\int f(t)dt. $$

再求导得到二阶常系数线性非齐次微分方程

$$ f^{''}(x)+f(x)=-\sin x. $$

其通解为

$$ f(x)=C_{1}\cos x+C_{2}\sin x+\frac{xcosx}{2}, C_{1},C_{2}为常数. $$

由 $f(0)=0,f^{'}(0)=1$ 可得 $C_{1}=0,C_{2}=\frac{1}{2}$ , 故 $f(x)=\frac{1}{2}\sin x+\frac{xcosx}{2}$ .

  - 答 $\frac{\pi }{8}ln2$ .

分析 可采用适当代换,利用换元积分法进行计算.

方法1 令 $x=\tan t$ ，则 $dx=\sec ^{2}tdt$ ，于是

$$ \begin{aligned} I&=\int \frac{\ln (1+\tan t)}{1+\tan ^{2}t}\sec ^{2}tdt=\int \ln (1+\tan t)dt \\ &=\int \ln \frac{\cos t+\sin t}{\cos t}dt=\int (\ln (\cos t+\sin t)-\ln \cos t)dt \\ &=\int (\ln (\sqrt{2}\sin (t+\frac{\pi }{4}))-\ln \cos t)dt \\ &=\int \frac{1}{2}ln2dt+\int \ln (\sin (t+\frac{\pi }{4}))dt-\int \ln \cos tdt. \end{aligned} $$

对上式右边第二个积分作代换，令 $t+\frac{\pi }{4}=\frac{\pi }{2}-u$ ，则有

$$ \begin{array}{l} \int \ln (\sin (t+\frac{\pi }{4}))dt=-\int \ln (\sin (\frac{\pi }{2}-u))du=\int \ln \cos udu=\int \ln \cos tdt. \\ I=\frac{1}{2}ln2\int dt=\frac{\pi }{8}ln2. \end{array} $$

所以

方法2(简述) 令 $x=\frac{1-t}{1+t}$ , 则

$$ \begin{aligned} I&=\int \frac{\ln \frac{2}{1+t}}{\frac{2(1+t^{2})}{(1+t)^{2}}}(-\frac{2}{(1+t)^{2}})dt=\int \frac{ln2-\ln (1+t)}{1+t^{2}}dt \\ &=\int \frac{ln2}{1+t^{2}}dt-\int \frac{\ln (1+t)}{1+t^{2}}dt=ln2\cdot \arctan t|_{0}^{1}-I. \end{aligned} $$

移项、合并．两边除以系数，有

$$ I=\frac{1}{2}ln2(arctan1-arctan0)=\frac{\pi }{8}ln2. $$

- 答 $I=4n,n\in N$ .

分析 从式 $\frac{d}{dx}\cos (\ln \frac{1}{x})$ 的计算中，可得被积函数有 $|\sin lnx|$ 形式的积分，再可作 $\ln x=u$ 的换元计算.

因为 $0<e^{-2n\pi }\le x\le 1$ ，故

$$ I=\int |-\sin (\ln \frac{1}{x})\cdot x\cdot (-\frac{1}{x^{2}})|dx=\int |\sin (\ln x^{-1})|\frac{1}{x}dx $$

$$ \begin{array}{l} =\int |\sin (-\ln x)|dlnx=\int |-\sin (\ln x)|dlnx \\ =\int |\sin lnx|dlnx. \end{array} $$

令 $\ln x=u$ ，则 $I=\int |\sin u| du$ 。由于 $|\sin u|$ 以 $\pi $ 为周期，则它在任何长度为 $\frac{\pi }{2}$ 的区间上的积分都相等，于是有

$$ \begin{aligned} &I=\int |\sin u|du \\ &=\int |\sin u|du+\int |\sin u|du+\ldots +\int |\sin u|du+\int |\sin u|du \\ &=2n\int |\sin u|du=4n. \end{aligned} $$

右边从第二项起每一个积分通过变换都可以化成

$$ \int |\sin u|du. $$

如右边第 $k(k=2,3,\cdots ,2n)$ 项：

$$ \begin{aligned} \int |\sin u|du^{令u=t-(k-1)\pi }&=\int |\sin (k-1)\pi -t)|dt \\ &=\int |-\sin (t-(k-1)\pi )|dt \\ &=\int |\sin t|dt=\int |\sin u|du. \end{aligned} $$

于是可得 $I=2n\int |\sin u|du=-2n\int \sin udu=2ncosu|_{-\pi }^{0}$ ，故

$$ I=4n, n\in N. $$

- 答 $2e^{y}-(y+2)\frac{1}{e}-ey.$

分析 由于被积函数含有绝对值符号, 故应先把它用分段函数来表示; 其次把被积函数中的 $y$ 视为参数; 积分时用分部积分法即可以求出此题.

被积函数

$$ f(x)=|x-y|e^{x}={\begin{matrix} (x-y)e^{x}, & x\ge y, \\ (y-x)e^{x}, & x<y. \end{matrix} $$

因为 $|y|<1$ ，故

$$ \int |x-y|e^{x}dx=\int (y-x)e^{x}dx+\int (x-y)e^{x}dx $$

其中

$$ \int (y-x)e^{x}dx=\int (y-x)d(e^{x})=(y-x)e^{x}|_{-1}^{y}+\int e^{x}dx $$

$$ =-(y+1)e^{-1}+e^{y}-e^{-1}=e^{y}-(y+2)\frac{1}{e}. $$

同理可得

$$ \int (x-y)e^{x}dx=e^{y}-ey. $$

故

$$ \int |x-y|e^{x}dx=2e^{y}-(y+2)\frac{1}{e}-ey. $$

- 答 $\frac{1}{16}$ .

$$ \begin{aligned} I(f)-J(f)&=\int x^{2}f(x)dx-\int x(f(x))^{2}dx=\int (\frac{x^{3}}{4}-x(f(x)-\frac{x}{2})^{2})dx \\ &\le \int \frac{x^{3}}{4}dx=\frac{1}{16}. \end{aligned} $$

等号在 $f(x)=\frac{x}{2}$ 时成立.

- 分析 可从需证明的结论进行分析. $f(x)$ 是线性函数的充要条件是对任意的 $x,f^{'}(x)$ 恒为一常数. 循此方向, 要证明 $f(x)$ 连续, 可导并求其导数.

证由

$$ f(x)=\frac{1}{2a}\int f(t)dt, a\ne 0 $$

可知 $f(x)$ 是连续的；而 $f(x)$ 作为一个连续函数的原函数也必是可导的，且其导数 $f^{'}(x)$ 连续。重复这个推理过程得到 $f(x)$ 是任意次可导的。

再由式（*）有

$$ 2af(x)=\int f(t)dt. $$

因为式（**）对任意非零的 $a$ 均成立，故两边对 $a$ 求导，得

$$ 2f(x)=f(x+a)-f(x-a)\cdot (-1), $$

即

$$ 2f(x)=f(x+a)+f(x-a). $$

式（**）两边对 $a$ 再次求导，有 $f^{'}(x+a)-f^{'}(x-a)=0$ ，即

$$ f^{'}(x+a)=f^{'}(x-a). $$

令 $a=x\ne 0$ ，则 $f^{'}(2x)=f^{'}(0)$ ，即对任何非零 $x,f^{'}(2x)$ 是一个常数。又 $f^{'}(x)$ 连续，故对任何 $x,f^{'}(x)\equiv b$ ，从而 $f(x)=bx+c$ ，即 $f(x)$ 是线性函数。

- 答 如果 $a\ne 1,\varphi (x)=Cx^{\frac{1-a}{a}}$ (C 为任意常数); 如果 $a=1,\varphi (x)=C$ (C 为任意常数).

分析 作适当代换,已知条件中积分式变成变上限的积分形式,求导后得微分方程,可解之得 $\varphi (x)$ .

解 令 $tx=u$ ，则 $xdt=du$ ，于是

$$ \int \varphi (tx)dt=\frac{1}{x}\int \varphi (u)du=a\varphi (x), $$

故

$$ \int \varphi (u)du=ax\varphi (x). $$

两边对 $x$ 求导 $(\varphi (u)$ 在[0,1]连续)，得

$$ \varphi (x)=a\varphi (x)+ax\varphi ^{'}(x), $$

所以

$$ ax\varphi ^{'}(x)=(1-a)\varphi (x). $$

若 $a=0$ ，则 $\varphi (x)\equiv 0.$

若 $a\ne 0$ ，则 $\frac{d\varphi (x)}{dx}=\frac{1-a}{ax}\varphi (x)$ ，即 $\frac{d\varphi (x)}{\varphi (x)}=\frac{1-a}{a}\cdot \frac{dx}{x}$ .

如果 $a\ne 1$ ，有 $\ln \varphi (x)=\frac{1-a}{a}\ln x+\ln C=\ln Cx^{\frac{1-a}{a}}$ ，故

$\varphi (x)=Cx^{\frac{1-a}{a}}$ (C为任意常数).

如果 $a=1$ ，有 $\frac{d\varphi (x)}{dx}=0$ ，故

$\varphi (x)=C$ (C为任意常数).

- 证 令 $F(x)=\int f(t) dt$ ，则 $F(x)$ 是 $f(x)$ 的一个原函数.

- 当 $f(x)$ 是奇函数时， $F(-x)=\backslash int_\{0\}^\{-x\}f(t)\backslash mathrm\{d\}t\backslash xlongequal\{t=-u\}\backslash int_\{0\}^\{x\}f(u)\backslash mathrm\{d\}u=F(x)$ ，则 $F(x)$ 是偶函数。对于 $f(x)$ 的任意原函数 $G(x)$ ，都存在常数 C，使得 $G(x)=F(x)+C$ 。故 $G(x)$ 也是偶函数；

- 当 $f(x)$ 是偶函数时， $F(-x)=\backslash int_\{0\}^\{-x\}f(t)\backslash mathrm\{d\}t\backslash xlongequal\{t=-u\}\backslash int_\{0\}^\{x\}f(u)\backslash mathrm\{d\}u=-F(x)$ ，则 $F(x)$ 是奇函数；

- 对于偶函数 $f(x)=1$ ，它的一个原函数 $G(x)=x+1$ 是非奇非偶函数；

对于周期函数 $f(x)=\cos x+1$ ，它的一个原函数 $G(x)=\sin x+x$ 是非周期函数.

- 证 将函数在点 $x=\frac{a+b}{2}$ 处展开为泰勒公式

$$ f(x)=f(\frac{a+b}{2})+f^{'}(\frac{a+b}{2})(x-\frac{a+b}{2})+\frac{f^{''}(\xi )}{2!}(x-\frac{a+b}{2})^{2}. $$

逐项积分,则有

$$ \begin{aligned} \int f(x)dx&=\int f(\frac{a+b}{2})dx+f^{'}(\frac{a+b}{2})\int (x-\frac{a+b}{2})dx+\frac{1}{2!}\int f^{''}(\xi )(x-\frac{a+b}{2})^{2}dx. \\ &=f(\frac{a+b}{2})(b-a)+0+\frac{f^{''}(\xi )}{2!}\int (x-\frac{a+b}{2})^{2}dx \\ &=f(\frac{a+b}{2})(b-a)+\frac{(b-a)^{3}}{24}f^{''}(\xi ). \end{aligned} $$

- 证 用数学归纳法. 当 $n=1$ 时结论显然成立; 假定 $n=k$ 时结论成立;

当 $n=k+1$ 时，由归纳假定

$$ I_{k+1}=\int dt_{k}(\int dt_{k-1}\ldots \int dt_{1}\int f(t)dt)=\frac{1}{(k-1)!}\int dt_{k}\int (t_{k}-t_{k-1})^{k-1}f(t_{k-1})dt_{k-1}. $$

交换积分次序可得

$$ \begin{aligned} I_{k+1}&=\frac{1}{(k-1)!}\int f(t_{k-1})dt_{k-1}\int (t_{k}-t_{k-1})^{k-1}dt_{k} \\ &=\frac{1}{k!}\int (x-t_{k-1})^{k}f(t_{k-1})dt_{k-1}=\frac{1}{k!}\int (x-t)^{k}f(t)dt. \end{aligned} $$

由数学归纳法原理可知所证公式成立.

- 证 (1) 令 $F(x)=xf(x)$ ，条件 $f(1)=2\int xf(x) dx$ 等价于 $\int 2(f(1)-xf(x)) dx=0$ ，由积分中值定理，存在 $c\in (0,\frac{1}{2})$ ，使得 $(f(1)-cf(c))=0$ ，即 $F(c)=f(1)=F(1)$ . 由罗尔定理可知存在 $\xi \in (c,1)$ ，使得 $F^{'}(\xi )=0$ ，即 $f^{'}(\xi )=-\frac{f(\xi )}{\xi }$ .

- $f(1)=k\int xe^{1-x}f(x)dx$ ，则 $\int k(f(1)-xe^{1-x}f(x))dx=0.$ 由积分中值定理存在 $\eta \in (0,\frac{1}{k})$ ，使得 $f(1)-\eta e^{1-\eta }f(\eta )=0.$ 令 $F(t)=te^{1-t}f(t)$ ，则

$$ F(1)-F(\eta )=f(1)-\eta e^{1-\eta }f(\eta )=0. $$

再由拉格朗日中值定理存在 $\xi \in (0,\eta )\subset (0,\frac{1}{k})\subset (0,1)$ ，使得 $F^{'}(\xi )(1-\eta )=0$ .

即 $f^{'}(\xi )=(1-\xi ^{-1})f(\xi )$

- 证作变量代换 $x^{2}=y$ ，则

$$ \int \sin x^{2}dx=\frac{1}{2}\int \frac{\sin y}{\sqrt{y}}dy=\frac{1}{2}(\int \frac{\sin y}{\sqrt{y}}dy+\int \frac{\sin y}{\sqrt{y}}dy). $$

对第二个积分式作代换 $z+\pi =y$ ，得

$$ \frac{1}{2}\int (\frac{\sin y}{\sqrt{y}}-\frac{\sin y}{\sqrt{y+\pi }})dy=\frac{1}{2}\int \sin y(\frac{1}{\sqrt{y}}-\frac{1}{\sqrt{y+\pi }})dy. $$

因为被积函数在 $(0,\pi )$ 上是正数，所以积分值为正.

- 证 由函数的连续性和凸性, 得

$$ f(x)=f(\frac{b-x}{b-a}\cdot a+\frac{x-a}{b-a}\cdot b)\le \frac{f(a)(b-x)+f(b)(x-a)}{b-a} $$

当 $x\in [a,b]$ 时成立。由此推出右边的不等式。为证明左边的不等式，作变量代换， $x=\frac{a+b}{2}+t$ ，则

$$ \int f(x)dx=\int f(\frac{a+b}{2}+t)dt=\int (f(\frac{a+b}{2}+t)+f(\frac{a+b}{2}-t))dt $$

$$ \ge \int 2f(\frac{a+b}{2})dt=(b-a)f(\frac{a+b}{2}). $$

- 分析 利用 $f(x)$ 与最大值 $M$ 、最小值 $m$ 导出过渡不等式，再利用定积分的性质进行讨论。

证 由题设及柯西不等式有

$$ \int f(x)dx\int \frac{1}{f(x)}dx\ge (\int \sqrt{f(x)}\sqrt{\frac{1}{f(x)}}dx)^{2}=1. $$

因为 $0<m\le f(x)\le M$ ，所以 $f(x)-m\ge 0,f(x)-M\le 0$ . 于是有

$$ \frac{(f(x)-m)(f(x)-M)}{f(x)}\le 0, $$

即

$$ (f(x)-m)(1-\frac{M}{f(x)})\le 0, $$

或

$$ f(x)-M-m+\frac{Mm}{f(x)}\le 0, $$

所以

$$ f(x)+\frac{Mm}{f(x)}\le M+m. $$

于是有

$$ \int (f(x)+\frac{Mm}{f(x)})dx\le \int (M+m)dx=M+m, $$

即

$$ \int f(x)dx+Mm\int \frac{1}{f(x)}dx\le M+m. $$

于是

$$ (\int f(x)dx+Mm\int \frac{1}{f(x)}dx)^{2}\le (M+m)^{2}, $$

即

$$ 4Mm\int \frac{1}{f(x)}dx\int f(x)dx\le (M+m)^{2}(因为(a+b)^{2}\ge 4ab) $$

故

$$ (\int \frac{1}{f(x)}dx)(\int f(x)dx)\le \frac{(M+m)^{2}}{4Mm}. $$

- 分析 利用 $e^{t}$ 的泰勒展开式或泰勒公式, 用泰勒展开式时, 可再用逐项积分; 另一方法, 利用 $e^{t}$ 的泰勒公式得关于

$$ e^{\sin x} 及 \int e^{\sin x}dx $$

的不等式,根据积分性质分别对不等式两边予以计算和讨论,可得结果.

证 由泰勒公式, 对任意实数 $t$ 及自然数 $n$ , 存在 $\theta \in (0,1)$ , 使

$$ e^{t}=1+t+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!}+\frac{e^{\theta t}}{(n+1)!}t^{n+1}. $$

取 $n=3,t=\sin x$ ，即得

$$ e^{\sin x}>1+\sin x+\frac{1}{2!}\sin ^{2}x+\frac{1}{3!}\sin ^{3}x, $$

因此

$$ \int e^{\sin x}dx>\int (1+\sin x+\frac{1}{2!}\sin ^{2}x+\frac{1}{3!}\sin ^{3}x)dx=\frac{5\pi }{2}. $$

取 $n=2m,n=1,2,\ldots $ ，由式 $(*)$ 及 $\int \sin ^{k}xdx=0(k$ 为奇数）得

$$ \begin{aligned} &\int e^{\sin x}dx=2\pi +\sum \frac{1}{(2k)!}\int \sin ^{2k}xdx+\frac{1}{(2m+1)!}\int e^{\theta \sin x}\sin ^{2m+1}xdx \\ & <2\pi +\sum \frac{(2k-1)!!}{(2k)!(2k)!!}\cdot 2\pi +\frac{e}{(2m+1)!}\cdot 2\pi . \end{aligned} $$

令 $m\to +\infty $ ，即得

故得

$$ \begin{aligned} &\int e^{\sin x}dx\le 2\pi (1+\sum \frac{(2k-1)!!}{(2k)!(2k)!!})<2\pi e^{\frac{1}{4}}. \\ & \frac{5\pi }{2}<\int e^{\sin x}dx<2\pi e^{\frac{1}{4}}. \end{aligned} $$

- 证 由题设不等式的左边应视为广义积分。由于上式左边的被积函数非负，若它发散，不等式显然成立。设不等式左边的积分收敛。

因为 $|f(x)|$ 在 $[a,b]$ 上连续，则存在最大值点 $x_{0}\in (a,b)$ ，使得

$$ |f(x_{0})|=\max_{x\in [a,b]}|f(x)|>0, $$

从而 $\int |\frac{f^{''}(x)}{f(x)}|dx\ge \frac{1}{|f(x_{0})|}\int f^{''}(x)dx.$

而

$$ \begin{array}{l} f(x_{0})=f(x_{0})-f(a)=f^{'}(\xi _{1})(x_{0}-a),\xi _{1}\in (a,x_{0}), \\ -f(x_{0})=f(b)-f(x_{0})=f^{'}(\xi _{2})(b-x_{0}),\xi _{2}\in (x_{0},b), \end{array} $$

于是

$$ \begin{aligned} \int |f^{''}(x)|dx&\ge \int |f^{''}(x)|dx\ge |\int f^{''}(x)dx| \\ &=|f^{'}(\xi _{2})-f^{'}(\xi _{1})|=|\frac{-f(x_{0})}{b-x_{0}}-\frac{f(x_{0})}{x_{0}-a}|. \end{aligned} $$

又

$$ (b-x_{0})(x_{0}-a)\le \frac{(b-a)^{2}}{4}, $$

所以

$$ \int |f^{''}(x)|dx\ge |f(x_{0})|\frac{4}{b-a}, $$

故

$$ \int |\frac{f^{''}(x)}{f(x)}|dx\ge \frac{4}{b-a}. $$

- 证 令 $f(x)=\sin x^{a}-\sin ^{a}x$ ，则 $f^{'}(x)=a(x^{a-1}\cos x^{a}-\sin ^{a-1}x\cdot \cos x)$ .

当 $0<x<1$ 时，因 $x>\sin x$ ，则 $x^{a-1}>\sin ^{a-1}x$ ；又因 $0<x^{a}<x$ 及 $\cos x$ 单调减少，则 $\cos x^{a}>\cos x.$ 于是 $f^{'}(x)>0$ ，由 $f(0)=0$ ，推出 $\sin x^{a}>\sin ^{a}x$ ，从而 $\int \sin x^{a}xdx>\int \sin ^{a}xdx.$

  - 证 对区间 $[a,b]$ 做等距分割，分点为 $x_{i}=a+\frac{(b-a)}{n}\cdot i(i=0,1,\ldots ,n)$ . 则积

分和

$$ \sum f(x_{i})\frac{b-a}{n}=(b-a)\sum f(x_{i})\frac{1}{n}. $$

因 $\sum \frac{1}{n}=1$ ，由凹函数的性质，则有

$$ \varphi (\frac{1}{b-a}\sum f(x_{i})\frac{b-a}{n})=\varphi (\sum f(x_{i})\frac{1}{n}) $$

$$ \le \sum \varphi (f(x_{i}))\frac{1}{n}=\frac{1}{b-a}\sum \varphi (f(x_{i}))\frac{b-a}{n}. $$

后一个式子正是连续函数 $\varphi (f(x))$ 的一个积分和，故当 $n\to \infty $ 时，由定积分的定义就有

$$ \frac{1}{b-a}\sum f(x_{i})\frac{b-a}{n}\to \frac{1}{b-a}\int f(x)dx, $$

$$ \frac{1}{b-a}\sum \varphi (f(x_{i}))\frac{b-a}{n}\to \frac{1}{b-a}\int \varphi (f(x))dx. $$

由 $\varphi (x)$ 的连续性, 可知成立不等式

$$ \varphi (\frac{1}{b-a}\int f(x)dx)\le \frac{1}{b-a}\int \varphi (f(x))dx. $$

- 证 证法与(1)类似.

- 证 取 $\varphi (x)=\ln x$ ，则 $\varphi ^{''}(x)=-\frac{1}{x^{2}}<0$ ，因此 $\ln x$ 是凸函数，由(2)的结论可知

$$ \ln (\frac{1}{b-a}\int f(x)dx)\ge \frac{1}{b-a}\int \ln f(x)dx. $$

  - 答 $2ln2-1$ .

原极限 $=\lim _{n\to \infty }\sum \ln (1+\frac{k}{n})\cdot \frac{1}{n}\cdot (\frac{1}{1+\frac{k}{n^{2}}})$ ，其中的和式满足不等式

$$ \sum \ln (1+\frac{k}{n})\cdot \frac{1}{n}\cdot (\frac{1}{1+\frac{n}{n^{2}}})\le \sum \ln (1+\frac{k}{n})\cdot \frac{1}{n}\cdot (\frac{1}{1+\frac{k}{n^{2}}})\le \sum \ln (1+\frac{k}{n})\cdot \frac{1}{n}. $$

不等式左右两端的极限为 $\int \ln (1+x)dx$ ，积分后得到原极限为 $2ln2-1$

- 答 $\frac{1}{ln2}$ .

由于 $\lim _{n\to \infty }\frac{1}{n+1}\sum 2^{\frac{i}{n}}\le $ 原式 $\le \lim _{n\to \infty }\frac{1}{n}\sum 2^{\frac{i}{n}}.$

$$ 左边=\lim_{n\to \infty }\frac{n}{n+1}\sum 2^{\frac{i}{n}}\cdot \frac{1}{n}=\int 2^{x}dx=右边. $$

$$ 原式 =\int 2^{x}dx=\frac{1}{ln2}. $$

- 答 e-1.

方法1 原和式 $\sum \frac{e^{\frac{k}{n}}}{n+\frac{1}{k}}=\sum e^{\frac{k}{n}}\cdot \frac{1}{n}\frac{1}{1+\frac{1}{nk}}$ .

由于当 $x>0$ 时， $1-x<\frac{1}{1+x}<1$ ，从而可得

$$ \sum e^{\frac{k}{n}}\cdot \frac{1}{n}(1-\frac{1}{nk})<\sum e^{\frac{k}{n}}\cdot \frac{1}{n}\frac{1}{1+\frac{1}{nk}}<\sum e^{\frac{k}{n}}\cdot \frac{1}{n}. $$

由定积分的定义, 不等式右端的极限 $\lim _{n\to \infty }\sum e^{\frac{k}{n}}\cdot \frac{1}{n}=\int e^{x}dx=e-1.$ 不等式左端 $=\sum e^{\frac{k}{n}}$ ： $\frac{1}{n}-\frac{1}{n}\sum e^{\frac{k}{n}}\cdot \frac{1}{nk}$ ，其中 $\frac{1}{n}|\sum e^{\frac{k}{n}}\cdot \frac{1}{nk}|\le \frac{e}{n}\sum \frac{1}{n}=\frac{e}{n}\to 0(n\to \infty )$ 因此不等式右端的极限也为 $e-1$ ，由夹逼准则可知原极限为 $e-1$

方法2 由佩亚诺形余项的泰勒公式 $\frac{1}{1+x}=1+O(x)$ ，其中 $O(x)$ 是 $x\to 0$ 时的同阶无穷小。即当 $|x|$ 充分小时， $|O(x)|\le K|x|$ ，其中常数 $K>0$ 。因此原和式

$$ \begin{aligned} \sum \frac{e^{\frac{k}{n}}}{n+\frac{1}{k}}&=\sum e^{\frac{k}{n}}\cdot \frac{1}{n}\frac{1}{1+\frac{1}{nk}}=\sum e^{\frac{k}{n}}\cdot \frac{1}{n}(1+O(\frac{1}{nk})) \\ &=\sum e^{\frac{k}{n}}\cdot \frac{1}{n}+\frac{1}{n}\sum e^{\frac{k}{n}}\cdot O(\frac{1}{nk}). \end{aligned} $$

当 $n$ 充分大时，

于是

$$ \begin{aligned} &|O(\frac{1}{nk})|\le \frac{K}{nk}\le \frac{K}{n}, \\ &|\frac{1}{n}\sum e^{\frac{k}{n}}\cdot O(\frac{1}{nk})|\le \frac{eK}{n}\cdot \sum \frac{1}{n}=\frac{eK}{n}\to 0(n\to \infty ). \end{aligned} $$

于是原极限为 e-1.

- 证 由分部积分公式

$$ \begin{aligned} \int f(t)\sin xtdt&=\frac{-f(t)\cos xt}{x}|_{a}^{b}+\frac{\int f^{'}(t)\cos xtdt}{x} \\ &=\frac{f(a)\cos ax-f(b)\cos bx}{x}+\frac{\int f^{'}(t)\cos xtdt}{x}. \end{aligned} $$

因 $f^{'}(x)$ 连续，上式中的两个分式的分子都有界，从而 $\lim _{x\to \infty }\int f(t)\sin xtdt=0.$

- 答 $1+\frac{\pi }{4}$ .

因为 $f^{'}$ 处处为正，故 $f$ 严格递增，从而

$$ f(t)>f(1), t>1. $$

所以

$$ f^{'}(t)=\frac{1}{t^{2}+f^{2}(t)}<\frac{1}{t^{2}+1}, t>1. $$

于是 $f(x)=1+\int f^{'}(t)dt<1+\int \frac{1}{1+t^{2}}dt<1+\int \frac{dt}{1+t^{2}}=1+\frac{\pi }{4}.$

由于 $f$ 递增有界，所以 $\lim _{x\to \infty }f(x)$ 存在且至多为 $1+\frac{\pi }{4}$ 再由式（ $*$ ）便得到严格的不等式

$$ \lim_{x\to \infty }f(x)=1+\int f^{'}(t)dt<1+\int \frac{dt}{1+t^{2}}=1+\frac{\pi }{4}. $$

- 分析 若设 $f(x)=x,[a,b]=[0,1]$ ，满足题目所给条件，不难计算出 $x_{n}\to 1(n\to \infty )$ ，因此可启发我们得出结论 $\lim _{n\to \infty }x_{n}=b$ . 这种以特殊例子猜测一般结论再进行严格证明的方法在不少讨论性题目中是有效的.

证 由所给等式

$$ (f(x_{n}))^{n}=\frac{1}{b-a}\int (f(x))^{n}dx(b>a), $$

得

$$ 1=\frac{1}{b-a}\int (\frac{f(t)}{f(x_{n})})^{n}dt\ge \frac{1}{b-a}\int (\frac{f(t)}{f(x_{n})})^{n}dt. $$

由于 $f(x)$ 是严格单调增加的，所以

$$ 1\ge \frac{1}{b-a}\int (\frac{f(t)}{f(x_{n})})^{n}dt\ge \frac{b-x_{n}}{2(b-a)}[\frac{f(\frac{x_{n}+b}{2})}{f(x_{n})}]^{n}, $$

从而

$$ b-x_{n}\le 2(b-a)(\frac{f(x_{n})}{f(\frac{x_{n}+b}{2})})^{n}. $$

由于 $\frac{x_{n}+b}{2}>x_{n}$ 和 $f(x)$ 是严格单调增加，故 $\frac{f(x_{n})}{f(\frac{x_{n}+b}{2})}<1$ 。于是断言当 $n\to \infty $ 时， $b-x_{n}\to 0$ 。

下面证明这个断言,事实上,若不然,则存在 $\{x_{n}\}$ 的一个子列 $\{x_{n_{k}}\}$ 和正整数k.使当 $k\ge k_{0}$ 时, $b-x_{n_{k}}>p>0$ ,其中p是常数.这样就有

$$ \begin{aligned} &1=\frac{1}{b-a}\int (\frac{f(t)}{f(x_{n_{k}})})^{n_{k}}dt\ge \frac{1}{b-a}\int (\frac{f(t)}{f(x_{n_{k}})})^{n_{k}}dt \\ & \ge \frac{p}{2(b-a)}(\frac{f(b-\frac{p}{2})}{f(x_{n_{k}})})^{n_{k}}\ge \frac{p}{2(b-a)}(\frac{f(b-\frac{p}{2})}{f(b-p)})^{n_{k}}(因x_{n_{k}}<b-p). \end{aligned} $$

由于 $f(b-\frac{p}{2})>f(b-p)$ ，且此不等式在 $k$ 充分大后与 $k$ 无关，所以当 $k\to \infty $ 时，

$$ (\frac{f(b-\frac{p}{2})}{f(b-p)})^{n_{k}}\to \infty , $$

从而得 $1\ge \infty $ ，这是矛盾的，故断言成立，即 $\lim _{n\to \infty }x_{n}=b$ .

评注 (1) 证明中对断言的论证是必要的. 因为

$$ \frac{f(x_{n})}{f(\frac{x_{n}+b}{2})} $$

虽然小于1,但由于与n有关,所以当 $n\to \infty $ 时,

$$ (\frac{f(x_{n})}{f(\frac{x_{n}+b}{2})})^{n} $$

未必趋于0.例如 $(1-\frac{1}{n})^{n}\to \frac{1}{e}(n\to \infty ).$

- 若利用本节例 14 的结论将使证明更为简便. 事实上, 由例 14 可得

$$ \lim f(x_{n})=\lim_{n\to \infty }\sqrt[n]{\frac{1}{b-a}\int f^{n}(x)dx}=M, $$

其中 $M$ 是 $f(x)$ 在 $[a,b]$ 上的最大值 $f(b)$ ，即 $\lim _{n\to \infty }f(x_{n})=f(b)$ . 由 $f(x)$ 严格单调增加可知 $\lim _{n\to \infty }x_{n}=b$ .

- 证 对任何 $x>0$ ，都存在唯一的非负整数 $n$ 使得 $2n\pi \le x<2(n+1)\pi $ ，并且 $G(x)=\int f(t)dt$ 是 $f(x)$ 的一个原函数。因 $f(x)\ge 0$ 且不恒为零，它以 $2\pi $ 为周期，因此在任何一个以 $2\pi $ 为长度的积分区间上的积分值都相等，即

则

$$ \begin{aligned} &\int f(x)dx=\int f(x)dx=\delta >0. \\ &G(x)=\int f(t)dt+\int f(t)dt\ge \int f(t)dt=n\delta . \end{aligned} $$

因此当 $x\to +\infty $ 时， $G(x)\to +\infty $ 。由于 $F(x)$ 与 $G(x)$ 仅相差一个常数，则结论成立。

- 答 $2\pi ^{2}dR^{2}$

设环体是由圆周 $y=d\pm \sqrt{R^{2}-x^{2}}$ 对 $x$ 轴旋转而成，则其体积为

$$ \begin{array}{l} \pi \int (d+\sqrt{R^{2}-x^{2}})^{2}dx-\pi \int (d-\sqrt{R^{2}-x^{2}})^{2}dx \\ =4\pi d\int (\sqrt{R^{2}-x^{2}})dx=4\pi dR^{2}\int \cos ^{2}\theta d\theta =2\pi ^{2}dR^{2}. \end{array} $$

- 答 $\frac{\sqrt{2}\pi }{15}$ .

类似于上题，在曲线上取点 $P(x,y)=P(x,(1-\sqrt{x})^{2})$ ，该点到旋转轴的距离为

$$ \rho =\frac{|x+(1-\sqrt{x})^{2}-1|}{\sqrt{2}}=\frac{|2x-2\sqrt{x}|}{\sqrt{2}}, $$

体积微元 $dV=\pi \rho ^{2}\sqrt{2}dx=\frac{\pi 4(x^{2}-2x\sqrt{x}+x)}{\sqrt{2}}dx$ ，则

$$ V=\frac{4\pi }{\sqrt{2}}\int (x^{2}-2x\sqrt{x}+x)dx=\frac{\sqrt{2}\pi }{15}. $$

- 答 $(9\sqrt{2}-\frac{32}{3})\pi .$

此时抛物线可写为 $y=\sqrt{8x},x\in [0,\frac{1}{4}]$ ，则弧微分 $ds=\sqrt{1+\frac{2}{x}}dx$ ，旋转面的面积微元 $dA=2\pi yds$ ，旋转面面积为

$$ A=2\pi \int yds=2\pi \int \sqrt{8x}\cdot \sqrt{1+\frac{2}{x}}dx=2\pi \int \sqrt{8x+16}dx=(9\sqrt{2}-\frac{32}{3})\pi . $$

- 答 $\frac{8}{27}(2\sqrt{2}-1)$ .

在第一象限的弧用方程 $y=x^{\frac{3}{2}}$ 表示，它的斜率是 $\frac{3}{2}x^{\frac{1}{2}}$ 。点 $P(x_{0},y_{0})$ 处切线与 $x$ 轴成 $45^{\circ }$ ，有关系 $\frac{3}{2}x^{\frac{1}{2}}=1$ 得 $x_{0}=\frac{4}{9}$ 。因此所求长度为

$$ \int \sqrt{1+\frac{9x}{4}}dx=\frac{8}{27}(1+\frac{9x}{4})^{\frac{3}{2}}|_{0}^{\frac{4}{9}}=\frac{8}{27}(2\sqrt{2}-1). $$

- 答 $\frac{kR^{4}}{r^{2}}$ .

设 $P$ 是距离球心为 $r$ 的一点，把实心球看作许多薄同心球壳体的一个并集。对 $P$ 的引力量是各个壳体的引力之和。所有这些引力都作用在同一个方向，所以可把它们的量值简单相加。

距离球心为 $s$ ，厚度为 $\Delta s$ 的壳体体积近似地等于 $4\pi s^{2}\Delta s$ ，质量近似等于 $4\pi \rho (s)s^{2}\Delta s$ ，所以当 $r>s$ 时该壳体对 $P$ 的引力值近似等于

$$ \frac{4\pi \rho (s)s^{2}\Delta s}{r^{2}}. $$

当 r<s 时引力值为零，因此对 P 的总引力的精确值是

$$ F={\begin{matrix} \int \frac{4\pi \rho (s)s^{2}ds}{r^{2}}, & 若r\le R, \\ \int \frac{4\pi \rho (s)s^{2}ds}{r^{2}}, & 若r>R. \end{matrix} $$

已知当 $r\le R$ 时， $F=kr^{2}$ ，故有

$$ kr^{2}=\int \frac{4\pi \rho (s)s^{2}ds}{r^{2}}, r\le R. $$

要解出 $\rho $ ，两边乘以 $r^{2}$ ，然后关于 $r$ 微分则得 $4kr^{3}=4\pi \rho (r)r^{2}$ ，所以 $\rho (r)=\frac{k}{\pi }r$ 即为所求的 $\rho $ 之表达式。把 $\rho $ 代入（*），就有

$$ F=\frac{4\pi }{r^{2}}\int \frac{ks}{\pi }s^{2}ds=\frac{kR^{4}}{r^{2}}, r>R. $$

- 答 $\frac{4\pi }{3}\cdot \frac{r^{2}R^{2}}{R+r}$ .

设 $\alpha $ 为锥面角，两球面的位置如截痕图(答题32图)所示，球心在 $O_{1}$ 和 $O_{2}$ ，坐标原点在切点 $O$ 。较大圆的方程是

$$ x^{2}+y^{2}+2Rx=0. $$

较小圆的方程是

$$ x^{2}+y^{2}-2rx=0. $$

由答题32图可知

$$ \sin \alpha =\frac{O_{1}P}{O_{1}O_{2}}=\frac{R-r}{R+r}. $$

从而

$$ \cos ^{2}\alpha =\frac{4Rr}{(R+r)^{2}}. $$

![](jj_v2/rId47.jpg)

现计算由面积 $A_{1}A_{2}B_{2}B_{1}$ 绕 $x$ 轴旋转所产生的平截头圆锥体的体积 $V_{1}$ . 因为

答题32图

$$ \begin{aligned} 较大锥体的体积&=\frac{1}{3}\pi (A_{1}B_{1})^{2}\cdot B_{1}T=\frac{1}{3}\pi R^{2}\cos ^{2}\alpha \cdot Rcot\alpha \cos \alpha  \\ &=\frac{16}{3}\pi R^{3}\frac{r^{2}R^{2}}{(R-r)(R+r)^{3}}, \end{aligned} $$

较小锥体的体积 $=\frac{16}{3}\pi r^{3}\frac{r^{2}R^{2}}{(R-r)(R+r)^{3}}.$

故它们的体积差为

$$ V_{1}=\frac{16}{3}\pi \cdot \frac{r^{2}R^{2}}{(R+r)^{3}}\cdot (R^{2}+Rr+r^{2}). $$

设 $V_{2}$ 和 $V_{3}$ 分别是含于平截头圆锥体内的较大球截形和较小球截形的体积，则有

$$ \begin{aligned} V_{2}&=\pi \int (-x^{2}-2Rx)dx \\ &=[-\frac{x^{3}}{3}-Rx^{2}]_{R(\sin \alpha -1)}^{0}=\frac{4\pi R^{3}r^{2}}{3(R+r)^{3}}(3R+r), \end{aligned} $$

这里利用了

$$ R(\sin \alpha -1)=-\frac{2Rr}{R+r}. $$

同样有

$$ V_{3}=\pi \int (-x^{2}+2rx)dx=\pi [-\frac{x^{3}}{3}+rx^{2}]_{0}^{r(\sin \alpha +1)}=\frac{4\pi }{3}\frac{R^{2}r^{3}}{(R+r)^{3}}(R+3r). $$

于是，要求的体积由下式给出

$$ V_{1}-V_{2}-V_{3}=\frac{4\pi }{3}\frac{r^{2}R^{2}}{(R+r)^{3}}(4(R^{2}+Rr+r^{2})-3R^{2}-Rr-3r^{2}-Rr)=\frac{4\pi }{3}\cdot \frac{r^{2}R^{2}}{R+r}. $$

- 答 $\frac{64a^{2}}{3}$ .

选取坐标系,使得抛物线的方程为 $4ay=x^{2}(a>0)$ .

将点 $P(2as,as^{2})$ 连接到点 $Q(2at,at^{2})$ 的弦有方程

$$ y=\frac{1}{2}(t+s)x-ast. $$

( * )

在 $(2at,at^{2})$ 处的切线有斜率 $t$ , 因此, 直线 (*) 为抛物线在 $Q$ 处的法线必须且只须满足

$$ \frac{1}{2}t(t+s)=-1. $$

即

$$ s=-\frac{2}{t}-t. $$

所以 $s$ 和 $t$ 有相反的符号. 取 $s<0$ 和 $t>0$ , 则由弦截出的面积是

$$ \int (\frac{1}{2}(t+s)x-ast-\frac{1}{4a}x^{2})dx=\frac{1}{3}a^{2}(t-s)^{3}. $$

当 $t-s$ 为最小时此面积将为最小，但

$$ t-s=2t+\frac{2}{t}=2(\sqrt{t}-\frac{1}{\sqrt{t}})^{2}+4\ge 4. $$

等号仅当 $\sqrt{t}=1$ 时成立，从而 $t=1$

因此，在抛物线轴右方的一切法线中，经过 $(2a,a)$ 的法线截出最小面积，其值为 $\frac{64a^{2}}{3}$ . 根据对称性，在轴左方的一切法线中，经过 $(-2a,a)$ 的法线截出最小面积。故临界法线具有与轴相交成 $45^{\circ }$ 角的特征。

- 答 $b^{2}=a^{2}+c^{2}$ .

椭圆的参数形式为 $x=acos\theta ,y=bsin\theta $ 。用熟知的关于弧长的公式，椭圆的周长为

$$ \int \sqrt{a^{2}\sin ^{2}\theta +b^{2}\cos ^{2}\theta }d\theta . $$

正弦曲线的一个周期的长度为

$$ \int \sqrt{1+\frac{c^{2}}{a^{2}}\cos ^{2}(\frac{x}{a})}dx=\int \sqrt{a^{2}+c^{2}\cos ^{2}\theta }d\theta . $$

由等式 $a^{2}+c^{2}\cos ^{2}\theta =a^{2}\sin ^{2}\theta +(a^{2}+c^{2})\cos ^{2}\theta $ ，得到两个弧长相等当且仅当 $b^{2}=a^{2}+c^{2}$ .

- 答 $\beta -\alpha .$

假设 s 的起始角和终止角分别是 $\alpha $ 和 $\beta $ ，其中角度是从正半水平轴向逆时针方向测量的。

$$ A=\int \sqrt{1-x^{2}}dx=\int \sqrt{1-\cos ^{2}u}(-\sin u)du=\int \sin ^{2}udu. $$

类似地

$$ B=\int \sqrt{1-y^{2}}dy=\int \cos ^{2}udu. $$

因此

$$ A+B=\int (\sin ^{2}u+\cos ^{2}u)du=\int du=\beta -\alpha . $$

- 答 $\frac{\pi m^{5}}{30\sqrt{1+m^{2}}}.$

(用微元法)在曲线上取一点 $P(x,y)$ , 该点到旋转轴的距离为 $\rho =\frac{|y-mx|}{\sqrt{1+m^{2}}}=\frac{|x^{2}-mx|}{\sqrt{1+m^{2}}}$ . 过该点垂直于旋转轴的截面面积为 $\pi \rho ^{2}$ , 沿旋转轴给截面一个厚度 $dl$ , $dl$ 在 $x$ 轴上的投影为 $dx$ , 则 $dl=\sqrt{1+m^{2}}dx$ . 于是体积微元为 $dV=\pi \rho ^{2}dl=\frac{\pi (x^{2}-mx)^{2}}{\sqrt{1+m^{2}}}dx$ (此处用到了微元的代换). 于是

![](jj_v2/rId50.jpg)

答题36图

$$ V=\frac{\pi }{\sqrt{1+m^{2}}}\int (x^{2}-mx)^{2}dx=\frac{\pi m^{5}}{30\sqrt{1+m^{2}}}. $$

3.3 重积分

- 答 $\frac{1}{6}(e-1)$ .

原式 $=\int dx\int te^{(\frac{t}{x})^{2}}dt=\frac{1}{2}\int (x^{2}e^{(\frac{t}{x})^{2}})|_{0}^{x}dx=\frac{1}{2}\int x^{2}(e-1)dx=\frac{1}{6}(e-1).$

- 答 $f(t)=\frac{1}{\pi }(e^{\pi t^{4}}-1)$ .

分析 不难看出 $f(t)$ 是偶函数, 再根据二重积分的被积函数和积分域的特点, 化为极坐标系来计算, 然后两端求导后, 再解微分方程.

因为 $f(0)=0$ ，且 $f(t)$ 是偶函数，故只需讨论 $t>0$ 的情况.

当 $x=\rho \cos \theta ,y=\rho \sin \theta $ 时，有

$$ f(t)=2\int d\theta \int \rho ^{3}f(\rho )d\rho +t^{4}=4\pi \int \rho ^{3}f(\rho )d\rho +t^{4}. $$

等式两边对 $t$ 求导得

$$ f^{'}(t)=4\pi t^{3}f(t)+4t^{3}. $$

解此一阶线性微分方程，且利用 $f(0)=0$ ，得

$$ f(t)=\frac{1}{\pi }(e^{\pi t^{4}}-1), t\ge 0. $$

而 $f(t)$ 是偶函数，所以在 $(-\infty ,+\infty )$ 内，有 $f(t)=\frac{1}{\pi }(e^{\pi t^{4}}-1)$ .

- 答 $4(sin1)^{4}$ .

因为 $f(x)f(y-x)$ 仅在区域 $D_{1}:x\le y\le x+2,0\le x\le 2$ 内非零，故

$$ \iint f(x)f(y-x)dxdy=\iint f(x)f(y-x)dxdy=\int dx\int \sin xsin(y-x)dy=4(sin1)^{4}. $$

4. 答 $2\pi $

分析 从被积函数 $f(x^{2}+y^{2})$ 及积分域 $x^{2}+y^{2}\le t^{2}$ 看，显然取极坐标变换，变成变上限的定积分后可对上限的变量求导，由条件假设二阶可导，所以 $F^{''}(0)$ 要由定义来计算.

作极坐标变换，令 $x=\rho \cos \theta ,y=\rho \sin \theta .$ 所以

$$ F(t)=\iint f(\rho ^{2})\rho d\rho d\theta =\int d\theta \int f(\rho ^{2})\rho d\rho =2\pi \int f(\rho ^{2})\rho d\rho . $$

因为 $f(x)$ 连续，所以 $F^{'}(t)=2\pi tf(t^{2})$ ，且 $F^{'}(0)=0$ 。于是

$$ \begin{aligned} F^{''}(0)&=\lim_{t\to 0^{+}}\frac{F^{'}(t)-F^{'}(0)}{t-0}(因t\ge 0) \\ &=\lim_{t\to 0^{+}}\frac{2\pi tf(t^{2})}{t}=\lim_{t\to 0^{+}}2\pi f(t^{2}) \\ &=2\pi f(0)=2\pi . \end{aligned} $$

- 分析 由积分中值定理(参见答题 5 图)

$$ \iint \frac{d\sigma }{\sqrt{(x-a)^{2}+(y-b)^{2}}}=\frac{1}{|P_{0}P_{1}|}\pi (R^{2}-K^{2}), $$

再由直观看出 $R+K\ge |P_{0}P_{1}|\ge r-K$ 而知结果.

证 函数 $f(x,y)=\frac{1}{\sqrt{(x-a)^{2}+(y-b)^{2}}}$ 在环域 $D:r^{2}\le x^{2}+y^{2}\le R^{2}$ 内连续，由积分中值定理，存在点 $P_{0}(\xi ,\eta )\in D$ ，使

$$ \begin{aligned} \iint \frac{d\sigma }{\sqrt{(x-a)^{2}+(y-b)^{2}}}&=\frac{1}{\sqrt{(\xi -a)^{2}+(\eta -b)^{2}}}\iint d\sigma  \\ &=\frac{1}{|P_{0}P_{1}|}\pi (R^{2}-r^{2}), \end{aligned} $$

![](jj_v2/rId55.jpg)

答题5图

其中 $|P_{0}P_{1}|$ 为点 $P_{0}(\xi ,\eta ),P_{1}(a,b)$ 之间的距离，且 $r\le |OP_{0}|\le R.$ 由已知

$$ r-K\le |OP_{0}|-K=|OP_{0}|-|OP_{1}|\le |P_{0}P_{1}|\le |OP_{0}|+|OP_{1}|\le R+K, $$

所以 $\frac{1}{R+K}\le \frac{1}{|P_{0}P_{1}|}\le \frac{1}{r-K}$ . 从而

$$ \frac{\pi (R^{2}-r^{2})}{R+K}\le \frac{1}{|P_{0}P_{1}|}\pi (R^{2}-r^{2})\le \frac{\pi (R^{2}-r^{2})}{r-K}, $$

即

$$ \frac{\pi (R^{2}-r^{2})}{R+K}\le \iint \frac{d\sigma }{\sqrt{(x-a)^{2}+(y-b)^{2}}}\le \frac{\pi (R^{2}-r^{2})}{r-K}. $$

- 答 $\frac{2\pi }{\sqrt{3}}$ .

方法1 可求出椭圆的两个半轴长分别为 $\sqrt{2}$ 和 $\sqrt{\frac{2}{3}}$ ，面积为 $\frac{2\pi }{\sqrt{3}}$ .

方法2 用二次型的理论方程可化为 $(x+\frac{y}{2})^{2}+(\frac{\sqrt{3}y}{2})^{2}=1.$ 令 $u=x+\frac{y}{2},v=\frac{\sqrt{3}y}{2}$ ，则雅可比行列式为 $J=\frac{\partial (u,v)}{\partial (x,y)}=\frac{\sqrt{3}}{2}$ ，则 $\frac{\partial (x,y)}{\partial (u,v)}=\frac{1}{J}=\frac{2}{\sqrt{3}}.$

于是 $|D|=\iint dxdy=\iint \frac{2}{\sqrt{3}}dudv=\frac{2\pi }{\sqrt{3}}.$ 7. 答 $\frac{1}{6}$ .

如答题 7 图, 利用对称奇偶性简化重积分计算.

![](jj_v2/rId58.jpg)

$I=4\iint xydxdy(D_{1}$ 为 $D$ 的第一象限部分） $=4\int xdx\int ydy=\frac{1}{6}.$

答题7图

8. 答 $2\pi (b-a)$ .

积分域是圆 $D:(x+1)^{2}+(y-1)^{2}\le 2$ ，其面积是 $2\pi $ ，形心 $(\hat{x},\hat{y})=(-1,1)$ 。由形心公式得 $\hat{x}=\frac{D}{2\pi }$ ，故 $\iint xd\sigma =-2\pi $ 。同样， $\iint yd\sigma =2\pi $ 。故 $I=\iint (ax+by)dxdy=2\pi (b-a)$ 。

注 用积分可求形心,若形心已知了,反过来可用来计算积分.

- 答 (1) $\ln \frac{b+1}{a+1}$ ; (2) $ln2$ .

$$ I=\int \frac{x^{b}-x^{a}}{\ln x}dx=\int (\frac{x^{t}}{\ln x}|_{t=a}^{t=b})dx=\int dx\int x^{t}dt, $$

交换积分次序得

$$ I=\int dt\int x^{t}dx=\int (\frac{x^{t+1}}{t+1}|_{x=0}^{x=1})dt=\int \frac{dt}{t+1}=\ln \frac{b+1}{a+1}. $$

- 由(1)题中的结论 $I=\int \frac{x^{3}-x}{\ln x}dx=ln2$ .

- 答 $\frac{4\pi R^{3}}{3r_{0}}$ .

分析 将求物体质量转化为求三重积分问题,再用球坐标表示 $|PP_{0}|$ ,并计算积分值. 以球心为原点建立空间直角坐标系,使点 $P_{0}$ 位于z轴的 $P_{0}(0,0,r_{0})$ 处,利用球面坐标及余弦定理，球体内任一点 $P(r,\varphi ,\theta )$ 到 $P_{0}$ 的距离等于 $|PP_{0}|=\sqrt{r^{2}+r_{0}^{2}-2rr_{0}\cos \varphi }$ ，则该物体的质量

$$ \begin{array}{l} m=\iiint \frac{1}{|PP_{0}|}dv=\int d\theta \int r^{2}dr\int \frac{\sin \varphi d\varphi }{\sqrt{r^{2}+r_{0}^{2}-2rr_{0}\cos \varphi }} \\ =\frac{2\pi }{r_{0}}\int r\sqrt{r^{2}+r_{0}^{2}-2rr_{0}\cos \varphi }|_{0}^{\pi }dr=\frac{4\pi }{r_{0}}\int r^{2}dr=\frac{4\pi R^{3}}{3r_{0}}. \end{array} $$

- 答 $\frac{\pi }{3}$ .

$$ \begin{aligned} F(t)&=\int dz\int d\theta \int (z^{2}+f(\rho ^{2}))\rho d\rho =\pi (\frac{1}{3}t^{2}+2\int \rho f(\rho ^{2})d\rho ). \\ \lim_{t\to 0^{+}}\frac{F(t)}{t^{2}}&=\pi [\frac{1}{3}+\lim_{t\to 0^{+}}\frac{2\int \rho f(\rho ^{2})d\rho }{t^{2}}]=\pi (\frac{1}{3}+\lim_{t\to 0^{+}}\frac{2tf(t^{2})}{2t}) \\ &=\pi (\frac{1}{3}+f(0))=\frac{\pi }{3}. \end{aligned} $$

- 分析 设 $f(x,y,z)=x+2y-2z+5$ ，讨论 $f(x,y,z)$ 在区域 $\Omega $ 上的最值即可.

证 设 $f(x,y,z)=x+2y-2z+5$ 。由于 $f_{x}^{'}=1\ne 0,f_{y}^{'}=2\ne 0,f_{z}^{'}=-2\ne 0$ ，所以函数 $f(x)$ 在区域 $\Omega $ 的内部无驻点，必在边界上取得最值。故令

$$ F(x,y,z,\lambda )=x+2y-2z+5+\lambda (x^{2}+y^{2}+z^{2}-1). $$

由

$$ {\begin{array}{l} F_{x}^{'}=1+2\lambda x=0, \\ F_{y}^{'}=2+2\lambda y=0, \\ F_{z}^{'}=-2+2\lambda z=0, \\ x^{2}+y^{2}+z^{2}=1. \end{array} $$

得出 $F$ 的驻点为 $P_{1}=(\frac{1}{3},\frac{2}{3},-\frac{2}{3}),P_{2}=(-\frac{1}{3},-\frac{2}{3},\frac{2}{3})$ 而 $f(P_{1})=8,f(P_{2})=2$ ，所以函数 $f(x,y,z)$ 在闭区域 $\Omega $ 的最大值为8，最小值为2，由于 $f(x,y,z)$ 与 $\sqrt[3]{f(x,y,z)}$ 有相同的极值点，所以函数 $\sqrt[3]{f(x,y,z)}$ 的最大值为2，最小值为 $\sqrt[3]{2}$ ，所以有

$$ \frac{4\sqrt[3]{2}\pi }{3}=\iiint \sqrt[3]{2}dv\le \iiint \sqrt[3]{x+2y-2z+5}dv\le \iiint 2dv=\frac{8\pi }{3}. $$

- 证 令 $u=\frac{a}{k}x+\frac{b}{k}y+\frac{c}{k}z$ ，则向量 $(\frac{a}{k},\frac{b}{k},\frac{c}{k})=(a_{11},a_{12},a_{13})$ 是向量 $(a,b,c)$ 方向的单位化向量。对 $Oxyz$ 坐标系做旋转变换，使得新的坐标轴 $Ou$ 与 $(a,b,c)$ 同向。设旋转变换公式

$$ {\begin{array}{l} u=a_{11}x+a_{12}y+a_{13}z, \\ v=a_{21}x+a_{22}y+a_{23}z, \\ w=a_{31}x+a_{32}y+a_{33}z, \end{array} $$

其系数行列式恰是变换的雅可比行列式 $J$ ，此时 $\Omega $ 变为 $\Omega ^{'}$ : $u^{2}+v^{2}+w^{2}\le 1$ . 因旋转变换保持立体的体积不变，根据变换的雅可比行列式的几何意义，可知 $|J|=1$ .（这与旋转变换的系数行列式的值也是 1 相吻合）. 于是

$$ I=\iiint f(ku)dudvdw=\pi \int f(ku)du\iint dvdw=\pi \int (1-u^{2})f(ku)du. $$

3.4 曲线与曲面积分

1. 答 4l.

本题既可按求对弧长的曲线积分的方法去做(有一定的工作量)，更可通过对被积函数的分析而直接得到结果：由对称性，第一项 $xy$ 取积分为0．而 $x^{2}+4y^{2}=4(\frac{x^{2}}{4}+y^{2})=4$ ，故

$$ \oint (xy+x^{2}+4y^{2})ds=4\oint ds=4l. $$

- 答 $\frac{e}{2}-e^{-1}$ .

令 $\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}$ 得 $e^{x}+f(x)=-f^{'}(x)$ . 再由初始条件 $f(0)=\frac{1}{2}$ 得 $f(x)=-\frac{1}{2}e^{x}+e^{-x}$ .

所以

$$ \begin{aligned} I&=\int (e^{x}+f(x))ydx-f(x)dy \\ &=\int (\frac{1}{2}e^{x}+e^{-x})ydx+(\frac{1}{2}e^{x}-e^{-x})dy \\ &=\int (\frac{1}{2}e^{1}-e^{-1})dy=\frac{e}{2}-e^{-1}. \end{aligned} $$

- 答 -1.

补 $L_{1}$ ：线段 $B$ 到 $A:y=1-x,x$ 从0到1，则由格林公式得

$$ \begin{aligned} &\oint (y^{2}+\sin ^{2}(x+y))dx+(x^{2}-\cos ^{2}(x+y))dy=\iint 2(x-y)dxdy \\ &=\int dx\int 2(x-y)dy \\ &=\int (2x(\sqrt{1-x^{2}}-1+x)-(1-x^{2})+(1-x)^{2})dx \\ &=0(其中D为L,L_{1}所围区域), \end{aligned} $$

所以

$$ \begin{aligned} 原式&=-\oint (y^{2}+\sin ^{2}(x+y))dx+(x^{2}-\cos ^{2}(x+y))dy \\ &=-\int ((1-x)^{2}+\sin ^{2}1-x^{2}+\cos ^{2}1)dx=-1. \end{aligned} $$

- 答 $\pi +2e^{4}-2.$

补线段 $L_{1}$ ：从 $O(0,0)$ 到 $B(2,0)$ ；线段 $L_{2}$ ：从 $B(2,0)$ 到 $A(2,2)$ ，则有

$$ \int (xe^{2y}+y)dx+(x^{2}e^{2y}-y)dy=\int xdx+\int (4e^{2y}-y)dy=2e^{4}-2. $$

设 $D$ 为 $L,L_{1},L_{2}$ 所围区域. 由格林公式

$$ \oint (xe^{2y}+y)dx+(x^{2}e^{2y}-y)dy=\iint 1dxdy=\pi . $$

所以

$$ \int (xe^{2y}+y)dx+(x^{2}e^{2y}-y)dy=\pi +\int (xe^{2y}+y)dx+(x^{2}e^{2y}-y)dy=\pi +2e^{4}-2. $$

- 答 $-\frac{3\pi }{2}$ .

当 $(x,y)\ne (0,0)$ 时， $\frac{\partial P}{\partial y}=\frac{y^{2}-x^{2}-2xy}{(x^{2}+y^{2})^{2}}=\frac{\partial Q}{\partial x}$ .

补线段 $L_{1}$ ：从 $B(1,-1)$ 到 $A(-1,-1)$ ；逆时针的小圆周 $L_{2}:x^{2}+y^{2}=a^{2},a>0$ 适当小，使 $L_{2}$ 在 $L,L_{1}$ 所围区域内.则由格林公式

$$ \begin{aligned} &I=\int \frac{(x-y)dx+(x+y)dy}{x^{2}+y^{2}} \\ &=-\int \frac{(x-y)dx+(x+y)dy}{x^{2}+y^{2}}-\int \frac{(x-y)dx+(x+y)dy}{x^{2}+y^{2}} \\ &=I_{1}+I_{2}, \\ &I_{1}=\int \frac{(x+1)dx}{x^{2}+1}=\frac{\pi }{2}, \\ &I_{2}=-\int \frac{(x-y)dx+(x+y)dy}{a^{2}}=-\iint \frac{1}{a^{2}}[1-(-1)]dxdy=-2\pi . \end{aligned} $$

所以， $I=I_{1}+I_{2}=-\frac{3\pi }{2}.$

- 答 $f(\frac{y}{x})=(\frac{y}{x})^{3}-(\frac{y}{x})^{2}+1.$

$$ P(x,y)=\frac{y^{2}}{x}+xf(\frac{y}{x}), Q(x,y)=y-xf^{'}(\frac{y}{x}), $$

问题化为确定 $f$ ，使 $\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}$ 即 $f$ 要满足

$$ {\begin{array}{l} \frac{2y}{x}+f^{'}(\frac{y}{x})=-f^{'}(\frac{y}{x})+\frac{y}{x}f^{''}(\frac{y}{x}), \\ f(1)=f^{'}(1)=1. \end{array} $$

令 $u=\frac{y}{x},z=f^{'}(u)$ ，则得

$$ {\begin{array}{l} \frac{dz}{du}-\frac{2z}{u}=2, \\ z(1)=1. \end{array} $$

解此一阶线性方程得 $z=3u^{2}-2u$ ，即 $f^{'}(u)=3u^{2}-2u$ ，利用初始条件 $f(1)=1$ ，解得 $f(u)=u^{3}-u^{2}+1$ ，所以

$$ f(\frac{y}{x})=(\frac{y}{x})^{3}-(\frac{y}{x})^{2}+1. $$

- 答 -4.

分析 先考虑此曲线积分是否与路径无关,然后将曲线积分化为定积分,积分时注意采用适当的变量代换.

设 $P=\frac{1+y^{2}f(xy)}{y},Q=\frac{x}{y^{2}}(y^{2}f(xy)-1)$ . 因为

$$ \frac{\partial P}{\partial y}=\frac{(2yf(xy)+y^{2}xf^{'}(xy))y-(1+y^{2}f(xy))}{y^{2}}=xyf^{'}(xy)+f(xy)-\frac{1}{y^{2}}, $$

$$ \frac{\partial Q}{\partial x}=\frac{1}{y^{2}}(y^{2}f(xy)-1)+\frac{x}{y^{2}}(y^{2}f^{'}(xy)y)=xyf^{'}(xy)+f(xy)-\frac{1}{y^{2}}, $$

故 $\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}$ . 所以积分与路径无关. 于是

$$ 原式=\int \frac{3}{2}(1+\frac{4}{9}f(\frac{2}{3}x))dx+\int \frac{1}{y^{2}}(y^{2}f(y)-1)dy. $$

再令 $u=\frac{2}{3}x$ ，则上式化为

$$ -3+\int f(u)du+\int f(y)dy-1=-4+\int f(u)du-\int f(y)dy=-4. $$

- 答 $f(x,y)=\sin y+2x-\sin x^{2}-2x^{2}\cos x^{2}$ .

由 $f_{y}^{'}(x,y)=\cos y$ ，得 $f(x,y)=\sin y+C(x)$ .从而

$$ \int (\sin y+C(x))dx+xcosydy=t^{2}, $$

即

$$ \int C(x)dx+\int tcosydy=t^{2}, \int C(x)dx+tsint^{2}=t^{2}. $$

两边求导得

$$ C(t)=2t-\sin t^{2}-2t^{2}\cos t^{2}, $$

于是

$$ f(x,y)=\sin y+2x-\sin x^{2}-2x^{2}\cos x^{2}. $$

- 答 $6\pi $ .

设 $C:{\begin{array}{l} (x-1)^{2}+(y-1)^{2}=1, \\ z=0, \end{array}$ 则 $C$ 的参数式为 ${\begin{array}{l} x=\cos \theta +1, \\ y=\sin \theta +1, \\ z=0. \end{array}$

$$ A=\int (x^{2}+y^{2})ds=\int (3+2\sin \theta +2\cos \theta )\sqrt{\sin ^{2}\theta +\cos ^{2}\theta }d\theta =6\pi . $$

- 答 $-2\pi $ .

设 $\Sigma $ 为 $C$ 所围成的平面 $x-y+z=2$ 的上侧. 则由Stokes公式

$$ \begin{matrix} I=\oint (z-y)dx+(x-z)dy+(x-y)dz \\ =-\iint |\begin{matrix} dydz & dzdx & dxdy \\ \frac{\partial }{\partial x} & \frac{\partial }{\partial y} & \frac{\partial }{\partial z} \\ z-y & x-z & x-y \end{matrix}| \\ =-\iint (-1-(-1))dydz+(1-1)dzdx+(1-(-1))dxdy \\ =-\iint 2dxdy=-2\pi . \end{matrix} $$

- 答 $-\frac{\pi }{2}a^{3}$ .

注意到在 $\Sigma $ 上， $x^{2}+y^{2}+z^{2}=a^{2}$ . 故

$$ I=\iint \frac{axdydz+(z+a)^{2}dxdy}{(x^{2}+y^{2}+z^{2})^{\frac{1}{2}}}=\iint \frac{1}{a}(axdydz+(z+a)^{2}dxdy). $$

补 $\Sigma _{1}$ 为 $xOy$ 平面上的圆 $x^{2}+y^{2}\le a^{2}$ ，取下侧．则由格林公式，有

$$ \begin{aligned} \iint xdydz+\frac{(z+a)^{2}}{a}dxdy&=-\iiint (1+0+\frac{2(z+a)}{a})dv=-2\pi a^{3}-\iiint \frac{2}{a}zdv \\ &=-2\pi a^{3}-\iint dxdy\int \frac{2z}{a}dz \\ &=-2\pi a^{3}+\iint \frac{1}{a}(a^{2}-x^{2}-y^{2})dxdy \\ &=-2\pi a^{3}+\pi a^{3}-\frac{\pi }{2}a^{3}=-\frac{3}{2}\pi a^{3}, \end{aligned} $$

其中 $\Omega $ 为 $\Sigma ,\Sigma _{1}$ 所围立体， $D:x^{2}+y^{2}\le a^{2}$ 为平面区域。于是

$$ \begin{aligned} I&=-\frac{3}{2}\pi a^{3}-\iint (xdydz+\frac{(z+a)^{2}}{a}dxdy)=-\frac{3}{2}\pi a^{3}-\iint adxdy \\ &=-\frac{3}{2}\pi a^{3}+\pi a^{3}=-\frac{\pi }{2}a^{3}. \end{aligned} $$

- 答 $\frac{4}{3}\pi a^{4}$ .

设 $\Sigma $ 表示上半球面 $z=\sqrt{a^{2}-x^{2}-y^{2}}$ ，则由对称性得

$$ 原式 =2\iint x^{2}dS $$

$$ \begin{array}{l} =2\iint x^{2}\sqrt{1+\frac{x^{2}}{a^{2}-x^{2}-y^{2}}+\frac{y^{2}}{a^{2}-x^{2}-y^{2}}}dxdy \\ =2\iint x^{2}\cdot \frac{a}{\sqrt{a^{2}-x^{2}-y^{2}}}dxdy \\ =2\int d\theta \int a^{2}\rho ^{2}\cos ^{2}\theta \cdot \frac{1}{\sqrt{1-\rho ^{2}}}a^{2}\rho d\rho  \\ =a^{4}\int \cos ^{2}\theta d\theta \int \frac{\rho ^{2}}{\sqrt{1-\rho ^{2}}}d\rho ^{2} \\ =a^{4}[\frac{1}{2}\theta +\frac{1}{2}\sin \theta \cos \theta ]_{0}^{2\pi }\cdot \{[\frac{2}{3}(1-\rho ^{2})^{\frac{3}{2}}]_{0}^{1}+[-2(1-\rho ^{2})^{\frac{1}{2}}]_{0}^{1}\} \\ =a^{4}\pi (-\frac{2}{3}+2)=\frac{4}{3}\pi a^{4}. \end{array} $$

- 答 $-8\pi $ .

补 $\Sigma _{1}$ 为 $x+z=2$ 被 $x^{2}+y^{2}=4$ 所截部分的上侧. 则

于是

$$ \begin{array}{l} ∯ -ydxdz+(z+1)dxdy=\iiint (0-1+1)dv=0. \\ I=-\iint -ydxdz+(z+1)dxdy=0-\iint (2-x)dxdy \\ =\int d\theta \int \rho \cos \theta \cdot \rho d\rho -\iint 2dxdy=-8\pi . \end{array} $$

- 答 $\frac{\pi ^{2}R}{2}$ .

设 $\Sigma _{1},\Sigma _{2},\Sigma _{3}$ 分别表示 $\Sigma $ 的上、下及侧面部分曲面.易知

$$ \iint \frac{xdydz+z^{2}dxdy}{x^{2}+y^{2}+z^{2}}=\iint \frac{R^{2}dxdy}{x^{2}+y^{2}+R^{2}}=0, $$

所以

$$ \begin{aligned} \iint \frac{xdydz+z^{2}dxdy}{x^{2}+y^{2}+z^{2}}&=\iint \frac{xdydz+z^{2}dxdy}{x^{2}+y^{2}+z^{2}}=\iint \frac{\sqrt{R^{2}-y^{2}}dydz}{R^{2}+z^{2}} \\ &=2\iint \frac{\sqrt{R^{2}-y^{2}}dydz}{R^{2}+z^{2}}=2(\int \sqrt{R^{2}-y^{2}}dy)(\int \frac{1}{R^{2}+z^{2}}dz) \\ &=2[\frac{1}{2}(y\sqrt{R^{2}-y^{2}}+R^{2}\arcsin \frac{y}{R})]_{-R}^{R}\cdot [\frac{1}{R}\arctan \frac{z}{R}]_{-R}^{R} \\ &=\frac{\pi ^{2}R}{2}, \end{aligned} $$

其中 $D=\{(x,y)|-R\le x\le R,-R\le y\le R\}$

- 答 $34\pi $ .

令 $\Sigma _{1}$ 为圆 ${\begin{array}{l} x^{2}+z^{2}\le 2, \\ y=3 \end{array}$ 的右侧. 则由格林公式有

$$ \begin{aligned} \iint (8y+1)xdydz+2(1-y^{2})dxdz-4yzdxdy&=\iiint (8y+1-4y-4y)dv \\ &=\iiint dv=V(\Omega )=2\pi . \end{aligned} $$

所以

$$ \begin{aligned} &I=\iint (8y+1)xdydz+2(1-y^{2})dxdz-4yzdxdy \\ &=2\pi -\iint (8y+1)xdydz+2(1-y^{2})dxdz-4yzdxdy \\ &=2\pi -\iint 2(1-3^{2})dzdx=34\pi , \end{aligned} $$

其中 $V(\Omega )$ 表示 $\Sigma ,\Sigma _{1}$ 所围立体 $\Omega $ 的体积 $(V(\Omega )=\int \pi z^{2}dy=\pi \int (y-1)dy=2\pi )$ .

- 答 $4\pi $

由两类曲面积分的关系得

$$ 原式=\iint \frac{xdx+ydy+zdz}{(x^{2}+y^{2}+z^{2})^{\frac{3}{2}}}=\frac{1}{a^{3}}\iiint 3dV=\frac{3}{a^{3}}\cdot \frac{4\pi }{3}a^{3}=4\pi , $$

其中 $\Omega $ 是由曲面 $\Sigma $ 包围的球体区域.

- 答 $\frac{128}{3}\pi .$

方法1

$$ \begin{aligned} &式=\iint \frac{x^{2}+y^{2}}{\sqrt{4-x^{2}-y^{2}}}dxdy=4\int d\theta \int \frac{\rho ^{3}d\rho }{\sqrt{4-\rho ^{2}}} \\ & =64\pi \int \sin ^{3}\theta d\theta =64\pi \cdot \frac{2}{3}\cdot 1=\frac{128}{3}\pi . \end{aligned} $$

方法2 原式 $=\frac{1}{3}\iint (x^{2}+y^{2}+y^{2}+z^{2}+z^{2}+x^{2})dS$ $=\frac{2}{3}\iint (x^{2}+y^{2}+z^{2})dS=\frac{8}{3}\iint dS=\frac{128}{3}\pi .$

- 答 $\frac{64\sqrt{2}a^{4}}{15}$ （提示：利用对称性 $I=\iint xzdS$ ）

$$ I=\iint xydS+\iint yzdS+\iint xzdS. $$

因 $\Sigma $ 关于 $xOz$ 平面对称，被积函数关于 $y$ 是奇函数，则前两个积分为零.

将 $\Sigma $ 投影到 $xOy$ 平面上， $dS=\sqrt{1+(\frac{\partial z}{\partial x})^{2}+(\frac{\partial z}{\partial y})^{2}}=\sqrt{2}dxdy.$ 故

$$ \begin{array}{l} I=\iint xzdS=\iint \sqrt{2}x\sqrt{x^{2}+y^{2}}dxdy=\sqrt{2}\int \cos \theta d\theta \int \rho ^{3}d\rho  \\ =2\sqrt{2}\int \cos \theta d\theta \int \rho ^{3}d\rho =8\sqrt{2}a^{4}\int \cos ^{5}\theta d\theta =8\sqrt{2}a^{4}\cdot \frac{4}{5}\cdot \frac{2}{3}\cdot 1=\frac{64\sqrt{2}a^{4}}{15}. \end{array} $$

其中用到了递推公式 $I_{n}=\int \cos ^{n}xdx=\int \sin ^{n}xdx=\frac{n-1}{n}I_{n-2}$ （见本章内容要点）.

- 答 $2\pi \arctan \frac{H}{R}$ .

$I=\iint \frac{dS}{r^{2}}=\iint \frac{dS}{x^{2}+y^{2}+z^{2}}=\iint \frac{dS}{R^{2}+z^{2}}$ . 将 $\Sigma $ 投影到 $xOz$ 平面上, 投影区域为 $D:[-R,R]\times [0,H]$ , 注意这是个重叠投影. 此时 $\Sigma :y=\pm \sqrt{R^{2}-x^{2}}$ .

$$ dS=\sqrt{1+(\frac{\partial y}{\partial x})^{2}+(\frac{\partial y}{\partial z})^{2}}dxdz=\sqrt{1+(\frac{\pm x}{\sqrt{R^{2}-x^{2}}})^{2}+0^{2}}dxdz=\frac{R}{\sqrt{R^{2}-x^{2}}}dxdz, $$

$$ I=2\iint \frac{dxdz}{R^{2}+z^{2}}=2\int \frac{R}{\sqrt{R^{2}-x^{2}}}dx\int \frac{dz}{R^{2}+z^{2}}=2\pi \arctan \frac{H}{R}. $$

- 答 $2\pi a^{2}(e^{2a}-1)$ .

分析 利用高斯公式.

作平面 $x=e^{a}$ ，与曲面 $\Sigma $ 围成闭区域 $\Omega $ （答题20图）：由高斯公式可得

$$ I+\iint 2(1-e^{2a})dydz=\iiint 0dV, $$

![](jj_v2/rId64.jpg)

答题20图

故原积分

$$ I=-\iint 2(1-e^{2a})dydz=2\pi a^{2}(e^{2a}-1). $$

- 答 $\pi $ .

分析 先求原点到平面 $\pi $ 的距离，而后利用求关于面积的曲面积分公式即可.

设切平面上的点为 $(X,Y,Z)$ ，则 $\pi $ 的方程为

$$ \frac{xX}{2}+\frac{yY}{2}+zZ=1. $$

从而

$$ \rho (x,y,z)=\frac{1}{\sqrt{(\frac{x}{2})^{2}+(\frac{y}{2})^{2}+z^{2}}}. $$

由 $S$ 的方程 $z=\sqrt{1-\frac{x^{2}}{2}-\frac{y^{2}}{2}}$ ，得

$$ \rho (x,y,z)=\frac{2}{\sqrt{4-x^{2}-y^{2}}}, $$

以及

$$ \frac{\partial z}{\partial x}=-\frac{x}{2\sqrt{1-\frac{x^{2}}{2}-\frac{y^{2}}{2}}}, \frac{\partial z}{\partial y}=-\frac{y}{2\sqrt{1-\frac{x^{2}}{2}-\frac{y^{2}}{2}}}, $$

故

$$ dS=\sqrt{1+(\frac{\partial z}{\partial x})^{2}+(\frac{\partial z}{\partial y})^{2}}dxdy=\frac{\sqrt{4-x^{2}-y^{2}}}{2\sqrt{1-\frac{x^{2}}{2}-\frac{y^{2}}{2}}}dxdy. $$

所以 $I=\iint (1-\frac{x^{2}}{2}-\frac{y^{2}}{2})dxdy=\int d\theta \int (1-\frac{\rho ^{2}}{2})\rho d\rho =2\pi (\frac{\rho ^{2}}{2}-\frac{\rho ^{4}}{8})|_{0}^{\sqrt{2}}=\pi .$

- 答 $\pi $ .

分析 利用高斯公式易得

设 $\Omega $ 是 $\Sigma $ 所围的区域，它在 $xOz$ 面上的投影为 $x^{2}+z^{2}\le 1$ ，由高斯公式

$$ \begin{array}{l} I=\iiint [\frac{\partial }{\partial x}(\frac{1}{y}f(\frac{x}{y}))+\frac{\partial }{\partial y}(\frac{1}{x}f(\frac{x}{y}))+\frac{\partial }{\partial z}(z)]dxdydz \\ =\iiint (\frac{1}{y^{2}}f^{'}(\frac{x}{y})-\frac{1}{y^{2}}f^{'}(\frac{x}{y})+1)dxdydz=\iiint dxdydz. \end{array} $$

用柱坐标可以算得

$$ I=\int d\theta \int \rho d\rho \int dy=\pi . $$

- 答 $2.19\times 10^{8}$ .

分析 将地球近似视为球体,通信卫星覆盖地球的面积即为球面上被一圆锥所限部分.

![](jj_v2/rId67.jpg)

如答题23图示，卫星覆盖地球的面积为 $S=\iint dS,\Sigma $ 为上半球面上被圆锥角 $\beta $ 所限部分， $D:x^{2}+y^{2}\le R^{2}\sin ^{2}\beta $ ，则

答题23图

$$ \begin{aligned} S&=\iint \sqrt{1+(z_{x}^{'})^{2}+(z_{y}^{'})^{2}}dxdy=\iint \frac{R}{\sqrt{R^{2}-x^{2}-y^{2}}}dxdy \\ &=\int d\theta \int \frac{R}{\sqrt{R^{2}-\rho ^{2}}}\rho d\rho =2\pi R^{2}(1-\cos \beta ) \\ &=\frac{2\pi R^{2}h}{R+h}=2.19\times 10^{8}. \end{aligned} $$

- 答 $\frac{4\pi }{3}abc(\frac{1}{a^{2}}+\frac{1}{b^{2}}+\frac{1}{c^{2}})$ .

切平面的方程为 $\frac{x}{a^{2}}X+\frac{y}{b^{2}}Y+\frac{z}{c^{2}}Z-1=0$ ，故 $\lambda =\frac{1}{\sqrt{\frac{x^{2}}{a^{4}}+\frac{y^{2}}{b^{4}}+\frac{z^{2}}{c^{4}}}}$ .

设 $\Sigma _{1}$ 为 $\Sigma $ 中 $z\ge 0$ 的部分， $D_{xy}$ 为 $\Sigma _{1}$ 在 $xOy$ 面上的投影，则

$$ \iint \frac{1}{\lambda }dS=2\iint \sqrt{\frac{x^{2}}{a^{4}}+\frac{y^{2}}{b^{4}}+\frac{z^{2}}{c^{4}}}dS=2c\iint \frac{\frac{x^{2}}{a^{4}}+\frac{y^{2}}{b^{4}}+\frac{1}{c^{2}}(1-\frac{x^{2}}{a^{2}}-\frac{y^{2}}{b^{2}})}{\sqrt{1-\frac{x^{2}}{a^{2}}-\frac{y^{2}}{b^{2}}}}dxdy. $$

而

$$ \iint \frac{\frac{x^{2}}{a^{4}}dxdy}{\sqrt{1-\frac{x^{2}}{a^{2}}-\frac{y^{2}}{b^{2}}}}=\frac{ab}{a^{2}}\int \cos ^{2}\theta d\theta \int \frac{\rho ^{3}}{\sqrt{1-\rho ^{2}}}d\rho =\frac{2b\pi }{3a}; $$

$$ \iint \frac{\frac{y^{2}}{b^{4}}dxdy}{\sqrt{1-\frac{x^{2}}{a^{2}}-\frac{y^{2}}{b^{2}}}}=\frac{ab}{b^{2}}\int \sin ^{2}\theta d\theta \int \frac{\rho ^{3}}{\sqrt{1-\rho ^{2}}}d\rho =\frac{2a\pi }{3b}; $$

$$ \iint \frac{\frac{1}{c^{2}}(1-\frac{x^{2}}{a^{2}}-\frac{y^{2}}{b^{2}})dxdy}{\sqrt{1-\frac{x^{2}}{a^{2}}-\frac{y^{2}}{b^{2}}}}=\frac{1}{c^{2}}\int d\theta \int \rho \sqrt{1-\rho ^{2}}d\rho =\frac{2ab\pi }{3c^{2}}. $$

所以

$$ \iint \frac{1}{\lambda }dS=2c(\frac{2b\pi }{3a}+\frac{2a\pi }{3b}+\frac{2ab\pi }{3c^{2}})=\frac{4\pi }{3}abc(\frac{1}{a^{2}}+\frac{1}{b^{2}}+\frac{1}{c^{2}}). $$

- 答 $\frac{25}{3}\pi $ .

设 $\Sigma _{0}:y=1$ ，左侧， $D:(x-1)^{2}+\frac{z^{2}}{4}\le 1$ ，则原式 $=\iint -\iint $ 。又

$$ \begin{aligned} &\oint =-\iint dzdx=-2\pi , \\ &\oint =2\iiint (x+y+z)dv=2\iiint (x+y)dv \\ & =2\int d\theta \int d\varphi \int 2(rcos\theta \sin \varphi +rsin\theta \sin \varphi +2)r^{2}\sin \varphi dr \\ & =4\int d\theta \int (\frac{1}{4}\cos \theta \sin ^{2}\varphi +\frac{1}{4}\sin \theta \sin ^{2}\varphi +\frac{2}{3}\sin \varphi )d\varphi =\frac{19}{3}\pi , \end{aligned} $$

所以 原式 $=\frac{19}{3}\pi +2\pi =\frac{25}{3}\pi .$

3.5 综合题

  - 答 $\frac{\sqrt{2}}{4}\arctan \frac{x^{2}-1}{\sqrt{2}x}-\frac{\sqrt{2}}{8}ln|\frac{x^{2}-\sqrt{2}x+1}{x^{2}+\sqrt{2}x+1}|+C.$

$$ \begin{aligned} 原式&=\frac{1}{2}\int \frac{1+x^{2}-x^{2}+1}{1+x^{4}}dx=\frac{1}{2}\int \frac{1+x^{2}}{1+x^{4}}dx-\frac{1}{2}\int \frac{x^{2}-1}{1+x^{4}}dx \\ &=\frac{1}{2}\int \frac{1+\frac{1}{x^{2}}}{x^{2}+\frac{1}{x^{2}}}dx-\frac{1}{2}\int \frac{1-\frac{1}{x^{2}}}{x^{2}+\frac{1}{x^{2}}}dx \\ &=\frac{1}{2}\int \frac{d(x-\frac{1}{x})}{(x-\frac{1}{x})^{2}+2}-\frac{1}{2}\int \frac{d(x+\frac{1}{x})}{(x+\frac{1}{x})^{2}-2} \\ &=\frac{\sqrt{2}}{4}\arctan \frac{x^{2}-1}{\sqrt{2}x}-\frac{\sqrt{2}}{8}ln|\frac{x^{2}-\sqrt{2}x+1}{x^{2}+\sqrt{2}x+1}|+C. \end{aligned} $$

评注 本题采用了拆项凑微分的方法。当然本题也可用部分分式法求解，但较繁。

- 答 $-\frac{1}{5x^{5}}+\frac{1}{4x^{4}}-\frac{1}{3x^{3}}+\frac{1}{2x^{2}}-\frac{1}{x}+ln|1+\frac{1}{x}|+C.$

$$ \begin{aligned} 原式&=\int \frac{(1+x)-xdx}{x^{6}(x+1)}=\int \frac{dx}{x^{6}}-\int \frac{dx}{x^{5}(x+1)} \\ &=-\frac{1}{5x^{5}}-\int \frac{(1+x)-xdx}{x^{5}(x+1)}=-\frac{1}{5x^{5}}+\frac{1}{4x^{4}}+\int \frac{dx}{x^{4}(x+1)} \\ &=-\frac{1}{5x^{5}}+\frac{1}{4x^{4}}-\frac{1}{3x^{3}}+\frac{1}{2x^{2}}-\frac{1}{x}+ln|1+\frac{1}{x}|+C. \end{aligned} $$

评注 本题反复加项减项拆项使分母降幂凑微分从而得结果.

- 答 $\frac{1}{4}cos2x-\frac{1}{4x}sin2x+C.$

$$ =\frac{1}{2}\int xd(f(2x))=\frac{1}{2}xf(2x)-\frac{1}{2}\int f(2x)dx=\frac{1}{2}xf(2x)-\frac{1}{4}\int f(2x)d(2x) $$

因为 $\frac{\sin x}{x}$ 为 $f(x)$ 的原函数，所以 $f(x)=(\frac{\sin x}{x})^{'}=\frac{xcosx-\sin x}{x^{2}}$ . 于是 $f(2x)=\frac{2xcos2x-sin2x}{4x^{2}}$ ，故

$$ \int xf^{'}(2x)dx=\frac{2xcos2x-sin2x}{8x}-\frac{sin2x}{8x}+C=\frac{1}{4}cos2x-\frac{1}{4x}sin2x+C. $$

评注 被积函数是由抽象函数所构成的一类积分, 其解法同样可用换元法和分部积分法.

- 答 $\int f(x)dx={\begin{matrix} x+C, & x<0, \\ \frac{1}{2}x^{2}+x+C, & 0\le x\le 1, \\ x^{2}+\frac{1}{2}+C, & x>1. \end{matrix}$

当 $x<0$ 时， $\int f(x)dx=\int 1dx=x+C_{1}$

当 $0\le x\le 1$ 时， $\int f(x)dx=\int (x+1)dx=\frac{1}{2}x^{2}+x+C_{2}$ ；

当 $x>1$ 时， $\int f(x)dx=\int 2xdx=x^{2}+C_{3}.$

由原函数的连续性,分别考虑 x=0,x=1 处的左、右极限可知

$$ C_{1}=C_{2}, \frac{1}{2}+1+C_{2}=1+C_{3}, $$

解之，有 $C_{1}=C_{2}=C_{3}-\frac{1}{2}$ ，令 $C_{1}=C_{2}=C_{3}-\frac{1}{2}=C$ ，则

$$ \int f(x)dx={\begin{matrix} x+C, & x<0, \\ \frac{1}{2}x^{2}+x+C, & 0\le x\le 1, \\ x^{2}+\frac{1}{2}+C, & x>1. \end{matrix} $$

评注 对于分段连续函数求不定积分时,首先各段分别积分,然后利用原函数的连续性来寻找各段积分常数之间的关系.

*4. 证 记 $c=\max _{x\in [0,1]}|f^{''}(x)|$ ，则由泰勒公式

$$ f(\frac{k}{n})=f(\frac{k-1}{n})+f^{'}(\frac{k-1}{n})\frac{1}{n}+f^{''}(\alpha )\frac{1}{2n^{2}}, $$

其中 $\alpha \in (\frac{k-1}{n},\frac{k}{n})$ ，即

$$ f^{'}(\frac{k-1}{n})=n(f(\frac{k}{n})-f(\frac{k-1}{n}))+\delta _{n,k}, $$

其中 $|\delta _{n,k}|<\frac{c}{2n}$ . 其次

$$ \int f(t)dt=\int (f(\frac{k-1}{n})+f^{'}(\frac{k-1}{n})(t-\frac{k-1}{n})+\varphi _{k,n}(t))dt $$

式中 $\varphi _{k,n}(t)\le \frac{c}{2n^{2}}$ , (当 $t\in [\frac{k-1}{n},\frac{k}{n}]$ 时).

考虑到 $f^{'}(\frac{k-1}{n})$ 的表达式，此积分等于 $\frac{f(\frac{k}{n})+f(\frac{k-1}{n})}{2n}+\varepsilon _{n,k}$ ，

其中 $|\varepsilon _{n,k}|\le \frac{3}{4}\frac{c}{n^{3}}$ 于是

$$ \begin{aligned} &n\int f(t)dt-\sum f(\frac{k}{n})=n(\sum \int f(t)dt-\frac{1}{n}\sum f(\frac{k}{n})) \\ & =n[\frac{1}{n}\sum \frac{f(\frac{k-1}{n})+f(\frac{k}{n})}{2}-\frac{1}{n}\sum f(\frac{k}{n})]+o(\frac{1}{n}) \\ & =\frac{f(1)-f(0)}{2}+o(\frac{1}{n}). \end{aligned} $$

故

$$ \lim_{n\to \infty }n(\int f(t)dt-\frac{1}{n}\sum f(\frac{k}{n}))=\frac{f(1)-f(0)}{2}. $$

- 答 $\frac{2}{\pi }$ .

分析 $\frac{\int |\sin t| dt}{x}$ 的意义是被积函数在区间 $[0,x]$ 上的平均值. 由于被积函数以 $\pi $ 为周期, 则此极限应是被积函数在一个周期上的平均值 $\frac{\int |\sin t| dt}{\pi }=\frac{2}{\pi }$ .

对于 $x>\pi $ ，存在唯一的正整数 $n$ 使得 $n\pi \le x<(n+1)\pi $ ，于是

$$ \int |\sin t|dt=\sum \int |\sin t|dt+\int |\sin t|dt=2n+\int |\sin t|dt. $$

从而 $2n\le \int |\sin t| dt\le 2n+2$ . 故有 $\frac{2n}{(n+1)\pi }\le \frac{\int |\sin t| dt}{x}\le \frac{2n+2}{n\pi }$ .

当 $x\to +\infty $ 时，由夹逼准则可知该极限为 $\frac{2}{\pi }$ .

- 答 $\frac{2\pi }{3}$ .

线段 $AB$ 的方程为 ${\begin{array}{l} y=z, \\ x=1-z. \end{array}$ 设点 $(x,y,z)$ 在曲面上，则它到 $z$ 轴的距离为 $\rho =\sqrt{x^{2}+y^{2}}=\sqrt{2z^{2}-2z+1}$ . 过该点垂直于 $z$ 轴的截面面积为 $\pi \rho ^{2}=\pi (2z^{2}-2z+1)$ ，则体积微元为 $dV=\pi \rho ^{2}dz=\pi (2z^{2}-2z+1)dz$ ，于是 $V=\pi \int (2z^{2}-2z+1)dz=\frac{2\pi }{3}$ .

- 证 因 $acosx+bsinx=\sqrt{a^{2}+b^{2}}(\frac{a}{\sqrt{a^{2}+b^{2}}}\cos x+\frac{b}{\sqrt{a^{2}+b^{2}}}\sin x)=\sqrt{a^{2}+b^{2}}\cos (x-\varphi )$ , 其中 $\frac{a}{\sqrt{a^{2}+b^{2}}}=\cos \varphi ,\frac{b}{\sqrt{a^{2}+b^{2}}}=\sin \varphi .$ 于是

$$ 左端=\int f(\sqrt{a^{2}+b^{2}}\cos (x-\varphi ))dx=^{u=x-\varphi }\int f(\sqrt{a^{2}+b^{2}}\cos u)du. $$

又因被积函数以 $2\pi $ 为周期，且是偶函数，则

$$ 左端=\int f(\sqrt{a^{2}+b^{2}}\cos x)dx=2\int f(\sqrt{a^{2}+b^{2}}\cos x)dx=右端. $$

- 证 必要性是显然的, 只需证明充分性.

设 $f(x)$ 在 $[a,b]$ 上的平均值为 $m$ ，即 $m=\frac{1}{b-a}\int f(x)dx$ . 对于 $g(x)=m-f(x)$ ，则有 $\int g(x)dx=\int (m-f(x))dx=0$ . 于是

$$ \int (m-f(x))^{2}dx=\int (m-f(x))g(x)dx=m\int g(x)dx-\int f(x)g(x)dx=0. $$

于是有 $f(x)\equiv m$

- 证 如果 $f(x)$ 在 $[a,b]$ 的某个区间上恒为零，则结论成立。排除这种情况进行以下讨论。

设 $Z=\{a_{1},a_{2},\cdots \}$ 是 $f(x)$ 在区间 $(a,b)$ 上的这样一些零点的集合，在它们左右附近函数的符号相反。该集合中的零点按照从小到大编号。用反证法，假设 Z 中有 k 个零点，且 $k\le m$ 。

这 k 个零点将区间 $(a,b)$ 分为依次相邻的若干个区间 $(a,a_{1}),(a_{1},a_{2}),\cdots ,(a_{k},b)$ ，则 $f(x)$ 在这些区间上恒不为零，且依次符号相异。构造多项式 $g(x)=(x-a_{1})(x-a_{2})\cdots (x-a_{k})$ ，该多项式的零点集合也是 Z。在上述的区间上恒不为零，且依次符号相异。则在 $[a,b]$ 上恒有 $g(x)f(x)\ge 0$ 或 $g(x)f(x)\le 0$ ，且 $g(x)f(x)\ne 0$ 。因此 $\int g(x)f(x)dx\ne 0$ 。将该多项式展开，设 $g(x)=x^{k}+b_{1}x^{k-1}+\cdots +b_{k-1}x+b_{k}$ ，于是

$$ \int g(x)f(x)dx=\int (x^{k}+b_{1}x^{k-1}+\ldots +b_{k-1}x+b_{k})f(x)dx=0. $$

矛盾！因此必有 $k\ge m+1$

- 证 设 $F(x)$ 是被积函数的原函数, 对任何 $\alpha \in (a,b)$ , 则有

$$ |\frac{\int f(x)dx}{\beta -\alpha }|=|\frac{F(\beta )-F(\alpha )}{\beta -\alpha }|\le M|\beta -\alpha |^{\delta }. $$

令 $\beta \to \alpha $ ，由导数的定义可知 $F^{'}(\alpha )=0$ 。由 $\alpha $ 的任意性可知 $F^{'}(x)=f(x)\equiv 0$ .

- 证 首先将微分不等式变换为积分不等式. 设 $x\ge 0$ , 利用(1), (2) 和 $g^{'}$ 的连续性, 有

$$ |g(x)|=|\int g^{'}(t)dt|\le \int |g^{'}(t)|dt\le \int |g(t)|dt. $$

于是

$$ |g(x)|\le \int |g(t)|dt, x\ge 0. $$

$$ |g(x)|\le k, 0\le x\le a. $$

任取 $a\ge 0$ 。因为 $g$ 是可微的，所以 $g$ 在任何有限区间连续且有界。故存在正数 $k$ ，使得

如果 $0\le t\le x\le a$ ，有 $|g(t)|\le k$ 则式（*）给出

$$ |g(x)|\le \int kdt=kx, 0\le x\le a. $$

若当 $0\le t\le x\le a$ 时，有 $|g(t)|\le kt$ 则式 $(*)$ 又给出

$$ |g(x)|\le \int ktdt=\frac{1}{2}kx^{2}, 0\le x\le a. $$

类推可得

$$ |g(x)|\le \frac{1}{n!}kx^{n}, 0\le x\le a. $$

对一切正整数 n 均成立.

为要严格地证明式（），我们采用数学归纳法，已经证明式（）当 $n=1$ 时成立.

假设式 $(**)$ 当 n=p 时成立，即设 $0\le t\le x\le a$ 时，有 $|g(t)|\le \frac{kt^{p}}{p!}$ . 把这一假设用于式 $(*)$ 中，得到

$$ |g(x)|\le \int \frac{1}{p!}kt^{p}dt=\frac{1}{(p+1)!}kx^{p+1}, 0\le x\le a. $$

所以式（**）当 $n=p+1$ 时也成立．故对一切 $n$ 都成立.

在式（**）中令 $x=a$ ，且令 $n\to \infty $ ，则有

$$ |g(a)|=\lim_{n\to \infty }\frac{1}{n!}ka^{n}=0, $$

故 $g(a)=0$ 。由于 $a$ 是任意的，所以 $g(x)$ 在整个 $[0,+\infty )$ 上等于零。

考虑由等式 $h(x)=g(-x)$ 定义的函数 $h(x)$ ，因为 $h$ 有连续的导数且满足(1)和(2)，根据已经证得的结论， $h(x)$ 在 $[0,+\infty )$ 上必等于零，所以 $g(x)$ 在 $(-\infty ,0]$ 上也等于零。

评注 与上述结论稍有不同的一种证法是直接证明下面形式的不等式成立

$$ |g(x)|\le \frac{1}{n!}L|x|^{n},-a\le x\le a. $$

然后对正的和负的变元同时获得命题的证明.

- 答 $\ln \frac{4}{\pi }$ .

由 $a_{n}$ 和 $\parallel u\parallel $ 的定义得出

$$ \begin{aligned} a_{n}&=\sum \frac{1}{n}(\int (\frac{n}{x}-k)dx+\int (k+1-\frac{n}{x})dx) \\ &=\sum (\ln \frac{2k+1}{2k}-\frac{1}{2k+1}+\frac{1}{2k+1}-\ln \frac{2k+2}{2k+1}) \\ &=\ln \prod \frac{(2k+1)^{2}}{2k(2k+2)} \\ &=\ln (\frac{3}{2}\cdot \frac{3}{4}\cdot \frac{5}{4}\cdot \frac{5}{6}\ldots \frac{2n-1}{2n-2}\cdot \frac{2n-1}{2n}). \end{aligned} $$

由于

$$ \frac{2}{1}\cdot \frac{2}{3}\cdot \frac{4}{3}\cdot \frac{4}{5}\cdot \frac{6}{5}\cdot \frac{6}{7}\ldots =\frac{\pi }{2}, $$

并且当 $x>0$ 时 $\ln x$ 是连续的，就得出 $\lim _{n\to \infty }a_{n}=\ln \frac{4}{\pi }$

- 证 先设 $g(x)\ge 0$ ，将 $[0,1]$ 等分为 $n$ 份，由积分中值定理，存在 $\xi _{k}\in [\frac{k}{n},\frac{k+1}{n}]$ ， $(k=0,1,\cdots ,n-1)$ ，使得

$$ I_{n}=\int f(x)g(nx)dx=\sum \int f(x)g(nx)dx=\sum f(\xi _{k})\int g(nx)dx. $$

令 $nx=u$ ，再由 $g(x)$ 以1为周期，则

$$ I_{n}=\int f(x)g(nx)dx=\sum \frac{1}{n}f(\xi _{k})\int g(u)du=(\int g(u)du)\cdot \sum \frac{1}{n}f(\xi _{k}). $$

由定积分的定义可知 $\lim _{n\to \infty }\sum \frac{1}{n}f(\xi _{k})=\int f(x)dx$ ，于是

$$ \lim_{n\to \infty }I_{n}=(\int f(x)dx)(\int g(x)dx). $$

对于一般的 $g(x)$ ，可设 $m$ 是区间 $[0,1]$ 上的最小值，则 $h(x)=g(x)-m\ge 0$ 也在区间 $[0,1]$ 上连续并以1为周期。于是

$\lim _{n\to \infty }\int f(x)h(nx)dx=(\int f(x)dx)(\int h(x)dx),$ 即 $\lim _{n\to \infty }\int f(x)g(nx)dx-m\int f(x)dx=(\int f(x)dx)(\int g(x)dx)-m\int f(x)dx.$ 从而结论成立.

评注 若 $g(x)$ 是周期为 $T$ 的连续函数, 则 $\lim _{n\to \infty }\int f(x)g(nx)dx=\frac{1}{T}(\int f(x)dx)(\int g(x)dx)$ .

- 答 $4\pi r$ .

取已知圆圆心为原点，先把积分变换成极坐标下的积分，若点 $(x,y)$ 的极坐标为 $(\rho ,\theta )$ ，则 $l(x,y)=L(\rho )$ ，这里 $L(\rho )=0$ ( $0\le \rho \le r-\delta $ ).

![](jj_v2/rId71.jpg)

在 $△OPQ$ 中利用余弦定理(如答题14图所示), 得 $r^{2}=\rho ^{2}+\delta ^{2}-2\rho \delta \cos (\pi -\varphi )$ .

又知 $L(\rho )=2\delta \varphi =2\delta \arccos (\frac{r^{2}-\rho ^{2}-\delta ^{2}}{2\rho \delta }),r-\delta \le \rho \le r.$

答题14图

因此，必须求出

$$ A=\lim_{\delta \to 0}\frac{1}{\delta ^{2}}\int d\theta \int L(\rho )\rho d\rho =\lim_{\delta \to 0}\frac{1}{\delta ^{2}}\int d\theta \int 2\delta \rho \arccos (\frac{r^{2}-\rho ^{2}-\delta ^{2}}{2\rho \delta })d\rho $$

$$ =\lim_{\delta \to 0}\frac{4\pi }{\delta }\int \rho \arccos (\frac{r^{2}-\rho ^{2}-\delta ^{2}}{2\rho \delta })d\rho . $$

作代换 $\rho =r-\delta u$ ，则得

$$ A=\lim_{\delta \to 0}4\pi \int (r-\delta u)\arccos (\frac{2ur-\delta (1+u^{2})}{2(r-\delta u)})du. $$

因为当 $u\in [0,1]$ 和 $\delta \in [0,\frac{1}{2}r]$ 时，被积函数是 $u$ 和 $\delta $ 的一个连续函数，且积分区域是有界的，所以能够断言极限 $A$ 存在，而且

$$ A=4\pi \int \lim_{\delta \to 0}(r-\delta u)\arccos (\frac{2ur-\delta (1+u^{2})}{2(r-\delta u)})du=4\pi \int rarccosudu. $$

利用分部积分法，得

$$ A=4\pi r(uarccosu)|_{0}^{1}+4\pi r\int \frac{udu}{\sqrt{1-u^{2}}}=0+4\pi r(-\sqrt{1-u^{2}})|_{0}^{1}=4\pi r. $$

评注 本题将二重积分的直角坐标化为极坐标,利用余弦定理及极限与定积分交换次序即可得解.

*15. 答 $\frac{\pi ^{2}(e-1)^{2}}{2\sqrt{|A|}}$ ，其中 $|A|=\lambda _{1}\lambda _{2}\lambda _{3}\lambda _{4}$

用正交变换化二次型到主轴上，变换后积分如下式

$$ \iiint e^{\sum \lambda _{i}x_{i}^{2}}dx_{1}dx_{2}dx_{3}dx_{4}. $$

$$ \sqrt{\lambda _{i}}x_{i}=y_{i} $$

$$ \frac{1}{\sqrt{\lambda _{1}\lambda _{2}\lambda _{3}\lambda _{4}}}\iiint \int e^{\sum y_{i}^{2}}dy_{1}dy_{2}dy_{3}dy_{4}. $$

引入极坐标 $y_{1}=r_{1}\cos \varphi _{1},y_{2}=r_{1}\sin \varphi _{1},y_{3}=r_{2}\cos \varphi _{2},y_{4}=r_{2}\sin \varphi _{2}$ ，得

$$ \frac{1}{\sqrt{|A|}}\iint r_{1}r_{2}dr_{1}dr_{2}\int d\varphi _{1}\int e^{r_{1}^{2}+r_{2}^{2}}d\varphi _{2}=\frac{\pi ^{2}}{\sqrt{|A|}}\iint e^{t_{1}+t_{2}}dt_{1}dt_{2}=\frac{\pi ^{2}(e-1)^{2}}{2\sqrt{|A|}}. $$

其中 $|A|=\lambda _{1}\lambda _{2}\lambda _{3}\lambda _{4}$ 为矩阵 $A$ 的行列式.

*16. 答 $\frac{1!9!8!4!}{25!}$ .

对 $t>0$ ，设 $R_{t}$ 是所有满足 $x+y+z\le t$ 的所有非负三元组 $(x,y,z)$ 组成的区域，又设

$$ I(t)=\iiint x^{1}y^{9}z^{8}(t-x-y-z)^{4}dxdydz, $$

并作变量替换 $x=tu,y=tv,z=tw$ ，可看出 $I(t)=I(1)t^{25}$ .

设 $J=\int I(t)e^{-t}dt$ ，则

$$ J=\int I(1)t^{25}e^{-t}dt=I(1)\Gamma (26)=I(1)25!. $$

同时还有

$$ J=\int \iiint e^{-t}x^{1}y^{9}z^{8}(t-x-y-z)^{4}dxdydzdt. $$

设 $s=t-x-y-z$ ，则

$$ \begin{aligned} J&=\int \int \int \int e^{-s}e^{-x}e^{-y}e^{-z}x^{1}y^{9}z^{8}s^{4}dxdydzds \\ &=\Gamma (2)\Gamma (10)\Gamma (9)\Gamma (5)=1!\times 9!\times 8!\times 4!. \end{aligned} $$

这样所求的积分即为

$$ I(1)=\frac{J}{25!}=\frac{1!\times 9!\times 8!\times 4!}{25!}. $$

*17. 答 $\frac{\partial f}{\partial y}|_{(0,0)}$

分析 先对分子上的积分交换次序,然后用洛必达法则,再对分子用积分中值定理,化简后,再对分子使用二元函数的一阶泰勒公式,即可求出其极限.

先换积分次序

$$ \int dt\int f(t,u)du=-\int du\int f(t,u)dt. $$

从而

$$ \begin{aligned} 原式&=\lim_{x\to 0^{+}}\frac{-\int du\int f(t,u)dt}{1-e^{-\frac{x^{4}}{4}}}=-\lim_{x\to 0^{+}}\frac{\int f(t,x)dt}{x^{3}e^{-\frac{x^{4}}{4}}} \\ &=\lim_{x\to 0^{+}}\frac{x^{2}f(\xi ,x)}{x^{3}}=-\lim_{x\to 0^{+}}\frac{f(\xi ,x)}{x} (0<\xi <x^{2}). \end{aligned} $$

因为二元函数 $f(x,y)$ 在 $(0,0)$ 处可微，且 $f(0,0)=0$ 及 $0<\xi <x^{2}$ ，所以由全微分的意义

$$ f(\xi ,x)=f(0,0)+f_{x}^{'}(0,0)\xi +f_{y}^{'}(0,0)x+o(\sqrt{\xi ^{2}+x^{2}})=f_{y}^{'}(0,0)x+o(x). $$

故 原式 $=-\lim _{x\to 0^{+}}\frac{f_{y}^{'}(0,0)x+o(x)}{x}=-f_{y}^{'}(0,0)=\frac{\partial f}{\partial y}|_{(0,0)}.$

- 证 设存在两个连续解且令 $g$ 是它们的差, 则 $g$ 连续且

$$ g(x,y)=\int \int g(u,v)dudv. $$

因为 $g$ 连续，则它在给定的正方形上有界，令 $M$ 是某个界数，则当 $0\le x\le 1,0\le y\le 1$ 时有

$$ |g(x,y)|\le \int \int |g(u,v)|dudv\le \int \int Mdudv=Mxy. $$

现在证明对于任何正整数 $n$

$$ |g(x,y)|\le M\frac{x^{n}}{n!}\frac{y^{n}}{n!}. $$

当 $n=1$ 时情况已证，假定当 $n=k$ 时结论成立，则

$$ |g(x,y)|\le \int \int |g(u,v)|dudv\le \int \int M\frac{u^{k}}{k!}\frac{v^{k}}{k!}dudv=M\frac{x^{k+1}}{(k+1)!}\frac{y^{k+1}}{(k+1)!}. $$

于是由数学归纳法知 $(*)$ 式成立．但是对于任意固定的 $x$ 与 $y$

$$ \lim_{n\to \infty }M\frac{x^{n}}{n!}\frac{y^{n}}{n!}=0. $$

所以 $|g(x,y)|\le 0$ ，故 $g(x,y)=0$ 。因而不可能存在两个不同的连续解。

- 证 假定有一个解 $u$ , 则对 $x$ 从 0 到 1 积分得

$$ \int u(x)dx=\int 1\cdot dx+\lambda \int (\int u(y)u(y-x)dy)dx. $$

后面的二次积分可改变积分顺序且设 $\int u(x)dx=\alpha $ ，得

$$ \alpha =1+\lambda \int (u(y)\int u(y-x)dx)dy. $$

现在保持 $y$ 不变，令 $z=y-x$ 得

$$ \alpha =1+\lambda \int (u(y)\int u(z)dz)dy. $$

设 $f(y)=\int u(z)dz$ ，则

$$ \alpha =1+\lambda \int f^{'}(y)f(y)dy=1+\lambda (\frac{1}{2}f^{2}(1)-\frac{1}{2}f^{2}(0))=1+\lambda \cdot \frac{1}{2}\alpha ^{2}. $$

即有

$$ \lambda \alpha ^{2}-2\alpha +2=0. $$

由二次方程根的判别式可知若 $\lambda >\frac{1}{2}$ , 则 $\alpha $ 为虚数. 可见这时不存在那样的解 $u(x)$ .

- 答 $\frac{2\pi }{3}R^{3}$ .

方法1 先找 $c$ 的一个较易的参数方程，为此，于其方程中消去 $z$ 得

$$ x^{2}+xy+y^{2}=\frac{R^{2}}{2} 或 \frac{3x^{2}}{4}+(y+\frac{x}{2})^{2}=\frac{R^{2}}{2}. $$

令 $x=\frac{\sqrt{2}Rcost}{\sqrt{3}},y+\frac{x}{2}=\frac{Rsint}{\sqrt{2}}$ ，则

$$ x^{'}=-\sqrt{\frac{2}{3}}Rsint, y^{'}=\frac{R}{\sqrt{2}}\cos t-\frac{x^{'}}{2}=\frac{R}{\sqrt{2}}\cos t+\frac{1}{2}\sqrt{\frac{2}{3}}Rsint, z^{'}=-x^{'}-y^{'}, $$

所以 $x^{'2}+y^{'2}+z^{'2}=2(x^{'2}+y^{'2}+x^{'}y^{'})=R^{2}$

$$ \int x^{2}ds=R\int \frac{2}{3}R^{2}\cos ^{2}tdt=\frac{2\pi }{3}R^{3}. $$

方法2 由 $x,y,z$ 变元间对称性知

$$ \int x^{2}ds=\int y^{2}ds=\int z^{2}ds. $$

所以

$$ \int x^{2}ds=\frac{1}{3}\int (x^{2}+y^{2}+z^{2})ds=\frac{R^{2}}{3}\int ds=\frac{2\pi }{3}R^{3}. $$

评注 一般二次曲线还是以角作为参数较好. 尤其是圆, 找到圆心角为参数, 则 ds=

Rdt 在意料之中. 方法 2 是利用对称性的技巧, 此法解第一型线、面积分往往有事半功倍之效.

- 答 $(\frac{4a}{3\pi },\frac{4a}{3\pi },\frac{4a}{3\pi })$ .

由对称性知,形心为 $(\hat{x},\hat{x},\hat{x})$ ,边界的周长为 $\frac{3\pi a}{2}$ ,如答题21图所示

![](jj_v2/rId74.jpg)

$$ \int xds=\int +\int +\int . $$

答题21图

在 $c_{1}$ 上

$$ {\begin{array}{l} x^{2}+y^{2}=a^{2}, \\ z=0, \end{array}ds=adt(x=acost,y=asint). $$

所以 $\int x ds=a^{2}\int \cos t dt=a^{2}$ . 而 $\int x ds=\int x ds,\int x ds=0$ , 故 $\int x ds=2a^{2}$ . 所以形心坐标为 $(\frac{4a}{3\pi },\frac{4a}{3\pi },\frac{4a}{3\pi })$ .

评注 用对称性知 $\overline{x}=\overline{y}=\overline{z}$ ，这样只要算一个坐标即可，据 $\int x ds=\int x ds$ 又省一半的计算量.

- 答 $\frac{1}{3}x^{3}+x^{2}y-xy^{2}-\frac{1}{3}y^{3}+C.$

方法1 用线积分法. 由

$$ \frac{\partial (x^{2}+2xy-y^{2})}{\partial y}=2(x-y), \frac{\partial (x^{2}-2xy-y^{2})}{\partial x}=2(x-y). $$

所以

$$ u(x,y)=\int (x^{2}+2xy-y^{2})dx+(x^{2}-2xy-y^{2})dy+C $$

$$ \begin{array}{l} =\int x^{2}dx+\int (x^{2}-2xy-y^{2})dy+C \\ =\frac{1}{3}x^{3}+x^{2}y-xy^{2}-\frac{1}{3}y^{3}+C. \end{array} $$

方法2 用偏积分法. 由

$$ u_{x}^{'}=x^{2}+2xy-y^{2}, $$

对 $x$ 积分得

$$ u=\frac{1}{3}x^{3}+x^{2}y-xy^{2}+\varphi (y), u_{y}^{'}=x^{2}-2xy+\varphi ^{'}(y)=x^{2}-2xy-y^{2}. $$

所以 $\varphi (y)=-\frac{1}{3}y^{3}+C.$ 故

$$ u(x,y)=\frac{1}{3}x^{3}+x^{2}y-xy^{2}-\frac{1}{3}y^{3}+C. $$

方法3 凑全微分法. 此方法不必先验证原表达式是否为全微分.

$$ \begin{array}{l} (x^{2}+2xy-y^{2})dx+(x^{2}-2xy-y^{2})dy \\ =d(\frac{1}{3}x^{3}-\frac{1}{3}y^{3})+(2xydx+x^{2}dy)-(y^{2}dx+2xydy) \\ =d(\frac{1}{3}x^{3}-\frac{1}{3}y^{3})+(ydx^{2}+x^{2}dy)-(y^{2}dx+xdy^{2}) \\ =d(\frac{1}{3}x^{3}-\frac{1}{3}y^{3})+d(x^{2}y)+d(-xy^{2}) \\ =d(\frac{1}{3}x^{3}-\frac{1}{3}y^{3}+x^{2}y-xy^{2}). \end{array} $$

所以 $u(x,y)=\frac{1}{3}x^{3}+x^{2}y-xy^{2}-\frac{1}{3}y^{3}+C.$

评注 方法1得先判断是否为全微分是不可少的；方法2中 $\varphi (y)$ 是待定的函数。此法也必须先判别原积分是否为全微分；方法3凑微分法是个好方法，希望掌握。

- 答 $\frac{2\pi }{\sqrt{AC-B^{2}}}.$

容易验证被积表达式是全微分，(0,0)是奇点．作椭圆 $Ax^{2}+2Bxy+Cy^{2}=1$ ，记为 $c$ ，则由格林公式得

$$ I=\oint =\oint xdy-ydx. $$

又 $Ax^{2}+2Bxy+Cy^{2}=A(x+\frac{By}{A})^{2}+(C-\frac{B^{2}}{A})y^{2}.$

令 $x+\frac{By}{A}=\frac{1}{\sqrt{A}}\cos t,y=\frac{\sqrt{A}}{\sqrt{AC-B^{2}}}\sin t$ ，所以

$$ xdy-ydx=\frac{1}{\sqrt{AC-B^{2}}}dt. $$

于是

$$ I=\oint xdy-ydx=\int \frac{dt}{\sqrt{AC-B^{2}}}=\frac{2\pi }{\sqrt{AC-B^{2}}}. $$

评注 由被积表达式分母的特殊性,用一个椭圆 $Ax^{2}+2Bxy+Cy^{2}=1$ 来抠去奇点(0, 0). 按定义计算第二型曲线积分也可以用格林公式,但要算椭圆面积.

24. 答 $2\pi $ .

因

$$ \frac{\partial P}{\partial y}=\frac{e^{x}(xcosy-\cos y+ysiny)(x^{2}+y^{2})-2ye^{x}(xsiny-ycosy)}{(x^{2}+y^{2})^{2}}=\frac{\partial Q}{\partial x}, $$

故曲线积分与路径无关．作以原点为圆心， $r$ 为半径的圆 $C_{r}$ ，使得 $C_{r}$ 含于 $l$ 的内部，并取 $C_{r}$ 为所围区域的正向．于是对于充分小的 $r$ ，总有

$$ F(r)=\oint Pdx+Qdy=\oint Pdx+Qdy, $$

这表明 $F(r)$ 是常数. 于是

$$ \begin{aligned} F(r)&=\int e^{rcos\theta }[-(\cos \theta \cdot \sin (rsin\theta )-\sin \theta \cdot \cos (rsin\theta ))\sin \theta  \\ &+(\cos \theta \cdot \cos (rsin\theta )+\sin \theta \cdot \sin (rsin\theta ))\cos \theta ]d\theta . \end{aligned} $$

由于被积函数是连续的，从而这个含参数 $r$ 的积分 $F(r)$ 也连续。于是

$$ \lim_{r\to 0}F(r)=F(0)=\int (\sin ^{2}\theta +\cos ^{2}\theta )d\theta =2\pi . $$

25. 答 1.

设 $\Sigma $ 所围平行八面体为 $V$ ，则由高斯公式得 $I=3\iiint dx dy dz$ . 作变换

$$ u=x-y+z,v=y-z+x,w=z-x+y, $$

则

$$ \frac{\partial (u,v,w)}{\partial (x,y,z)}=|\begin{matrix} 1 & -1 & 1 \\ 1 & 1 & -1 \\ -1 & 1 & 1 \end{matrix}|=4. $$

所以

$$ \frac{\partial (x,y,z)}{\partial (u,v,w)}=\frac{1}{4}. $$

$$ I=3\iiint dxdydz=\frac{3}{4}\iiint dudvdw=\frac{3}{4}\cdot 8\int du\int dv\int dw=1. $$

评注 先用高斯公式变成求平行八面体之体积,再利用对称性计算在第一卦限的体积之八倍.

- 答 100.

记雪堆体积为 V，侧面积为 S，如答题 26 图所示

$$ D_{z}:x^{2}+y^{2}\le \frac{1}{2}h^{2}(t)-h(t)z. $$

则

$$ V=\int dz\iint dxdy=\int \frac{1}{2}\pi (h^{2}(t)-h(t)z)dz $$

![](jj_v2/rId79.jpg)

答题26图

$$ \begin{aligned} &=\frac{\pi }{4}h^{3}(t). \\ &S=\iint \sqrt{1+z_{x}^{2}+z_{y}^{2}}dxdy(D_{0}:x^{2}+y^{2}\le \frac{1}{2}h^{2}(t)) \\ &=\iint \sqrt{1+\frac{16(x^{2}+y^{2})}{h^{2}(t)}}dxdy(用极坐标) \\ &=\frac{2\pi }{h(t)}\int \sqrt{h^{2}(t)+16\rho ^{2}}\rho d\rho =\frac{13\pi }{12}h^{2}(t). \end{aligned} $$

由题意知 $\frac{dV}{dt}=-0.9S,{\begin{array}{l} \frac{dh}{dt}=-\frac{13}{10}, \\ h(0)=130, \end{array}$ 得 $h(t)=-\frac{13}{10}t+130.$

令 $h(t)\to 0$ ，得 $t=100h$ . 因此高度为 $130cm$ 的雪堆全部融化所需的时间为 $100h$ .

- 答 $F(t)={\begin{matrix} \frac{\pi }{18}(3-t^{2})^{2}, & |t|<\sqrt{3}, \\ 0, & |t|\ge \sqrt{3}. \end{matrix}$

当 $|t|\ge \sqrt{3}$ 时，平面 $x+y+z=t$ 与球面 $x^{2}+y^{2}+z^{2}=1$ 相切或不相交，这时总有

$$ \iint f(x,y,z)dS=0. $$

故考虑 $|t|<\sqrt{3}$ 的情况. 此时 $f(x,y,z)=1-\rho ^{2},\rho =\sqrt{x^{2}+y^{2}+z^{2}}$ 是球体 $x^{2}+y^{2}+z^{2}\le 1$ 与平面 $x+y+z=t$ 所交成的圆域上的任一点 $(x,y,z)$ 到原点的距离. 积分域就是此圆域, 此圆域到原点的距离为 $\frac{|t|}{\sqrt{3}}$ . 由对称性, 可以将此坐标系作一旋转, 使平面 $x+y+z=t$ 上的积分域旋转到 $z=\frac{|t|}{\sqrt{3}}$ 这一平面上. 则

$$ \begin{aligned} F(t)&=\iint f(x,y,z)dS=\iint (1-\frac{t^{2}}{3}-x^{2}-y^{2})dxdy \\ &=\pi (1-\frac{t^{2}}{3})^{2}-\int d\theta \int \rho ^{3}d\rho =\frac{\pi }{18}(3-t^{2})^{2}. \\ F(t)&={\begin{matrix} \frac{\pi }{18}(3-t^{2})^{2}, & |t|<\sqrt{3}, \\ 0, & |t|\ge \sqrt{3}. \end{matrix} \end{aligned} $$

所以

评注 被积函数只在单位球内不取零值, 故先考虑平面与球的关系; 其次被积函数与积分域二者兼顾是计算多元函数积分技巧的基础; 最后这里所用的对称性等价作了一个转轴的变换,但又可以不写出变换式来,可见对称性在积分学中非常有用.

- 答 $4\pi abc(\frac{1}{a^{2}}+\frac{1}{b^{2}}+\frac{1}{c^{2}})$ .

因为

由对称性得

$$ \begin{aligned} &\oint \frac{dxdy}{z}=\frac{2}{c}\iint \frac{dxdy}{\sqrt{1-\frac{x^{2}}{a^{2}}-\frac{y^{2}}{b^{2}}}}=\frac{2}{c}ab\int d\theta \int \frac{\rho d\rho }{\sqrt{1-\rho ^{2}}}=\frac{4\pi abc}{c^{2}}. \\ &得 I=4\pi abc(\frac{1}{a^{2}}+\frac{1}{b^{2}}+\frac{1}{c^{2}}). \end{aligned} $$

*29. 答 (1) 0; (2) 1.

- 用凑微分法.

$$ yzdx+xzdy+xydz=d(xyz), $$

所以

$$ I=\int d(xyz)=(xyz)|_{(1,2,3)}^{(6,1,1)}=0. $$

$$ \begin{aligned} (x^{2}-2yz)dx+(y^{2}-2xz)dy+(z^{2}-2xy)dz&=d\frac{x^{2}+y^{2}+z^{2}}{3}-2d(xyz) \\ &=d(\frac{x^{2}+y^{2}+z^{2}}{3}-2xyz), \end{aligned} $$

所以

$$ I=(\frac{x^{2}+y^{2}+z^{2}}{3}-2xyz)|_{(1,0,-1)}^{(1,2,0)}=1. $$

$$ \begin{aligned} &答\frac{1}{2}ln[(x+y)^{2}+z^{2}]+\arctan \frac{z}{x+y}+C. \\ & du=\frac{(x+y-z)(dx+dy)+(x+y+z)dz}{x^{2}+y^{2}+z^{2}+2xy} \\ & =\frac{(x+y)d(x+y)+zdz-zd(x+y)+(x+y)dz}{(x+y)^{2}+z^{2}} \\ & =\frac{\frac{1}{2}d((x+y)^{2}+z^{2})}{(x+y)^{2}+z^{2}}+\frac{(x+y)dz-zd(x+y)}{(x+y)^{2}(1+\frac{z^{2}}{(x+y)^{2}})} \\ & =d(\ln \sqrt{(x+y)^{2}+z^{2}})+\frac{\frac{(x+y)dz-zd(x+y)}{(x+y)^{2}}}{1+(\frac{z}{x+y})^{2}} \\ & =d(\ln \sqrt{(x+y)^{2}+z^{2}})+\frac{d(\frac{z}{x+y})}{1+(\frac{z}{x+y})^{2}} \\ & =d(\ln \sqrt{(x+y)^{2}+z^{2}}+\arctan \frac{z}{x+y}). \end{aligned} $$

所以

$$ u(x,y,z)=\frac{1}{2}\ln ((x+y)^{2}+z^{2})+\arctan \frac{z}{x+y}+C. $$

- 证 把彗星和地球看作质点，(如答题31所示)当彗星运动到点 $P$ 时，在平面直角坐标系中写出其表达式.

$$ \begin{aligned} F&=\frac{GmM}{x^{2}+y^{2}}(\frac{-x}{\sqrt{x^{2}+y^{2}}},\frac{-y}{\sqrt{x^{2}+y^{2}}}) \\ &=-\frac{GmM}{(x^{2}+y^{2})^{\frac{3}{2}}}(x,y), \end{aligned} $$

![](jj_v2/rId82.jpg)

对应位移为 $ds=(dx,dy)$ 的功微元为

答题31图

$$ dW=F\cdot ds=-GmM\frac{xdx+ydy}{(x^{2}+y^{2})^{\frac{3}{2}}}, $$

所以

$$ W=-GmM\oint \frac{xdx+ydy}{(x^{2}+y^{2})^{\frac{3}{2}}}. $$

由 $P=\frac{x}{(x^{2}+y^{2})^{\frac{3}{2}}},Q=\frac{y}{(x^{2}+y^{2})^{\frac{3}{2}}}$ , 可得 $\frac{\partial Q}{\partial x}=-\frac{3xy}{(x^{2}+y^{2})^{\frac{5}{2}}}=\frac{\partial P}{\partial x}$ .

但由于 $P,Q$ 在 $L$ 所围的区域内有奇点 $O(0,0)$ ，所以不能直接使用格林公式。根据分母特点，取一个以 $O$ 为圆心，充分小的正数 $a(0<a<\frac{\epsilon p}{1+\varepsilon })$ 为半径的反时针方向的圆周

$$ L^{'}:x=acost, y=asint, 0\le t\le 2\pi , $$

则 $W=-GmM\oint \frac{x dx+y dy}{(x^{2}+y^{2})^{\frac{3}{2}}}=-\frac{GmM}{a}\int (-\cos tsint+\sin tcost) dt=0.$

- 答 $\frac{3\sqrt{3}\pi a^{2}}{2}$ .

由对称性, 只需计算出第一卦限内一部分(如答题 32 图中阴影部分)面积即可. 在 $xOy$ 坐标面第一象限内的平面曲线 $L:x^{\frac{2}{3}}+y^{\frac{2}{3}}=a^{\frac{2}{3}}$ 上取一段弧长元素 $ds$ , 对应的柱面面积元素为

$$ dS=\sqrt{a^{2}-x^{2}-y^{2}}ds. $$

![](jj_v2/rId85.jpg)

所得面积在第一卦限内一部分的8倍，即

$$ S=8\int \sqrt{a^{2}-x^{2}-y^{2}}ds, $$

将曲线 $L_{1}:x^{\frac{2}{3}}+y^{\frac{2}{3}}=a^{\frac{2}{3}}$ 写成参数形式为

$$ L_{1}:x=acos^{3}t,y=asin^{3}t,0\le t\le \frac{\pi }{2}. $$

答题32图

故

$$ \begin{array}{l} S=8\int \sqrt{a^{2}-a^{2}\cos ^{6}t-a^{2}\sin ^{6}t}\sqrt{(-3acos^{2}tsint)^{2}+(3asin^{2}tcost)^{2}}dt \\ =24a^{2}\int \sqrt{1-\cos ^{6}t-\sin ^{6}t}\cos tsintdt=\frac{3\sqrt{3}\pi a^{2}}{2}. \end{array} $$

- 证 在水平面上建立 $xOy$ 坐标面, 铅直向下为 $z$ 轴, 如答题33图, 设物体 $\Omega $ 的表面 $\Sigma $ 是一个光滑的闭曲面, 其方程为

$$ F(x,y,z)=0. $$

在曲面 $\Sigma $ 上任取一包含点 $P(x,y,z)$ 的面积元素 $dS,\Sigma $ 在点 $P$ 处的单位外法向量为 $n$ ，由于在点 $P$ 处的水压强为 $\rho gz$ ，所以作用在 $dS$ 上的压力元素为 $dF=\rho gz dS$ 由于压力是一个向量，所以

![](jj_v2/rId88.jpg)

$$ dF=dF(-n)=-\rho gzndS=-\rho gzdS, $$

从而有 $F=-\iint \rho gzdS$ . F 在 x 轴方向的分力为

答题33图

$$ \begin{aligned} F_{x}&=i\cdot F=-\iint \rho gz(1,0,0)\cdot (dydz,dzdx,dxdy) \\ &=-\iint \rho gzdydz=-\iiint \frac{\partial (\rho gz)}{\partial x}dxdydz=0. \end{aligned} $$

类似地， $F$ 在 $y$ 轴方向的分力也为零，在 $z$ 轴方向的分力为

$$ \begin{aligned} F_{z}&=k\cdot F=-\iint \rho gz(0,0,1)\cdot (dydz,dzdx,dxdy) \\ &=-\iint \rho gzdxdy=-\iiint \frac{\partial (\rho gz)}{\partial z}dxdydz=-\rho gV. \end{aligned} $$

这就证明了阿基米德浮力定理.

# 无穷级数

4.1 数项级数

  - 答 $\frac{1}{3}$ .

用拆项相消法，原级数 $=\frac{1}{3}\sum (\frac{1}{3n-2}-\frac{1}{3n+1})=\frac{1}{3}(1-\lim _{n\to \infty }\frac{1}{3n+1})=\frac{1}{3}.$

- 答 $\frac{1}{4}$ .

用拆项相消法，原级数的部分和

$$ S_{N}=\frac{1}{2}\sum (\frac{1}{n(n+1)}-\frac{1}{(n+1)(n+2)})=\frac{1}{2}(\frac{1}{2}-\frac{1}{(N+1)(N+2)}), $$

则 $\lim _{N\to \infty }S_{N}=\frac{1}{4}$

- 答 2.

用拆项相消法,该级数的部分和为

$$ S_{n}=\sum \frac{6^{k}}{(3^{k}-2^{k})(3^{k+1}-2^{k+1})}=\sum (\frac{3^{k}}{3^{k}-2^{k}}-\frac{3^{k+1}}{3^{k+1}-2^{k+1}})=3-\frac{3^{n+1}}{3^{n+1}-2^{n+1}}. $$

令 $n\to \infty $ ，则该级数的和为2.

- 答 $\frac{5}{3}$ .

用拆项相消法，该级数的部分和为

$$ S_{n}=\sum (\frac{1}{k!}-\frac{1}{(k+3)!})=1+\frac{1}{2!}+\frac{1}{3!}-\frac{1}{(n+1)!}-\frac{1}{(n+2)!}-\frac{1}{(n+3)!}. $$

因此， $S_{n}\to 1+\frac{1}{2}+\frac{1}{6}=\frac{5}{3}.$

  - 答 收敛. 一般项与 $\frac{1}{n^{3/2}}$ 同阶, 该级数收敛.

- 答 发散. 一般项与 $\frac{1}{\sqrt{n}}$ 同阶, 该级数发散.

- 答 发散. 一般项与 $\frac{1}{n}$ 同阶, 该级数发散.

- 答 收敛. 一般项与 $\frac{1}{n^{2}}$ 同阶, 该级数收敛.

- 答 收敛. 一般项与 $\frac{1}{n^{2}}$ 同阶, 该级数收敛.

- 答 发散. 一般项与 $\frac{1}{n}$ 同阶, 该级数发散.

- 答 收敛. 一般项与 $\frac{1}{n^{2}}$ 同阶, 该级数收敛.

- 答 收敛. 一般项 $\frac{1}{3^{\ln n}}=\frac{1}{n^{ln3}}$ , 因 $ln3>1$ , 故该级数收敛.

- 答 发散. 由积分判别法(4.1节, 例4.(2))知该级数发散.

- 答 收敛. 一般项与 $\frac{1}{n^{2}}$ 同阶, 该级数收敛.

- 答 收敛. 用根值判别法 $\lim _{n\to \infty }\sqrt[n]{u_{n}}=e^{-\frac{1}{6}}<1$ ，该级数收敛.

- 答 收敛. 用比值判别法 $\lim _{n\to \infty }\frac{u_{n+1}}{u_{n}}=\frac{1}{3}<1$ ，该级数收敛.

- 证 由 $a_{2n+1}\le a_{2n}$ , 则 $\sum a_{2n+1}$ 收敛. 因 $\sum a_{n}=\sum a_{2n}+\sum a_{2n+1}$ , 故该级数收敛.

- 证 因 $\lim _{n\to \infty }a_{n}=0$ ，故当 $n$ 充分大以后就有 $0<a_{n}<1$ .于是 $a_{n}^{2}<a_{n}$ ，由比较法可知 $\sum a_{n}^{2}$ 收敛.反之不成立，如级数 $\sum \frac{1}{n^{2}}$ 收敛，而 $\sum \frac{1}{n}$ 发散.

- 证 可将 $\sum a_{n}$ 看作正项级数, 由题设可知它与 $\sum \frac{1}{n^{p}(e^{\frac{1}{n}}-1)}$ 同敛散. 因 $\frac{1}{n^{p}(e^{\frac{1}{n}}-1)}$ 与 $\frac{1}{n^{p-1}}$ 是等价无穷小, 于是 $\sum a_{n}$ 与 $\sum \frac{1}{n^{p-1}}$ 同敛散. 因此结论成立.

- 答 发散.

因 $n!<n^{n}$ ，则 $\frac{1}{\ln n!}>\frac{1}{nlnn}$ ，由 $\sum \frac{1}{nlnn}$ 发散(4.1节，例4.(2))，可知原级数发散。

或

$$ \lim_{n\to \infty }\frac{\frac{1}{\ln n!}}{\frac{1}{nlnn}}=\lim_{n\to \infty }\frac{nlnn}{\ln n!}=\lim_{n\to \infty }\frac{(n+1)\ln (n+1)-nlnn}{\ln (n+1)} $$

$$ =\lim_{n\to \infty }\frac{nln(1+\frac{1}{n})+\ln (n+1)}{\ln (n+1)}=\lim_{n\to \infty }\frac{\ln (1+\frac{1}{n})^{n}}{\ln (n+1)}+1=1. $$

推导中用了施笃兹定理. 这表明该级数与发散级数 $\sum \frac{1}{nlnn}$ 同敛散, 故该级数发散. 7. (1) 答 $\alpha >1$ 或 $\beta >1$ 时收敛.

当 $\alpha >1$ 时，因 $0<\frac{1}{\alpha ^{n}+\beta ^{n}}<(\frac{1}{\alpha })^{n}$ ，由比较法知该级数收敛。同理当 $\beta >1$ 时，该级数也收敛。当 $\alpha \le 1$ 且 $\beta \le 1$ 时，该级数的一般项不趋于零，从而发散。

- 答 $\beta >\alpha $ 时收敛, $\beta \le \alpha $ 时发散.

当 $\beta >\alpha $ ，因 $0<\frac{\alpha ^{n}}{\alpha ^{n}+\beta ^{n}}<(\frac{\alpha }{\beta })^{n}$ ，由比较法知该级数收敛。当 $\beta \le \alpha $ 时，由 $\frac{\alpha ^{n}}{\alpha ^{n}+\beta ^{n}}=\frac{1}{1+(\frac{\beta }{\alpha })^{n}}$ 可知一般项不趋于零，该级数发散。

- 答 $\alpha >\beta $ 时收敛, $\alpha \le \beta $ . 与(2)同理.

- 证 由题设可知 $0\le \frac{a_{n+1}}{b_{n+1}}\le \frac{a_{n}}{b_{n}}$ , 这表明数列 $\{\frac{a_{n}}{b_{n}}\}$ 单调减少且有下界. 则存在极限 $\lim _{n\to \infty }\frac{a_{n}}{b_{n}}=k\ge 0$ . 若 $k>0$ , 则两个级数同敛散, 结论成立. 若 $k=0$ , 由比较法的极限形式可知结论 (1), (2) 成立.

- 证 由题设可知存在 $M>0$ ，使得对一切 $n$ 都有 $|na_{n}|\le M$ 成立，即 $|a_{n}|\le \frac{M}{n}$ . 于是 $a_{n}^{2}\le \frac{M^{2}}{n^{2}}$ ，由比较法可知该级数收敛.

  - 证 设 $\{s_{n}\}$ 是 $\sum a_{n}$ 的部分和数列, 则 $a_{n+1}+a_{n+2}+\cdots +a_{2n}=S_{2n}-S_{n}\to 0$ , 故 $a_{n+1}+a_{n+2}+\cdots +a_{2n}\ge na_{2n}\to 0$ , 于是数列 $\{na_{n}\}$ 的子数列 $2na_{2n}\to 0$ . 又因 $(2n+1)a_{2n+1}\le (2n+1)a_{2n}$ , 及 $\lim _{n\to \infty }a_{n}=0$ , 则子数列 $(2n+1)a_{2n+1}\to 0$ . 综上所述有 $\lim _{n\to \infty }na_{n}=0$ .

- 证 设级数 $\sum n(a_{n-1}-a_{n})$ 的部分和数列为 $\{\sigma _{n}\}$ , 则

$$ \sigma _{n}=a_{1}+a_{2}+\ldots +a_{n-1}-na_{n}=s_{n-1}-na_{n}. $$

由(1)的结果可知 $\lim _{n\to \infty }\sigma _{n}=\lim _{n\to \infty }s_{n-1}-\lim _{n\to \infty }na_{n}=\sum a_{n}.$

- 证 因 $0\le c_{n}-b_{n}\le b_{n}-a_{n}$ , 由正项级数的比较法可知级数 $\sum (c_{n}-b_{n})$ 收敛. 因此 $\sum c_{n}=\sum (c_{n}-b_{n})+\sum b_{n}$ , 它是两个收敛级数的和, 从而也收敛.

- 证 (1) 由 $0\le \int \frac{\sqrt{x}}{1+x^{4}}dx\le \int \sqrt{x}dx=\frac{2}{3}\frac{1}{n^{\frac{3}{2}}}$ . 由比较法可知该级数收敛.

- 当 $0\le x\le \frac{\pi }{n}$ 时, $\sin x\le x\le \frac{\pi }{n}$ , 则有 $0\le \int \frac{\sin x}{1+x}dx\le \frac{\pi }{n}\int \frac{1}{1+x}dx=\frac{\pi }{n}\ln (1+\frac{\pi }{n})$ .

因 $\frac{\pi }{n}\ln (1+\frac{\pi }{n})$ 与 $\frac{1}{n^{2}}$ 是同阶无穷小，则级数 $\sum \frac{\pi }{n}\ln (1+\frac{\pi }{n})$ 收敛，从而原级数收敛.

- 证 根据 $e^{x}$ 的泰勒公式, 取 $x=1$ 可得 $e=1+\frac{1}{1!}+\frac{1}{2!}+\cdots +\frac{1}{n!}+\frac{e^{\xi _{n}}}{(n+1)!}$ , 其中 $0<\xi _{n}<1$ , 因此 $e^{\xi _{n}}<3$ . $0<e-(1+\frac{1}{1!}+\frac{1}{2!}+\cdots +\frac{1}{n!})=\frac{e^{\xi _{n}}}{(n+1)!}<\frac{3}{(n+1)!}$ . 由 $\sum \frac{1}{(n+1)!}$ 收敛, 知原正项级数收敛.

- 证 设集合 $T=\{n\in N^{+}|(a_{n})^{\frac{n}{n+1}}<2a_{n}\}$ . 当 $n\notin T$ 时, $(a_{n})^{\frac{n}{n+1}}\ge 2a_{n}$ , 则 $(a_{n})^{-\frac{1}{n+1}}\ge 2$ , 进而 $\frac{1}{2}\ge (a_{n})^{\frac{1}{n+1}}$ , 于是 $\frac{1}{2^{n}}\ge (a_{n})^{\frac{n}{n+1}}$ . 该级数 $\sum (a_{n})^{\frac{n}{n+1}}=\sum (a_{n})^{\frac{n}{n+1}}+\sum (a_{n})^{\frac{n}{n+1}}\le \sum 2a_{n}+\sum \frac{1}{2^{n}}<+\infty $ . 从而原级数收敛.

- 证 此时必有 $\lim _{n\to \infty }(a_{1}+a_{3}+\ldots +a_{2n-1})=+\infty $ ，否则正项级数 $\sum a_{2n-1}$ 收敛.由 $a_{2n}\le a_{2n-1}$ 可知 $\sum a_{2n}$ 收敛，于是 $\sum a_{n}$ 收敛，矛盾！再由 $a_{2n+1}\le a_{2n}$ ，可得

$$ 1-\frac{a_{1}-a_{2n+1}}{a_{1}+a_{3}+\cdots +a_{2n-1}}=\frac{a_{3}+a_{5}+\cdots +a_{2n+1}}{a_{1}+a_{3}+\cdots +a_{2n-1}}\le x_{n}\le \frac{a_{1}+a_{3}+\cdots +a_{2n-1}}{a_{1}+a_{3}+\cdots +a_{2n-1}}=1. $$

注意到 $\lim _{n\to \infty }\frac{a_{1}-a_{2n+1}}{a_{1}+a_{3}+\cdots +a_{2n-1}}=0$ ，由夹逼准则可知结论成立.

- 证 若 $q>1$ ，可取 $\alpha $ 使得 $q>\alpha >1$ ，则当 $n$ 充分大以后，恒有 $\ln (1/a_{n})>\alpha \ln n$ ，即 $a_{n}<\frac{1}{n^{\alpha }}$ . 由于级数 $\sum \frac{1}{n^{\alpha }}$ 收敛，故原级数收敛.

若 $q<1$ ，可取 $\alpha $ 使得 $q<\alpha <1$ ，则当 $n$ 充分大以后恒有 $\ln (1/a_{n})<\alpha \ln n$ ，即 $a_{n}>\frac{1}{n^{\alpha }}$ ，则该级数发散.

17. 答 条件收敛.

由 $\sin (\pi \sqrt{n^{2}+1})=(-1)^{n}sin[\pi (\sqrt{n^{2}+1}-n)]=(-1)^{n}\sin \frac{\pi }{\sqrt{n^{2}+1}+n}$ ，则该级数是交错级数。由莱布尼茨判别法可知该级数收敛。又 $|\sin (\pi \sqrt{n^{2}+1})|=\sin \frac{\pi }{\sqrt{n^{2}+1}+n}$ ，它与$\frac{1}{n}$ 同阶，则 $\sum |\sin (\pi \sqrt{n^{2}+1})|$ 发散. 故原级数条件收敛.

- 证 因两个正项级数 $\sum a_{n}^{2}$ 与 $\sum \frac{1}{n^{2}}$ 都收敛, 则它们的部分和都有界. 由柯西不等式可知, 正项级数 $\sum |\frac{a_{n}}{n}|$ 的部分和 $S_{n}=\sum |\frac{a_{k}}{k}|\le \sqrt{a_{1}^{2}+a_{2}^{2}+\cdots +a_{n}^{2}}\cdot \sqrt{1+\frac{1}{2^{2}}+\cdots +\frac{1}{n^{2}}}$ 也有界. 故该级数绝对收敛.

- 证 此时当 $n$ 充分大以后恒有不等式 $0<\frac{|a|}{2}<|a_{n}|<2|a|$ 成立. 于是有不等式

$$ \frac{|a_{n+1}-a_{n}|}{4a^{2}}<|\frac{1}{a_{n+1}}-\frac{1}{a_{n}}|<\frac{4}{a^{2}}|a_{n+1}-a_{n}|. $$

当 $\sum |a_{n+1}-a_{n}|$ 收敛时，由（）式右边的不等式可知 $\sum |\frac{1}{a_{n+1}}-\frac{1}{a_{n}}|$ 收敛； 当 $\sum |a_{n+1}-a_{n}|$ 发散时，由（）式左边的不等式可知 $\sum |\frac{1}{a_{n+1}}-\frac{1}{a_{n}}|$ 发散.

20. 答 收敛.

由单调有界原理知存在极限 $\lim _{n\to \infty }a_{n}=a\ge 0$ ，若 $a=0$ ，则由莱布尼茨判别法可知交错级数 $\sum (-1)^{n}a_{n}$ 收敛，矛盾！必有 $a>0$ .又因 $\lim _{n\to \infty }\sqrt[n]{(\frac{1}{a_{n}+1})^{n}}=\frac{1}{a+1}<1$ ，由根值判别法可知正项级数 $\sum (\frac{1}{a_{n}+1})^{n}$ 是收敛的.

- 证 此时 $\lim _{n\to \infty }x_{n}=0$ 则 $\lim _{n\to \infty }\cos x_{n}=1.$ 则 $\prod \cos x_{n}=\lim _{n\to \infty }\prod \cos x_{k}=\lim _{n\to \infty }\exp (\sum \ln \cos x_{k}).$ 只需证明负项级数 $\sum \ln \cos x_{k}$ 收敛即可. 因 $\lim _{n\to \infty }\frac{\ln \cos x_{n}}{x_{n}^{2}}=-\frac{1}{2}$ , 该级数与 $\sum x_{n}^{2}$ 同敛散. 则 $\sum \ln \cos x_{k}$ 收敛.

22. (1) 答 1.

由 $a_{n+2}=\int \tan ^{n}x\cdot (\sec ^{2}x-1)dx=\frac{1}{n+1}-a_{n}$ ，得 $a_{n}+a_{n+2}=\frac{1}{n+1}$ .由拆项相消法可知

$$ \sum \frac{1}{n}(a_{n}+a_{n+2})=\sum \frac{1}{n(n+1)}=\sum (\frac{1}{n}-\frac{1}{n+1})=1. $$

- 证 因 $0\le a_{n}\le a_{n}+a_{n+2}=\frac{1}{n+1}$ , 则 $\lim _{n\to \infty }a_{n}=0$ . 显然 $\{a_{n}\}$ 单调减少, 由莱布尼茨判别法知 $\sum (-1)^{n}a_{n}$ 收敛. 因 $a_{n}\ge \frac{a_{n}+a_{n+2}}{2}=\frac{1}{2(n+1)}$ , 由 $\sum \frac{1}{n+1}$ 发散可知级数 $\sum a_{n}$ 发

散. 故 $\sum (-1)^{n}a_{n}$ 条件收敛.

- 证 (2) 已得到不等式 $0\le a_{n}\le \frac{1}{n+1}$ , 于是 $0\le \frac{a_{n}}{n^{\lambda }}\le \frac{1}{n^{\lambda }(n+1)}$ . 由级数 $\sum \frac{1}{n^{\lambda }(n+1)}$ 收敛可知级数 $\sum \frac{a_{n}}{n^{\lambda }}$ 收敛.

- 证 当 $p=2$ 时, 由不等式 $|2u_{n}v_{n}|\le u_{n}^{2}+v_{n}^{2}$ 可推知 $(u_{n}\pm v_{n})^{2}\le 2u_{n}^{2}+2v_{n}^{2}$ . 由比较法可知正项级数 $\sum (u_{n}\pm v_{n})^{2}$ 收敛.

当 $p>2$ 时，因 $\lim _{n\to \infty }(u_{n}\pm v_{n})^{2}=0$ ，故当 $n$ 充分大以后恒有 $|u_{n}\pm v_{n}|\le 1$ ，从而 $(u_{n}\pm v_{n})^{p}\le $ $(u_{n}\pm v_{n})^{2}$ .此时 $\sum (u_{n}\pm v_{n})^{p}$ 绝对收敛.

24. 答 $\frac{\pi }{2}$ .

由公式 $\cot (\alpha -\beta )=\frac{\cot \alpha \cdot \cot \beta +1}{\cot \beta -\cot \alpha }$ ，可知

$$ \cot (arccotn-arccot(n+1))=\frac{n(n+1)+1}{(n+1)-n}=n^{2}+n+1. $$

从而 $arccot(n^{2}+n+1)=arccotn-arccot(n+1)$ . 由拆项相消法可知

$$ \begin{aligned} \sum arccot(n^{2}+n+1)&=\lim_{n\to \infty }\sum [arccotk-arccot(k+1)] \\ &=\lim_{n\to \infty }[arccot0-arccot(n+1)]=\frac{\pi }{2}. \end{aligned} $$

25. 答 $\sum a_{n}=\sum \frac{1}{nln^{2}n}$ .

由积分判别法(4.1节,例4.(2))可知 $\sum \frac{1}{nln^{2}n}$ 收敛, 而 $\sum a_{n}\ln n=\sum \frac{1}{nlnn}$ 发散. 26. (1) 答 收敛.

由 $\tan x$ 以 $\pi $ 为周期，则 $x_{n}=n\pi +y_{n}$ ，其中 $0\le y_{n}=\arctan x_{n}<\frac{\pi }{2}$ . 于是级数 $\sum \frac{1}{x_{n}^{2}}$ 与 $\sum \frac{1}{n^{2}}$ 同敛散. 故该级数收敛.

- 答 收敛.

由 $\tan x$ 以 $\pi $ 为周期，则 $\sqrt{x_{n}}=n\pi +y_{n}$ ，其中 $0\le y_{n}=\arctan x_{n}<\frac{\pi }{2}$ . 于是级数 $\sum \frac{1}{x_{n}}$ 与 $\sum \frac{1}{n^{2}}$ 同敛散. 故该级数收敛.

27. 答 收敛.

令 $A_{1}=\sqrt{2},A_{n}=\sqrt{2+A_{n-1}}(n=1,2,\cdots )$ ，则原级数可表示为 $\sqrt{2}+\sum \sqrt{2-A_{n}}\cdot \{A_{n}\}$ 单调增加且有上界 2，则存在极限 $\lim _{n\to \infty }A_{n}=2(1.1$ 节例 3). 再由比值判别法可知 $\lim _{n\to \infty }\frac{\sqrt{2-A_{n+1}}}{\sqrt{2-A_{n}}}=\lim _{n\to \infty }\frac{\sqrt{2-\sqrt{2+A_{n}}}}{\sqrt{2-A_{n}}}=\lim _{x\to 2}\frac{\sqrt{2-\sqrt{2+x}}}{\sqrt{2-x}}=\frac{1}{2}<1$ ，该级数收敛.

- 证 考查级数 $\sum (x_{n}-x_{n-1})$ 的敛散性. 由递推公式可知 $x_{n}\ge 2$ , 则

$$ \begin{aligned} |x_{n}-x_{n-1}|&=|\frac{1}{x_{n-1}}-\frac{1}{x_{n-2}}|=\frac{|x_{n-1}-x_{n-2}|}{x_{n-1}x_{n-2}} \\ &\le \frac{1}{4}|x_{n-1}-x_{n-2}|\le \ldots \le \frac{1}{4^{n-2}}|x_{2}-x_{1}|. \end{aligned} $$

由比较法可知级数 $\sum (x_{n}-x_{n-1})$ 绝对收敛. 因此极限 $\lim _{n\to \infty }x_{n}$ 存在, 在递推公式两端取极限可得该极限值为 $1+\sqrt{2}$ (见1.3节, 3题).

4.2 函数项级数

  - 答 开区间 $(-e,e)$ .

因

$$ \lim_{n\to \infty }\frac{|a_{n+1}|}{|a_{n}|}=\lim_{n\to \infty }\frac{1}{(1+\frac{1}{n})^{n}}=\frac{1}{e}, $$

则收敛区间为 $(-e,e)$ . 当 $x=e$ 时, 原级数为 $\sum \frac{n!}{n^{n}}e^{n}$ . 比值

$$ (\frac{(n+1)!}{(n+1)^{n+1}}e^{n+1})/(\frac{n!}{n^{n}}e^{n})=\frac{e}{(1+\frac{1}{n})^{n}}>1. $$

这表明一般项单调增加,从而不趋于零.此时级数发散.同理当x=-e时级数也发散.原级数的收敛域为 $(-e,e)$ .

- 答 区间 $[-\frac{4}{3},-\frac{2}{3})$ .

因

$$ \lim_{n\to \infty }\frac{|a_{n+1}|}{|a_{n}|}=\lim_{n\to \infty }\frac{n}{n+1}\cdot \frac{3^{n+1}+(-2)^{n+1}}{3^{n}+(-2)^{n}}=3, $$

收敛半径为 $\frac{1}{3}$ . 收敛域为 $[-\frac{4}{3},-\frac{2}{3})$ .

- 答 区间 $(-\frac{1}{2},\frac{1}{2})$ .

令 $y=x^{2}$ ，则原级数变为 $\sum \frac{(2n)!}{(n!)^{2}}y^{n}$ . 新幂级数的收敛半径为 $\frac{1}{4}$ .

当 $y=\frac{1}{4}$ 时为正项级数 $\sum \frac{(2n)!}{(n!)^{2}}\cdot \frac{1}{4^{n}}$ , 其一般项

$$ \begin{aligned} &\frac{(2n)!}{(n!)^{2}}\cdot \frac{1}{4^{n}}=\frac{(2n)!!\cdot (2n+1)!!}{(n!)^{2}}\cdot \frac{1}{4^{n}} \\ &  >\frac{(2n)!!\cdot (2n)!!}{(n!)^{2}}\cdot \frac{1}{4^{n}}=\frac{4^{n}(n!)^{2}}{(n!)^{2}}\cdot \frac{1}{4^{n}}=1\to 0. \end{aligned} $$

则新幂级数的收敛域为区间 $(-\frac{1}{4},\frac{1}{4})$ ，故原幂级数的收敛域为 $(-\frac{1}{2},\frac{1}{2})$ .

- 答 区间 $[\frac{1}{2},\frac{3}{2}]$ .

原级数 $=\sum \frac{3^{n}}{n}(x-1)^{2n-1}+\sum \frac{(-4)^{n}}{n}(x-1)^{2n-1}.$

前一个级数的收敛域为 $(1-\frac{1}{\sqrt{3}},1+\frac{1}{\sqrt{3}})$ , 后一个为 $[\frac{1}{2},\frac{3}{2}]$ . 取两个区间的交集就是原幂级数的收敛域 $[\frac{1}{2},\frac{3}{2}]$ .

  - 答 $ln4+\sum \frac{1}{n}[\frac{(-1)^{n-1}}{4^{n}}-1]x^{n},x\in [-1,1)$ .

因 $\ln (4-3x-x^{2})=\ln (4+x)(1-x)=ln4+\ln (1+\frac{x}{4})+\ln (1-x).$

由

$$ \ln (1+\frac{x}{4})=\sum \frac{1}{n}\cdot \frac{(-1)^{n-1}}{4^{n}}x^{n},x\in (-4,4], $$

$$ \ln (1-x)=-\sum \frac{1}{n}x^{n},x\in [-1,1). $$

得 $\ln (4-3x-x^{2})=ln4+\sum \frac{1}{n}[\frac{(-1)^{n-1}}{4^{n}}-1]x^{n},x\in [-1,1)$ .

- 答 $\sum (2^{n+1}-1)x^{n},x\in (-\frac{1}{2},\frac{1}{2}).$

$$ \frac{1}{2x^{2}-3x+1}=\frac{1}{(2x-1)(x-1)}=\frac{2}{1-2x}-\frac{1}{1-x}=\sum (2^{n+1}-1)x^{n},x\in (-\frac{1}{2},\frac{1}{2}). $$

- 答 $\sum \frac{(n+2)(n+1)}{2}x^{2n},x\in (-1,1).$

根据 $\frac{1}{(1-y)^{3}}=\frac{1}{2}(\frac{1}{1-y})^{''}=\frac{1}{2}\sum (n+2)(n+1)y^{n},y\in (-1,1)$ .

则

$$ \frac{1}{(1-x^{2})^{3}}=\sum \frac{(n+2)(n+1)}{2}x^{2n},x\in (-1,1). $$

- 答 $\sum \frac{(-1)^{n}2^{2n+1}}{2n+1}x^{2n+1},x\in [-\frac{1}{2},\frac{1}{2}].$

由

$$ (arctan2x)^{'}=\frac{2}{1+4x^{2}}=2\sum (-1)^{n}4^{n}x^{2n},x\in (-\frac{1}{2},\frac{1}{2}). $$

故

$$ arctan2x=\int \frac{2dt}{1+4t^{2}}=2\sum (-1)^{n}4^{n}\int t^{2n}dt=\sum \frac{(-1)^{n}2^{2n+1}}{2n+1}x^{2n+1},x\in (-\frac{1}{2},\frac{1}{2}). $$

该幂级数的收敛域为 $[-\frac{1}{2},\frac{1}{2}]$ .

  - 答 $S(x)=\frac{1+x}{(1-x)^{2}},x\in (-1,1)$ .

$$ \begin{aligned} S(x)&=\sum (2n+1)x^{n}=2\sum (n+1)x^{n}-\sum x^{n} \\ &=2(\sum x^{n+1})^{'}-\frac{1}{1-x}=\frac{2}{(1-x)^{2}}-\frac{1}{1-x}=\frac{1+x}{(1-x)^{2}}, x\in (-1,1). \end{aligned} $$

- 答 $S(x)=\frac{1+x}{(1-x)^{3}},x\in (-1,1)$ .

$$ \begin{aligned} S(x)&=\sum (n+1)nx^{n-1}-\sum nx^{n-1} \\ &=(\sum x^{n+1})^{''}-(\sum x^{n})^{'}=(\frac{1}{1-x}-x-1)^{''}-(\frac{1}{1-x}-1)^{'} \\ &=\frac{2}{(1-x)^{3}}-\frac{1}{(1-x)^{2}}=\frac{1+x}{(1-x)^{3}},x\in (-1,1). \end{aligned} $$

- 答 $S(x)={\begin{matrix} \frac{ln2-\ln (2-x)}{x}, & x\ne 0, \\ \frac{1}{2}, & x=0, \end{matrix}$ $x\in [-2,2)$ . $xS(x)=\sum \frac{x^{n}}{n2^{n}}=\sum \frac{1}{n}(\frac{x}{2})^{n}=-\ln (1-\frac{x}{2})$ .

则当 $x\ne 0$ 时，有

$$ S(x)=\frac{-\ln (1-\frac{x}{2})}{x}=\frac{ln2-\ln (2-x)}{x}. $$

当 $x=0$ 时，由和函数的连续性 $\lim _{x\to 0}S(x)=\frac{1}{2}=S(0)$ 故

$$ S(x)={\begin{matrix} \frac{ln2-\ln (2-x)}{x}, & x\ne 0, \\ \frac{1}{2}, & x=0, \end{matrix} x\in [-2,2). $$

  - 答 $\frac{5}{8}-\frac{3}{4}ln2$ .

该数项级数是幂级数 $S(x)=\sum \frac{1}{n^{2}-1}x^{n}$ 在收敛点 $x=\frac{1}{2}$ 时的值，而

$$ S(x)=\frac{1}{2}\sum \frac{1}{n-1}x^{n}-\frac{1}{2}\sum \frac{1}{n+1}x^{n}, x\in (-1,1). $$

$$ \sum \frac{1}{n-1}x^{n}=x\sum \frac{x^{n-1}}{n-1}=-xln(1-x), $$

$$ \sum \frac{1}{n+1}x^{n}=\frac{1}{x}\sum \frac{1}{n+1}x^{n+1}=\frac{-1}{x}(x+\frac{x^{2}}{2}+\ln (1-x)),x\ne 0. $$

于是

$$ S(x)=\frac{1}{2}[\frac{1}{x}(x+\frac{x^{2}}{2}+\ln (1-x))-xln(1-x)], x\ne 0. $$

故 $S(\frac{1}{2})=\frac{5}{8}-\frac{3}{4}ln2.$

- 答 $-1+cos1+ln2.$

$$ 原级数=\sum \frac{(-1)^{n}}{(2n)!}-\sum \frac{(-1)^{n}}{n}. $$

前一个级数的和为 $-1+cos1$ ，后一个级数的和为 $-ln2$ .则原级数的和为 $-1+$ $cos1+ln2$

$$ \frac{1}{\sqrt{2}}\sum (-1)^{n}[\frac{1}{(2n)!}(x-\frac{\pi }{4})^{2n}+\frac{1}{(2n+1)!}(x-\frac{\pi }{4})^{2n+1}],x\in (-\infty ,+\infty ). $$

$$ \sin x=\sin (\frac{\pi }{4}+(x-\frac{\pi }{4}))=\frac{1}{\sqrt{2}}(\cos (x-\frac{\pi }{4})+\sin (x-\frac{\pi }{4})), $$

$$ \cos (x-\frac{\pi }{4})=\sum \frac{(-1)^{n}}{(2n)!}(x-\frac{\pi }{4})^{2n},x\in (-\infty ,+\infty ); $$

$$ \sin (x-\frac{\pi }{4})=\sum \frac{(-1)^{n}}{(2n+1)!}(x-\frac{\pi }{4})^{2n+1},x\in (-\infty ,+\infty ). $$

则

$$ \sin x=\frac{1}{\sqrt{2}}\sum (-1)^{n}[\frac{1}{(2n)!}(x-\frac{\pi }{4})^{2n}+\frac{1}{(2n+1)!}(x-\frac{\pi }{4})^{2n+1}],x\in (-\infty ,+\infty ). $$

- 答 $\sum (1+\frac{1}{1!}+\frac{1}{2!}+\cdots +\frac{1}{n!})x^{n},x\in (-1,1)$ .

由幂级数的乘法则有

$$ \frac{e^{x}}{1-x}=(\sum \frac{1}{n!}x^{n})\cdot (\sum x^{n})=\sum (1+\frac{1}{1!}+\frac{1}{2!}+\ldots +\frac{1}{n!})x^{n},x\in (-1,1). $$

  - 答 $(0,+\infty )$ .

令 $y=\frac{1-x}{1+x}$ ，则幂级数 $\sum \frac{1}{2n+1}y^{n}$ 的收敛域为 $-1\le y<1$ ，即 $-1\le \frac{1-x}{1+x}<1$ ，解此不等式可得该级数的收敛域为 $(0,+\infty )$ .

- 答 $(-1,+\infty )$ .

该级数是正项级数，由根值判别法可知 $\lim _{n\to \infty }\sqrt[n]{(1+\frac{1}{n})^{-n^{2}}e^{-nx}}=e^{-x-1}$ 故当 $x>-1$ 时，该级数收敛； $x<-1$ 时，级数发散； $x=-1$ 时，该级数变为 $\sum (1+\frac{1}{n})^{-n^{2}}e^{n}$ ，一般项为 $[\frac{e}{(1+\frac{1}{n})^{n}}]^{n}>1$ ，该级数发散.综上所述，该级数的收敛域是 $(-1,+\infty )$

- 答 $(\frac{1}{e},e]$

令 $z=\ln x$ ，则原级数可变为 $\sum (-1)^{n}\frac{z^{n}}{n}$ ，该级数只在 $-1<z\le 1$ 时收敛，故原级数只在 $\frac{1}{e}<x\le e$ 时收敛.

- 答 $[0,+\infty )$ .

该级数是正项级数，由比值判别法可知 $\lim _{n\to \infty }\frac{e^{-(n+1)x}}{\frac{1+(n+1)^{2}}{e^{-nx}}}$ $=e^{-x}$ ，因此当 $x<0$ 时级数发散，当 $x>0$ 时级数收敛，当 $x=0$ 时，原级数为收敛级数 $\sum \frac{1}{1+n^{2}}.$

- 答 $(-\frac{1}{2},\frac{1}{2}]$ .

设一般项为 $u_{n}(x)$ ，则

$$ \lim_{n\to \infty }|\frac{u_{n+1}(x)}{u_{n}(x)}|=\lim_{n\to \infty }|\frac{8^{n+1}nln(n^{3}+n)}{8^{n}(n+1)ln[(n+1)^{3}+(n+1)]}\cdot x^{3}|=8|x|^{3}. $$

收敛区间为 $(-\frac{1}{2},\frac{1}{2})$ .

当 $x=\frac{1}{2}$ 时，级数为 $\sum \frac{(-1)^{n}4}{nln(n^{3}+n)}$ ，根据莱布尼茨判别法可知这个级数是收敛的。

当 $x=-\frac{1}{2}$ 时，级数为正项级数 $\sum \frac{4}{nln(n^{3}+n)}$ 。当 $n$ 充分大之后，由于

$$ \frac{4}{nln(n^{3}+n)}\ge \frac{4}{nlnn^{4}}=\frac{1}{nlnn}, $$

根据积分判别法可知级数 $\sum \frac{1}{nlnn}$ 是发散的, 从而级数 $\sum \frac{4}{nln(n^{3}+n)}$ 发散. 该幂级数的收敛域为 $(-\frac{1}{2},\frac{1}{2}]$ .

- 答 $1-2x+\frac{7}{2}x^{2}-\frac{7}{6}\cdot \frac{4x^{3}+3x^{4}}{(1+x)^{2}},x\in (-1,1)$ .

此时 $a_{n}=(-1)^{n}\frac{7}{6}(n+1)(n=2,3,\cdots )$ . 则该级数为

$$ \begin{aligned} S(x)&=1-2x+\frac{7}{2}x^{2}+\sum \frac{7}{6}(-1)^{n}(n+1)x^{n} \\ &=1-2x+\frac{7}{2}x^{2}+(\sum \frac{7}{6}(-1)^{n}x^{n+1})^{'}=1-2x+\frac{7}{2}x^{2}+\frac{7}{6}(-x^{4}\sum (-1)^{m}x^{m})^{'} \\ &=1-2x+\frac{7}{2}x^{2}-\frac{7}{6}(\frac{x^{4}}{1+x})^{'}=1-2x+\frac{7}{2}x^{2}-\frac{7}{6}\cdot \frac{4x^{3}+3x^{4}}{(1+x)^{2}},x\in (-1,1). \end{aligned} $$

- 答 ln2.

用拆项相消法直接求和，则有

$$ \begin{array}{l} =\sum \ln \{\frac{(1+(n-1)x)}{(1+2(n-1)x)}/\frac{(1+nx)}{(1+2nx)}\}=\sum (\ln \frac{1+(n-1)x}{1+2(n-1)x}-\ln \frac{1+nx}{1+2nx}) \\ =-\lim_{n\to \infty }\ln \frac{1+nx}{1+2nx}=ln2. \end{array} $$

- 答 $-2^{100}(100)!$ .

将 $f(x)$ 展开为麦克劳林级数

$$ f(x)=\frac{1-2x}{1-(2x)^{3}}=\sum 2^{3n}x^{3n}-\sum 2^{3n+1}x^{3n+1}. $$

幂级数的系数 $a_{m}=\frac{f^{(m)}(0)}{m!}$ ，当 $m=100=3\times 33+1$ 时，幂级数的系数为 $-2^{100}$ ，从而 $f^{(100)}(0)=-2^{100}(100)!$ .

4.3 综合题

- 答 2.

此时有 $(1-x-x^{2})f(x)=1$ ，在等式两端求 $n$ 阶导数，由高阶导数的莱布尼茨公式得

$$ (1-x-x^{2})f^{(n)}(x)-n(1+2x)f^{(n-1)}(x)-n(n-1)f^{(n-2)}(x)=0. $$

令 $x=0$ ，则有

$$ f^{(n)}(0)-nf^{(n-1)}(0)-n(n-1)f^{(n-2)}(0)=0. $$

于是有递推公式

$$ \frac{f^{(n)}(0)}{n!}=\frac{nf^{(n-1)}(0)}{n!}+\frac{n(n-1)f^{(n-2)}(0)}{n!}, $$

即 $a_{n}=a_{n-1}+a_{n-2}$ ，或 $a_{n+1}=a_{n+2}-a_{n}$

因 $a_{0}=1,a_{1}=1$ ，由数学归纳法可推知 $a_{n}>n$ ，则 $\lim _{n\to \infty }a_{n}=+\infty $ 。由拆项相消法可得

$$ \sum \frac{a_{n+1}}{a_{n}a_{n+2}}=\sum \frac{a_{n+2}-a_{n}}{a_{n}a_{n+2}}=\sum (\frac{1}{a_{n}}-\frac{1}{a_{n+2}})=\lim_{n\to \infty }(\frac{1}{a_{0}}-\frac{1}{a_{n+1}}+\frac{1}{a_{1}}-\frac{1}{a_{n+2}})=2. $$

- 证 先用数学归纳法证明部分和 $S_{n}=\sum \frac{1}{u_{i}}=1-\frac{1}{u_{n+1}-1}$ .

当 $n=1$ 时结论显然成立. 假定 $n=k$ 时结论成立. 注意到 $u_{n}-1=u_{n-1}(u_{n-1}-1)$ , 则

$$ S_{k+1}=\sum \frac{1}{u_{i}}=1-\frac{1}{u_{k+1}-1}+\frac{1}{u_{k+1}}=1-\frac{1}{u_{k+1}(u_{k+1}-1)}=1-\frac{1}{u_{k+2}-1}. $$

由 $u_{n+1}-u_{n}=(u_{n}-1)^{2}\ge 0$ 可知数列 $\{u_{n}\}$ 是单调增加的，并有 $u_{n}\ge 2$ ，又因

$$ u_{n}-1=u_{n-1}(u_{n-1}-1)=\ldots =u_{n-1}u_{n-2}\ldots u_{1}(u_{1}-1)>2^{n-1}, $$

则 $\lim _{n\to \infty }u_{n}=\infty $ 故 $\lim _{n\to \infty }S_{n}=1$ ，得证.

- 答 1.

设 $a_{n}=1+\frac{1}{2}+\ldots +\frac{1}{n}$ ，则该级数的一般项为 $\frac{a_{n}}{(n+1)(n+2)}$ ，其部分和设为 $S_{n}$

当 $n\ge 2$ 时， $S_{n}=\sum \frac{a_{k}}{(k+1)(k+2)}=\sum (\frac{a_{k}}{(k+1)}-\frac{a_{k}}{(k+2)})$ $=(\frac{a_{1}}{2}-\frac{a_{1}}{3})+(\frac{a_{2}}{3}-\frac{a_{2}}{4})+(\frac{a_{3}}{4}-\frac{a_{3}}{5})+\cdots $ $+(\frac{a_{n-1}}{n}-\frac{a_{n-1}}{n+1})+(\frac{a_{n}}{n+1}-\frac{a_{n}}{n+2})$ $=\frac{a_{1}}{2}+\frac{a_{2}-a_{1}}{3}+\frac{a_{3}-a_{2}}{4}+\frac{a_{4}-a_{3}}{5}+\cdots +\frac{a_{n}-a_{n-1}}{n+1}-\frac{a_{n}}{n+2}$ $=\frac{1}{2\times 1}+\frac{1}{3\times 2}+\frac{1}{4\times 3}+\frac{1}{5\times 4}+\cdots +\frac{1}{(n+1)n}-\frac{a_{n}}{n+2}$ $=1-\frac{1}{n+1}-\frac{a_{n}}{n+2}$ .

由施笃兹定理(见第1章内容要点)可知 $\lim _{n\to \infty }\frac{a_{n}}{n+2}=0.$ 于是 $\lim _{n\to \infty }S_{n}=1.$

  - 答 收敛. 用根值判别法可得 $\lim _{n\to \infty }\sqrt[n]{(\cos \frac{1}{n})^{n^{3}}}=e^{-\frac{1}{2}}<1.$

- 答 发散. 该级数是收敛级数 $\sum \tan ^{2}\frac{1}{n}$ 与发散级数 $\sum \sin \frac{1}{n}$ 的差.

- 答 发散. 一般项的极限 $\lim _{n\to \infty }(1+\frac{1}{n})^{n^{2}}e^{-n}=\lim _{n\to \infty }\frac{\exp (n^{2}[\frac{1}{n}-\frac{1}{2n^{2}}+o(\frac{1}{n^{2}})])}{e^{n}}=\frac{1}{\sqrt{e}}\ne 0.$

- 答 收敛. 因 $n\to \infty $ 时, $n^{3}e^{-\sqrt{n}}$ 是 $\frac{1}{n^{2}}$ 的高阶无穷小.

- 答 发散. 因 $\lim _{n\to \infty }(\sqrt[n]{a}-\sqrt[n]{b})/\frac{1}{n}=\ln \frac{a}{b}\ne 0.$

- 答 发散. 因 $\lim _{n\to \infty }\sqrt[n]{n}=1$ , 则 $\frac{1}{n\sqrt[n]{n}}$ 与 $\frac{1}{n}$ 同阶.

*5. 证 考虑 $B_{n}(log_{n}2)$ 中的第 $k$ 项

$$ 0<k^{log_{n}2}=(e^{\frac{\ln k}{\ln n}})^{ln2}\le (e^{\frac{\ln n}{\ln n}})^{ln2}=2,k=1,2,\ldots ,n. $$

从而 $B_{n}(log_{n}2)\le 2n.$ 则

$$ 0\le \frac{B_{n}(log_{n}2)}{(nlog_{2}n)^{2}}\le \frac{2}{n(log_{2}n)^{2}}=\frac{2\ln ^{2}2}{n(\ln n)^{2}}. $$

根据积分判别法可知级数 $\sum \frac{1}{n(\ln n)^{2}}$ 是收敛的(4.1节例4,(2)). 从而原级数收敛.

*6. 证 若 $\sum \frac{n}{p_{1}+p_{2}+\cdots +p_{n}}$ 收敛，由不等式

$$ \frac{1}{p_{n}}<\frac{n}{p_{1}+p_{2}+\cdots +p_{n}} $$

知 $\sum \frac{1}{p_{n}}$ 收敛.

若 $\sum \frac{n}{p_{1}+p_{2}+\cdots +p_{n}}$ 发散，由不等式

$$ \frac{2n}{p_{1}+p_{2}+\cdots +p_{2n}}\le \frac{2n}{p_{n+1}+\cdots +p_{2n}}\le \frac{2}{p_{n+1}}, $$

及

$$ \frac{2n+1}{p_{1}+p_{2}+\cdots +p_{2n+1}}\le \frac{2n}{p_{1}+p_{2}\cdots +p_{2n}}+\frac{1}{p_{1}+p_{2}\cdots +p_{2n}}\le \frac{2}{p_{n+1}}+\frac{1}{p_{n}}, $$

知 $\sum \frac{1}{p_{n}}$ 发散.

- 答 $\sum \frac{1}{F_{n}}$ 收敛. 而 $\sum \frac{1}{\ln F_{n}}$ 发散.

显然 $F_{n}>0$ 且 $\{F_{n}\}$ 单调增加.因此

$$ F_{n}=F_{n-1}+F_{n-2}\le 2F_{n-1}\le \ldots \le 2^{n-1}F_{1}=2^{n-1}; $$

又有 $F_{n-1}\le 2F_{n-2}$ ，即 $F_{n-2}\ge \frac{1}{2}F_{n-1}$ ，则

$$ F_{n}\ge \frac{3}{2}F_{n-1}\ge \ldots \ge (\frac{3}{2})^{n-1} F_{1}=(\frac{3}{2})^{n-1}. $$

故有 $(\frac{3}{2})^{n-1}<F_{n}<2^{n-1}$ . 于是有不等式

$$ 0<\frac{1}{F_{n}}\le (\frac{2}{3})^{n-1} 及 \frac{1}{\ln F_{n}}\ge \frac{1}{(n-1)ln2} $$

成立．根据比较法知 $\sum \frac{1}{F_{n}}$ 收敛，而 $\sum \frac{1}{\ln F_{n}}$ 发散.

*8. 证 若 $p_{n}\to \infty $ ，原级数 $=\sum (\frac{1}{p_{n-1}^{a}}-\frac{p_{n-1}}{p_{n}}\cdot \frac{1}{p_{n-1}^{a}})$ .

考虑交错级数

$$ \frac{1}{p_{0}^{\alpha }}-\frac{p_{0}}{p_{1}}\frac{1}{p_{0}^{\alpha }}+\frac{1}{p_{1}^{\alpha }}-\frac{p_{1}}{p_{2}}\frac{1}{p_{1}^{\alpha }}+\ldots +\frac{1}{p_{n-1}^{\alpha }}-\frac{p_{n-1}}{p_{n}}\cdot \frac{1}{p_{n-1}^{\alpha }}+\ldots . $$

因

$$ (\frac{p_{n-1}}{p_{n}}\cdot \frac{1}{p_{n-1}^{\alpha }}/\frac{1}{p_{n}^{\alpha }})=(\frac{p_{n-1}}{p_{n}})^{1-\alpha }>1, $$

则 $\frac{p_{n-1}}{p_{n}}\cdot \frac{1}{p_{n-1}^{\alpha }}\ge \frac{1}{p_{n}^{\alpha }}$ ，并有 $\frac{1}{p_{n-1}^{\alpha }}\ge \frac{p_{n-1}}{p_{n}}\cdot \frac{1}{p_{n-1}^{\alpha }}$ .又因

$$ \lim_{n\to \infty }\frac{1}{p_{n-1}^{\alpha }}=\lim_{n\to \infty }\frac{p_{n-1}}{p_{n}}\cdot \frac{1}{p_{n-1}^{\alpha }}=0, $$

根据莱布尼茨判别法该交错级数收敛,故原级数收敛.

若 $p_{n}\to A<+\infty $ ，此时 $A>0$ 且数列 $\{\frac{1}{p_{n}p_{n-1}^{a}}\}$ 有界，存在常数 $M>0$ 使得不等式 $\frac{p_{n}-p_{n-1}}{p_{n}p_{n-1}^{a}}\le M(p_{n}-p_{n-1})$ 成立。由拆项相消法可知正项级数 $\sum M(p_{n}-p_{n-1})$ 收敛，则原级数收敛。

*9. (1) 证 此时 $\{S_{n}\}$ 单调增加，且 $S_{n}\to +\infty (n\to \infty )$ . 对于任意的 $n$ ，考虑余项

$$ \sum \frac{u_{k}}{S_{k}}\ge \sum \frac{u_{k}}{S_{k}}\ge \frac{1}{S_{n+p}}\sum u_{k}=\frac{S_{n+p}-S_{n}}{S_{n+p}}=1-\frac{S_{n}}{S_{n+p}}. $$

当 $p$ 充分大时， $\frac{S_{n}}{S_{n+p}}<\frac{1}{2}$ . 于是 $\sum \frac{u_{k}}{S_{k}}\ge \frac{1}{2}$ ，这表明级数的余项不趋于零，从而级数发散.

- 证 由 $\{S_{n}\}$ 单调增加可知

$$ \sum \frac{u_{k}}{S_{k}^{2}}\le \sum \frac{S_{k}-S_{k-1}}{S_{k}S_{k-1}}\le \sum (\frac{1}{S_{k-1}}-\frac{1}{S_{k}})=\frac{1}{S_{1}}-\frac{1}{S_{n}}<\frac{1}{u_{1}}. $$

故正项级数 $\sum \frac{u_{n}}{S_{n}^{2}}$ 的部分和有上界, 从而收敛.

*10. 证 由 $\{u_{n}\}$ 单调增加, 则所给级数为正项级数. 设部分和 $S_{n}=\sum (1-\frac{u_{k}}{u_{k+1}})$ .

(充分性)如果 $\{u_{n}\}$ 有界，则存在M>0，对于所有的n都有 $u_{n}\le M$ ，则

$$ S_{n}=(\frac{u_{2}-u_{1}}{u_{2}})+(\frac{u_{3}-u_{2}}{u_{3}})+\ldots +(\frac{u_{n+1}-u_{n}}{u_{n+1}})\le \frac{u_{n+1}-u_{1}}{u_{2}}\le \frac{1}{u_{2}}(M-u_{1}). $$

这表明部分和有上界，从而级数收敛.

(必要性)反证法. 如果级数收敛而 $\{u_{n}\}$ 无界, 则 $\lim _{n\to \infty }u_{n}=+\infty $ . 于是对于任意固定的正整数 $n_{0}$ , 存在 $n>n_{0}$ , 使得 $u_{n}>2u_{n_{0}}$ . 考虑余项

$$ \sum (1-\frac{u_{k}}{u_{k+1}})\ge \sum (1-\frac{u_{k}}{u_{k+1}})\ge \frac{u_{n}-u_{n_{0}}}{u_{n}}\ge \frac{1}{2}. $$

由 $n_{0}$ 的任意性，这表明数列的余项不趋于零，即该级数发散，矛盾！

- 证 设 $a_{n}=\sum \frac{c_{n}}{k^{2}+n^{2}}$ , 只需证明正项级数 $\sum a_{n}$ 收敛. 因

$$ 0\le a_{n}=\frac{c_{n}}{n^{2}}\sum \frac{1}{(\frac{k}{n})^{2}+1}\le \frac{c_{n}}{n^{2}}\sum \int \frac{dx}{(\frac{x}{n})^{2}+1}=\frac{c_{n}}{n^{2}}\int \frac{dx}{(\frac{x}{n})^{2}+1}\le \frac{c_{n}}{n}\cdot \frac{\pi }{2}, $$

由 $\sum \frac{c_{n}}{n}$ 收敛可知 $\sum a_{n}$ 收敛.

- 证 取实数 $b$ 满足 $0<b<a$ , 则存在 $N$ , 当 $n>N$ 时就有, $a_{n}=\frac{u_{n}v_{n}}{u_{n+1}}-v_{n+1}>b$ , 即 $u_{n}v_{n}-v_{n+1}u_{n+1}>bu_{n+1}>0$ . 这表明当 $n>N$ 时, 数列 $\{u_{n}v_{n}\}$ 单调减少并有下界 0 , 则极限 $\lim _{n\to \infty }u_{n}v_{n}$ 存在. 由拆项相消法知, 正项级数 $\sum (u_{n}v_{n}-u_{n+1}v_{n+1})$ 收敛. 故级数 $\sum u_{n}$ 收敛.

*13. (1) 答 0.

$$ \begin{aligned} \frac{a_{1}+2a_{2}+\cdots +na_{n}}{n}&=\frac{S_{n}+S_{n}-S_{1}+S_{n}-S_{2}+\cdots +S_{n}-S_{n-1}}{n} \\ &=S_{n}-\frac{S_{1}+S_{2}+\cdots +S_{n-1}}{n}=S_{n}-\frac{S_{1}+S_{2}+\cdots +S_{n-1}}{n-1}\cdot \frac{n-1}{n}. \end{aligned} $$

由极限的平均值定理(1.1节,例2)可知

$$ \lim_{n\to \infty }\frac{S_{1}+S_{2}+\cdots +S_{n-1}}{n-1}=S. $$

则

$$ \lim_{n\to \infty }\frac{a_{1}+2a_{2}+\cdots +na_{n}}{n}=S-S=0. $$

- 答 S.

$$ \frac{a_{1}+2a_{2}+\cdots +na_{n}}{n(n+1)}=\frac{a_{1}+2a_{2}+\cdots +na_{n}}{n}-\frac{a_{1}+2a_{2}+\cdots +na_{n}}{n+1} $$

$$ =\frac{a_{1}+2a_{2}+\cdots +na_{n}}{n}-\frac{a_{1}+2a_{2}+\cdots +na_{n}+(n+1)a_{n+1}}{n+1}+a_{n+1}. $$

令 $b_{n}=\frac{a_{1}+2a_{2}+\cdots +na_{n}}{n}$ ，则 $b_{n}\to 0$ ，并有

$$ \frac{a_{1}+2a_{2}+\cdots +na_{n}}{n(n+1)}=b_{n}-b_{n+1}+a_{n+1}. $$

再由拆项相消可知

$$ \sum \frac{a_{1}+2a_{2}+\cdots +na_{n}}{n(n+1)}=b_{1}+\sum a_{n+1}=\sum a_{n}=S. $$

- 证 令 $M_{n}=(3+\sqrt{5})^{n}+(3-\sqrt{5})^{n}$ , 则由二项式展开式

$$ M_{n}=\sum C_{n}^{k}3^{n-k}(\sqrt{5})^{k}+\sum (-1)^{k}C_{n}^{k}3^{n-k}(\sqrt{5})^{k}=\sum [1-(-1)^{k}]C_{n}^{k}3^{n-k}(\sqrt{5})^{k}, $$

知 $M_{n}$ 是偶数. 事实上, 在此和式中, 当 $k$ 取奇数时 $M_{n}$ 中的项为零; 而当 $k$ 为偶数时, $M_{n}$ 中的项均为偶数. 于是

$$ 原级数=\sum \sin \pi [M_{n}-(3-\sqrt{5})^{n}]=-\sum \sin \pi (3-\sqrt{5})^{n}. $$

注意 $0<3-\sqrt{5}<1$ ，则

$$ 0<\sin \pi (3-\sqrt{5})^{n}\le \pi (3-\sqrt{5})^{n}. $$

而正项级数 $\sum \pi (3-\sqrt{5})^{n}$ 收敛。由比较法可知原级数收敛。

- 答 收敛.

由泰勒公式，当 $x\to 0$ 时， $\ln (1+x)=x-\frac{1}{2}x^{2}+o(x^{2})$ ，则

$$ \begin{aligned} \frac{1}{\sqrt{n}}-\sqrt{\ln (1+\frac{1}{n})}&=\sqrt{\frac{1}{n}}-\sqrt{\ln (1+\frac{1}{n})}=\frac{\frac{1}{n}-\ln (1+\frac{1}{n})}{\sqrt{\frac{1}{n}}+\sqrt{\ln (1+\frac{1}{n})}} \\ &=\frac{\frac{1}{2}\cdot \frac{1}{n^{2}}+o(\frac{1}{n^{2}})}{\sqrt{\frac{1}{n}}+\sqrt{\ln (1+\frac{1}{n})}}=\frac{\frac{1}{2}\cdot \frac{1}{n\sqrt{n}}+o(\frac{1}{n\sqrt{n}})}{1+\sqrt{nln(1+\frac{1}{n})}}. \end{aligned} $$

当 $n\to \infty $ 时，一般项与 $\frac{1}{n\sqrt{n}}$ 同阶。因此原级数绝对收敛。

*16. 证 (1) 当 $p>1$ 时, $|\ln (1+\frac{(-1)^{n}}{n^{p}})|$ 与 $\frac{1}{n^{p}}$ 同阶, 则该级数绝对收敛.

- 当 $\frac{1}{2}<p\le 1$ 时，由泰勒公式

$$ \ln (1+\frac{(-1)^{n}}{n^{p}})=\frac{(-1)^{n}}{n^{p}}-\frac{1}{2n^{2p}}+o(\frac{1}{n^{2p}}). $$

$$ 原级数=\sum \frac{(-1)^{n}}{n^{p}}-\sum \frac{1}{2n^{2p}}+\sum o(\frac{1}{n^{2p}}), $$

它是两个绝对收敛的级数与一个条件收敛级数的和，则原级数条件收敛.

- 当 $0<p\le \frac{1}{2}$ 时，设 m 是使得 $mp\ge 1$ 的最小正整数，则 $m\ge 2$ ，并有 $(m+1)p>1$ . 由 m 阶泰勒公式

$$ \ln (1+\frac{(-1)^{n}}{n^{p}})=\frac{(-1)^{n}}{n^{p}}-\frac{1}{2n^{2p}}+\frac{(-1)^{n}}{3n^{3p}}+\ldots +(-1)^{m-1}\frac{(-1)^{mn}}{mn^{mp}}+o(\frac{1}{n^{(m+1)p}}), $$

因此该级数可以表示为有限个收敛级数的和，与有限个发散的正项级数 $(如\sum \frac{1}{2n^{2p}}发散)$ 的差，故该级数发散.

- 答 只有当 $\alpha =1$ 。时该级数才收敛。

当 $\alpha =1$ 时，级数为

$$ 1-\frac{1}{2}+\frac{1}{3}-\frac{1}{4}+\frac{1}{5}-\frac{1}{6}+\ldots $$

由莱布尼茨判别法可知它收敛.

当 $a>1$ 时，级数 $\frac{1}{2^{a}}+\frac{1}{4^{a}}+\frac{1}{6^{a}}+\cdots $ 收敛，而级数 $1+\frac{1}{3}+\frac{1}{5}+\cdots $ 发散，此时原级数是发散级数与收敛级数的差，则原级数发散.

当 $\alpha <1$ 时，此时级数 $\sum \frac{1}{(2n)^{n}}$ 发散. 因

$$ \lim_{n\to \infty }[(\frac{1}{(2n)^{a}}-\frac{1}{2n-1})/\frac{1}{(2n)^{a}}]=1, $$

故正项级数 $\sum (\frac{1}{(2n)^{a}}-\frac{1}{2n-1})$ 发散. 假若原级数收敛, 则该正项级数必收敛, 矛盾! 因此原级数必发散.

18. 证 显然有

$$ u_{1}\ge u_{2}\ge u_{3}\ge \ldots \ge u_{n}\ge u_{n+1}\ge \ldots \ge 0. $$

则若某一个 $u_{n}=0$ ，其后继项皆为零.因 $\sum u_{n}$ 收敛，其余项趋于零，则可选择 $p$ 使得余项 $\sum u_{n}<1.$ 于是

$$ u_{p}=\sum u_{n}^{2}\le \sum u_{p}u_{n}\le u_{p}\sum u_{n}\le u_{p}. $$

这个不等式只有在 $u_{p}=0$ 时成立. 因此, $u_{p-1}=\sum u_{n}^{2}=0$ , 依次类推可得 $u_{1}=u_{2}=\ldots =u_{p-2}=0$ , 故结论成立.

*19. 答 $ln2-\frac{1}{2}$ .

由 $\frac{(-1)^{i+j}}{i+j}=-\int x^{i+j-1}dx$ ，则

$$ \begin{aligned} S_{mn}&=-\int (\sum \sum x^{i+j-1})dx=-\int (\sum x^{i}\sum x^{j-1})dx=-\int \frac{x(1-x^{m})(1-x^{n})}{(1-x)^{2}}dx \\ &=-\int \frac{x}{(1-x)^{2}}dx+\int \frac{x^{m+1}}{(1-x)^{2}}dx+\int \frac{x^{n+1}}{(1-x)^{2}}dx-\int \frac{x^{m+n+1}}{(1-x)^{2}}dx \\ &=-\int \frac{x}{(1-x)^{2}}dx+I_{m}+I_{n}-I_{mn}. \end{aligned} $$

又因

$$ |I_{m}|=|\int \frac{x^{m+1}}{(1-x)^{2}}dx|\le \int |x|^{m+1}dx=\frac{1}{m+2}\to 0,(m\to \infty ). $$

同理， $|I_{n}|\to 0,|I_{mn}|\to 0(m,n\to \infty )$ ，故

$$ \lim_{m,n\to \infty }S_{mn}=-\int \frac{x}{(1-x)^{2}}dx=ln2-\frac{1}{2}. $$

  - 证 先证不动点的存在性. 任取 $x_{1}\in (-\infty ,+\infty )$ , 令 $x_{n+1}=f(x_{n})(n=1,2,\cdots )$ , 则

$$ |x_{n+1}-x_{n}|=|f(x_{n})-f(x_{n-1})|\le \alpha |x_{n}-x_{n-1}|\le \ldots \le a^{n-1}|x_{2}-x_{1}|. $$

注意到 $0<\alpha <1$ ，可知级数 $\sum (x_{n}-x_{n-1})$ 绝对收敛.于是数列 $\{x_{n}\}$ 收敛.设 $x_{0}=\lim _{n\to \infty }x_{n}$ 再由 $f(x)$ 的连续性可知

$$ x_{0}=\lim_{n\to \infty }x_{n}=\lim_{n\to \infty }f(x_{n-1})=f(x_{0}), $$

即 $x_{0}$ 是 $f(x)$ 的一个不动点.

再证不动点的唯一性. 设 $\hat{x}_{0}=f(\hat{x}_{0})$ 也是 $f(x)$ 的一个不动点. 则

$$ |\hat{x}_{0}-x_{0}|=|f(\hat{x}_{0})-f(x_{0})|\le a|\hat{x}_{0}-x_{0}|. $$

注意到 $0<\alpha <1$ ，这个不等式只有在 $|\hat{x}_{0}-x_{0}|=0$ 时才成立，即 $\hat{x}_{0}=x_{0}$ .

- 证 由拉格朗日中值定理可知, 对任何 x, y 都有

$$ |f(x)-f(y)|=|f^{'}(\xi )|•|x-y|\le \alpha |x-y|. $$

由(1)的证明可知存在极限 $\lim _{n\to \infty }x_{n}=x_{0}$ ，它是 $f(x)$ 唯一的不动点且这个不动点不依赖于初始值 $x_{1}$

- 证 由泰勒公式

$$ f(x)=f(0)+f^{'}(0)x+\frac{f^{''}(\xi )}{2}x^{2}, $$

其中 $\xi $ 介于0与 $x$ 之间.由题设条件易证 $f(0)=f^{'}(0)=0$ ，则

$$ f(\frac{1}{n})=\frac{f^{''}(\xi _{n})}{2!}\cdot \frac{1}{n^{2}}, $$

其中 $0<\xi _{n}<\frac{1}{n}$ . 由 $f^{''}(x)$ 的连续性可知它在 $x=0$ 的某个邻域内有界, 即, 在这个邻域中存在 $M>0$ 使得 $|f^{''}(x)|\le M$ . 于是当 $n$ 充分大以后就有 $|f(\frac{1}{n})|\le \frac{M}{2}\cdot \frac{1}{n^{2}}$ . 这表明级数 $\sum f(\frac{1}{n})$ 绝对收敛.

- 证 易证 $f(0)=0,f^{'}(0)=a>0$ . 由导函数的连续性可知, 存在 $x=0$ 的一个邻域使得 $f^{'}(x)>k>0$ , 其中 $0<k<a$ , 这表明 $f(x)$ 在此邻域中单调增加. 因此当 $n$ 充分大以后 $f(\frac{1}{n})$ 单调减少且 $\lim _{n\to \infty }f(\frac{1}{n})=0$ . 由莱布尼茨判别法可知级数 $\sum (-1)^{n}f(\frac{1}{n})$ 收敛.

利用泰勒公式 $f(\frac{1}{n})=\frac{f^{'}(\xi _{n})}{n}$ ，其中 $0<\xi _{n}<\frac{1}{n}$ . 当 $n$ 充分大以后就有 $f^{'}(\xi _{n})>k>0$ ，于是 $f(\frac{1}{n})>\frac{k}{n}$ . 由比较法可知正项级数 $\sum f(\frac{1}{n})$ 发散.

- 证 只需证明级数 $\sum (x_{n+1}-x_{n})$ 收敛即可(4.1节例8). 由拉格朗日中值定理

$$ \begin{aligned} |x_{n+1}-x_{n}|=&|\cos x_{n}-\cos x_{n-1}|=|\sin \xi _{n}|\cdot |x_{n}-x_{n-1}| \\ =&\ldots =|\sin \xi _{n}|\cdot |\sin \xi _{n-1}|\cdot \ldots \cdot |\sin \xi _{2}\cdot |\cdot |x_{2}-x_{1}|, \\ &-1\le \xi _{k}\le 1, k=2,3,\ldots ,n. \end{aligned} $$

其中

由 $|\sin \xi _{k}|\le sin1<1$ 可知 $|x_{n+1}-x_{n}|\le |sin1|^{n-1}\cdot |x_{2}-x_{1}|$ . 这表明级数 $\sum (x_{n+1}-x_{n})$ 绝对收敛. 因此极限 $\lim _{n\to \infty }x_{n}$ 存在.

24. 证 考虑级数

$$ \sum (x_{n}-x_{n-1})=\sum (\frac{1}{\sqrt{n}}-2\sqrt{n}+2\sqrt{n-1}) $$

的敛散性. 因一般项

$$ \frac{1}{\sqrt{n}}-2\sqrt{n}+2\sqrt{n-1}=\frac{-1}{\sqrt{n}(\sqrt{n}+\sqrt{n-1})^{2}}, $$

当 $n\to \infty $ 时它与 $\frac{1}{n\sqrt{n}}$ 同阶. 则该级数绝对收敛, 从而 $\lim _{n\to \infty }x_{n}$ 存在.

- 证 设所给级数的部分和为 $\{\sigma _{n}\}$ , 级数 $ln2=\sum (-1)^{n-1}\frac{1}{n}$ 的部分和设为 $\{s_{n}\}$ , $l_{n}=1+\frac{1}{2}+\frac{1}{3}+\cdots +\frac{1}{n}(n=1,2,\cdots )$ . 则

$$ \begin{aligned} \sigma _{3n}&=1+\frac{1}{3}-\frac{1}{2}+\frac{1}{5}+\frac{1}{7}-\frac{1}{4}+\frac{1}{9}+\frac{1}{11}-\frac{1}{6}+\ldots +\frac{1}{4n-3}+\frac{1}{4n-1}-\frac{1}{2n} \\ &=(1+\frac{1}{3}+\frac{1}{5}+\ldots +\frac{1}{4n-3}+\frac{1}{4n-1})-(\frac{1}{2}+\frac{1}{4}+\frac{1}{6}+\ldots +\frac{1}{2n}) \\ &=(1+\frac{1}{2}+\frac{1}{3}+\ldots +\frac{1}{4n-1}+\frac{1}{4n})-(\frac{1}{2}+\frac{1}{4}+\frac{1}{6}\ldots +\frac{1}{4n}) \\ &-(\frac{1}{2}+\frac{1}{4}+\frac{1}{6}+\ldots +\frac{1}{2n}) \\ &=l_{4n}-\frac{1}{2}l_{2n}-\frac{1}{2}l_{n}=(l_{4n}-l_{2n})+\frac{1}{2}(l_{2n}-l_{n}). \end{aligned} $$

因 $l_{2n}-l_{n}=s_{2n},l_{4n}-l_{2n}=s_{4n}$ （参看4.1节，例6），于是

$$ \lim_{n\to \infty }\sigma _{3n}=\lim_{n\to \infty }(s_{4n}+\frac{1}{2}s_{2n})=\frac{3}{2}ln2. $$

又因

$$ \sigma _{3n+1}=\sigma _{3n}+\frac{1}{4n+1}, \sigma _{3n+2}=\sigma _{3n}+\frac{1}{4n+1}-\frac{1}{4n+3}, $$

则有 $\lim _{n\to \infty }\sigma _{3n+1}=\lim _{n\to \infty }\sigma _{3n+2}=\frac{3}{2}ln2$ ，因此 $\lim _{n\to \infty }\sigma _{n}=\frac{3}{2}ln2.$

*26. 证 由拉格朗日中值定理可知, 存在 $\xi _{n}$ 满足 $\frac{1}{\sqrt[p]{n+1}}<\xi _{n}<\frac{1}{\sqrt[p]{n}}$ , 使得

$$ \frac{1}{(n+1)\sqrt[p]{n}}=\frac{n^{1-\frac{1}{p}}}{(n+1)n}=n^{\frac{p-1}{p}}[(\frac{1}{\sqrt[p]{n}})^{p}-(\frac{1}{\sqrt[p]{n+1}})^{p}]=n^{\frac{p-1}{p}}p(\frac{1}{\sqrt[p]{n}}-\frac{1}{\sqrt[p]{n+1}})\xi _{n}^{p-1}. $$

又因

$$ n^{\frac{p-1}{p}}\xi _{n}^{p-1}=(\sqrt[p]{n}\xi _{n})^{p-1}<(\sqrt[p]{n}\frac{1}{\sqrt[p]{n}})^{p-1}=1, $$

则

$$ \frac{1}{(n+1)\sqrt[p]{n}}<p(\frac{1}{\sqrt[p]{n}}-\frac{1}{\sqrt[p]{n+1}}). $$

由拆项相消法可知级数 $\sum (\frac{1}{\sqrt[p]{n}}-\frac{1}{\sqrt[p]{n+1}})=1$ ，从而结论成立。

  - 答 给出的级数为 $\sum \frac{(-1)^{n}}{\sqrt{n}+(-1)^{n}}$ .

该级数 $=\sum (\frac{(-1)^{n}\sqrt{n}}{n-1}-\frac{1}{n-1})$ ，它是交错级数.因级数 $\sum \frac{(-1)^{n}\sqrt{n}}{n-1}$ 收敛，而级数 $\sum \frac{1}{n-1}$ 发散.因此所给的级数是发散的.

- 答 给出的级数为 $\sum a_{n}$ ，其中 $a_{n}={\begin{matrix} 1/n, & 当 n 是整数的平方, \\ 1/n^{2}, & 当 n 不是整数的平方. \end{matrix}$

此时 $a_{n}\ne o(\frac{1}{n})$ . 设 $T=\{n|n=k^{2},k=1,2,\cdots \}$ . 则 $\sum a_{n}=\sum a_{n}+\sum a_{n}$ , 后一个级数

显然是收敛的,前一个级数 $\sum a_{n}=\sum \frac{1}{k^{2}}$ 也是收敛的.于是 $\sum a_{n}$ 收敛.

*28. 答 所求的级数为

$$ 1-\frac{1}{2\cdot \sqrt[3]{2}}-\frac{1}{2\cdot \sqrt[3]{2}}+\frac{1}{\sqrt[3]{2}}-\ldots -\frac{1}{n\cdot \sqrt[3]{n}}-\cdots -\frac{1}{n\cdot \sqrt[3]{n}}_{⏟}_{n个}+\frac{1}{\sqrt[3]{n}}-\ldots . $$

它是收敛的，其和为1.事实上，将此级数加括号得

$$ 1+(-\frac{1}{2\sqrt[3]{2}}-\frac{1}{2\sqrt[3]{2}}+\frac{1}{\sqrt[3]{2}})+\ldots +(-\frac{1}{n\sqrt[3]{n}}-\ldots -\frac{1}{n\sqrt[3]{n}}+\frac{1}{\sqrt[3]{n}})+\ldots . $$

可得部分和的子数列

$$ \begin{aligned} S_{N(m)}&=1+(-\frac{1}{2\sqrt[3]{2}}-\frac{1}{2\sqrt[3]{2}}+\frac{1}{\sqrt[3]{2}})+\ldots +(-\frac{1}{m\sqrt[3]{m}}-\ldots -\frac{1}{m\sqrt[3]{m}}+\frac{1}{\sqrt[3]{m}}) \\ &=1+0+\ldots +0=1. \\ N(m)&=1+3+4+\ldots +(m+1)=\frac{(m+1)(m+2)}{2}-2, \end{aligned} $$

其中

则 $\lim _{m\to \infty }S_{N(m)}=1.$

对于任何 $n$ ，存在唯一的 $m$ 使得 $N(m-1)<n\le N(m)$ ，于是

$S_{N(m-1)}-\frac{1}{\sqrt[3]{m}}\le S_{n}\le S_{N(m)}$ ，由夹逼准则可知 $\lim _{n\to \infty }S_{n}=1.$

但其各项的立方所组成的级数却发散，此时的级数为

$$ \begin{aligned} &1-\frac{1}{2^{3}\times 2}-\frac{1}{2^{3}\times 2}+\frac{1}{2}-\ldots -\frac{1}{n^{3}\cdot n}-\cdots -\frac{1}{n^{3}\cdot n}_{⏟}_{n个}+\frac{1}{n}-\ldots  \\ &=(1+\frac{1}{2}+\ldots +\frac{1}{n}+\ldots )-(\frac{1}{2^{3}}+\ldots +\frac{1}{n^{3}}+\ldots ). \end{aligned} $$

它是发散级数与收敛级数的差,从而发散.

29. 答 收敛域为[-3,3).

易求得原级数的收敛半径为3. 当 $x=3$ 时，该级数变为 $\sum \frac{3^{n}}{n(3^{n}+(-2)^{n})}$ ，它的一般项与 $\frac{1}{n}$ 同阶，此时级数发散。 $x=-3$ 时，该级数变为 $\sum \frac{(-3)^{n}}{n(3^{n}+(-2)^{n})}$ 。由泰勒公式可得

$$ \begin{aligned} \frac{(-3)^{n}}{n(3^{n}+(-2)^{n})}&=\frac{(-1)^{n}}{n(1+(-\frac{2}{3})^{n})}=\frac{(-1)^{n}}{n}[1+(-\frac{2}{3})^{n}+o((-\frac{2}{3})^{n})] \\ &=\frac{(-1)^{n}}{n}+(-\frac{2}{3})^{n}\cdot \frac{(-1)^{n}}{n}+o((-\frac{2}{3})^{n})\cdot \frac{(-1)^{n}}{n}. \end{aligned} $$

因此级数 $\sum \frac{(-3)^{n}}{n(3^{n}+(-2)^{n})}$ 可以表示为三个收敛级数的和，从而它也是收敛的.

- 答 $p<0$ 时为 $(-1,1)$ : $0\le p\le 1$ 时为 $[-1,1)$ ; $p>1$ 时为 $[-1,1]$ .

显然该幂级数的收敛半径为1. 收敛区间端点的敛散性参见4.1节，例4(2).

- 证 设 $\sum a_{n}x^{n}$ 与 $\sum A_{n}x^{n}$ 的收敛半径分别设为 $r,R$ . 若有 $x>0$ 使得 $\sum A_{n}x^{n}$ 收敛, 则由 $0\le a_{n}x^{n}\le A_{n}x^{n}$ 可知必有 $\sum a_{n}x^{n}$ 收敛, 于是 $r\ge R$ .

由 $\lim _{n\to \infty }\frac{a_{n}}{A_{n}}=0$ 可推出 $\lim _{n\to \infty }\frac{A_{n+1}}{A_{n}}=1$ ，则 $R=1$

又因 $\{A_{n}\}$ 是 $\sum a_{n}$ 的部分和，由 $\lim _{n\to \infty }A_{n}=+\infty $ 可知级数 $\sum a_{n}$ 发散。因此 $r\le 1$ 。故 $r=1$ 。

  - 答 $f(x)=1-x+x^{16}-x^{17}+x^{32}-x^{33}\cdots ,x\in (-1,1)$ .

因 $f(x)=\frac{1-x}{1-x^{16}}$ 由此可得

$$ f(x)=(1-x)\sum x^{16k}=1-x+x^{16}-x^{17}+\ldots ,x\in (-1,1). $$

- 答 $f(x)=\sum \frac{1}{4n+1}x^{4n+1},x\in (-1,1)$ .

求导数得 $f^{'}(x)=\frac{1}{2}\cdot \frac{1}{1-x^{2}}+\frac{1}{2}\cdot \frac{1}{1+x^{2}}-1=\frac{x^{4}}{1-x^{4}}$ ，则

$$ \frac{x^{4}}{1-x^{4}}=\sum x^{4n+4}=\sum x^{4n},x\in (-1,1). $$

逐项积分,则对于某个常数 C 有等式成立

$$ f(x)=\frac{1}{4}\ln \frac{1+x}{1-x}+\frac{1}{2}\arctan x-x=\sum \frac{1}{4n+1}x^{4n+1}+C,x\in (-1,1). $$

因 $f(0)=0$ ，知 $C=0$ .于是

$$ f(x)=\sum \frac{1}{4n+1}x^{4n+1},x\in (-1,1). $$

- 答 $f(x)=\sum (-1)^{n-1}(1+\frac{1}{2}+\cdots +\frac{1}{n})x^{n},x\in (-1,1).$

由幂级数的乘法则可得

$$ \begin{aligned} \frac{\ln (1+x)}{1+x}&=(\sum \frac{(-1)^{n-1}}{n}x^{n})\cdot (\sum (-1)^{n}x^{n}) \\ &=\sum (-1)^{n-1}(1+\frac{1}{2}+\ldots +\frac{1}{n})x^{n},x\in (-1,1). \end{aligned} $$

- 答 $\sum \frac{4^{n}(n!)^{2}}{(2n+1)!}x^{2n+1},x\in (-1,1)$ .

用直接法. 令 $f(x)=\frac{\arcsin x}{\sqrt{1-x^{2}}}$ ，则

$$ f^{'}(x)=\frac{1}{1-x^{2}}+\frac{xarcsinx}{(1-x^{2})\sqrt{1-x^{2}}}=\frac{1}{1-x^{2}}+\frac{x}{(1-x^{2})}f(x). $$

于是得到微分方程 $(1-x^{2})f^{'}(x)-xf(x)=1$ ，在这个方程两端求 $n$ 阶导数，得

$$ ((1-x^{2})f^{(n+1)}(x)-2nxf^{(n)}(x)-n(n-1)f^{(n-1)}(x))-(xf^{(n)}(x)+nf^{(n-1)}(x))=0. $$

令 $x=0$ ，得到 $f^{(n+1)}(0)=n^{2}f^{(n-1)}(0)$ .其奇数阶导数

$$ f^{(2n+1)}(0)=(2n)^{2}f^{(2n-1)}(0)=\ldots =[(2n)!!]^{2}f^{'}(0)=4^{n}(n!)^{2}. $$

因 $f(x)$ 是奇函数，则其偶数阶导数 $f^{(2n)}(0)=0$

考虑 $f(x)=\frac{1}{\sqrt{1-x^{2}}}\cdot \arcsin x$ 能够表示为两个幂级数的乘积，因此它可以表示为幂级数。由幂级数表达式的唯一性可知 $\frac{\arcsin x}{\sqrt{1-x^{2}}}=\sum \frac{4^{n}(n!)^{2}}{(2n+1)!}x^{2n+1},x\in (-1,1)$ 。在 $x=\pm 1$ 端点处 $f(x)$ 是间断的，故该幂级数的收敛域为区间 $(-1,1)$ 。

- 答 $S(x)={\begin{matrix} 1-\ln (1-x)+\frac{\ln (1-x)}{x}, & x\ne 0, \\ 0, & x\in [-1,1]. \end{matrix}$

因 $xS(x)=\sum \frac{x^{n+1}}{n(n+1)}$ , 则

$$ [xS(x)]^{'}=\sum \frac{x^{n}}{n}=-\ln (1-x),x\in (-1,1). $$

于是

$$ xS(x)=-xln(1-x)+x+\ln (1-x)+C. $$

令 $x=0$ 可得 $C=0$ . 于是当 $x\ne 0$ 时

$$ S(x)=1-\ln (1-x)+\frac{\ln (1-x)}{x}. $$

在 $x=0$ 时，由和函数的连续性可知 $\lim _{x\to 0}S(x)=0=S(0)$ ，故

$$ S(x)={\begin{matrix} 1-\ln (1-x)+\frac{\ln (1-x)}{x}, & x\ne 0, \\ 0, & x\in [-1,1]. \end{matrix} $$

- 答 和函数为 $\frac{\ln (1-x)}{x-1},x\in (-1,1)$ .

因

$$ a_{n}=1+\frac{1}{2}+\ldots +\frac{1}{n}\to +\infty (n\to \infty ), $$

由施笃兹定理(见第1章内容要点)

$$ \lim_{n\to \infty }|\frac{a_{n+1}}{a_{n}}|=\lim_{n\to \infty }\frac{a_{n+1}-a_{n}}{a_{n}-a_{n-1}}=\lim_{n\to \infty }(\frac{1}{n+1}/\frac{1}{n})=1. $$

于是收敛半径为1，收敛域为 $(-1,1)$ .

由于 $u(x)=\frac{1}{1-x}=\sum x^{n}$ ，其系数 $a_{n}=1(n=0,1,2,\cdots )$ ; $v(x)=-\ln (1-x)=\sum \frac{1}{n}x^{n}$ ， 其系数 $b_{0}=0,b_{n}=\frac{1}{n}(n=1,2,\cdots )$ .

它们都在 $(-1,1)$ 内绝对收敛.由幂级数的乘法,则有

$$ \begin{aligned} u(x)v(x)&=(\sum x^{n})\cdot (\sum \frac{1}{n}x^{n})=(\sum a_{n}x^{n})\cdot (\sum b_{n}x^{n}) \\ &=\sum (a_{0}b_{n}+a_{1}b_{n-1}+\ldots +a_{n}b_{0})x^{n}=\sum (1+\frac{1}{2}+\ldots +\frac{1}{n})x^{n}, \end{aligned} $$

即原幂级数的和函数为 $\frac{\ln (1-x)}{x-1}$ .

- 答 $f^{(n)}(0)={\begin{matrix} (-1)^{n}n!, & n=3m, \\ (-1)^{n-1}n!, & n=3m+1, \\ 0, & n=3m+2. \end{matrix}$

将 $f(x)=\frac{1}{1-x+x^{2}}=\frac{1+x}{1+x^{3}}$ 展开为麦克劳林级数.

$$ f(x)=(1+x)\sum (-1)^{m}x^{3m}=\sum ((-1)^{m}x^{3m}+(-1)^{m}x^{3m+1})=\sum a_{n}x^{n},x\in (-1,1). $$

由 $f^{(n)}(0)=a_{n}\cdot n!$ 即可得到结果.

- 证 各个幂级数的收敛域皆为 $(-\infty ,+\infty )$ , 并有

$$ u^{'}=w, v^{'}=u, w^{'}=v. $$

考虑导数

$$ (u^{3}+v^{3}+w^{3}-3uvw)^{'}=3u^{2}w+3v^{2}u+3w^{2}v-3(vw^{2}+u^{2}w+uv^{2})\equiv 0. $$

于是 $u^{3}+v^{3}+w^{3}-3uvw\equiv C$ (常数). 因

$$ (u^{3}+v^{3}+w^{3}-3uvw)|_{x=0}=1, $$

则 $C=1$ 故结论成立.

  - 答 $(-1,1)$ .

考虑

$$ \lim_{n\to \infty }(|\frac{x^{n+1}}{1-x^{n+1}}|/|\frac{x^{n}}{1-x^{n}}|)=\lim_{n\to \infty }(|x|\cdot \frac{|1-x^{n}|}{|1-x^{n+1}|})={\begin{matrix} |x|, & |x|<1, \\ 1, & |x|>1. \end{matrix} $$

因此，当 $|x|<1$ 时该级数绝对收敛；当 $|x|\ge 1$ 时，该级数的一般项不趋于零。故该级数的收敛域为 $(-1,1)$ 。

- 答 $(-1,1)$ .

考虑 $\lim _{n\to \infty }\frac{|x|^{(n+1)!}}{|x|^{n!}}={\begin{matrix} 0, & |x|<1, \\ \infty , & |x|>1. \end{matrix}$ 因此，当 $|x|<1$ 时该级数绝对收敛；当 $|x|\ge 1$ 时，该级数的一般项不趋于零.故该级数的收敛域为 $(-1,1)$

- 答 $\frac{\pi ^{2}}{12}$ .

将被积函数展开为麦克劳林级数,然后逐项积分,利用 4.2 节,例 7 中的有关结论

$$ \sigma _{1}=1+\frac{1}{3^{2}}+\frac{1}{5^{2}}+\ldots =\frac{\pi ^{2}}{8}, \sigma _{2}=\frac{1}{2^{2}}+\frac{1}{4^{2}}+\frac{1}{6^{2}}+\ldots =\frac{\pi ^{2}}{24}, $$

故得

$$ \begin{aligned} \int \frac{\ln (1+x)}{x}dx&=\int (\sum \frac{(-1)^{n-1}}{n}x^{n-1})dx \\ &=\sum \frac{(-1)^{n-1}}{n}\int x^{n-1}dx=\sum \frac{(-1)^{n-1}}{n^{2}}=\frac{\pi ^{2}}{12}. \end{aligned} $$

*40. 证 利用泰勒展开式,然后逐项积分可得

$$ \int x^{-x}dx=\int e^{-xlnx}dx=\int (\sum \frac{1}{n!}(-xlnx)^{n})dx=\sum \frac{(-1)^{n}}{n!}\int x^{n}\ln ^{n}xdx. $$

$$ I(m,n)=\int x^{m}\ln ^{n}xdx=\frac{x^{m+1}\ln ^{n}x}{m+1}|_{0}^{1}-\frac{n}{m+1}\int x^{m}\ln ^{n-1}xdx=-\frac{n}{m+1}I(m,n-1). $$

则

$$ I(m,n)=\frac{(-1)^{n}n!}{(m+1)^{n}}I(m,0)=\frac{(-1)^{n}n!}{(m+1)^{n}}\int x^{m}dx=\frac{(-1)^{n}n!}{(m+1)^{n+1}}. $$

当 $m=n$ 时， $I(n,n)=\frac{(-1)^{n}n!}{(n+1)^{n+1}}$ . 于是

$$ \int x^{-x}dx=\sum \frac{1}{(n+1)^{n+1}}=\sum \frac{1}{n^{n}}. $$

*41. (1) 证 令 $F(x)=f(x)+f(1-x)+\ln x\cdot \ln (1-x)$ (当 $x=0,1$ 时定义 $\ln x\cdot \ln (1-x)$ 的值为 0, 可使 $F(x)$ 在[0,1]上连续). 由泰勒展开式, 则当 $x\in (0,1)$ 时

$$ \begin{array}{l} F^{'}(x)=f^{'}(x)-f^{'}(1-x)+\frac{\ln (1-x)}{x}-\frac{\ln x}{1-x} \\ =\sum \frac{x^{n-1}}{n}-\sum \frac{(1-x)^{n-1}}{n}-\frac{1}{x}\sum \frac{x^{n}}{n}-\frac{1}{1-x}\sum \frac{(-1)^{n-1}}{n}(x-1)^{n}\equiv 0, \end{array} $$

故在 $[0,1]$ 上 $F(x)\equiv C$ （常数）.由 $F(1)=f(1)=\sum \frac{1}{n^{2}}=\frac{\pi ^{2}}{6}(4.2$ 节，例7），故等式成立.

- 答 $\frac{\pi ^{2}}{12}-\frac{1}{2}\ln ^{2}2.$

当 $x\in (-2,2)$ 时，由 $\frac{1}{x-2}$ 的麦克劳林级数可得

$$ \int \frac{1}{x-2}\ln xdx=-\frac{1}{2}\int (\sum \frac{1}{2^{n}}x^{n}\ln x)dx=-\frac{1}{2}\sum \frac{1}{2^{n}}\int x^{n}\ln xdx=\sum \frac{1}{2^{n+1}}\cdot \frac{1}{(n+1)^{2}}. $$

此级数的和是幂级数 $f(x)=\sum \frac{x^{n}}{n^{2}}$ 在 $x=\frac{1}{2}$ 时的值.

在(1)中的等式中令 $x=\frac{1}{2}$ 可得 $2f(\frac{1}{2})+\ln ^{2}2=\frac{\pi ^{2}}{6}$ . 于是 $f(\frac{1}{2})=\frac{\pi ^{2}}{12}-\frac{1}{2}\ln ^{2}2$ .

- 答 需存入本金 $\frac{(1+r)(2+r)}{r^{3}}$ (元).

设第 $n$ 年末可提取 $n^{2}$ 元所需的本金至少为 $B_{n}$ 元，此时第 $n$ 年末本金与利息的和为 $B_{n}(1+r)^{n}$ . 于是 $B_{n}(1+r)^{n}\ge n^{2}$ ，即 $B_{n}\ge n^{2}(1+r)^{-n}$ . 如果永远这样提取，所需本金的总和至少为

$$ S=\sum B_{n}=\sum n^{2}(1+r)^{-n}. $$

令 $x=\frac{1}{1+r}$ ，故 $S=\sum n^{2}x^{n}$ . 求得此幂级数的和为 $S=\frac{x(x+1)}{(1-x)^{3}}$ ，从而

$$ S=\frac{(1+r)(2+r)}{r^{3}}. $$

*43. 证 由函数的表达式可得 $2y^{2}=(1+x)y-x$ . 将函数的展开式代入该等式可得

$$ 2(a_{1}x+a_{2}x^{2}+a_{3}x^{3}+\ldots )^{2}=(1+x)(a_{1}x+a_{2}x^{2}+a_{3}x^{3}+\ldots )-x. $$

将等式的两端都表达为幂级数，比较等式两端幂级数的系数得 $a_{1}=1$ ；当 $n>1$ 时，

$$ 2(a_{1}a_{n-1}+a_{2}a_{n-2}+\ldots +a_{n-1}a_{1})=a_{n}+a_{n-1}. $$

由此 $a_{2}=1$ ; 对于 $n>2,a_{n}=3a_{n-1}+2\sum a_{i}a_{n-i}$ . 当所有的 $a_{1},a_{2},\cdots ,a_{n-1}$ 都是正整数时， $a_{n}$ 也是正整数.

- 证 分子和分母的幂级数对任何 $x$ 都收敛.

分母中的级数 $=1+\frac{1}{1!}(\frac{x^{2}}{2})+\frac{1}{2!}(\frac{x^{2}}{2})^{2}+\frac{1}{3!}(\frac{x^{2}}{2})^{3}+\cdots =e^{x^{2}/2}$ .

设分子中级数的和函数为 $f(x)$ ，问题等价于证明 $f(x)=e^{x^{2}/2}\int e^{-t^{2}}dt.$ 由

$$ f^{'}(x)=1+\frac{x^{2}}{1}+\frac{x^{4}}{1\times 3}+\frac{x^{6}}{1\times 3\times 5}+\ldots =1+x(x+\frac{x^{3}}{1\times 3}+\frac{x^{5}}{1\times 3\times 5}+\ldots ), $$

则得到微分方程 $f^{'}(x)=1+xf(x)$ ，此方程得到的通解可以表示为 $f(x)=e^{x^{2}/2}\int e^{-t^{2}/2}dt$ ，其中 $c$ 是任意常数。由于 $f(0)=0$ ，则 $c=0$ 。于是 $f(x)=e^{x^{2}/2}\int e^{-t^{2}}dt$

- 答 $\frac{x}{1-x}$ .

$$ \frac{x^{2^{n}}}{1-x^{2^{n+1}}}=\frac{x^{2^{n}}}{1-(x^{2^{n}})^{2}}=\frac{(x^{2^{n}}+1)-1}{(1-x^{2^{n}})(1+x^{2^{n}})}=\frac{1}{1-x^{2^{n}}}-\frac{1}{1-x^{2^{n+1}}}. $$

由拆项相消法可得其部分和

$$ S_{N}=\sum \frac{x^{2^{n}}}{1-x^{2^{n+1}}}=\sum (\frac{1}{1-x^{2^{n}}}-\frac{1}{1-x^{2^{n+1}}})=\frac{1}{1-x}-\frac{1}{1-x^{2^{N+1}}}, $$

令 $N\to \infty $ ，得到原级数的和为 $\frac{x}{1-x}$ .

- 答 $\frac{1}{3}(ln2+\frac{\pi }{\sqrt{3}})$ .

设 $f(x)=\sum \frac{(-1)^{n+1}}{3n-2}x^{3n-2}$ , 其收敛半径是 1, $f(1)$ 即为所给级数的和, 它是条件收敛的.

在收敛区间内逐项求得 $f^{'}(x)=\sum (-1)^{n+1}x^{3(n-1)}=\frac{1}{1+x^{3}}$ ，则

$$ f(x)=\int \frac{dx}{1+x^{3}}=\frac{1}{3}(\ln (1+x)-\frac{1}{2}\ln (1-x+x^{2})+\sqrt{3}\arctan \frac{2x-1}{\sqrt{3}})+C. $$

由 $f(0)=0$ 得知 $C=\frac{\pi }{6\sqrt{3}}$ ，则 $f(1)=\frac{1}{3}(ln2+\frac{\pi }{\sqrt{3}})$ .

*47. 答 $c\in [1/2,+\infty )$ .

由泰勒展开可得

$$ \frac{e^{x}+e^{-x}}{2}=\sum \frac{x^{2n}}{(2n)!}\le \sum \frac{x^{2n}}{2^{n}n!}=e^{\frac{1}{2}x^{2}}, $$

这里用到 $(2n)!\ge 2^{n}n!$ . 当 $c\ge \frac{1}{2}$ 时，由 $e^{\frac{x^{2}}{2}}\le e^{cx^{2}}$ 可知这样的 $c$ 仍然满足要求.

另一方面若 $c<\frac{1}{2}$ ，由于极限

$$ \lim_{x\to 0}\frac{e^{cx^{2}}-\frac{e^{x}+e^{-x}}{2}}{x^{2}}=c-\frac{1}{2}<0, $$

根据极限的保号性可推知，当 $|x|$ 充分小时有

$$ \frac{e^{cx^{2}}-\frac{e^{x}+e^{-x}}{2}}{x^{2}}<0, $$

于是 $e^{\alpha ^{2}}<\frac{e^{x}+e^{-x}}{2}$ . 因此 $c$ 的取值范围是 $[1/2,+\infty )$ .

- 答 $x\in (1/2,+\infty )$ .

考查 ycscy-1 的麦克劳林公式

$$ ycscy-1=\frac{y}{y-\frac{y^{3}}{3!}+o(y^{3})}-1=(1+\frac{y^{2}}{6}+o(y^{2}))-1=\frac{y^{2}}{6}+o(y^{2}), y\to 0, $$

则

$$ \frac{1}{n}\csc \frac{1}{n}-1=\frac{1}{6n^{2}}+o(\frac{1}{n^{2}}), n\to \infty . $$

因 $\frac{1}{n}\csc \frac{1}{n}-1>0$ ，则该级数是正项级数．因

$$ \lim_{n\to \infty }\frac{(\frac{1}{n}\csc \frac{1}{n}-1)^{x}}{(\frac{1}{n^{2}})^{x}}=\lim_{n\to \infty }(\frac{1}{6}+o(\frac{1}{n^{2}})\cdot n^{2})^{x}=\frac{1}{6^{x}}\ne 0, $$

则该级数与正项级数 $\sum \frac{1}{n^{2x}}$ 同敛散. 而 $\sum \frac{1}{n^{2x}}$ 只在 $x>1/2$ 时收敛, 故该级数的收敛域是区间 $(1/2,+\infty )$ .

  - 答 仅在 $x\ne k\pi (k=0,\pm 1,\pm 2,\ldots )$ 时才收敛.

当 $x\ne k\pi $ 时， $\lim _{n\to +\infty }\sin nx\ne 0$ (1.3节21题)，故级数发散。当 $x=k\pi $ 时， $\sin nx=0$ ，故级数收敛。

- 答 该级数处处发散.

若级数在点 $x$ 收敛, 则当 $n\to \infty $ 时, $\cos nx\to 0$ , 即当 $n\to \infty $ 时, $\frac{1-cos2nx}{2}\to \frac{1}{2}$ . 而另一方面 $\frac{1-cos2nx}{2}=\sin ^{2}nx=1-\cos ^{2}nx\to 1$ , 矛盾! 故级数处处发散.

*50. 答 $x\in (-25,25)$ .

对于每一个正整数 $k$ ，当 $3^{k}\le n\le 3^{k+1}-1$ 时，有

$$ n=a_{k}3^{k}+a_{k-1}3^{k-1}+\ldots +a_{1}3+a_{0}, $$

其中 $a_{j}$ 取值 0,1,2 ( $j=0,1,\cdots ,k-1$ ), $a_{k}$ 只取 1,2. 因此在这个区间中的整数有 $2C_{k}^{i}2^{k-i}$ 个使得 $a(n)=i(i=0,1,\cdots ,k)$ . 于是

$$ \sum x^{a(n)}=2\sum C_{k}^{i}x^{i}2^{k-i}=2(x+2)^{k}. $$

故

$$ \frac{2(x+2)^{k}}{3^{3k+3}}<\sum \frac{x^{a(n)}}{n^{3}}<\frac{2(x+2)^{k}}{3^{3k}}, $$

从而

$$ \frac{2}{27}\sum (\frac{x+2}{27})^{k}<\sum \frac{x^{a(n)}}{n^{3}}<2\sum (\frac{x+2}{27})^{k}. $$

令 $m\to \infty $ ，则有

$$ \frac{2}{27}\sum (\frac{x+2}{27})^{k}\le \sum \frac{x^{a(n)}}{n^{3}}\le 2\sum (\frac{x+2}{27})^{k}. $$

因此当 $x>0$ 时，当且仅当 $(x+2)/27<1$ ，即 $0<x<25$ 时该幂级数收敛.由阿贝尔定理可知，该幂级数的收敛域为区间（-25,25）.

- 证 因 $f_{0}(x)=\sum \frac{x^{k}}{k!}$ , 则

$$ f_{1}(x)=xf_{0}^{'}(x)=\sum \frac{kx^{k}}{k!}. $$

用数学归纳法易证，当 $x\in (-\infty ,+\infty )$ 时 $f_{n}(x)=\sum \frac{k^{n}x^{k}}{k!}$ ，因此

$$ \sum \frac{f_{n}(x)}{n!}=\sum \frac{1}{n!}\sum \frac{k^{n}x^{k}}{k!}. $$

交换求和次序

$$ \sum \frac{f_{n}(x)}{n!}=\sum \frac{x^{k}}{k!}\sum \frac{k^{n}}{n!}=\sum \frac{x^{k}e^{k}}{k!}=e^{ex}. $$

- 答 3.

令 $T(x,y)=\sum x^{m}y^{n}$ ，则 $T(y,x)=\sum x^{m}y^{n}$ .于是

$$ S(x,y)=\sum \sum x^{m}y^{n}-T(x,y)-T(y,x). $$

它是从 $\sum \sum x^{m}y^{n}$ 中去掉不满足 $\frac{1}{2}\le \frac{m}{n}\le 2$ 的项. 显然

$$ \sum \sum x^{m}y^{n}=\frac{xy}{(1-x)(1-y)}, $$

$$ T(x,y)=\sum \sum x^{m}y^{n}=\sum y^{n}\cdot \frac{x^{2n+1}}{1-x}=\frac{x}{1-x}\sum (x^{2}y)^{n}=\frac{x}{1-x}\cdot \frac{x^{2}y}{1-x^{2}y}. $$

由对称性可知 $T(y,x)=\frac{y}{1-y}\cdot \frac{xy^{2}}{1-xy^{2}}.$ 从而

$$ S(x,y)=\frac{xy}{(1-x)(1-y)}-\frac{x}{1-x}\cdot \frac{x^{2}y}{1-x^{2}y}-\frac{y}{1-y}\cdot \frac{xy^{2}}{1-xy^{2}}. $$

于是

$$ (1-y^{2}x)(1-x^{2}y)S(x,y)=xy(1+y)(1+x)-x^{3}y^{3}, $$

故所求极限值为3.

  - 答 $z(0)=1,z(1)=1,z(2)=2.$

$$ z(0)=\sum \frac{1}{n!}e^{-1}=e^{-1}\cdot e=1; $$

$$ z(1)=\sum \frac{n}{n!}e^{-1}=e^{-1}(\sum \frac{nx^{n}}{n!})|_{x=1}=e^{-1}\cdot x(e^{x})^{'}|_{x=1}=1; $$

$$ z(2)=\sum \frac{n^{2}}{n!}e^{-1}=e^{-1}(\sum \frac{n^{2}x^{n}}{n!})|_{x=1}=e^{-1}\cdot x(xe^{x})^{'}|_{x=1}=2. $$

- 证 方法1 设 $P_{0}(x)=1,P_{1}(x)=x,P_{k}(x)=x(P_{k-1}^{'}(x)+P_{k-1}(x))(k=2,3,\cdots )$ , 则它们都为系数是正整数的多项式. 于是 $P_{k}(1)$ 都是正整数. 由 $x(e^{x})^{'}=P_{1}(x)e^{x}=\sum \frac{nx^{n}}{n!}$ , 用数学归纳法易证

$$ x(P_{k-1}(x)e^{x})^{'}=\sum \frac{n^{k}x^{n}}{n!}=P_{k}(x)e^{x}. $$

因此 $z(k)=e^{-1}\sum \frac{n^{k}}{n!}=P_{k}(1)$ 是正整数.

方法2 用数学归纳法, 假定结论对不超过 $k$ 的正整数成立. 则

$$ \begin{aligned} z(k+1)&=\sum \frac{n^{k+1}}{n!}e^{-1}=\sum \frac{n^{k}}{(n-1)!}e^{-1}=\sum \frac{(n+1)^{k}}{n!}e^{-1} \\ &=\sum \frac{1}{n!}\sum C_{k}^{i}n^{i}e^{-1}=\sum C_{k}^{i}\sum \frac{n^{i}}{n!}e^{-1}=\sum C_{k}^{i}z(i) \end{aligned} $$

也是正整数.

- 答 收敛半径为 $\frac{\sqrt{5}-1}{2},S(x)=\frac{x}{1-x-x^{2}}$ .

通常的收敛半径为 $R=\lim _{n\to \infty }\frac{a_{n}}{a_{n+1}}$ 注意到

$$ 1=\frac{a_{n+1}}{a_{n+1}}=\frac{a_{n}}{a_{n+1}}+\frac{a_{n}}{a_{n+1}}\cdot \frac{a_{n-1}}{a_{n}}, $$

在此等式两端令 $n\to \infty $ ，则有 $1=R+R^{2}$ ，故 $R=\frac{\sqrt{5}-1}{2}(=0.618\cdots ,黄金分割比)$ .

以上结论的前提是极限 $\lim _{n\to \infty }\frac{a_{n}}{a_{n+1}}$ 存在性，这等价于数项级数

$$ \frac{a_{1}}{a_{2}}+\sum (\frac{a_{k+1}}{a_{k+2}}-\frac{a_{k}}{a_{k+1}}) $$

收敛. 易证 $a_{k}\ge k-1$ . 又有

$$ \begin{aligned} |\frac{a_{k+1}}{a_{k+2}}-\frac{a_{k}}{a_{k+1}}|&=|\frac{a_{k+1}^{2}-a_{k+2}a_{k}}{a_{k+2}a_{k+1}}|=|\frac{a_{k+1}^{2}-(a_{k+1}+a_{k})a_{k}}{a_{k+2}a_{k+1}}|=|\frac{a_{k}^{2}-a_{k+1}(a_{k+1}-a_{k})}{a_{k+2}a_{k+1}}| \\ &=|\frac{a_{k}^{2}-a_{k+1}a_{k-1}}{a_{k+2}a_{k+1}}|=\ldots =|\frac{a_{2}^{2}-a_{3}a_{1}}{a_{k+2}a_{k+1}}|=\frac{1}{a_{k+2}a_{k+1}}\le \frac{1}{(k+1)k}. \end{aligned} $$

可见该数项级数是绝对收敛的.

因 $a_{n+1}x^{n+1}=a_{n}x^{n+1}+a_{n-1}x^{n+1}$ ，则

$$ \sum a_{n+1}x^{n+1}=x\sum a_{n}x^{n}+x^{2}\sum a_{n-1}x^{n-1}=x(S(x)-x)+x^{2}S(x). $$

于是

$$ S(x)=x+x^{2}+\sum a_{n+1}x^{n+1}=x+x^{2}+x(S(x)-x)+x^{2}S(x). $$

解出 $S(x)=\frac{x}{1-x-x^{2}},|x|<\frac{\sqrt{5}-1}{2}$ .

*55. 证 考虑泰勒公式

$$ e^{\sin x}=1+\sin x+\frac{\sin ^{2}x}{2!}+\ldots +\frac{\sin ^{n}x}{n!}+\frac{e^{\theta \sin x}}{(n+1)!}\sin ^{n+1}x, 0<\theta <1. $$

当 $n=3$ 时， $e^{\sin x}>1+\sin x+\frac{\sin ^{2}x}{2!}+\frac{\sin ^{3}x}{3!}$ 于是

$$ \begin{array}{l} \int e^{\sin x}dx>\int (1+\sin x+\frac{\sin ^{2}x}{2!}+\frac{\sin ^{3}x}{3!})dx=\frac{5\pi }{2}. \\ \int e^{\sin x}dx=\int (1+\sin x+\ldots +\frac{\sin ^{n}x}{n!})dx+\frac{1}{(n+1)!}\int e^{\theta \sin x}\sin ^{n+1}xdx. \\ |\frac{1}{(n+1)!}\int e^{\theta \sin x}\sin ^{n+1}xdx|\le \frac{2\pi e}{(n+1)!}\to 0. \end{array} $$

其中

积分

$$ \int \sin ^{n}xdx={\begin{matrix} 0, & n=2k-1, \\ \frac{4(2k-1)!!}{(2k)!!}\cdot \frac{\pi }{2}, & n=2k. \end{matrix} $$

取 $n=2m$ ，则有

$$ \begin{aligned} &\int e^{\sin x}dx=2\pi +\sum \frac{1}{(2k)!}\int \sin ^{2k}xdx+\frac{1}{(2m+1)!}\int e^{\theta \sin x}\sin ^{2m+1}xdx \\ & \le 2\pi +2\pi \sum \frac{(2k-1)!!}{(2k)!(2k)!!}+\frac{2\pi e}{(2m+1)!}. \end{aligned} $$

令 $m\to \infty $ ，得

$$ \begin{aligned} &\int e^{\sin x}dx\le 2\pi (1+\sum \frac{(2k-1)!!}{(2k)!(2k)!!})=2\pi (1+\sum \frac{1}{((2k)!!)^{2}}) \\ &  =2\pi (1+\sum \frac{1}{(k!)^{2}}\cdot \frac{1}{4^{k}})<2\pi (1+\sum \frac{1}{k!}\cdot \frac{1}{4^{k}})=2\pi e^{\frac{1}{4}}. \end{aligned} $$

  - 答 $\pi ^{2}$ .

设 $p,q$ 分别是分子与分母的和，则

$$ \begin{aligned} p\pi -q\pi ^{3}&=(\pi +\frac{\pi ^{5}}{5!}+\frac{\pi ^{9}}{9!}+\frac{\pi ^{13}}{13!}+\ldots )-(\frac{\pi ^{3}}{3!}+\frac{\pi ^{7}}{7!}+\frac{\pi ^{11}}{11!}+\frac{\pi ^{15}}{15!}+\ldots ) \\ &=\pi -\frac{\pi ^{3}}{3!}+\frac{\pi ^{5}}{5!}-\frac{\pi ^{7}}{7!}+\frac{\pi ^{9}}{9!}-\frac{\pi ^{11}}{11!}+\frac{\pi ^{13}}{13!}-\frac{\pi ^{15}}{15!}+\ldots =\sin \pi =0. \end{aligned} $$

故 $p=q\pi ^{2}$ ，即 $p/q=\pi ^{2}$

- 答 $\frac{\pi ^{2}}{4}$ .

设分子与分母的和分别为 $p,q$ ，则

$$ \begin{aligned} p-\frac{\pi ^{2}}{4}q&=1-\frac{1}{2!}(\frac{\pi }{2})^{2}+\frac{1}{4!}(\frac{\pi }{2})^{4}-\frac{1}{6!}(\frac{\pi }{2})^{6}+\frac{1}{8!}(\frac{\pi }{2})^{8}-\frac{1}{10!}(\frac{\pi }{2})^{10}+\ldots  \\ &=\cos \frac{\pi }{2}=0. \end{aligned} $$

故 原式 $=\frac{p}{q}=\frac{\pi ^{2}}{4}$ .

*57. 证 设系数从第 $s$ 项开始出现周期 $r$ , 即当 $n\ge s$ 时, $a_{n}=a_{n+r}$ , 记

$$ p(x)=a_{0}+a_{1}x+\ldots +a_{s-1}x^{s-1},q(x)=a_{s}+a_{s+1}x+\ldots +a_{s+r-1}x^{r-1}, $$

则它们两个都是有理函数. 于是当 $|x|<1$ 时, 幂级数的和函数为

$$ \sum a_{n}x^{n}=p(x)+\sum q(x)(x^{s})^{n}=p(x)+\frac{x^{s}q(x)}{1-x^{s}}, $$

它是有理函数.

评注 有理函数(也包括多项式)对“+、-、\times 、\div ”四则运算是封闭的.

*58. 证 当 $f(x)=\sum a_{k}x^{k}=\frac{b_{0}+b_{1}x+\cdots +b_{m}x^{m}}{c_{0}+c_{1}x+\cdots +c_{n}x^{n}}$ 是有理函数时, 则有

$$ (a_{0}+a_{1}x+a_{2}x^{2}+\ldots +a_{k}x^{k}+\ldots )(c_{0}+c_{1}x+\ldots +c_{n}x^{n})=b_{0}+b_{1}x+\ldots +b_{m}x^{m}. $$

则由幂级数的乘法，比较两端幂级数的系数可知，当 $k>N=\max \{m,n\}$ 时成立

$$ b_{k}=0=c_{0}a_{k}+c_{1}a_{k-1}+\ldots +c_{n}a_{k-n}. $$

反之，构造多项式 $c_{0}+c_{1}x+\ldots +c_{n}x^{n}$ ，将它看作幂级数，其中 $c_{k}=0(k>n)$ .考虑幂级数的乘法

$$ g(x)=(c_{0}+c_{1}x+\ldots +c_{n}x^{n})(\sum a_{k}x^{k})=\sum b_{k}x^{k}. $$

当 $k>N$ 时

$$ \begin{aligned} b_{k}&=c_{0}a_{k}+c_{1}a_{k-1}+\ldots +c_{n}a_{k-n}+c_{n+1}a_{k-n-1}+\ldots +c_{k}a_{0} \\ &=c_{0}a_{k}+c_{1}a_{k-1}+\ldots +c_{n}a_{k-n}=0. \end{aligned} $$

因此 $g(x)$ 的次数有限，即它是一个多项式。从而 $f(x)=\frac{g(x)}{c_{0}+c_{1}x+\cdots +c_{n}x^{n}}$ 是有理函数。

*59. 证 显然当 $|x|<1$ 时该幂级数是绝对收敛的. 设

$$ a=f(\frac{1}{2})=a_{0}+\frac{a_{1}}{2}+\frac{a_{2}}{2^{2}}+\ldots +\frac{a_{n}}{2^{n}}+\ldots , $$

它恰是 a 的二进制展开式，记 $a=a_{0}a_{1}a_{2}\cdots a_{n}\cdots $ 与十进制表示一样，一个实数为有理数的充要条件是它可表示为二进制无限循环小数的形式。当然这种表示法不是唯一的，如 $3/8=0.011000000\cdots =0.010111111\cdots $ ，但它们都是无限循环小数，这不影响以下的讨论。

(充分性)若 $f(\frac{1}{2})=a$ 是有理数，则 a 的二进制表示有循环周期 t，即存在非负整数 N 和 t，使得对于所有的 n>N, $a_{n+t}=a_{n}$ . 根据本节 57 题可知 $f(x)$ 是有理函数.

（必要性）若 $f(x)$ 是有理函数，设 $f(x)=\frac{b_{0}+b_{1}x+\cdots +b_{m}x^{m}}{c_{0}+c_{1}x+\cdots +c_{k}x^{k}}$ . 则

$$ (a_{0}+a_{1}x+a_{2}x^{2}+\ldots +a_{n}x^{n}+\ldots )(c_{0}+c_{1}x+\ldots +c_{k}x^{k})=b_{0}+b_{1}x+\ldots +b_{m}x^{m}. $$

当 $k+n>m$ 时，由幂级数的乘法比较等式两端的系数可得

$$ b_{k+n}=0=c_{0}a_{n+k}+c_{1}a_{n+k-1}+\ldots +c_{k}a_{n}. $$

不妨设 $c_{0}\ne 0$ （否则 $f(0)$ 无意义），则有递推公式

$$ a_{n+k}=-\frac{1}{c_{0}}(c_{1}a_{n+k-1}+\ldots +c_{k}a_{n}). $$

以下证明数组 $a_{0}a_{1}a_{2}\cdots a_{n}\cdots $ 有周期，即存在正整数 $t>0$ ，当 $n$ 充分大以后有 $a_{n+t}=a_{n}$ 成立.

因为每一个 $a_{n}$ 取值0或1，最多可有 $2^{k}$ 个不同 $k$ 数组的0,1排列.因此对于 $r>m-k$ 存在 $t>0$ ，使得两个 $k$ 数组 $(a_{r},a_{r+1},\ldots ,a_{r+k-1})$ 与 $(a_{r+t},a_{r+t+1},\ldots ,a_{r+t+k-1})$ 相同，即

$$ a_{r+t}=a_{r}, a_{r+t+1}=a_{r+1}, \ldots , a_{r+t+k-1}=a_{r+k-1}. $$

或表示为 $a_{r+t+s}=a_{r+s}(s=0,1,2,\cdots ,k-1)$ 因 $r+k>m$ ，将递推式 (*) 中的 n 换为 $r+t$ ，就可得 $a_{r+t+k}=-\frac{1}{c_{0}}(c_{1}a_{r+k-1}+\cdots +c_{k}a_{r})=a_{r+k}.$

这样 $a_{r+t+s}=a_{r+s}$ 对于 $s=k$ 也成立. 可归纳地证明等式 $a_{r+s+t}=a_{r+s}$ 对于 $s=k+1,k+2,\ldots $ 都成立. 这表明 $t$ 是数组 $a_{0}a_{1}a_{2}\ldots a_{n}\ldots $ 的一个周期. 从而 $a$ 是有理数.

*60. 证 如4.2节例7, 取以 $2\pi $ 为周期的函数 $f(x)=|x|,x\in [-\pi ,\pi ]$ . 其傅里叶级数为

$$ f(x)=\frac{\pi }{2}-\frac{4}{\pi }(\cos x+\frac{1}{9}cos3x+\ldots +\frac{1}{(2k-1)^{2}}\cos (2k-1)x+\ldots ). $$

考虑积分

$$ g_{1}(x)=\int f(t)dt=\frac{x^{2}}{2},x\in [0,\pi ], $$

由逐项积分可得

$$ g_{1}(x)=\frac{\pi }{2}x-\frac{4}{\pi }(\sin x+\frac{1}{3^{3}}sin3x+\ldots +\frac{1}{(2k-1)^{3}}\sin (2k-1)x+\ldots ). $$

对于 $x\in [0,\pi ]$ ，再考虑逐项积分

$$ \begin{aligned} g_{2}(x)&=\int g_{1}(t)dt=\frac{x^{3}}{6} \\ &=\frac{\pi }{4}x^{2}-\frac{4}{\pi }((1-\cos x)+\frac{1}{3^{4}}(1-cos3x)+\ldots +\frac{1}{(2k-1)^{4}}(1-\cos (2k-1)x)+\ldots ). \end{aligned} $$

由于 $g_{2}(\pi )=\frac{\pi ^{3}}{6}$ ，可推出

$$ \frac{\pi ^{3}}{6}=\frac{\pi ^{3}}{4}-\frac{8}{\pi }(1+\frac{1}{3^{4}}+\ldots +\frac{1}{(2k-1)^{4}}+\ldots ), $$

即 $\frac{\pi ^{3}}{6}=\frac{\pi ^{3}}{4}-\frac{8}{\pi }s_{1}$ ，其中

$$ s_{1}=1+\frac{1}{3^{4}}+\ldots +\frac{1}{(2k-1)^{4}}+\ldots . $$

则 $s_{1}=\frac{\pi ^{4}}{96}$ . 设所求级数的和为 $s$ , 于是 $s=s_{1}+s_{2}$ , 其中

$$ s_{2}=\frac{1}{2^{4}}+\frac{1}{4^{4}}+\frac{1}{6^{4}}+\ldots +\frac{1}{(2k)^{4}}+\ldots =\frac{1}{16}s, $$

则 $s=\frac{\pi ^{4}}{90}$

- 答 $|r|\le \frac{1}{2}$ .

考虑前两项的和 $\frac{1}{2}+rcosx\ge 0$ ，则需 $|r|\le \frac{1}{2}$ . 记

$$ \varphi (r,y)=rcosy+r^{2}cos2y, $$

先来求 $\varphi (r,y)$ 在 $|r|\le \frac{1}{2}$ 时的最小值.

令 $\varphi _{y}^{'}(r,y)=-rsiny(1+4rcosy)=0$ ，则有 $y=k\pi $ 或 $\cos y=-1/4r$ .

在第一种情况下

$$ \varphi (r,y)=\pm r+r^{2}=(r\pm \frac{1}{2})^{2}\mp \frac{1}{4}\ge -\frac{1}{4}; $$

在第二种情况下，当 $|r|\le \frac{1}{2}$ 时，有

$$ \varphi (r,y)=-\frac{1}{4}+r^{2}(\frac{1}{8r^{2}}-1)\ge -\frac{3}{8}. $$

于是，对任意的 $y,\varphi (r,y)\ge -\frac{3}{8}$ . 对于固定的 $r$ ，记 $\varphi (x)=rcosx+r^{2}cos2x$ . 考虑该级数的部分和，对于 $|r|\le \frac{1}{2}$ 有

$$ \begin{aligned} S_{2n+1}&=\frac{1}{2}+\varphi (x)+r^{2}\varphi (4x)+\ldots +r^{2(n-1)}\varphi (4^{n-1}x) \\ &\ge \frac{1}{2}-\frac{3}{8}(1+r^{2}+\ldots +r^{2(n-1)})\ge \frac{1}{2}-\frac{3}{8}(1+\frac{1}{4}+\ldots +\frac{1}{4^{n-1}})=\frac{1}{2^{2n+1}}\ge 0; \\ S_{2n+2}&=S_{2n+1}+r^{2n+1}cos2^{2n}x>S_{2n+1}-\frac{1}{2^{2n+1}}\ge 0. \end{aligned} $$

于是，当 $|r|\le \frac{1}{2}$ 时，一切部分和非负.

# 常微分方程

5.1 初等积分法

  - 答 $xy+(1-x^{2})y^{'}=0$ .

在通解的两端求导得 $2x+2Cyy^{'}=0$ 。由通解得到 $C=\frac{1-x^{2}}{y^{2}}$ ，于是 $2x+2\frac{(1-x^{2})yy^{'}}{y^{2}}=0$ 。化简得到微分方程为 $xy+(1-x^{2})y^{'}=0$ 。

- 答 $2xy^{''}+(y^{'})^{2}=0.$

在通解的两端依次求导数两次可得 $(y-C_{2})y^{'}=2C_{1}$ 和 $(y-C_{2})=-\frac{(y^{'})^{2}}{y^{''}}$ . 将它们代入到通解中得到微分方程 $2xy^{''}+(y^{'})^{2}=0$ .

  - 答 $f(s)-g(s)=\frac{C}{s}$ .

由 $du=w$ ，且 $f,g$ 为连续函数，得 $\frac{\partial }{\partial y}[yf(xy)]=\frac{\partial }{\partial x}[xg(xy)]$ ，令 $s=xy$ ，有

$$ f(s)+s\frac{df(s)}{ds}=g(s)+s\frac{dg(s)}{ds}, 即s\frac{d(f-g)}{ds}=-(f-g), $$

解得

$$ f(s)-g(s)=\frac{C}{s}(C为任意常数). $$

- 答 $u=\varphi (xy)-Clny+C_{1}$ .

当 $f(x)=\varphi ^{'}(x)$ 时，由(1)的结论得到

$$ \begin{aligned} &du=yf(xy)dx+xg(xy)dy=y\varphi ^{'}(xy)dx+x[\varphi ^{'}(xy)-\frac{C}{xy}]dy \\ &  =\varphi ^{'}(xy)(ydx+xdy)-\frac{C}{y}dy=\varphi ^{'}(xy)d(xy)-\frac{C}{y}dy=d(\varphi (xy)-Clny). \end{aligned} $$

故

$u=\varphi (xy)-Clny+C_{1}(C,C_{1}$ 为任意常数).

- 答 $y=\frac{1}{2x}(1+e^{2(1-x)}$ .

作变换 $xy=z$ ，方程变成 $z^{'}+2z=1.$ 于是

$$ z=\frac{1}{2}+ce^{-2x}, 即 y=\frac{1}{2x}+\frac{c}{x}e^{-2x}. $$

顾及初始条件，最后求得 $y=\frac{1}{2x}(1+e^{2(1-x)})$ .

- 答 $f(x)=\frac{2}{3e^{-x}-e^{x}}$ .

将原方程两边求导后将 $f(x)$ 带入得， $f^{'}(x)=f(x)+e^{x}[f(x)]^{2}$ ，即

$$ \frac{f^{'}(x)}{f^{2}(x)}-\frac{1}{f(x)}=e^{x}. $$

令 $u=\frac{1}{f(x)}$ ，则 $u^{'}=-\frac{f^{'}(x)}{f^{2}(x)}$ ，于是得到关于 $u$ 的方程 $u^{'}+u=-e^{x}$ ，其通解为 $u=Ce^{-x}-\frac{1}{2}e^{x}$ 。由原方程可知 $f(0)=1$ ，最后得到 $f(x)=\frac{2}{3e^{-x}-e^{x}}$ 。

- 答 $x=Ce^{-\arctan y}+\arctan y-1.$

将微分方程变形为

$$ \frac{dx}{dy}+\frac{1}{1+y^{2}}x=\frac{\arctan y}{1+y^{2}}, $$

则成了对未知函数 $x$ 来说的一阶线性微分方程，然后利用一阶线性微分方程的通解公式即可求得其通解， $x=Ce^{-\arctan y}+\arctan y-1.$

- 证 令 $u=xy$ ，可以得到 $\frac{dy}{dx}=\frac{1}{x}(\frac{du}{dx}-y)=\frac{1}{x}(\frac{du}{dx}-\frac{u}{x})$ . 由已知条件得

$$ \frac{x}{y}\frac{1}{x}(\frac{du}{dx}-y)=f(u), 即 \frac{1}{y}\frac{du}{dx}-1=f(u), $$

还可写成 $\frac{x}{u}\frac{du}{dx}-1=f(u)$ ，于是最后得到

$$ \frac{du}{u(f(u)+1)}=\frac{1}{x}dx. $$

答 (1) $y=Cx\sqrt{x^{2}y^{2}+2}$ ; (2) $ln|\frac{y}{x}|=\frac{1}{4}x^{2}y^{2}+C.$

- 证 由题设 $y_{1}^{'}=P(x)y_{1}+Q(x),y_{2}^{'}=P(x)y_{2}+Q(x)$ ，两式相减得

$$ (y_{2}-y_{1})^{'}+P(x)(y_{2}-y_{1})=0, 故 y_{2}-y_{1}=C_{1}e^{-\int P(x)dx}. $$

因为 $y_{2}\ne y_{1}$ , 所以 $C_{1}\ne 0$ . 设 $y(x)$ 为方程任意一解, 同理有, $y-y_{1}=C_{2}e^{-\int P(x)dx}$ , 两式相比得

$$ \frac{y(x)-y_{1}(x)}{y_{2}(x)-y_{1}(x)}=C. $$

- 证 因 $\phi (V)$ 连续, 则有原函数 $\Phi (V)$ . 在方程的两端同乘 $u\phi (V)$ , 可得

$$ u\phi (V)Pdx+u\phi (V)Qdy=0. $$

于是

$$ \phi (V)(uPdx+uQdy)=\phi (V)dV=d\Phi (V). $$

这表明 $u\phi (V)Pdx+u\phi (V)Qdy=0$ 是全微分方程，因此 $u\phi (V)$ 是该方程的积分因子.

- 证 因为 $\mu _{1}(x,y),\mu _{2}(x,y)$ 是方程的积分因子，所以

$$ \frac{\partial (\mu _{1}M)}{\partial y}=\frac{\partial (\mu _{1}N)}{\partial x}, \frac{\partial (\mu _{2}M)}{\partial y}=\frac{\partial (\mu _{2}N)}{\partial x}. $$

由此可以得到 $\frac{1}{\mu _{1}}[M\frac{\partial \mu _{1}}{\partial y}-N\frac{\partial \mu _{1}}{\partial x}]=\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}$ 即

$$ M\frac{\partial ln|\mu _{1}|}{\partial y}-N\frac{\partial ln|\mu _{1}|}{\partial x}=\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}. $$

同理可得

$$ M\frac{\partial ln|\mu _{2}|}{\partial y}-N\frac{\partial ln|\mu _{2}|}{\partial x}=\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}. $$

两式相减得到

$$ \frac{N}{M}=\frac{\frac{\partial ln|\mu _{1}/\mu _{2}|}{\partial y}}{\frac{\partial ln|\mu _{1}/\mu _{2}|}{\partial x}}. $$

而 $dx+\frac{N}{M}dy=0$ ，所以 $dx+\frac{\frac{\partial ln|\mu _{1}/\mu _{2}|}{\partial y}}{\frac{\partial ln|\mu _{1}/\mu _{2}|}{\partial x}}dy=0$ ，即 $\frac{\partial ln|\mu _{1}/\mu _{2}|}{\partial x}dx+\frac{\partial ln|\mu _{1}/\mu _{2}|}{\partial y}dy=0$ ，亦即 $d(ln|\mu _{1}/\mu _{2}|)=0$ ，积分得 $ln|\mu _{1}/\mu _{2}|=C_{1}$ ，从而有 $\mu _{1}/\mu _{2}=C$ ，即为方程 $M(x,y)dx+$ $N(x,y)dy=0$ 的通解.

- 证 光滑曲线 $y=f(x)$ 在点 $(k,m)$ 的切线方程是

$$ y-m=f^{'}(k)(x-k). $$

若 $f$ 是给定的微分方程的一个解，则上述方程成为

$$ y-m=(q(k)-mp(k))(x-k). $$

对于 $m$ 的任意值，该切线都通过点

$$ (k+\frac{1}{p(k)},\frac{q(k)}{p(k)}). $$

  - 证 两方程相减消去 $u(t)$ , 得最简单的方程 $d(x-y)/dt=2(x-y)$ . 它有解 $x-y=(x_{0}-y_{0})e^{2t}$ .

如果 $x_{0}\ne y_{0}$ ，右端永远不等于零，因此 $x=y=0$ 永远不可能发生。

- 证 若 $x_{0}=y_{0}$ 。在此情形 $x(t)=y(t)$ ，因此每个解都是直线 $x=y$ 的参数式。我们可以试图得到形式 $x=x_{0}-at,y=y_{0}-at$ 的解。如果 $u(t)=2(x_{0}-at)-a$ ，则它将是一个解。通过取 $a=x_{0}/t_{0}$ ，则 $t=t_{0}$ 时， $x=y=0$ 。

- 答 ${\begin{aligned} z&=125-2x^{2}-3y^{2}, \\ x^{3}&=5y^{2}. \end{aligned}$

设 $\Gamma $ 在 $xOy$ 平面上的投影为曲线 $L,\Sigma :z=f(x,y)=125-2x^{2}-3y^{2}$ 。因攀岩者总是沿最陡峭的方向攀登，该方向必是 $f(x,y)$ 的梯度方向

$$ gradf(x,y)=(-4x,-6y). $$

该方向应平行于 $L$ 的切线方向 $(dx,dy)$ ，由对应坐标成比例可得微分方程

$$ \frac{dx}{-4x}=\frac{dy}{-6y}. $$

解此微分方程可得 $x^{3}=Cy^{2}$ 。由初始条件 $y|_{x=5}=5$ ，则 $L:x^{3}=5y^{2}$ . $\Gamma $ 的方程为

$$ {\begin{array}{l} z=125-2x^{2}-3y^{2} \\ x^{3}=5y^{2} \end{array}. $$

- 答 $x=aln\frac{a+\sqrt{a^{2}-y^{2}}}{y}-\sqrt{a^{2}-y^{2}}$ .

分析 利用曲线运动的运动方向就是曲线的切线方程这一物理学基本概念,本题可转化为一个纯粹的几何问题.

当拖拉机前进到 $x$ 轴上的 $P$ 点时，重物运动到 $Q=(x,y)$ 点，记 $N$ 为 $Q$ 点在 $x$ 轴上的投影（答题13图），此时必有

$$ PQ=a, QN=y, PN=\sqrt{a^{2}-y^{2}} $$

及 $PQ$ 为所求曲线在 $Q$ 点处的切线. 由此可得微分方程

![](jj_v2/rId107.jpg)

$$ \frac{dy}{dx}=-\frac{QN}{PN}=-\frac{y}{\sqrt{a^{2}-y^{2}}}. $$

答题13图

这是一个可分离变量微分方程,其初始条件为 $y(0)=a$ . 分离变量并积分

$$ \int \frac{\sqrt{a^{2}-y^{2}}}{y}dy=-\int dx, $$

得

$$ x=aln\frac{a+\sqrt{a^{2}-y^{2}}}{y}-\sqrt{a^{2}-y^{2}}. $$

评注 关于左式积分,其计算过程如下

$$     \backslash begin\{array\}\{r l\} \backslash int \backslash frac \{\backslash sqrt \{a ^ \{2\} - y ^ \{2\}\}\}\{y\} \backslash mathrm\{d\} y \& \backslash xlongequal \{y = a \backslash cos t\} a \backslash int \backslash frac \{\backslash \sin ^ \{2\} t\}\{\backslash cos t\} \backslash mathrm\{d\} t \backslash \backslash  \& = - a \backslash int \backslash left(\backslash frac \{1\}\{\backslash cos t\} - \backslash cos t\backslash right) \backslash mathrm\{d\} t = - a \backslash ln | \backslash sec t + \backslash tan t | + a \backslash sin t + C \backslash \backslash  \& = - a \backslash ln \backslash left(\backslash frac \{a\}\{y\} + \backslash frac \{\backslash sqrt \{a ^ \{2\} - y ^ \{2\}\}\}\{y\}\backslash right) + \backslash sqrt \{a ^ \{2\} - y ^ \{2\}\} + C. \backslash end\{array\}     $$

  - 答 $m(20)=1000-900e^{-1}\approx 668.9(g)$

设时刻 $t$ 容器内的含盐量为 $m(t)$ ，由于盐水溶液的体积没有发生改变，仍然是 $100L$ ，所以此时容器内盐水的浓度为 $\frac{m}{100}g/L$ 。

设 $[t,t+dt]\subset [0,+\infty )$ ，在这一时间段内，根据物料平衡原理，有

容器内盐量的改变量 = 注入盐水的含盐量 - 排出盐水的含盐量，

即

$$ dm=5\times 10\times dt-5\times \frac{m}{100}\times dt. $$

这是一个可分离变量的微分方程,分离变量得

$$ \frac{dm}{m-1000}=-\frac{dt}{20}, $$

积分，得

$$ \ln (m-1000)=-\frac{t}{20}+\ln C, $$

即

$$ m=1000+Ce^{-\frac{t}{20}}. $$

代入初始条件 $m(0)=100$ ，得 $C=-900$ ，所以在时刻 $t$ 容器内的含盐量为

$$ m=1000-900e^{-\frac{t}{20}}, $$

于是可求出 20min 后容器内的盐水的含盐量为

$$ m(20)=1000-900e^{-1}\approx 668.9(g). $$

- 答 经过约 30 分 6 秒以后容器内盐水含盐量超过 800g.

解不等式

$$ 1000-900e^{-\frac{t}{20}}>800, $$

得

$$ t>-20\ln \frac{1000-800}{900}\approx 30.1(min), $$

可知经过约 30 分 6 秒时间容器内盐水含盐量超过 800g.

- 答 $t=\frac{2L}{3v_{0}}(h)$ .

以我缉私艇初始位置为原点 $O$ ，正东方为 $x$ 轴正向，建立坐标系如图。由题意知走私船自 $(L,0)$ 点开始在直线 $x=L$ 上沿正 $y$ 轴方向逃窜。

由于我缉私艇始终对准走私船进行追击,所以走出的路径一定是一条曲线,设其方程为 $y=y(x)$ .

![](jj_v2/rId110.jpg)

在时刻 $t$ ，我缉私艇的位置为 $P=(x,y)$ ，而走私船的位置为 $Q=(L,v_{0}t)$ ，则应有如下关系式

答题15图

$$ y^{'}=\frac{dy}{dx}=\frac{v_{0}t-y}{L-x}, 及 \int \sqrt{1+(y^{'})^{2}}dx=2v_{0}t. $$

从以上两式中消去 $t$ ，得到

$$ \int \sqrt{1+(y^{'})^{2}}dx=2[y+(L-x)y^{'}]. $$

方程两边同时对 $x$ 求导，得

$$ \sqrt{1+(y^{'})^{2}}=2(L-x)y^{''}. $$

这是一个可降阶的二阶方程，其初始条件为 $y(0)=0,y^{'}(0)=0$ .

以 $p=y^{'}$ 为新的未知函数，仍以 $x$ 为自变量，则有 $y^{''}=p^{'}$ ，原方程可化为

$$ \frac{dp}{\sqrt{1+p^{2}}}=\frac{dx}{2(L-x)}. $$

积分得

$$ \ln (p+\sqrt{1+p^{2}})=\ln C_{1}-\frac{1}{2}\ln (L-x). $$

代入初始条件 $p(0)=0$ ，可得 $C_{1}=\sqrt{L}$ ，即 $arshp=\ln \sqrt{\frac{L}{L-x}}$ ，由此可得

$$ p=y^{'}=sh(\ln \sqrt{\frac{L}{L-x}})=\frac{1}{2}(\sqrt{\frac{L}{L-x}}-\sqrt{\frac{L-x}{L}}). $$

再次积分得

$$ y=-\sqrt{L(L-x)}+\frac{1}{3\sqrt{L}}(L-x)^{\frac{3}{2}}+C_{2}. $$

代入初始条件 $y(0)=0$ ，可得 $C_{2}=\frac{2}{3}L$ ，即

$$ y=-\sqrt{L(L-x)}+\frac{1}{3\sqrt{L}}(L-x)^{\frac{3}{2}}+\frac{2}{3}L. $$

在上式中，令 $x=L$ ，则有 $y=\frac{2}{3}L$ ，这就说明了当走私船逃窜到 $(L,\frac{2}{3}L)$ 处时，被我缉私艇追及，由此可知追击走私船所需花的时间为 $t=\frac{2L}{3v_{0}}(h)$

评注 我缉私艇在追捕走私船过程中走出的轨迹也称为追线.

- 答 $x=e^{y}$ .

设在时刻 t，容器内水的液面高度为 h，而水的体积为 V，则有

$$ V=\pi \int f^{2}(y)dy, $$

![](jj_v2/rId113.jpg)

所以有

$$ \frac{dV}{dt}=\frac{dV}{dh}\cdot \frac{dh}{dt}=\pi f^{2}(h)\frac{dh}{dt}. $$

由题意中的条件可设 $\frac{dV}{dt}=k_{1}$ ，和

答题16图

$$ \frac{dh}{dt}=\frac{k_{2}}{2V+\pi }=\frac{k_{2}}{\pi +2\pi \int f^{2}(y)dy}, $$

其中 $k_{1},k_{2}$ 都是常数. 代入可得

$$ k_{1}=\pi f^{2}(h)\frac{k_{2}}{\pi +2\pi \int f^{2}(y)dy}, $$

化简得

$$ f^{2}(h)=\frac{k_{1}}{k_{2}}[1+2\int f^{2}(y)dy]. $$

根据 $f(0)=1$ ，可确认 $k_{1}=k_{2}$ ，再往上式两边同对 $h$ 求导，得

$$ 2f(h)f^{'}(h)=2f^{2}(h), 即 f^{'}(h)=f(h). $$

这是一个一阶可分离变量方程，分离变量积分，再利用初始条件 $f(0)=1$ ，即可解得 $f(h)=e^{h}$ ，即侧壁的轴截线方程为 $x=e^{y}$

- 答 $f(x)=\frac{1}{4e}x^{2}-\frac{e}{2}\ln x+\frac{e}{4}$ .

视 $M_{1}$ 为定点， $M_{2}$ 为动点，分别将它们的坐标记为

$$ M_{1}=(x_{0},f(x_{0})),M_{2}=(x,f(x)). $$

由题意可得方程

![](jj_v2/rId116.jpg)

$$ \begin{array}{l} [f(x_{0})-x_{0}f^{'}(x_{0})]-[f(x)-xf^{'}(x)] \\ =\int \sqrt{1+[f^{'}(x)]^{2}}dx. \end{array} $$

答题17图

等式两边同时对 $x$ 求导，得二阶方程

$$ xf^{''}(x)=\sqrt{1+[f^{'}(x)]^{2}}, $$

其初始条件为

$$ f(e)=0, f^{'}(e)=0. $$

由于方程中不含未知函数 $f(x)$ ，所以可作变量代换，以 $p=f^{'}(x)$ 为新未知函数，仍然以 $x$ 为自变量，则有 $f^{''}(x)=p^{'}$ ，原方程可化为

$$ xp^{'}=\sqrt{1+p^{2}}, p(e)=0. $$

这是一个可分离变量的一阶方程,分离变量并积分得

即

从而有

$$ \begin{array}{l} \ln (p+\sqrt{1+p^{2}})=\ln x+\ln C_{1}, \\ arshp=\ln x+\ln C_{1}, \\ f^{'}(x)=p=sh[\ln (C_{1}x)]=\frac{1}{2}(C_{1}x-\frac{1}{C_{1}x}). \end{array} $$

根据初始条件 $f^{'}(e)=0$ ，可确定出 $C_{1}=\frac{1}{e}$ ，所以有

$$ f^{'}(x)=\frac{1}{2}(\frac{x}{e}-\frac{e}{x}), $$

再积分得

$$ f(x)=\frac{1}{4e}x^{2}-\frac{e}{2}\ln x+C_{2}. $$

由初始条件 $f(e)=0$ ，可确定出 $C_{2}=\frac{e}{4}$ ，于是得到所求曲线之方程为

$$ f(x)=\frac{1}{4e}x^{2}-\frac{e}{2}\ln x+\frac{e}{4}. $$

- 答 15.1(m).

设在时刻 $t$ ，物体高度为 $x$ ，则根据牛顿第二运动定律可得到微分方程

$$ m\frac{d^{2}x}{dt^{2}}=-mg-k(\frac{dx}{dt})^{2}. $$

这是一个不显含 $x$ 的二阶特殊方程，以 $v=\frac{dx}{dt}$ 为新的未知函数，仍以 $t$ 为自变量，原方程可化为

$$ m\frac{dv}{dt}=-mg-kv^{2}. $$

这是一个可分离变量得方程,分离变量,再积分得

$$ v=\sqrt{\frac{mg}{k}}\tan (C-\sqrt{\frac{kg}{m}}t). $$

由 $v(0)=v_{0}$ ，可得到 $C=\arctan (\sqrt{\frac{k}{mg}}v_{0})$ ，即有

$$ v=\sqrt{\frac{mg}{k}}\tan (\arctan (\sqrt{\frac{k}{mg}}v_{0})-\sqrt{\frac{kg}{m}}t). $$

到达最高点时，有 $v(t)=0$ ，可解得

$$ t_{0}=\sqrt{\frac{m}{kg}}\arctan (\sqrt{\frac{k}{mg}}v_{0}). $$

从而可得此爆竹最高能到达的高度为

$$ \begin{array}{l} h=\int v(t)dt=\int \sqrt{\frac{mg}{k}}\tan (\arctan (\sqrt{\frac{k}{mg}}v_{0})-\sqrt{\frac{kg}{m}}t)dt \\ =\frac{m}{k}\{\ln cos[\arctan (\sqrt{\frac{k}{mg}}v_{0})-\sqrt{\frac{kg}{m}}t]\}|_{0}^{t_{0}}=\frac{m}{2k}\ln (1+\frac{k}{mg}v_{0}^{2}). \end{array} $$

以具体数据代入得

$$ h=\frac{1}{2\times 0.025}\ln (1+\frac{0.025}{1\times 9.81}\times 21^{2})=20ln2.124\approx 15.1(m). $$

- 答雪是从早晨7点22分55秒开始下的.

设 $x=x(t)$ 为扫雪机从开始下雪起到时刻 $t$ 走过的距离， $h=h(t)$ 为下雪时起到时刻 $t$ 时的积雪深度。因下雪速度是恒定的，则 $\frac{dh}{dt}=C$ （常数），于是 $h=Ct+C_{1}$ 。又因 $t=0$ 时， $h=0$ ，故 $C_{1}=0$ ，从而 $h=Ct$ 。

因为扫雪机每小时扫去的积雪的体积为常数，故扫雪机前进的速度与积雪的深度成反

比，即 $\frac{dx}{dt}=\frac{k}{h}$ ，其中 $k$ 是常数．这样 $\frac{dx}{dt}=\frac{A}{t}$ ，其中 $A=\frac{k}{C}$ 解此方程得到

$x=Alnt+B(B$ 为任意常数).

设 $T$ 是开始下雪到扫雪机起动工作这段时间，则 $t=T$ 时， $x=0;t=T+1$ 时， $x=2;t=T+2$ 时， $x=3$ . 于是有

$$ AlnT+B=0, Aln(T+1)+B=2, Aln(T+2)+B=3. $$

上述第二和第一个式子相减得 $Aln\frac{T+1}{T}=2$ ；第三和第二个式子相减得 $Aln\frac{T+2}{T+1}=1$ 。从而可推出 $(\frac{T+2}{T+1})^{2}=\frac{T+1}{T}$ 。于是 $T=\frac{\sqrt{5}-1}{2}\approx 0.618(h)$ ，约37分5秒。

则这场雪是从早晨7点22分55秒开始下的.

- 答 (1) 上界为 $15+\frac{20}{k}(C^{\circ }),k$ 是某个常数；(2) $9.8(C^{\circ }/h)$ .

设在启动后经 $t(h)$ 后CPU的温度为 $T(t)$ ，在时间段 $[t,t+dt]$ 内CPU温度的变化情况，根据

CPU 温度的改变量 $dT=$ 自身的升温作用 $20dt$ —空气的降温效果 $k(T-15)dt$ ,

即有

$$ \frac{dT}{dt}=20-k(T-15), $$

其中 k 是一个正的常数.

上述方程式是一个可分离变量方程，用分离变量法求解，可得通解为

$$ T=15+\frac{20}{k}+Ce^{-kt}. $$

由初始条件 $T(0)=15$ 可得 $C=-\frac{20}{k}$ ，从而得到特解

$$ T=15+\frac{20}{k}(1-e^{-k}). $$

- 由 $\frac{dT}{dt}=20e^{-kt}>0$ ，可知 CPU 温度 $T$ 是关于时间 $t$ 的单调增加函数。另一方面，因为 $T<\lim _{t\to +\infty }[15+\frac{20}{k}(1-e^{-kt})]=15+\frac{20}{k}$ ，

所以函数 $T(t)$ 有上界.

- 由 $\frac{dT}{dt}|_{t=1}=14$ ，可知 $e^{-k}=0.7$ ，于是有

$$ \frac{dT}{dt}|_{t=2}=20e^{-2k}=20(0.7)^{2}=9.8(C^{\circ }/h). $$

5.2 线性常微分方程

- 答 (1) $y=C_{1}+C_{2}e^{x}+C_{3}e^{-2x}+(\frac{1}{6}x^{2}-\frac{4}{9}x)e^{x}-x^{2}-x$ ; (2) $\tilde{y}=C_{1}e^{x}+C_{2}e^{3x}$ , $y^{*}=e^{x}(Acosx+Bsinx)+x(ax+b)e^{3x},y=\tilde{y}+y^{*}$ .

(1), (2) 均用待定系数法和叠加原理.

  - 答 $y=Ce^{x}-x^{3}-3x^{2}-6x-7$ .

对应的齐次方程的通解为 $\tilde{y}=Ce^{x}$ ，方程的算子形式为 $(D-1)y=x^{3}+1$ ，则特解为

$$ \begin{aligned} y^{*}&=\frac{1}{D-1}(x^{3}+1)=(-1-D-D^{2}-D^{3})(x^{3}+1) \\ &=-(x^{3}+1)-3x^{2}-6x-6=-x^{3}-3x^{2}-6x-7. \end{aligned} $$

于是该方程的通解为 $y=Ce^{x}-x^{3}-3x^{2}-6x-7$ .

- 答 $y=C_{1}\cos x+C_{2}\sin x+x^{2}-x.$

对应的齐次方程的通解为 $\tilde{y}=C_{1}\cos x+C_{2}\sin x$ 。方程的算子形式为 $(D^{2}+1)y=x^{2}-x+2$ ，特解为

$$ y^{*}=\frac{1}{D^{2}+1}(x^{2}-x+2)=(1-D^{2})(x^{2}-x+2)=(x^{2}-x+2)-2=x^{2}-x. $$

则方程的通解为 $y=C_{1}\cos x+C_{2}\sin x+x^{2}-x$ .

- 答 $y=(C_{1}+C_{2}x)e^{2x}+\frac{x^{2}}{2}e^{2x}.$

对应的齐次方程的通解为 $\tilde{y}=(C_{1}+C_{2}x)e^{2x}$ .方程的算子形式为 $(D-2)^{2}y=e^{2x}$ ，特解为

$$ y^{*}=\frac{1}{(D-2)^{2}}e^{2x}=e^{2x}\frac{1}{D^{2}}1=\frac{x^{2}}{2}e^{2x}. $$

故方程的通解为 $y=(C_{1}+C_{2}x)e^{2x}+\frac{x^{2}}{2}e^{2x}$ .

- 答 $y=C_{1}\sin x+C_{2}\cos x+x^{2}-x-\frac{9}{2}xcosx+sin2x.$

对应的齐次方程的通解为 $\tilde{y}=C_{1}\cos x+C_{2}\sin x$ 。方程的算子形式为 $(D^{2}+1)y=x^{2}-x+2+9\sin x-3sin2x$ 。

特解为 $y^{*}=\frac{1}{D^{2}+1}(x^{2}-x+2+9\sin x-3sin2x)$ $=\frac{1}{D^{2}+1}(x^{2}-x+2)+9\frac{1}{D^{2}+1}\sin x-3\frac{1}{D^{2}+1}sin2x$ $=x^{2}-x-\frac{9}{2}xcosx+sin2x.$

则方程的通解为 $y=C_{1}\sin x+C_{2}\cos x+x^{2}-x-\frac{9}{2}xcosx+sin2x.$

- 答 原方程为 $y^{''}+\frac{1}{2}y^{'}-\frac{1}{2}y=e^{x}$ ，通解为 $C_{1}e^{\frac{x}{2}}+C_{2}e^{-x}+e^{x}$ .

因两个非齐次特解的差是对应对齐次方程的解，故

$$ y_{1}=(e^{x}+e^{\frac{x}{2}})-e^{x}=e^{\frac{x}{2}}, y_{2}=(e^{x}+e^{-x})-e^{x}=e^{-x} $$

是对应齐次方程的两个线性无关的解。于是对应的齐次方程有两个特征根 $r_{1}=\frac{1}{2}$ 和 $r_{2}=-1$ ，这样非齐次方程为 $y^{''}+\frac{1}{2}y^{'}-\frac{1}{2}y=f(x)$ 。将特解 $e^{x}$ 代入到这个方程可得 $f(x)=e^{x}$ ，故原方程为 $y^{''}+\frac{1}{2}y^{'}-\frac{1}{2}y=e^{x}$ ，相应的通解为 $C_{1}e^{\frac{x}{2}}+C_{2}e^{-x}+e^{x}$ 。

- 答 $y=C_{1}+C_{2}x^{3}+C_{3}x^{-1}-\frac{1}{2}x^{2}$ .

取代换 $x=e^{t}$ ，微分算子记为 $D=\frac{d}{dt}$ ，则原方程可变为

化简得

$$ \begin{aligned} D(D-1)(D-2)y+D(D-1)y-4Dy&=3e^{2t}, \\ (D^{3}-2D^{2}-3D)y&=3e^{2t}. \end{aligned} $$

特征根 $r=0,3,-1$ ，新方程对应的齐次方程的通解为 $\tilde{y}=C_{1}+C_{2}e^{3t}+C_{3}e^{-t}$

新方程的特解为

$$ \begin{aligned} y^{*}&=\frac{1}{D^{3}-2D^{2}-3D}3e^{2t}=3e^{2t}\frac{1}{(D+2)^{3}-2(D+2)^{2}-3(D+2)}1 \\ &=3e^{2t}\frac{1}{D^{3}+4D^{2}+D-6}1=-\frac{1}{2}e^{2t}. \end{aligned} $$

则新方程的通解为

$$ \hat{y}=\tilde{y}+y^{*}=C_{1}+C_{2}e^{3t}+C_{3}e^{-t}-\frac{1}{2}e^{2t}. $$

最后，原方程的通解为

$$ y=C_{1}+C_{2}x^{3}+C_{3}x^{-1}-\frac{1}{2}x^{2}. $$

- 答 $f(u)={\begin{matrix} Ash\sqrt{cx}, & c>0, \\ Au, & c=0, \\ Asin\sqrt{-cx}, & c<0, \end{matrix}$ 其中 $A$ 是任意常数.

对于给定的方程令 $x=y=0$ ，则得 $f(0)=0$ 又对其两边关于 $x,y$ 先后求两次偏导数得

$$ \begin{array}{l} 2f(x)f^{'}(x)=f^{'}(x+y)f(x-y)+f(x+y)f^{'}(x-y), \\ 0=f^{''}(x+y)f(x-y)-f(x+y)f^{''}(x-y). \end{array} $$

作变量代换 $x+y=u,x-y=v$ ，则对于任何实数 $u,v$ 都有

$$ f^{''}(u)f(v)=f(u)f^{''}(v). $$

如果 $f(v)\equiv 0$ ，则该函数方程的解为 $f(x)\equiv 0$ 。若 $f(v)\ne 0$ ，则存在一点 $v_{0}$ 使得 $f(v_{0})\ne 0$ ，则可令 $c=\frac{f^{''}(v_{0})}{f(v_{0})}$ ，即化为 $f^{''}(u)=cf(u)$ . 根据初值条件 $f(0)=0$ 即可求得解为 $f(u)={\begin{matrix} Ash\sqrt{c}x, & c>0 \\ Au, & c=0 \\ Asin\sqrt{-c}x, & c<0, \end{matrix}$ ，其中 $A$ 是任意常数.

- 证 以 $e^{-x}y^{'}$ 乘方程，并从0到 $T$ 积分，得

$$ \int e^{-x}y^{'}y^{''}dx+\int yy^{'}dx=0. $$

从而

$$ y^{2}(T)+2\int e^{-x}y^{'}y^{''}dx=y^{2}(0). $$

这时存在对于某个 $\xi \in [0,T]$ ，使得

$$ 2\int e^{-x}y^{'}y^{''}dx=2\int y^{'}y^{''}dx=[y^{'}(\xi )]^{2}-[y^{'}(0)]^{2}(见本题注). $$

于是得到

$$ y^{2}(T)+[y^{'}(\xi )]^{2}=y^{2}(0)+[y^{'}(0)]^{2}. $$

这表明 $y(T)$ 是有界的.

评注 此处用到了一个积分中值定理：若 $f(x)$ 非负单调减少， $g(x)$ 可积，则存在 $\xi \in [a,b]$ 使得 $\int f(x)g(x)dx=f(a+0)\int g(x)dx.$

- 答 运行时间为 $12\ln \frac{10}{9}$ .

运动的微分方程是 $md^{2}x/dt^{2}=kdx/dt.$ 初始条件是当 $t=0$ 时， $x=0,dx/dt=1000.$ 当设 $t=T$ 时， $x=1200,dx/dt=900,T$ 是所求时间.

令 $b=k/m$ ，则 $d^{2}x/dt^{2}=(-b)dx/dt.$ 于是

$$ dx/dt=Ae^{-bx}, x=-\frac{1}{b}\cdot Ae^{-bx}-c, $$

其中 $A,c$ 是任意常数. 进一步可得 $dx/dt=-bx+c$ .

由条件得 $1000=c,900=-1200b+c$ ，即 $b=1/12$ 。于是

$$ T=\int (\frac{dt}{dx})dx=\int \frac{dx}{1000-(x/12)}=12\ln \frac{10}{9}. $$

- 证 该方程是二阶线性非齐次方程, 因为 $y_{1}(x),y_{2}(x),y_{3}(x)$ 都是非齐次方程的特解, 故 $y_{2}(x)-y_{1}(x),y_{3}(x)-y_{1}(x)$ 是原方程相应的齐次线性方程的特解, 且由

$$ \frac{y_{2}(x)-y_{1}(x)}{y_{3}(x)-y_{1}(x)}\ne 常数 $$

知 $y_{2}(x)-y_{1}(x)$ 与 $y_{3}(x)-y_{1}(x)$ 线性无关. 又 $y_{1}(x)$ 是原方程的一个特解, 故由线性方程解的结构定理知

$$ y=y_{1}(x)+C_{1}[y_{2}(x)-y_{1}(x)]+C_{2}[y_{3}(x)-y_{1}(x)] $$

是原方程的通解，即

$$ y(x)=(1-C_{1}-C_{2})y_{1}(x)+C_{1}y_{2}(x)+C_{2}y_{3}(x) $$

为给定方程的通解 $(C_{1},C_{2}$ 为任意常数).

- 证 设 $y_{i}(x)(i=1,2)$ 是齐次线性方程

$$ \frac{d^{2}y}{dx^{2}}+p(x)\frac{dy}{dx}+q(x)y=0 $$

的任意两个解，则

$$ \frac{d^{2}y_{1}}{dx^{2}}+p(x)\frac{dy_{1}}{dx}+q(x)y_{1}=0, $$

$$ \frac{d^{2}y_{2}}{dx^{2}}+p(x)\frac{dy_{2}}{dx}+q(x)y_{2}=0. $$

用 $y_{1}$ 乘式（**）减去用 $y_{2}$ 乘式（*）得到

$$ p(y_{1}y_{2}^{'}-y_{2}y_{1}^{'})+y_{1}y_{2}^{''}-y_{2}y_{1}^{''}=0, $$

可以化成

$$ (y_{1}y_{2}^{'}-y_{2}y_{1}^{'})^{'}=-p(y_{1}y_{2}^{'}-y_{2}y_{1}^{'}), $$

即

$$ \frac{dW(x)}{dx}=-p(x)W(x). $$

从而

$$ W(x)=W(x_{0})e^{-\int p(s)ds}. $$

- 答 $f(x)=a(\cos x+\frac{1+sin1}{cos1}\sin x)$ ，其中 $a$ 是任意常数.

在题设方程的两端求导可得 $f^{''}(x)=-f^{'}(1-x)=-f(x)$ ，则得到微分方程 $f^{''}(x)+f(x)=0$ ，此方程的通解为 $f(x)=acosx+bsinx$ ，其中 $a,b$ 是任意常数。又因 $f^{'}(1)=f(0)$ ， $f^{'}(x)=-asinx+bcosx$ ，则 $a=-asin1+bcos1$ 。于是 $b=\frac{a(1+sin1)}{cos1}$ ，这样 $f(x)=a(\cos x+\frac{1+sin1}{cos1}\sin x)$ ，其中 $a$ 是任意常数。

11. 答 最大滑行距离为 163.7m.

设汽艇的质量为 $m(kg)$ ，关闭动力后 $t(s)$ 后，汽艇滑行了 $x(m)$ ，根据牛顿第二运动定律，有

$$ m\frac{d^{2}x}{dt^{2}}=-k\frac{dx}{dt}, 即 x^{''}+\mu x^{'}=0, $$

其中 $\mu =\frac{k}{m}$ . 上述方程是二阶常系数线性齐次方程, 其通解为

$$ x=C_{1}+C_{2}e^{-\mu t}. $$

根据初始条件 $x(0)=0,x^{'}(0)=\frac{27000}{3600}=7.5(m/s)$ ，可确定出 $C_{1}=\frac{7.5}{\mu },C_{2}=-\frac{7.5}{\mu }$ ，从而可得方程的特解，即汽艇的运动方程为

$$ x=\frac{7.5}{\mu }(1-e^{-\mu t}). $$

根据条件 $x^{'}(20)=\frac{10800}{3600}=3(m/s)$ ，即 $3=7.5e^{-20\mu }$ ，可确定此特解中的另一个待定常数 $\mu =\frac{ln2.5}{20},$ 对应地 $x=\frac{150}{ln2.5}(1-e^{-\frac{ln2.5}{20}t}).$

由于在任何时刻都有 $\frac{dx}{dt}=7.5e^{-\frac{ln2.5}{20}t}>0$ ，从理论上说，这艘汽艇是永远不会停下来的，但是由于 $\lim _{t\to +\infty }\frac{150}{ln2.5}(1-e^{-\mu t})=\frac{150}{ln2.5}\approx 163.7(m)$ 所以，可得最大滑行距离为 $163.7m$

12. 答 779kg.

浮筒在重力等于浮力时, 是稳定地静止不动的. 若静止状态被破坏, 则当重力大于浮力时, 浮筒会做下沉运动; 当重力小于浮力时, 浮筒会做上浮运动.

取稳定、静止不动时的浮筒底部作为坐标原点，铅直向下作为 $x$ 轴正向.

现在设在时刻 $t$ ，浮筒底部运动到点 $x$ ，则当 $x>0$ 时，有一个向上的作用力，即在区间

$[0,x]$ 上新增加的浮力；当 $x<0$ 时，有一个向下的作用力，即在区间 $[x,0]$ 上新减少的浮力.

以 m, s, kg 表示长度、时间及质量的单位，当浮筒运动到点 x 时，浮筒除了受到浮力增减的作用外，还有一个正比于运动速度的阻力（设比例系数为正数 k），所以它受到的总的外力为

$$ F=-g(\pi r^{2}x)-k\frac{dx}{dt}=-7704.8x-k\frac{dx}{dt}. $$

![](jj_v2/rId122.jpg)

设浮筒的质量为 $m$ ，则根据牛顿第二运动定律可得微分方程

$$ m\frac{d^{2}x}{dt^{2}}=-7704.8x-k\frac{dx}{dt}. $$

答题12图

若记 $\mu =\frac{k}{m}$ ，则此方程可化为

$$ \frac{d^{2}x}{dt^{2}}+\mu \frac{dx}{dt}+\frac{7704.8}{m}x=0. $$

这是一个二阶线性常系数齐次微分方程,根据题意可知,必有 $\mu ^{2}<4\times \frac{7704.8}{m}$ (特征根的判别). 解此方程得到浮筒的运动方程为

$$ x=e^{-\frac{\mu }{2}t}(C_{1}\cos \sqrt{\frac{7704.8}{m}-\frac{\mu ^{2}}{4}}t+C_{2}\sin \sqrt{\frac{7704.8}{m}-\frac{\mu ^{2}}{4}}t)=e^{-\frac{\mu }{2}t}Asin(\omega t+\alpha ), $$

其中

$$ A=\sqrt{C_{1}^{2}+C_{2}^{2}},\alpha =\arctan \frac{C_{1}}{C_{2}},\omega =\sqrt{\frac{7704.8}{m}-\frac{\mu ^{2}}{4}}. $$

根据题意，振动周期为 $T=2$ ，即 $\frac{2\pi }{\omega }=2$ ，可得

$$ \sqrt{\frac{7704.8}{m}-\frac{\mu ^{2}}{4}}=\pi . $$

又根据振幅衰减规律，在一个周期后的振幅为 $e^{-\frac{\mu }{2}(t+2)}$ ，于是可得

$$ e^{-\frac{u}{2}}(t+2)/e^{-\frac{u}{2}t}=\frac{3}{4}, $$

即

$$ e^{-\mu }=\frac{3}{4}, \mu =\ln \frac{4}{3}. $$

代入式 $(*)$ ，即得

$$ m=\frac{7704.8}{\pi ^{2}+\frac{1}{4}\ln ^{2}(\frac{4}{3})}\approx 779(kg). $$

5.3 综合题

- 证 因 $r_{1}+r_{2}=-p,r_{1}r_{2}=q$ ，原方程可化为

$$ (y^{'}-r_{1}y)^{'}-r_{2}(y^{'}-r_{1}y)=f(x). $$

令 $u=y^{'}-r_{1}y$ ，则方程变为 $u^{'}-r_{2}u=f(x)$ .此一阶线性方程的通解为

$$ u=e^{r_{2}x}(\int e^{-r_{2}x}f(x)dx+C_{1}), $$

即

$$ y^{'}-r_{1}y=e^{r_{2}x}(\int e^{-r_{2}x}f(x)dx+C_{1}). $$

再解此一阶线性方程得

$$ y=e^{r_{1}x}(\int e^{-r_{1}x}(e^{r_{2}x}\int e^{-r_{2}x}f(x)dx+C_{1})dx+C_{2}). $$

*2. 证 此时在任何区间上，由 $y_{1}(x),y_{2}(x)$ 构成的朗斯基行列式

$$ W(x)=|\begin{matrix} y_{1}(x) & y_{2}(x) \\ y_{1}^{'}(x) & y_{2}^{'}(x) \end{matrix}|=y_{1}(x)y_{2}^{'}(x)-y_{1}^{'}(x)y_{2}(x)\ne 0. $$

不妨设 $\alpha <\beta $ 。此时 $y_{2}(\alpha )\ne 0,y_{2}(\beta )\ne 0$ ，否则与恒有 $W(x)\ne 0$ 相矛盾。用反证法，假若在区间 $(\alpha ,\beta )$ 上没有 $y_{2}(x)$ 的零点。令 $F(x)=\frac{y_{1}(x)}{y_{2}(x)}$ ，则 $F(x)$ 在区间 $[\alpha ,\beta ]$ 连续、可导，且 $F(\alpha )=F(\beta )=0$ 。由罗尔定理可知存在 $\xi \in (\alpha ,\beta )$ 使得 $F^{'}(\xi )=0$ ，即 $F^{'}(\xi )=\frac{y_{1}^{'}(\xi )y_{2}^{'}(\xi )-y_{1}(\xi )y_{2}^{'}(\xi )}{y_{2}^{2}(\xi )}=0$ ，则必有

$$ W(\xi )=y_{1}(\xi )y_{2}^{'}(\xi )-y_{1}^{'}(\xi )y_{2}(\xi )=0. $$

这与朗斯基行列式恒不为零相矛盾. 故在 $\alpha ,\beta $ 之间必存在 $y_{2}(x)$ 的一个零点.

- 答通解为 $\sqrt{x}\phi (y)+\psi (x)$ , 其中 $\phi (y),\psi (x)$ 有连续的二阶导数.

原方程可变为 $\frac{\partial }{\partial y}(\frac{\partial z}{\partial x}-\frac{1}{2x}\cdot z)=0$ ，故 $\frac{\partial z}{\partial x}-\frac{1}{2x}\cdot z=f(x)$ ，其中可假定 $f(x)$ 是任意的连续函数．将上述一阶偏微分方程看作关于 $x$ 的一阶线性方程，则

$$ z=e^{\int \frac{dx}{2x}}(\int f(x)e^{-\int \frac{dx}{2x}}dx+\phi (y))=\sqrt{x}\int f(x)e^{-\int \frac{dx}{2x}}dx+\sqrt{x}\phi (y), $$

其中 $\phi (y)$ 有连续的二阶导数。由 $f(x)$ 的任意性，可设 $\psi (x)=\sqrt{x}\int f(x)e^{-\int \frac{dx}{2x}}dx$ ，其中 $\psi (x)$ 有连续的二阶导数。因此该偏微分方程的通解为 $\sqrt{x}\phi (y)+\psi (x)$ ，其中 $\phi (y),\psi (x)$ 有连续的二阶导数。

*4. 答 当 $n\ne 0$ 时

$$ y=\frac{1}{2}(u+v)=\frac{1}{2}((1-nx)^{-\frac{1}{n}}+(1-nx)^{\frac{1}{n}}), $$

$$ z=\frac{1}{2}(u-v)=\frac{1}{2}((1-nx)^{-\frac{1}{n}}-(1-nx)^{\frac{1}{n}}). $$

当 n=0 时， $y=chx,z=shx.$

令 $u=y+z$ ，将两个给定的方程相加，得

$$ \frac{du}{dx}=u^{n+1}, $$

这里当 x=0 时，u=1。

暂时假定 $n\ne 0$ ，用分离变量法及初始条件得

$$ u^{n}=\frac{1}{1-nx} $$

对于 $-\infty <x<\frac{1}{n}(n>0)$ 以及对于 $\frac{1}{n}<x<+\infty (n<0)$ 成立.

现在令 $v=y-z$ 并将两个给定的方程相减得

$$ \frac{dv}{dx}=-vu^{n}=\frac{-v}{1-nx}, $$

这里当 $x=0$ 时， $v=1$ . 再用分离变量法及初始条件，得 $v^{n}=1-nx$ . 所以

$$ y=\frac{1}{2}(u+v)=\frac{1}{2}((1-nx)^{-\frac{1}{n}}+(1-nx)^{\frac{1}{n}}), $$

$$ z=\frac{1}{2}(u-v)=\frac{1}{2}((1-nx)^{-\frac{1}{n}}-(1-nx)^{\frac{1}{n}}) $$

对于 $-\infty <x<\frac{1}{n}(n>0)$ 以及对于 $\frac{1}{n}<x<+\infty (n<0)$ 成立.

当 $n=0$ 的情况可以用同样的方法解之. 在这种情况下, $\frac{du}{dx}=u$ , $\frac{dv}{dx}=-v$ , 所以 $u=e^{x}$ , $u=e^{-x}$ , 从而 $y=chx$ , $z=shx$ 对于所有的 $x$ 成立.

- 答 $y=\frac{v_{0}}{3al^{2}}(3lx^{2}-x^{3}),0\le x\le 2l.$

设指向对岸方向为 $x$ 轴方向，顺水方向为 $y$ 轴方向，建立坐标系如答题5图所示。根据题意条件可知，在时刻 $t$ ，水平与垂直方向上的分速度分别为

![](jj_v2/rId126.jpg)

$$ v_{x}=\frac{dx}{dt}=a,v_{y}=\frac{dy}{dt}=kx(2l-x)=\frac{v_{0}}{l^{2}}x(2l-x), $$

答题5图

即

$$ \frac{dy}{dx}=\frac{v_{0}}{al^{2}}x(2l-x), $$

这是一个可分离变量方程. 分离变量再积分, 可得

$$ y=C+\frac{v_{0}}{3al^{2}}(3lx^{2}-x^{3}). $$

由初始条件 $(x_{0},y_{0})=(0,0)$ ，可得 $C=0$ ，即小船航行的轨迹方程为

$$ y=\frac{v_{0}}{3al^{2}}(3lx^{2}-x^{3}), 0\le x\le 2l. $$

- 答 $y=\frac{h}{2}[(\frac{x}{h})^{1-\frac{a}{b}}-(\frac{x}{h})^{1+\frac{a}{b}}],0\le x\le h.$

取 O 点位坐标原点, 从 O 指向对岸 A 的方向为 x 轴正向, 以河岸的顺水方向为 y 轴正向, 如答题 6 图建立坐标系. 设在时刻 t 渡船的位置为 $P=(x,y)$ , 渡船实际的速度 v 是由水流速度

$$ u_{1}=(0,a) $$

![](jj_v2/rId129.jpg)

答题6图

和渡船的航行速度

$$ u_{2}=(-\frac{bx}{\sqrt{x^{2}+y^{2}}},-\frac{by}{\sqrt{x^{2}+y^{2}}}) $$

的合成 $v=u_{1}+u_{2}$ ，所以有

$$ \frac{dx}{dt}=-\frac{bx}{\sqrt{x^{2}+y^{2}}},\frac{dy}{dt}=a-\frac{by}{\sqrt{x^{2}+y^{2}}}. $$

由此得到

$$ \frac{dy}{dx}=\frac{\frac{dy}{dt}}{\frac{dx}{dt}}=\frac{a-\frac{by}{\sqrt{x^{2}+y^{2}}}}{-\frac{bx}{\sqrt{x^{2}+y^{2}}}}=\frac{y}{x}-\frac{a}{b}\sqrt{1+(\frac{y}{x})^{2}}. $$

这是一个一阶齐次型方程，令 $z=\frac{y}{x}$ 即 $y=xz$ ，则有 $\frac{dy}{dx}=z+x\frac{dz}{dx}$ 代入上面方程中，可得到新方程 $x\frac{dz}{dx}=-\frac{a}{b}\sqrt{1+z^{2}},$ 分离变量得 $\frac{dz}{\sqrt{1+z^{2}}}=-\frac{adx}{bx},$

积分得 $arshz=-\frac{a}{b}(\ln x+\ln C)$ ,

即

$$ z=sh[\ln (Cx)^{-\frac{a}{b}}]=\frac{1}{2}[(Cx)^{-\frac{a}{b}}-(Cx)^{\frac{a}{b}}]. $$

以 $z=\frac{y}{x}$ 代回，得 $\frac{y}{x}=\frac{1}{2}[(Cx)^{-\frac{a}{b}}-(Cx)^{\frac{a}{b}}]$ ，

根据初始条件 $y(h)=0$ ，可确定出 $C=\frac{1}{h}$ ，所以渡船的轨迹曲线方程为

$$ y=\frac{h}{2}[(\frac{x}{h})^{1-\frac{a}{b}}-(\frac{x}{h})^{1+\frac{a}{b}}],0\le x\le h. $$

*7. 答 $L_{1}:\rho =\sqrt{2}ae^{\frac{\pi }{4}-\theta },L_{2}:\rho =\sqrt{2}ae^{\frac{3\pi }{4}-\theta },L_{3}:\rho =\sqrt{2}ae^{\frac{5\pi }{4}-\theta },L_{4}:\rho =\sqrt{2}ae^{\frac{7\pi }{4}-\theta }$ .

如答题7图所示，设第1个人追逐的轨迹方程为 $L_{1}$ ： $y=y(x)$ ，在该追捉曲线上任取一点 $P_{1}=(x,y)$ ，根据4条曲线具有旋转对称性的特点，可知在同一个时刻，有 $P_{2}=(-y,x)$ 。由于直线 $P_{1}P_{2}$ 的方向就是曲线 $L_{1}$ 在 $P_{1}$ 点处的切线方向，据此可得微分方程

![](jj_v2/rId132.jpg)

$$ \frac{dy}{dx}=\frac{x-y}{-y-x}. $$

答题7图

这是一个一阶齐次型微分方程，一般可用换元法 $(令u=\frac{y}{x})$ 来解，具体过程请读者自行给出.

这里根据4条曲线具有旋转对称性的具体特点，放在极坐标系中来解应该是比较理想的。因为只要求出了第1个人的运动轨迹方程 $L_{1}=\rho =\rho (\theta )$ ，也就同时得到了其他3个人的运动轨迹 $L_{i}:\rho =\rho (\theta -\frac{i-1}{2}\pi )(i=2,3,4)$ 。

在换元 $x=\rho \cos \theta ,y=\rho \sin \theta $ 下，有

原方程可化为

$$ \begin{array}{l} \frac{dy}{dx}=\frac{\sin \theta d\rho +\rho \cos \theta d\theta }{\cos \theta d\rho -\rho \sin \theta d\theta }, \\ \frac{\sin \theta d\rho +\rho \cos \theta d\theta }{\cos \theta d\rho -\rho \sin \theta d\theta }=-\frac{\cos \theta -\sin \theta }{\cos \theta +\sin \theta }, \end{array} $$

化简得 $\frac{d\rho }{\rho }=-d\theta $ ，解得 $\rho =Ce^{-\theta }$

根据初始条件 $\rho (\frac{\pi }{4})=\sqrt{2}a$ ，可得 $C=\sqrt{2}ae^{\frac{\pi }{4}}$ ，这样得到了第一个人的运动轨迹方程

$$ L_{1}:\rho =\sqrt{2}ae^{\frac{\pi }{4}-\theta }. $$

根据前面分析知,另外3个人的运动轨迹方程分别为

$$ L_{2}:\rho =\sqrt{2}ae^{\frac{3\pi }{4}-\theta },L_{3}:\rho =\sqrt{2}ae^{\frac{5\pi }{4}-\theta },L_{4}:\rho =\sqrt{2}ae^{\frac{7\pi }{4}-\theta }. $$

8. 答约 6.592 年.

以明年年初作为时间坐标轴的原点，设在时刻 $t$ 湖泊中含污染物A的量为 $m=m(t)$ 则在时间段 $[t,t+dt]$ 内湖水中含污染物A的量的改变量为 $dm$ ，根据

湖泊内含 A 量的改变量 = 流入量 - 排出量

的原理，有

$$ dm=(\frac{V}{6})(\frac{m_{0}}{V})dt-(\frac{V}{3})(\frac{m}{V})dt=\frac{1}{3}(\frac{m_{0}}{2}-m)dt, $$

这是可分离变量方程.由分离变量法解得

$$ m=\frac{m_{0}}{2}+Ce^{-\frac{t}{3}}. $$

由初始条件 $m(0)=5m_{0}$ ，可得 $C=\frac{9}{2}m_{0}$ ，从而有 $m=\frac{m_{0}}{2}(1+9e^{-\frac{t}{3}})$ .解不等式

可得

$$ \begin{aligned} &m\le m_{0},即1+9e^{-\frac{t}{3}}\le 2, \\ &  t\ge 6ln3\approx 6.592. \end{aligned} $$

即至多经过 6.592 年, 湖泊内污染物 A 的含量就会降至不超过 $m_{0}$ .

- 答 问题1：不能排除张某是嫌犯的可能性. 问题2：可彻底排除张某有作案的可能性.

问题 1: 如所周知,一个正常的人在一般的温度环境下,受大脑神经中枢的调节,其体温能维持在 $37^{\circ }C$ ,但死亡后其体温调节功能立即丧失,于是逐渐冷却.

以20：30作为时间坐标的起始点，记为 $t=0$ ；而在时刻 $t$ ，尸体的体温为 $T(t)$ 。根据牛顿冷却定律可知，冷却速率与温差成正比，即在 $[t,t+dt]$ 时段内，体温的改变量服从等量关

系

$$ dT=-k(T-23)dt, $$

这是一个一阶可分离变量方程. 分离变量并积分得

$$ T=23+Ce^{-kt}. $$

根据初始条件 $T(0)=33.4$ ，即可确定 $C=10.4$ ，所以有

$$ T=23+10.4e^{-kt}. $$

另根据 $T(1)=32.2$ ，又可确定 $k=0.1226$ ，即

$$ T=23+10.4e^{-0.1226t}. $$

据此，可确定被害者死亡时间，在上式中令 $T=37$ ，解得 $t=-2.425$ 。也就是说被害者是在2.425h前，即在18:05遇害的。由此可知，从时间上看，暂时还不能排除张某是嫌犯的可能性。

问题2：在上面已经得到的结论

$$ T=23+10.4e^{-0.1226t} $$

中，代入 $T=38.3$ ，可解得 $t=-3.1488$ ，即死者遇害时间约为下午17:21，可彻底排除张某

有作案的可能性.

- 答 4 周后约有 845 人尚未掌握新技术；再过 4 周后约有五、六个人尚未掌握新技术.

设在时刻 $t$ (星期)已掌握的人数为 $N(t)$ , 在 $[t,t+dt]$ 时段内掌握新技术人数的增量为

$$ dN=kN(2000-N)dt. $$

分离变量得

$$ (\frac{1}{N}+\frac{1}{2000-N})dN=2000kdt, $$

积分得

$$ \ln \frac{N}{2000-N}=2000kt+\ln C, $$

即

$$ \frac{N}{2000-N}=Ce^{2000kt}. $$

根据 $N(0)=10$ ，可知 $C=\frac{1}{199}$ ，即

$$ \frac{N}{2000-N}=\frac{1}{199}e^{2000kt}. $$

又因为 $N(1)=40$ ，可确定 $k=\frac{\ln \frac{199\times 40}{2000-40}}{2000}=0.0007007$ ，即

$$ \frac{N}{2000-N}=\frac{1}{199}e^{1.4014t}. $$

由此可得

$$ N=\frac{2000}{1+199e^{-1.4014s}}. $$

当 $t=4$ 时，可解得 $N\approx 1155$ 人，即尚未掌握这种新技术的人数为

$$ 2000-N\approx 845; $$

当 $t=8$ 时，可解得 $N\approx 1994.6$ ，即经过8个星期的推广后，仅有五、六个人还没有掌握这种新技术.

- 答 当 $a\ne k$ 时, $v=\frac{g}{a-k}m_{0}^{1-\frac{k}{a}}(m_{0}-at)^{\frac{k}{a}}-\frac{g}{a-k}(m_{0}-at)$ ; 当 $a=k$ 时, $v=\frac{g}{a}(m_{0}-at)\ln \frac{m_{0}}{m_{0}-at}$ .

设在时刻 $t$ ，雨滴的质量为 $m=m_{0}-at$ ，根据牛顿第二运动定律，有

$$ (m_{0}-at)\frac{dv}{dt}=(m_{0}-at)g-kv, $$

即

$$ \frac{dv}{dt}+\frac{k}{m_{0}-at}v=g. $$

这是一个一阶线性方程,其通解为

$$ v=e^{-\int \frac{k}{m_{0}-at}dt}(C+\int ge^{\int \frac{k}{m_{0}-at}dt}dt)=(m_{0}-at)^{\frac{k}{a}}[C+g\int \frac{dt}{(m_{0}-at)^{\frac{k}{a}}}]. $$

当 $a\ne k$ 时， $v=C(m_{0}-at)^{\frac{k}{a}}-\frac{g}{a-k}(m_{0}-at)$ 。根据 $v(0)=0$ ，可得 $C=\frac{g}{a-k}m_{0}^{1-\frac{k}{a}}$ ，所以

$$ v=\frac{g}{a-k}m_{0}^{1-\frac{k}{a}}(m_{0}-at)^{\frac{k}{a}}-\frac{g}{a-k}(m_{0}-at); $$

当 $a=k$ 时， $v=(m_{0}-at)[C-\frac{g}{a}\ln (m_{0}-at)]$ . 根据 $v(0)=0$ ，可得 $C=\frac{g}{a}\ln m_{0}$ ，所以

$$ v=\frac{g}{a}(m_{0}-at)\ln \frac{m_{0}}{m_{0}-at}. $$

附录

# 附录 1 北京市大学生数学竞赛部分试题选编

第 16 届北京市大学生数学竞赛试题及答案(2005 年)

注意：本考卷共九题．甲组九题全做，乙组只做前七题 $^{①}$

一 填空题(每小题2分,共20分)

- 设函数 $y=y(x)$ 满足 $y^{''}+(x-1)y^{'}+x^{2}y=e^{x}$ ，且 $y^{'}(0)=1$ . 若 $\lim _{x\to 0}\frac{y(x)-x}{x^{2}}=a$ ，则 $a=$ ____.

- 已知 $f(x)=\frac{e^{x}-b}{(x-a)(x-b)}$ 在 $x=e$ 处为无穷间断点，在 $x=1$ 处为可去间断点，则 $b=$ ____.

- 设 $z=f(x,y)$ 满足 $\frac{\partial ^{2}z}{\partial x\partial y}=x+y$ ，且 $f(x,0)=x^{2},f(0,y)=y$ ，则 $f(x,y)=$ ____.

- 已知函数 $u=u(x,y,z)$ 可微，且 $du=(x^{2}-2yz)dx+(y^{2}-2xz)dy+(z^{2}-2xy)dz$ ，则 $u(x,y,z)=$ ____.

- 已知函数 $f(x)=3x-\sqrt{1-x^{2}}\int f^{2}(x) dx$ ，则 $f(x)=$ ____.

- 设 $D_{r}:x^{2}+y^{2}\le r^{2}$ , 则 $\lim _{r\to 0^{+}}\frac{1}{r^{2}}\iint e^{x^{2}-y^{2}}\cos (x+y) dx dy=$ ____.

- 已知 $\lim _{x\to 0}\frac{1}{2^{x}-1}\ln (1+\frac{f(x)}{1-\cos x})=4$ ，则 $\lim _{x\to 0}\frac{f(x)}{x^{3}}=$ ____.

- 若 $f^{'}(x)=\frac{f(x)}{x}$ ，且 $f(1)=a$ ，则 $f(2)=$ ____.

- 设曲线 $L:\frac{x^{2}}{4}+y^{2}=1$ 的周长为 $l$ , 则 $\oint (x+2y)^{2} ds=$ ____.

- 设 $x>0$ 或 $x<-1$ , 则级数 $\sum \ln \frac{[1+(n-1)x](1+2nx)}{(1+nx)[1+2(n-1)x]}$ 的和为 ____.

二 (10 分) 设 $f(x)$ 可导, 且 $\int x^{3}f^{'}(x) dx=x^{2}\cos x-4xsinx-6\cos x+C$ , 求 $f(x)$ .

三（10分）设函数 $y=f(x)=\frac{1}{1+|x|}+\frac{1}{1+|x-2|}$ ，作函数图形并填写下表：

| 单增区间 |  |
|---|---|
| 单减区间 |  |
| 最大值 |  |
| 最小值 |  |
| 极大值 |  |
| 极小值 |  |
| 拐点 |  |

四（10分）设 $f(x)$ 是 $(-\infty ,+\infty )$ 上的连续非负函数，且 $f(x)\cdot \int f(x-t)dt=\sin ^{4}x$ ，求 $f(x)$ 在区间 $[0,\pi ]$ 上的平均值.

五（10分）求常数 $a,b,c$ 的值，使函数 $f(x,y,z)=axy^{2}+byz+cx^{3}z^{2}$ 在点 $M(1,2,-1)$ 处沿 $z$ 轴正方向的方向导数有最大值64.

六（10分）设曲面 $\Sigma :\frac{x^{2}}{a^{2}}+\frac{y^{2}}{b^{2}}+\frac{z^{2}}{c^{2}}=1$ 上的点 $(x,y,z)$ 处的切平面为 $\Pi $ ，计算曲面积分 $\iint \frac{1}{\lambda }dS$ ，其中 $\lambda $ 是坐标原点到 $\Pi $ 的距离.

七（10分）设函数 $f(x)$ 在 $[0,1]$ 上连续且单调增加，证明不等式 $\int f(x)dx\le $ $2\int xf(x)dx.$

以下两题乙组考生不做

八（10分）证明方程 $2^{x}=x^{2}+1$ 有且仅有三个实根.

九（10分）（1）举例说明存在通项趋于零但发散的交错级数；

- 举例说明存在收敛的正项级数 $\sum a_{n}$ ，但 $a_{n}\ne o(\frac{1}{n})$ ，此处 $o(\frac{1}{n})$ 是当 $n\to \infty $ 时比 $\frac{1}{n}$ 高阶的无穷小.

参考答案

一 1. 1; 2. e; 3. $\frac{1}{2}(x^{2}y+xy^{2})+x^{2}+y$ ; 4. $\frac{1}{3}(x^{3}+y^{3}+z^{3})-2xyz+C$ ;

- $3x-3\sqrt{1-x^{2}}$ 或 $3x-\frac{3}{2}\sqrt{1-x^{2}}$ ; 6. $\pi $ ; 7. $2ln2$ ; 8. 2a; 9. 4l; 10. $ln2$ . 二 $f(x)=-\frac{\sin x}{x^{2}}+\frac{\cos x}{x}+C.$

| 单增区间 | (-\infty ,0),(1,2) |
|---|---|
| 单减区间 | (0,1),(2,+\infty ) |
| 最大值 | 4/3 |
| 最小值 | 无 |
| 极大值 | 4/3 |
| 极小值 | 1 |
| 拐点 | 无 |

![](jj_v2/rId140.jpg)

四 $f(x)$ 在区间 $[0,\pi ]$ 上的平均值为 $\frac{1}{\pi }\int f(x) dx=\frac{\sqrt{3\pi }}{2\pi }$ .

五 $a=6,b=24,c=-8.$

六 $\iint \frac{1}{\lambda }dS=\frac{4\pi }{3}abc(\frac{1}{a^{2}}+\frac{1}{b^{2}}+\frac{1}{c^{2}})$ .

七 证明 略.

八 证明 略.

九 (1) $\sum \frac{(-1)^{n}}{\sqrt{n}+(-1)^{n}}$ ;

- 定义 $a_{n}$ : 当 $n$ 是整数的平方时, $a_{n}=\frac{1}{n}$ ; 当 $n$ 不是整数的平方时, $a_{n}=\frac{1}{n^{2}}$ .

第 17 届北京市大学生数学竞赛试题及答案(2006 年)

注意：本考卷共九题.甲组九题全做，乙组只做前七题

一 填空题(每题2分,共20分)

- 设严格单调函数 $y=f(x)$ 有二阶连续导数，其反函数为 $x=\varphi (y)$ ，且 $f(1)=1,f^{'}(1)=2,f^{''}(1)=3$ ，则 $\varphi ^{''}(1)=$ ____.

- 设单位向量 $\alpha $ 与 $\beta $ 的夹角为 $\theta (0<\theta <\pi ),a,b$ 为正常数，则 $\lim _{\theta \to 0}\frac{1}{\theta ^{2}}[|a\alpha |+|b\beta |-|a\alpha +b\beta |]=$ ____.

- 设 $f(x)=\frac{1}{1+2x+4x^{2}}$ ，则 $f^{(100)}(0)=$ ____.

$$ \int x|\sin x|dx= $$

- 已知有整数 $n(n>4)$ 使极限 $\lim _{x\to +\infty }[(x^{n}+7x^{4}+2)^{a}-x]$ 存在且不为零，则 $\alpha =$ ____.

- 设 $a_{n}>0,p>1$ ，且 $\lim _{n\to \infty }n^{p}(e^{\frac{1}{n}}-1)a_{n}=1$ . $\sum a_{n}$ 收敛，则 $p$ 的取值范围为 ____.

- 圆柱面 $x^{2}+y^{2}=a^{2}$ 夹在平面 $z=y$ 与 $xOy$ 面之间的侧面积 $A=$ ____.

- 当 $u>0$ 时 $f(u)$ 有一阶连续导数，且 $f(1)=0$ ，又二元函数 $z=f(e^{x}-e^{y})$ 满足 $\frac{\partial z}{\partial x}+\frac{\partial z}{\partial y}=1$ ，则 $f(u)=$ ____.

- $y^{''}-\frac{1}{x}y^{''}=x$ 的通解为 $y=$ ____.

- 设函数 $f(x,y)=\frac{1}{xy}\tan \frac{xy}{1+xy}(xy\ne 0)$ ，则 $\lim _{x\to 0}\lim _{y\to \infty }f(x,y)-\lim _{y\to \infty }\lim _{x\to 0}f(x,y)=$ ____.

二（10分）已知 $f^{'}(\sin x)=\cos x+\tan x+x,-\frac{\pi }{2}<x<\frac{\pi }{2}$ ，且 $f(0)=1$ ，求 $f(x)$ .

三（10分）设 $f(x)$ 在 $(-\infty ,+\infty )$ 上有定义，且对于任意的实数 $a,b$ 都有等式 $f(a+b)=e^{a}f(b)+e^{b}f(a)$ 成立，又 $f^{'}(0)=1$ ，求 $f(x)$ .

四（10分）求抛物面 $z=x^{2}+y^{2}+1$ 上任意一点 $P_{0}(x_{0},y_{0})$ 处的切平面与抛物面 $z=x^{2}+y^{2}$ 所围成立体的体积.

五（10分）证明 $\iint (1-x^{2}-y^{2}) dS\le \frac{2\pi }{15}(8\sqrt{2}-7)$ ，其中 $\Sigma $ 为抛物面 $z=\frac{x^{2}+y^{2}}{2}$ 夹在平面 $z=0$ 和 $z=\frac{t}{2}(t>0)$ 之间的部分.

六（10分）分针和时针在零点重合后，两针针尖间的距离逐渐由小变大，再由大变小，经过 $\frac{12}{11}h$ 后再次重合.设时针和分针分别长 $a$ 与 $2a$ ，问两针尖相离的速度何时达到最大.

七（10分）设二元函数 $f(x,y)$ 有一阶连续偏导数，且 $f(0,1)=f(1,0)$ ，证明在单位圆周 $x^{2}+y^{2}=1$ 上至少存在两个不同的点满足方程 $y\frac{\partial f}{\partial x}=x\frac{\partial f}{\partial y}$ .

以下两题乙组考生不做

八（10分）设整数 $n>1$ ，求证： $\frac{1}{2ne}<\frac{1}{e}-(1-\frac{1}{n})^{n}<\frac{1}{ne}.$

九（10分）设函数 $f(x)$ 在闭区间 $[0,1]$ 上连续，且 $|f(x)|<1,\int f(x)dx=0$ ，证明对

于任意的 $a,b\in [0,1]$ 都有 $|\int f(x)dx|\le \frac{1}{2}$ 成立.

参考答案

  - $-\frac{3}{8}$ ; 2. $\frac{ab}{2(a+b)}$ ; 3. $-2^{100}(100)!$ ; 4. $2006^{2}\pi $ ; 5. $\frac{1}{5}$ ; 6. $(2,+\infty )$ ;

- $4a^{2}$ ; 8. $\ln u$ ; 9. $\frac{x^{4}}{12}+C_{1}x^{3}+C_{2}x+C_{3}$ ; 10. -1.

$$ 二 f(x)=\frac{1}{2}(x\sqrt{1-x^{2}}+\arcsin x)+xarcsinx+1. $$

三 $f(x)=xe^{x}$

四 $\frac{\pi }{2}$

五 证明 略.

六 从重合开始经过 10 分 54.54 秒时两针尖分离速度最大.

七 证明 略.

八 证明 略.

九 证明 略.

第 18 届北京市大学生数学竞赛试题及答案(2007 年)

注意：本考卷共九题。甲组九题全做，乙组只做前七题

一 填空题(每小题2分,共20分)

- 设当 $x\to 1$ 时, $1-\frac{m}{1+x+\cdots +x^{m-1}}$ 是 $x-1$ 的等价无穷小, $m=$ ____.

- 设 $f(x)=\frac{(x-1)(x-2)\cdots (x-n)}{(x+1)(x+2)\cdots (x+n)}$ ，则 $f^{'}(1)=$ ____.

- 已知曲线 $y=f(x)$ 在点(1,0)处的切线在 $y$ 轴上的截距为 -1，则

$$ \lim _{n\to \infty }[1+f(1+\frac{1}{n})]^{n}=_ $$

$$ \lim _{n\to \infty }\sum \frac{e^{\frac{k}{n}}}{n+\frac{1}{k}}= $$

$$ \int \frac{x+\sin ^{2}x}{(1+\cos x)^{2}}dx= $$

- 设函数 $z=f(x,y)$ 在点 $(0,1)$ 的某领域内可微，且 $f(x,y+1)=1+2x+3y+o(\rho )$ ，其中 $\rho =\sqrt{x^{2}+y^{2}}$ ，则曲面 $z=f(x,y)$ 在点 $(0,1)$ 处的切平面方程为 ____.

- 直线 $\frac{x-1}{0}=\frac{y-1}{1}=\frac{z-1}{1}$ 绕 $z$ 轴旋转的旋转曲面方程为 ____.

- 设 $L$ 为封闭曲线 $|x|+|x+y|=1$ 的正向一周，则

$$ \oint x^{2}y^{2}dx-\cos (x+y)dy=\underline{ }. $$

- 设向量场 $A=2x^{3}yz\dot{z}-x^{2}y^{2}z\dot{z}-x^{2}yz^{2}k$ ，则其散度 divA 在点 M(1,1,2) 处沿方向 l=(2,2,-1) 的方向导数 $\frac{\partial }{\partial l}(divA)|_{M}=$ ____.

- 设 $y=e^{2x}+(1+x)e^{x}$ 是二阶常系数线性微分方程 $y^{''}+\alpha y^{'}+\beta y=\gamma e^{x}$ 的一个特解，则 $\alpha ^{2}+\beta ^{2}+\gamma ^{2}=$ ____.

二（10分）设二元函数 $f(x,y)=|x-y|\varphi (x,y)$ ，其中 $\varphi (x,y)$ 在点(0,0)的一个领域内连续。试证明函数 $f(x,y)$ 在(0,0)点处可微的充分必要条件是 $\varphi (0,0)=0$ 。

三（10分）设 $f(x)$ 在区间 $[-1,1]$ 上三次可微，证明存在实数 $\xi \in (-1,1)$ ，使得

$$ \frac{f^{'''}(\xi )}{6}=\frac{f(1)-f(-1)}{2}-f^{'}(0). $$

四（10分）设函数 $u(x,y),v(x,y)$ 在闭区域 $D:x^{2}+y^{2}\le 1$ 上有一阶连续偏导数，又 $f(x,y)=v(x,y)i+u(x,y)j,g(x,y)=(\frac{\partial u}{\partial x}-\frac{\partial u}{\partial y})i+(\frac{\partial v}{\partial x}-\frac{\partial v}{\partial y})j$ ，且在 $D$ 的边界上有 $u(x,y)\equiv 1,v(x,y)\equiv y$ ，求 $\iint f\cdot g d\sigma $ .

五（10分）计算 $\iint x^{2}dydz+y^{2}dzdx+z^{2}dxdy$ ，其中 $\Sigma :(x-1)^{2}+(y-1)^{2}+\frac{z^{2}}{4}=1(y\ge 1)$ ，取外侧.

六（10分）设正项级数 $\sum a_{n}$ 收敛，且和为 $S$ 试求：

- $\lim _{n\to \infty }\frac{a_{1}+2a_{2}+\cdots +na_{n}}{n};$ (2) $\sum \frac{a_{1}+2a_{2}+\cdots +na_{n}}{n(n+1)}.$

七（10分）飞机在机场开始滑行着陆，在着陆时刻已失去垂直速度，水平速度为 $v_{0}(m/s)$ 。飞机和地面的摩擦系数为 $\mu $ ，且飞机运动时所受空气的阻力与速度的平方成正比，在水平方向的比例系数为 $k_{x}(kg\cdot s^{2}/m^{2})$ ，在垂直方向的比例系数为 $k_{y}(kg\cdot s^{2}/m^{2})$ 。设飞机的质量为 $m(kg)$ ，求飞机从着陆到停止所需的时间。

以下两题乙组考生不做

八（10分）证明 $sin1$ 是无理数.

九（10分）在区间 $(0,\frac{\pi }{2})$ 内，试比较函数 $\tan (\sin x)$ 与 $\sin (\tan x)$ 的大小，并证明你的结论.

参考答案

  - 3; 2. $\frac{(-1)^{n-1}}{n(n+1)}$ ; 3. e; 4. e-1; 5. $4-\pi $ ; 6. $2x+3y-z-2=0$ ;

- $x^{2}+y^{2}-z^{2}=1$ ；8.0；9. $\frac{22}{3}$ ；10.14.

二 证明 略.

三 证明 略.

四 $-\pi .$

五 $\frac{25}{3}\pi .$

六 (1) 0. (2) S.

七 $t=\sqrt{\frac{m}{(k_{x}-\mu k_{y})\mu g}}\arctan \sqrt{\frac{k_{x}-\mu k_{y}}{m\mu g}}v_{0}(s).$

八 证明 略.

九 当 $x\in (0,\frac{\pi }{2})$ 时， $\tan (\sin x)>\sin (\tan x)$ ，证明略.

第 19 届北京市大学生数学竞赛试题及答案(2008 年)

注意：本考卷供甲、乙组使用

一 填空题(每小题3分,共30分)

$$ \lim _{x\to +\infty }[(x^{3}-x^{2}+\frac{x}{2})e^{\frac{1}{x}}-\sqrt{x^{6}+1}]=\underline{ } $$

- 设 $f(x)$ 连续，在 $x=1$ 处可导，且满足 $f(1+\sin x)-3f(1-\sin x)=8x+o(x),x\to 0$ ，则曲线 $y=f(x)$ 在 $x=1$ 处的切线方程为 ____.

- 设 $\lim _{\begin{array}{l} x\to 0 \\ y\to 0 \end{array}}\frac{f(x,y)+3x-4y}{x^{2}+y^{2}}=2$ ，则 $2f_{x}^{'}(0,0)+f_{y}^{'}(0,0)=$ ____.

- 设函数 $\varphi (u)$ 可导且 $\varphi (0)=1$ ，二元函数 $z=\varphi (x+y)e^{xy}$ 满足 $\frac{\partial z}{\partial x}+\frac{\partial z}{\partial y}=0$ ，则 $\varphi (u)=$ ____.

- 设 $D$ 是由曲线 $y=\sin x(-\frac{\pi }{2}\le x\le \frac{\pi }{2})$ 和直线 $x=-\frac{\pi }{2},y=1$ 所围成的区域， $f$ 是连续函数，则 $I=\iint x[1+y^{3}f(x^{2}+y^{2})] dx dy=$ ____.

- $\lim _{n\to +\infty }[\frac{\ln (1+\frac{1}{n})}{n+\frac{1}{n}}+\frac{\ln (1+\frac{2}{n})}{n+\frac{2}{n}}+\frac{\ln (1+\frac{3}{n})}{n+\frac{3}{n}}+\ldots +\frac{\ln (1+\frac{n}{n})}{n+\frac{n}{n}}]=_$ .

- 数项级数 $\sum (-1)^{n}\frac{n-(2n)!}{n(2n)!}$ 的和 $S=\underline{ }$ .

- 计算积分 $I=\int dx\int dy\int \cos ^{2}[\frac{\pi }{6}(x+y+z)]dz=$ ____.

- 已知入射光线的路径为 $\frac{x-1}{4}=\frac{y-1}{3}=z-2$ ，则此光线经过平面 $x+2y+5z+17=0$ 反射后的反射线方程为 ____.

- 设曲线 $C:x^{2}+xy+y^{2}=a^{2}$ 的长度为 $L$ , 则 $\int \frac{asin(e^{x})+bsin(e^{y})}{\sin (e^{x})+\sin (e^{y})}ds=$ ____.

二（10分）设 $f(x)$ 在 $[a,+\infty )$ 上二阶可导，且 $f(a)>0,f^{'}(a)<0$ ，而当 $x>a$ 时， $f^{''}(x)\le 0$ ，证明在 $(a,+\infty )$ 内，方程 $f(x)=0$ 有且仅有一个实根。

三（10分）设 $f(x,y)$ 有二阶连续偏导数， $g(x,y)=f(e^{xy},x^{2}+y^{2})$ ，且 $f(x,y)=1-x-y+o(\sqrt{(x-1)^{2}+y^{2}})$ ，证明 $g(x,y)$ 在 $(0,0)$ 取得极值，判断此极值是极大值还是极小值，并求出此极值.

四（10分）设 $f(x)$ 在 $[0,1]$ 上连续， $f(0)=f(1)$ ，求证：对于任意正整数 $n$ ，必存在 $x_{n}\in [0,1]$ ，使 $f(x_{n})=f(x_{n}+\frac{1}{n})$ .

五（10分）设 $f(x)$ 有连续的二阶导数， $f(0)=f^{'}(0)=0$ ，且 $f^{''}(x)>0$ ，求 $\lim _{x\to 0^{+}}\frac{\int f(t)dt}{\int f(t)dt}$ ，其中 $u(x)$ 是曲线 $y=f(x)$ 在点 $(x,f(x))$ 处切线在 $x$ 轴上的截距。

六（10分）设函数 $f(x)$ 具有连续导数，在围绕原点的任意光滑简单闭曲面 $S$ 上，积分

$$ ∯ xf(x)dydz-xyf(x)dzdx-e^{2x}zdxdy $$

的值恒为同一常数.

- 证明：对空间区域 x > 0 内的任意光滑简单闭曲面 $\Sigma $ ，有

$$ ∯ xf(x)dydz-xyf(x)dzdx-e^{2x}zdxdy=0; $$

- 求函数 $f(x)(x>0)$ 满足 $\lim _{x\to 0^{+}}f(x)=1$ 的表达式.

七（10分）如图，一平面均匀薄片是由抛物线 $y=a(1-x^{2})$ ( $a>0$ ) 及 $x$ 轴所围成的，现要求当此薄片以(1,0)为支点向右方倾斜时，只要 $\theta $ 角不超过 $45^{\circ }$ ，则该薄片便不会向右翻倒，问参数 $a$ 最大不能超过多少？

![](jj_v2/rId152.jpg)

八（10分）讨论是否存在 $[0,2]$ 上满足下列条件的函数，并阐述理由.

$f(x)$ 在 $[0,2]$ 上有连续导数， $f(0)=f(2)=1$ ， $|f^{'}(x)|\le 1$ ， $|\int f(x)dx|\le 1$ .

参考答案

$$ -1.\frac{1}{6};2.y=2x-2;3.-2;4.e^{\frac{u^{2}}{4}};5.-2;6.2ln2-1; $$

$$ 7.-1+cos1+ln2; 8.\frac{1}{2}; 9.\frac{x+7}{3}=\frac{y+5}{1}=\frac{z}{-4}; 10.\frac{a+b}{2}L. $$

二 证明 略.

三 $g(0,0)=f(1,0)=0$ 是极大值.证明略.

四 证明 略.

五 $\frac{1}{8}$ .

六 $f(x)=\frac{e^{2x}-e^{x}}{x}(x>0)$ . 证明 略.

七 $a$ 最大不能超过 $\frac{5}{2}$ .

八 不存在满足所给条件的函数. 证明 略.

第 20 届北京市大学生数学竞赛试题及答案(2009 年)

注：此试题只针对经济管理类学生

一 填空题(本题 30 分, 每题 3 分)

- 极限 $\lim _{n\to +\infty }(\frac{\sqrt[n]{2}+\sqrt[n]{3}}{2})^{n}=$ ____.

- 设 $f(x)$ 在 $x=1$ 处可导，且 $f(1)=0,f^{'}(1)=1$ ，则极限 $\lim _{x\to 1}\frac{\int (t\int f(u)du)dt}{(x-1)^{3}}=$ ____.

- 设 $x=\int \frac{dt}{\sqrt{1+4t^{2}}}$ ，则 $\frac{d^{3}y}{dx^{3}}-4\frac{dy}{dx}=$ ____.

- 设 $f(x)$ 有一个原函数是 $\frac{\sin x}{x}$ ，那么 $\int xf^{'}(x) dx=$ ____.

- 曲线 $y=\frac{1}{1+x^{2}}$ 绕其渐近线旋转所得旋转体体积 $V=$ ____.

- 设 $z=x^{2}e^{y}+(x-1)\arctan \frac{y}{x}$ , 则 $(\frac{\partial z}{\partial x}+\frac{\partial z}{\partial y})|_{(1,0)}=$ ____.

- 设 $D=\{(x,y)||x|+|y|\le 1\}$ , 则积分 $\iint (x+|y|)dxdy=$ ____.

- 已知级数 $\sum (\frac{1}{n}-\sin \frac{1}{n})^{\alpha }$ 收敛, 则实数 $\alpha $ 的取值范围是 ____.

- 设 $y=e^{x}(c_{1}\sin x+c_{2}\cos x)$ 为某个二阶常系数齐次线性微分方程的通解，则该方程为 ____.

- 设 ${\begin{array}{l} u=x-2y \\ v=x+ay \end{array}$ 可以把等式 $6\frac{\partial ^{2}z}{\partial x^{2}}+\frac{\partial ^{2}z}{\partial x\partial y}-\frac{\partial ^{2}z}{\partial y^{2}}=0$ 化简为 $\frac{\partial ^{2}z}{\partial u\partial v}=0$ ，则 $a=$ ____.

二（本题10分）计算极限 $\lim _{n\to \infty }\frac{(1+\frac{1}{n})^{n^{2}}}{e^{n}}.$

三（本题10分）设 $f(x,y)$ 可微，且满足条件

$$ \frac{f_{y}(0,y)}{f(0,y)}=\cot y,\frac{\partial f}{\partial x}=-f(x,y),f(0,\frac{\pi }{2})=1, $$

求 $f(x,y)$

四（本题10分）计算 $\lim _{a\to +\infty }\iint \min \{x,y\}e^{-(x^{2}+y^{2})}dy$ ，其中 $D$ 为正方形区域 $[-a,a]\times $ $[-a,a]$ .五（本题10分）设 $a_{n}=\int \tan ^{n}xdx,$

- 求 $\sum \frac{1}{n}(a_{n}+a_{n+2})$ ; (2) 试证对于任意的常数 $\lambda >0$ , 级数 $\sum \frac{a_{n}}{n^{\lambda }}$ 收敛.

六（本题10分）某湖泊的蓄水量为 $V$ ，每年流入湖泊中的含污染物A的污水量为 $\frac{V}{6}$ ，流入湖泊中的不含污染物A的水量为 $\frac{V}{6}$ ，流出湖泊的水量为 $\frac{V}{3}$ 。已知2005年底湖泊中污染物A的含量为 $5m_{0}$ ，超过国家规定的指标，为了治理污染，从2006年初，限定流入湖泊中的含污染物A的污水浓度不超过 $\frac{m_{0}}{V}$ ，问至少需要经过多少年，湖泊中污染物A的含量降至 $m_{0}$ 以内。假设湖水中污染物A的分布是均匀的。

七（本题10分）设 $f(x)$ 是二次可微的实函数，满足 $f(0)=1,f^{'}(0)=0$ ，且对任意的 $x\ge 0$ 有 $f^{''}(x)-5f^{'}(x)+6f(x)\ge 0.$ 证明：对每个 $x\ge 0$ ，都有 $f(x)\ge 3e^{2x}-2e^{3x}$ .

八（本题10分）利用定积分证明恒等式：

$$ C_{n}^{1}-\frac{1}{2}C_{n}^{2}+\ldots +\frac{(-1)^{n+1}}{n}C_{n}^{n}=1+\frac{1}{2}+\ldots +\frac{1}{n}. $$

参考答案

$$ -1.\sqrt{6};2.-\frac{1}{6};3.0;4.\frac{4}{\pi }-1;5.\frac{\pi ^{2}}{2};6.3;7.\frac{2}{3};8.a>\frac{1}{3}; $$

- $y^{''}-2y^{'}+2y=0$ ；10. $a=3$ .

$$ =\frac{1}{\sqrt{e}}. $$

$$ 三 f(x,y)=e^{-x}\sin y. $$

四 $-\frac{\sqrt{2\pi }}{2}$

五 (1) $\sum \frac{1}{n}(a_{n}+a_{n+2})=1$ ; (2) 证明 略.

六 至少需要经过 6.6 年, 湖泊中污染物 A 的含量降至 $m_{0}$ 以内.

七 证明 略.

八 证明 略.

# 附录 2 首届中国大学生数学竞赛赛区赛(初赛)试卷及答案

非数学类,2009

考试形式：闭卷 考试时间：120 分钟 满分：100 分

一 填空题(每小题5分,共20分)

- 计算 $\iint \frac{(x+y)\ln (1+\frac{y}{x})}{\sqrt{1-x-y}}dxdy=$ ____，其中区域 D 由直线 $x+y=1$ 与两坐标轴所围三角形区域.

- 设 $f(x)$ 是连续函数，满足 $f(x)=3x^{2}-\int f(x)dx-2$ ，则 $f(x)=$ ____.

- 曲面 $z=\frac{x^{2}}{2}+y^{2}-2$ 平行平面 $2x+2y-z=0$ 的切平面方程是 ____.

- 设函数 $y=y(x)$ 由方程 $xe^{f(y)}=e^{y}ln29$ 确定，其中 f 具有二阶导数，且 $f^{'}\ne 1$ ，则 $\frac{d^{2}y}{dx^{2}}=$ ____ .

二 (5 分) 求极限 $\lim _{x\to 0}(\frac{e^{x}+e^{2x}+\cdots +e^{nx}}{n})^{\frac{e}{x}}$ ，其中 n 是给定的正整数.

三 (15 分) 设函数 $f(x)$ 连续, $g(x)=\int f(xt)dt$ , 且 $\lim _{x\to 0}\frac{f(x)}{x}=A,A$ 为常数, 求 $g^{'}(x)$ 并讨论 $g^{'}(x)$ 在 $x=0$ 处的连续性.

四（15分）已知平面区域 $D=\{(x,y)|0\le x\le \pi ,0\le y\le \pi \}$ ， $L$ 为 $D$ 的正向边界，试证：

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\oint xe^{-\sin y}dy-ye^{\sin x}dx; $$

- $\oint xe^{\sin y}dy-ye^{-\sin x}dx\ge \frac{5}{2}\pi ^{2}$ .

五（10分）已知 $y_{1}=xe^{x}+e^{2x},y_{2}=xe^{x}+e^{-x},y_{3}=xe^{x}+e^{2x}-e^{-x}$ 是某二阶常系数线性非齐次微分方程的三个解，试求此微分方程.

六（10分）设抛物线 $y=ax^{2}+bx+2\ln c$ 过原点，当 $0\le x\le 1$ 时， $y\ge 0$ ，又已知改抛物线与 $x$ 轴及直线 $x=1$ 所围图形的面积为 $\frac{1}{3}$ ，试确定 $a,b,c$ ，使此图形绕 $x$ 轴旋转一周而成的旋转体的体积 $V$ 最小.

七 (15 分) 已知 $u_{n}(x)$ 满足 $u_{n}^{'}(x)=u_{n}(x)+x^{n-1}e^{x}$ ( $n$ 为正整数), 且 $u_{n}(1)=\frac{e}{n}$ , 求函

数项级数 $\sum u_{n}(x)$ 之和.

八 (10 分) 求 $x\to 1^{-}$ 时, 与 $\sum x^{n^{2}}$ 等价的无穷大量.

参考答案

  - $\frac{16}{15}$ ; (2) $3x^{2}-\frac{10}{3}$ ; (3) $2x+2y-z-5=0$ ; (4) $-\frac{[1-f^{'}(y)]^{2}-f^{''}(y)}{x^{2}[1-f^{'}(y)]^{3}}$ .

$$ \begin{aligned} 二解&原式=\lim_{x\to 0}\exp \{\frac{e}{x}\ln (\frac{e^{x}+e^{2x}+\cdots +e^{nx}}{n})\} \\ &  =\exp \{\lim_{x\to 0}\frac{e(\ln (e^{x}+e^{2x}+\cdots +e^{nx})-\ln n)}{x}\}, \end{aligned} $$

其中大括号内的极限是 $\frac{0}{0}$ 型未定式，由洛必达法则，有

$$ \begin{aligned} \lim_{x\to 0}\frac{e(\ln (e^{x}+e^{2x}+\cdots +e^{nx})-\ln n)}{x}&=\lim_{x\to 0}\frac{e(e^{x}+2e^{2x}+\cdots +ne^{nx})}{e^{x}+e^{2x}+\cdots +e^{nx}} \\ &=\frac{e(1+2+\cdots +n)}{n}=(\frac{n+1}{2})e. \end{aligned} $$

于是 原式 $=e^{(\frac{n+1}{2})e}$

三 解 由题设, 知 $f(0)=0,g(0)=0$ .

令 $u=xt$ ，得

$$ g(x)=\frac{\int f(u)du}{x}(x\ne 0). $$

从而 $g^{'}(x)=\frac{xf(x)-\int f(u)du}{x^{2}}(x\ne 0).$ 由导数定义有

$$ g^{'}(0)=\lim_{x\to 0}\frac{\int f(u)du}{x^{2}}=\lim_{x\to 0}\frac{f(x)}{2x}=\frac{A}{2}. $$

由于

$$ \begin{aligned} \lim_{x\to 0}g^{'}(x)&=\lim_{x\to 0}\frac{xf(x)-\int f(u)du}{x^{2}}=\lim_{x\to 0}\frac{f(x)}{x}-\lim_{x\to 0}\frac{\int f(u)du}{x^{2}} \\ &=A-\frac{A}{2}=\frac{A}{2}=g^{'}(0), \end{aligned} $$

从而知 $g^{'}(x)$ 在 x=0 处连续.

四证 方法1 由于区域 $D$ 为一正方形，可以直接用对坐标曲线积分的计算法计算.

- 左边 $=\int \pi e^{\sin y}dy-\int \pi e^{-\sin x}dx=\pi \int (e^{\sin x}+e^{-\sin x})dx,$

右边 $=\int \pi e^{-\sin y}dy-\int \pi e^{\sin x}dx=\pi \int (e^{\sin x}+e^{-\sin x})dx.$

所以

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\oint xe^{-\sin y}dy-ye^{\sin x}dx. $$

- 由于 $e^{\sin x}+e^{-\sin x}\ge 2+\sin ^{2}x$ ，故

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\pi \int (e^{\sin x}+e^{-\sin x})dx\ge \frac{5}{2}\pi ^{2}. $$

方法 2 (1) 根据格林公式, 将曲线积分化为区域 D 上的二重积分

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\iint (e^{\sin y}+e^{-\sin x})d\delta , $$

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=∯ (e^{-\sin y}+e^{\sin x})d\delta . $$

因为关于 $y=x$ 对称，所以 $∯ (e^{\sin y}+e^{-\sin x}) d\delta =∯ (e^{-\sin y}+e^{\sin x}) d\delta $ ，故

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\oint xe^{-\sin y}dy-ye^{\sin x}dx. $$

- 由 $e^{t}+e^{-t}=2\sum \frac{t^{2n}}{(2n)!}\ge 2+t^{2}$ ，故

$$ \oint xe^{\sin y}dy-ye^{-\sin x}dx=\iint (e^{\sin y}+e^{-\sin x})d\delta =\iint (e^{\sin x}+e^{-\sin x})d\delta \ge \frac{5}{2}\pi ^{2}. $$

五 解 根据二阶线性非齐次微分方程解的结构的有关知识,由题设可知: $e^{2x}$ 与 $e^{-x}$ 是相应齐次方程两个线性无关的解,且 $xe^{x}$ 是非齐次的一个特解.因此可以用下述两种解法.

方法1 由上得此方程式 $y^{''}-y^{'}-2y=f(x)$ . 将 $y=xe^{x}$ 代入得 $f(x)=(xe^{x})^{'}-(xe^{x})^{'}-2xe^{x}=2e^{x}+xe^{x}-e^{x}-3xe^{x}=e^{x}-2xe^{x}$ ，因此所求方程为 $y^{''}-y^{'}-2y=e^{x}-2xe^{x}$ .

方法2 $y=xe^{x}+c_{1}e^{2x}+c_{2}e^{-x}$ 是所求方程的通解. 由 $y^{'}=e^{x}+xe^{x}+2c_{1}e^{2x}-c_{2}e^{-x},y^{''}=2e^{x}+xe^{x}+4c_{1}e^{2x}+c_{2}e^{-x}$ , 消去 $c_{1},c_{2}$ 得所求方程为 $y^{''}-y^{'}-2y=e^{x}-2xe^{x}$ .

六 解 因抛物线过原点, 故 c=1. 由题设有

$$ \int (ax^{2}+bx)^{2}dx=\frac{a}{3}+\frac{b}{2}=\frac{1}{3}, $$

即 $b=\frac{2}{3}(1-a)$ ，而

$$ \begin{aligned} V&=\pi \int (ax^{2}+bx)dx=\pi [\frac{1}{5}a^{2}+\frac{1}{2}ab+\frac{1}{3}b^{2}] \\ &=\pi [\frac{1}{5}a^{2}+\frac{1}{3}a(1-a)+\frac{1}{3}\cdot \frac{4}{9}(1-a)^{2}]. \end{aligned} $$

令 $\frac{dV}{da}=\pi [\frac{2}{5}a+\frac{1}{3}-\frac{2}{3}a-\frac{8}{27}(1-a)]=0$ ，得 $a=-\frac{5}{4}$ ，代入 $b$ 的表达式得 $b=\frac{3}{2}$ .所以 $y\ge 0.$ 又因 $\frac{d^{2}V}{da^{2}}|_{a=-\frac{5}{4}}=\pi [\frac{2}{5}-\frac{2}{3}+\frac{8}{27}]=\frac{4}{135}\pi >0$ 及实际情况，当 $a=-\frac{5}{4},b=\frac{3}{2},c=1$ 时，体积最小.

七 解 先解一阶常系数微分方程, 求出 $u_{n}(x)$ 的表达式, 然后再求 $\sum u_{n}(x)$ 的和.

由已知条件可知 $u_{n}^{'}(x)-u_{n}(x)=x^{n-1}e^{x}$ 是关于 $u_{n}(x)$ 的一个一阶常系数线性微分方程，故其通解为

$$ u_{n}(x)=e^{\int dx}(\int x^{n-1}e^{x}e^{-\int dx}dx+c)=e^{x}(\frac{x^{n}}{n}+c). $$

由条件 $u_{n}(1)=\frac{e}{n}$ ，得 $c=0$ ，故 $u_{n}(x)=\frac{x^{n}e^{x}}{n}$ ，从而 $\sum u_{n}(x)=\sum \frac{x^{n}e^{x}}{n}=e^{x}\sum \frac{x^{n}}{n}.$ $s(x)=\sum \frac{x^{n}}{n}$ ，其收敛域为[-1,1)，当 $x\in (-1,1)$ 时，有

$$ s^{'}(x)=\sum x^{n-1}=\frac{1}{1-x}, $$

故 $s(x)=\int \frac{1}{1-t}dt=-\ln (1-x).$

当 $x=-1$ 时， $\sum u_{n}(x)=-e^{-1}ln2.$ 于是，当 $-1\le x<1$ 时，有 $\sum u_{n}(x)=-e^{x}\ln (1-x)$ .

八 解 $\int x^{t^{2}}dt\le \sum x^{n^{2}}\le 1+\int x^{t^{2}}dt,$

$$ \int x^{t^{2}}dt=\int e^{-t^{2}\ln \frac{1}{x}}dt=\frac{1}{\sqrt{\ln \frac{1}{x}}}\int e^{-t^{2}}dt=\frac{1}{2}\sqrt{\frac{\pi }{\ln \frac{1}{x}}}\sim \frac{1}{2}\sqrt{\frac{\pi }{1-x}}. $$

数学类,2009

考试形式：闭卷 考试时间：120 分钟 满分：100 分

一 （15 分）求经过三平行直线 $L_{1}:x=y=z,L_{2}:x-1=y=z+1,L_{3}x=y+1=z-1$ 的圆柱面的方程.

二（20分）设 $C^{n\times n}$ 是 $n\times n$ 复矩阵全体在通常的运算下所构成的复数域 $C$ 上的线性空间，

$$ F=(\begin{matrix} 0 & 0 & \ldots  & 0 & -a_{n} \\ 1 & 0 & \ldots  & 0 & -a_{n-1} \\ 0 & 1 & \ldots  & 0 & -a_{n-2} \\ \vdots  & \vdots  &  & \vdots  & \vdots  \\ 0 & 0 & \ldots  & 1 & -a_{1} \end{matrix}). $$

- 假设 $A=(\begin{matrix} a_{11} & a_{12} & \cdots  & a_{1n} \\ a_{21} & a_{22} & \cdots  & a_{2n} \\ \vdots  & \vdots  &  & \vdots  \\ a_{n1} & a_{n2} & \cdots  & a_{nn} \end{matrix})$ ，若 AF=FA，证明：

$$ A=a_{n1}F^{n-1}+a_{n-11}F^{n-2}+\ldots +a_{21}F+a_{11}E. $$

- 求 $C^{n\times n}$ 的子空间 $C(F)=\{X\in C^{n\times n}|FX=XF\}$ 的维数.

三（15分）假设 $V$ 是复数域 $C$ 上 $n$ 维线性空间， $f,g$ 是 $V$ 上的线性变换。如果 $fg-gf=f$ ，证明： $f$ 的特征值都是 0，且 $f,g$ 有公共特征向量。

四（10分）设 $\{f_{n}(x)\}$ 是定义在 $[a,b]$ 上的无穷次可微的函数序列且逐点收敛，并在 $[a,b]$ 上满足 $|f_{n}^{'}(x)|\le M.$ (1)证明 $\{f_{n}(x)\}$ 在 $[a,b]$ 上一致收敛；(2)设 $f(x)=\lim _{n\to \infty }f_{n}(x)$ 问 $f(x)$ 是否一定在 $[a,b]$ 上处处可导，为什么？

五 (10 分) 设 $a_{n}=\int t|\frac{\sin nt}{\sin t}|^{3}dt$ ，证明 $\sum \frac{1}{a_{n}}$ 发散.

六（15分） $f(x,y)$ 是 $\{(x,y)|x^{2}+y^{2}\le 1\}$ 上二次连续可微函数，满足 $\frac{\partial ^{2}f}{\partial x^{2}}+\frac{\partial ^{2}f}{\partial y^{2}}=$ $x^{2}y^{2}$ ，计算积分 $I=\iint (\frac{x}{\sqrt{x^{2}+y^{2}}}\frac{\partial f}{\partial x}+\frac{y}{\sqrt{x^{2}+y^{2}}}\frac{\partial f}{\partial y})dxdy.$

七（15分）假设函数 $f(x)$ 在 $[0,1]$ 上连续，在(0,1)内二阶可导，过点 $A(0,f(0))$ ，与点 $B(1,f(1))$ 的直线与曲线 $y=f(x)$ 相交于点 $C(c,f(c))$ ，其中 $0<c<1$ 证明：在(0,1)内至少存在一点 $\xi $ ，使 $f^{''}(\xi )=0$

参考答案

一 解 先求圆柱面的轴 $L_{0}$ 的方程. 由已知条件易知, 圆柱面母线的方向是 $n=(1,1,1)$ , 且圆柱面经过点 $O(0,0,0)$ , 过点 $O(0,0,0)$ 且垂直于 $n=(1,1,1)$ 的平面 $\pi $ 的方程为 $x+y+z=0,\pi $ 与三已知直线的交点分别为 $O(0,0,0),P(1,0,-1),Q(0,-1,1)$ . 圆柱面的轴 $L_{0}$ 是到这三点等距离的点的轨迹, 即

$$ {\begin{array}{l} x^{2}+y^{2}+z^{2}=(x-1)^{2}+y^{2}+(z+1)^{2}, \\ x^{2}+y^{2}+z^{2}=x^{2}+(y+1)^{2}+(z-1)^{2}, \\ {\begin{array}{l} x-z=1, \\ y-z=-1. \end{array} \end{array} $$

即

将 $L_{0}$ 的方程改为标准方程

$$ x-1=y+1=z, $$

圆柱面的半径即为平行直线 $x=y=z$ 和 $x-1=y+1=z$ 之间的距离. $P_{0}(1,-1,0)$ 为 $L_{0}$ 上的点.对圆柱面上任意一点 $S(x,y,z)$ ，有 $\frac{|n\times \overline{P_{0}S}|}{|n|}=\frac{|n\times \overline{P_{0}O}|}{|n|}$ 即

$$ (-y+z-1)^{2}+(x-z-1)^{2}+(-x+y+2)^{2}=6, $$

所以，所求圆柱面的方程为

$$ x^{2}+y^{2}+z^{2}-xy-xz-yz-3x+6y=0. $$

二（1）证 记 $A=(\alpha _{1},\alpha _{2},\ldots ,\alpha _{n}),M=a_{n1}F^{n-1}+a_{n-11}F^{n-2}+\ldots +a_{21}F+a_{11}E$ ，要证明 $M=A$ ，只需证明 $A$ 与 $M$ 的各个列向量对应相等即可。若以 $e_{i}$ 记第 $i$ 个基本单位列向量。于是，只需证明：对每个 $i,Me_{i}=Ae_{i}(=a_{i})$ 。

若记 $\beta =(-a_{n},-a_{n-1},\cdots ,-a_{1})^{T}$ ，则 $F=(e_{2},e_{3},\cdots ,e_{n},\beta )$ 。注意到， $Fe_{1}=e_{2},F^{2}e_{1}=Fe_{2}=e_{3},\cdots ,F^{n-1}e_{1}=F(F^{n-2}e_{1})=Fe_{n-1}=e_{n},(*)$

由

知

$$ \begin{aligned} &Me_{1}=(a_{n1}F^{n-1}+a_{n-11}F^{n-2}+\ldots +a_{21}F+a_{11}E)e_{1} \\ &  =a_{n1}F^{n-1}e_{1}+a_{n-11}F^{n-2}e_{1}+\ldots +a_{21}Fe_{1}+a_{11}Ee_{1} \\ &  =a_{n1}e_{n}+a_{n-11}e_{n-1}+\ldots +a_{21}e_{2}+a_{11}e_{1} \\ &  =\alpha _{1}=Ae_{1}, \\ &Me_{2}=MFe_{1}=FMe_{1}=FAe_{1}=AFe_{1}=Ae_{2}, \\ &Me_{3}=MF^{2}e_{1}=F^{2}Me_{1}=F^{2}Ae_{1}=AF^{2}e_{1}=Ae_{3}, \\ &\ldots  \\ &Me_{3}=MF^{n-1}e_{1}=F^{n-1}Me_{1}=F^{n-1}Ae_{1}=AF^{n-1}e_{1}=Ae_{n}. \end{aligned} $$

所以， $M=A$

- 解 由(1)知, $C(F)=span\{E,F,F^{2},\cdots ,F^{n-1}\}$ , 设 $x_{0}E+x_{1}F+x_{2}F^{2}+\cdots +x_{n-1}F^{n-1}=0$ , 等式两边同右乘 $e_{1}$ , 利用 (*) 得

$$ \begin{aligned} 0&=0e_{1}=(x_{0}E+x_{1}F+x_{2}F^{2}+\ldots +x_{n-1}F^{n-1})e_{1} \\ &=x_{0}Ee_{1}+x_{1}Fe_{1}+x_{2}F^{2}e_{1}+\ldots +x_{n-1}F^{n-1}e_{1} \\ &=x_{0}e_{1}+x_{1}e_{2}+x_{2}e_{3}+\ldots +x_{n-1}e_{n}. \end{aligned} $$

因 $e_{1},e_{2},e_{3},\cdots ,e_{n}$ 线性无关，故， $x_{0}=x_{1}=x_{2}=\cdots =x_{n-1}=0$ 。所以， $E,F,F^{2},\cdots ,F^{n-1}$ 线性无关。因此 $E,F,F^{2},\cdots ,F^{n-1}$ 是 $C(F)$ 的基，特别地， $dimC(F)=n$ 。

三 证 假设 $\lambda _{0}$ 是的 $f$ 特征值, $W$ 是相应的特征子空间, 即 $W=\{\eta \in V|f(\eta )=\lambda _{0}\eta \}$ . 于是 $W$ 在 $f$ 下是不变的.

下面先证明 $\lambda _{0}=0$ . 任取非零 $\eta \in W$ , 记 m 为使得 $\eta ,g(\eta ),g^{2}(\eta ),\cdots ,g^{m}(\eta )$ 线性相关的最小的非负整数, 于是, 当 $0\le i\le m-1$ 时, $\eta ,g(\eta ),g^{2}(\eta ),\cdots ,g^{i}(\eta )$ 线性无关. 当 $0\le i\le m-1$ 时, 令 $W_{i}=span\{\eta ,g(\eta ),g^{2}(\eta ),\cdots ,g^{i-1}(\eta )\}$ , 其中, $W_{0}=\{0\}$ . 因此, $dimW=i(1\le i\le m)$ , 并且, $W_{m}=W_{m+1}=W_{m+2}=\cdots $ . 显然, $g(W_{i})\subseteq W_{i+1}$ , 特别地, $W_{m}$ 在 g 下是不变的.

下面证明， $W_{m}$ 在 $f$ 下也是不变的.事实上，由 $f(\eta )=\lambda _{0}\eta $ ，知

$$ \begin{aligned} fg(\eta )&=gf(\eta )+f(\eta )=\lambda _{0}g(\eta )+\lambda _{0}\eta , \\ fg^{2}(\eta )&=gfg(\eta )+fg(\eta ) \\ &=g(\lambda _{0}g(\eta )+\lambda _{0}\eta )+(\lambda _{0}g(\eta )+\lambda _{0}\eta ) \\ &=\lambda _{0}g^{2}(\eta )+2\lambda _{0}g(\eta )+\lambda _{0}\eta . \end{aligned} $$

根据

$$ fg^{k}(\eta )=gfg^{k-1}(\eta )+fg^{k-1}(\eta )=g(fg^{k-1})(\eta )+fg^{k-1}(\eta ), $$

用归纳法不难证明， $fg^{k}(\eta )$ 一定可以表示成 $\eta ,g(\eta ),g^{2}(\eta ),\cdots ,g^{k}(\eta )$ 的线性组合，且表示式中 $g^{k}(\eta )$ 前的系数为 $\lambda _{0}$ .

因此， $W_{m}$ 在 f 下也是不变的，f 在 $W_{m}$ 上的限制在基 $\eta ,g(\eta ),g^{2}(\eta ),\cdots ,g^{m-1}(\eta )$ 下的矩阵式上三角矩阵，且对角线元素都是 $\lambda _{0}$ ，因而，这一限制的迹为 $m\lambda _{0}$ 。

由于 $fg-gf=f$ 在 $W_{m}$ 上仍然成立，而 $fg-gf$ 的迹一定为零，故 $m\lambda _{0}=0$ ，即 $\lambda _{0}=0$

任取 $\eta \in W$ ，由于 $f(\eta )=0$ , $fg(\eta )=gf(\eta )+f(\eta )=g(0)+f(\eta )=0$ ，所以， $g(\eta )\in W$ 。因此， $W$ 在 $g$ 下是不变的。从而，在 $W$ 中存在 $g$ 的特征向量，这也是 $f,g$ 的公共特征向量。

四 (1) 证 $\forall \varepsilon >0$ ，将区间 $[a,b]K$ 等分，分点为 $x_{j}=a+\frac{j(b-a)}{K},j=0,1,2,\ldots ,K$ ，使得 $\frac{b-a}{K}<\varepsilon $ . 由于 $\{f_{n}(x)\}$ 在有限个点 $\{x_{j}\},j=0,1,2,\ldots ,K$ 上收敛，因此 $\exists N,\forall m>n>N$ ，使得 $|f_{m}(x_{j})-f_{n}(x_{j})|<\varepsilon $ 对每个 $j=0,1,2,\ldots ,K$ 成立. 于是 $\forall x\in [a,b]$ ，设 $x\in [x_{j},x_{j+1}]$ ，则

$$ \begin{aligned} |f_{m}(x)-f_{n}(x)|&\le |f_{m}(x)-f_{m}(x_{j})|+|f_{m}(x_{j})-f_{n}(x_{j})|+|f_{n}(x_{j})-f_{n}(x)| \\ &=|f_{m}^{'}(\xi )(x-x_{j})|+|f_{m}(x_{j})-f_{n}(x_{j})| \\ &+|f_{n}^{'}(\eta )(x-x_{j})|<(2M+1)\varepsilon . \end{aligned} $$

- 不一定. 令 $f_{n}(x)=\sqrt{x^{2}+\frac{1}{n}}$ , 则 $f(x)=\lim _{n\to \infty }f_{n}(x)$ 在 $[a,b]$ 上不能保证处处可导.

五 解 $\int t|\frac{\sin nt}{\sin t}|^{3}dt=\int t|\frac{\sin nt}{\sin t}|^{3}dt+\int t|\frac{\sin nt}{\sin t}|^{3}dt=I_{1}+I_{2}.$

$$ I_{1}=\int t|\frac{\sin nt}{\sin t}|^{3}dt<n^{3}\int tdt=\frac{\pi ^{2}n}{2}, $$

$$ I_{2}=\int t|\frac{\sin nt}{\sin t}|^{3}dt<\int t\cdot (\frac{\pi }{2t})^{3}dt=-\frac{\pi ^{3}}{8}\int d(\frac{1}{t})=\frac{\pi ^{3}}{8}(\frac{n}{\pi }-\frac{2}{\pi })<\frac{\pi ^{2}n}{8}. $$

因此 $\frac{1}{a_{n}}>\frac{1}{\pi ^{2}n}$ , 由此得到 $\sum \frac{1}{a_{n}}$ 发散.

六 解 采用极坐标 $x=rcos\theta ,y=rsin\theta $ ，则

$$ \begin{array}{l} I=\int dr\int (\cos \theta \cdot \frac{\partial f}{\partial x}+\sin \theta \cdot \frac{\partial f}{\partial y})rd\theta =\int dr\int (\frac{\partial f}{\partial x}dy-\frac{\partial f}{\partial y}dx) \\ =\int dr\iint (\frac{\partial f}{\partial x^{2}}+\frac{\partial f}{\partial y^{2}})dxdy=\int dr\iint (x^{2}y^{2})dxdy \\ =\int dr\int \rho ^{5}d\rho \int \cos ^{2}\theta \sin ^{2}\theta d\theta =\frac{\pi }{168}. \end{array} $$

七证 因为 $f(x)$ 在 $[0,c]$ 满足拉格朗日中值定理的条件，故存在 $\xi _{1}\in (0,c)$ ，使 $f^{'}(\xi _{1})=\frac{f(c)-f(0)}{c-0}$ .

由于 $C$ 在弦 $AB$ 上，故有

$$ \frac{f(c)-f(0)}{c-0}=\frac{f(1)-f(0)}{1-0}=f(1)-f(0). $$

从而 $f^{'}(\xi _{1})=f(1)-f(0)$ .

同理可证，存在 $\xi _{2}\in (c,1)$ ，使 $f^{'}(\xi _{2})=f(1)-f(0).$

由 $f^{'}(\xi _{1})=f^{'}(\xi _{2})$ ，知在 $[\xi _{1},\xi _{2}]$ 上 $f^{'}(x)$ 满足罗尔定理的条件，所以存在 $\xi \in (\xi _{1},\xi _{2})\subset $ (0,1)，使 $f^{''}(\xi )=0$

# 附录 3 首届全国大学生数学竞赛决赛试卷及答案

非数学类,2010

一 计算下列各题(共20分,每小题各5分,要求写出重要步骤):

- 求极限 $\lim _{n\to \infty }\sum (1+\frac{k}{n})\sin \frac{k\pi }{n^{2}}.$

- 计算 $\iint \frac{ax dy dz+(z+a)^{2} dx dy}{\sqrt{x^{2}+y^{2}+z^{2}}}$ ，其中 $\Sigma $ 为下半球面 $z=-\sqrt{a^{2}-y^{2}-x^{2}}$ 的上侧， $a>0$ .

（3）现要设计一个容积为 $V$ 的一个圆柱体容器. 已知上下两底的材料费为单位面积 $a$ 元, 而侧面的材料费为单位面积 $b$ 元. 试给出最节省的设计方案: 即高和上下底的直径之比为何值时所需费用最少?

- 已知 $f(x)$ 在区间 $(\frac{1}{4},\frac{1}{2})$ 内满足 $f^{'}(x)=\frac{1}{\sin ^{3}x+\cos ^{3}x}$ ，求 $f(x)$ .

二（10分）求下列极限：(1) $\lim _{n\to \infty }n((1+\frac{1}{n})^{n}-e)$ (2) $\lim _{n\to \infty }(\frac{a^{\frac{1}{n}}+b^{\frac{1}{n}}+c^{\frac{1}{n}}}{3})^{n}$ ，其中 $a>0,b>0,c>0.$

三（10分）设 $f(x)$ 在 $x=1$ 点附近有定义，且在 $x=1$ 点可导， $f(1)=0,f^{'}(1)=2$ . 求 $\lim _{x\to 0}\frac{f(\sin ^{2}x+\cos x)}{x^{2}+xtanx}$ .

四（10分）设 $f(x)$ 在 $[0,+\infty )$ 上连续，无穷积分 $\int f(x)dx$ 收敛，求

$$ \lim_{y\to +\infty }\frac{1}{y}\int xf(x)dx. $$

五（12分）设函数 $f(x)$ 在 $[0,1]$ 上连续，在(0,1)内可微，且 $f(0)=f(1)=0$ ， $f(\frac{1}{2})=1.$ 证明：(1)存在 $\xi \in (\frac{1}{2},1)$ 使得 $f(\xi )=\xi $ ；(2)存在 $\eta \in (0,\xi )$ 使得 $f^{'}(\eta )=f(\eta )-\eta +1.$

六（14分）设 $n>1$ 为整数， $F(x)=\int e^{-t}(1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!})dt.$ 证明方程 $F(x)=\frac{n}{2}$ 在区间 $(\frac{n}{2},n)$ 内至少有一个实根.

七（12分）是否存在 $R^{1}$ 中的可微函数 $f(x)$ 使得 $f(f(x))=1+x^{2}+x^{4}-x^{3}-x^{5}$ ? 若存在，请给出一个例子；若不存在，请给出证明.

八 (12 分) 设 $f(x)$ 在 $[0,\infty )$ 上一致连续，且对于固定的 $x\in [0,\infty )$ ，当自然数 $n\to \infty $

时 $f(x+n)\to 0$ . 证明：函数序列 $\{f(x+n):n=1,2,\cdots \}$ 在 $[0,1]$ 上一致收敛于0.

参考答案

一 解 (1) 由 $\sin x=x+O(x^{3})$ , 则存在常数 $K>0$ , 当 $|x|<4$ 时有 $|O(x^{3})|\le K|x|^{3}$ . 则有 $\sin \frac{k\pi }{n^{2}}=\frac{k\pi }{n^{2}}+O((\frac{k\pi }{n^{2}})^{3})$ .

于是 $\sum (1+\frac{k}{n})\sin \frac{k\pi }{n^{2}}=\sum (1+\frac{k}{n})\cdot \frac{k\pi }{n^{2}}+\sum (1+\frac{k}{n})\cdot O((\frac{k\pi }{n^{2}})^{3}).$

对于第一个和式,由定积分的定义可得

$$ \lim_{n\to \infty }\pi \sum (1+\frac{k}{n})\frac{k}{n}\cdot \frac{1}{n}=\pi \int (1+x)xdx=\frac{5\pi }{6}; $$

对于第二个和式,对于所有的正整数 n

$$ \begin{aligned} &|\sum (1+\frac{k}{n})\cdot O((\frac{k\pi }{n^{2}})^{3})|\le \sum (1+1)\cdot K(\frac{k\pi }{n^{2}})^{3} \\ & =2K\pi ^{3}\sum \frac{k^{3}}{n^{6}}\le \frac{2K\pi ^{3}}{n^{2}}\to 0(n\to \infty ). \end{aligned} $$

故原极限为 $\frac{5\pi }{6}$ .

- 原积分 $=\frac{1}{a}\iint ax dy dz+(z+a)^{2} dx dy=\frac{1}{a}(\iint -\iint )ax dy dz+(z+a)^{2} dx dy$ ，其中 $\Sigma _{1}$ 是平面 $z=0,x^{2}+y^{2}\le a^{2}$ 的下侧。由高斯公式得到

$$ 原积分=\frac{1}{a}(-\iiint (2z+3a)dv-\iint a^{2}dxdy)=-\frac{\pi }{2}a^{3}. $$

- 设圆柱体的容器的高为 h，底半径为 r，则上下底面积共为 $2\pi r^{2}$ ，侧面积为 $2\pi rh$ ，故所需费用为

$$ L=2\pi r^{2}a+2\pi rhb. $$

由于 $V=\pi r^{2}h$ ，故 $h=\frac{V}{\pi r^{2}}$ ，则有

$$ L(r)=2\pi r^{2}a+\frac{2bV}{r},r>0. $$

由于 $L^{'}(r)=4\pi ra-\frac{2bV}{r^{2}},r>0$ ，所以函数 $L(r)$ 有唯一驻点 $r=\sqrt[3]{\frac{bV}{2\pi a}}$ .

由于 $L^{''}(r)=4\pi a+\frac{4bV}{r^{3}}>0,r>0$ ，故 $L(r)$ 在 $r=\sqrt[3]{\frac{bV}{2\pi a}}$ 处取最小值。此时 $h/(2r)=V/(2\pi r^{3})=a/b$ 。故高和上下底的直径之比为 $a/b$ 时所需费用最少。

- 方法 1 $f(x)=\int \frac{dx}{\cos ^{3}x+\sin ^{3}x}=\int \frac{dx}{(\cos x+\sin x)(\sin ^{2}x-\sin xcosx+\cos ^{2}x)}$

$$ \begin{array}{l} =\int \frac{dx}{\sqrt{2}\sin (x+\frac{\pi }{4})(1-\frac{1}{2}sin2x)} \\ =\int \frac{dx}{\sqrt{2}\sin (x+\frac{\pi }{4})(1+\frac{1}{2}\cos (\frac{\pi }{2}+2x))} \\ =\int \frac{dx}{\sqrt{2}\sin (x+\frac{\pi }{4})[\frac{1}{2}+\frac{1+\cos (\frac{\pi }{2}+2x)}{2}]} \\ =\int \frac{dx}{\sqrt{2}\sin (x+\frac{\pi }{4})(\frac{1}{2}+\cos ^{2}(x+\frac{\pi }{4}))} \\ =\int \frac{\sin (x+\frac{\pi }{4})dx}{\sqrt{2}\sin ^{2}(x+\frac{\pi }{4})(\frac{1}{2}+\cos ^{2}(x+\frac{\pi }{4}))} \\ =\frac{u=\cos (x+\frac{\pi }{4})}{\sqrt{2}}\int \frac{-du}{\sqrt{2}(1-u^{2})(\frac{1}{2}+u^{2})} \\ =\frac{-1}{\sqrt{2}}\int \frac{2}{3}(\frac{1}{1-u^{2}}+\frac{1}{\frac{1}{2}+u^{2}})du \\ =\frac{-1}{3\sqrt{2}}ln|\frac{1+u}{1-u}|-\frac{2}{3}\arctan (\sqrt{2}u)+C \\ =\frac{-1}{3\sqrt{2}}ln|\frac{1+\cos (x+\frac{\pi }{4})}{1-\cos (x+\frac{\pi }{4})}|-\frac{2}{3}\arctan (\sqrt{2}\cos (x+\frac{\pi }{4}))+C. \end{array} $$

方法2 作万能代换 $t=\tan \frac{x}{2}$ ，则 $f(x)=\int \frac{dx}{\sin ^{3}x+\cos ^{3}x}=\int \frac{2(1+t^{2})^{2}dt}{(2t)^{3}+(1-t^{2})^{3}}$ . 用辗转相除法，被积函数可化为

$$ \begin{aligned} \frac{2(1+t^{2})^{2}}{(2t)^{3}+(1-t^{2})^{3}}&=-\frac{4}{3}\cdot \frac{1}{t^{2}-2t-1}+\frac{2}{3}\cdot \frac{-t^{2}+2t+1}{t^{4}+2t^{3}+2t^{2}-2t+1} \\ &=-\frac{4}{3}\cdot \frac{1}{(t-1)^{2}-2}+\frac{2}{3}\cdot \frac{-t^{2}+2t+1}{(t^{2}+t)^{2}+(t-1)^{2}}, \end{aligned} $$

注意到 $\frac{d}{dt}(\frac{t-1}{t^{2}+t})=\frac{-t^{2}+2t+1}{(t^{2}+t)^{2}}$ ，因此

$$ f(x)=\int \frac{2(1+t^{2})^{2}}{(2t)^{3}+(1-t^{2})^{3}}dt=\int (-\frac{4}{3}\cdot \frac{1}{(t-1)^{2}-2}+\frac{2}{3}\cdot \frac{-t^{2}+2t+1}{(t^{2}+t)^{2}+(t-1)^{2}})dt $$

$$ \begin{array}{l} =-\frac{4}{3}\int \frac{d(t-1)}{(t-1)^{2}-2}+\frac{2}{3}\int \frac{1}{1+(\frac{t-1}{t^{2}+t})^{2}}d(\frac{t-1}{t^{2}+t}) \\ =-\frac{\sqrt{2}}{3}ln|\frac{t-1-\sqrt{2}}{t-1+\sqrt{2}}|+\frac{2}{3}\arctan \frac{t-1}{t^{2}+t}+C \\ =-\frac{\sqrt{2}}{3}ln|\frac{\tan \frac{x}{2}-1-\sqrt{2}}{\tan \frac{x}{2}-1+\sqrt{2}}|+\frac{2}{3}\arctan \frac{\tan \frac{x}{2}-1}{\tan ^{2}\frac{x}{2}+\tan \frac{x}{2}}+C. \end{array} $$

二 解 （1）由归结原则及洛必达法则可得

$$     \backslash begin\{array\}\{r l\} \backslash text \{原极限\} \& = \backslash lim _ \{n \backslash to \backslash \inf ty\} \backslash frac \{\backslash left(1 + \backslash frac \{1\}\{n\}\backslash right) ^ \{n\} - \backslash mathrm\{e\}\}\{\backslash frac \{1\}\{n\}\} \backslash xlongequal \{x = \backslash frac \{1\}\{n\}\} \backslash lim _ \{x \backslash to 0\} \backslash frac \{(1 + x) ^ \{\backslash frac \{1\}\{x\}\} - \backslash mathrm\{e\}\}\{x\} \backslash \backslash  \& = \backslash lim _ \{x \backslash to 0\} (1 + x) ^ \{\backslash frac \{1\}\{x\}\} \backslash left(\backslash frac \{1\}\{x (1 + x)\} - \backslash frac \{\backslash ln (1 + x)\}\{x ^ \{2\}\}\backslash right) = - \backslash frac \{\backslash mathrm\{e\}\}\{2\}. \backslash end\{array\}     $$

- 原极限 $\frac{x=\frac{1}{n}}{\lim _{x\to 0}(\frac{a^{x}+b^{x}+c^{x}}{3})^{\frac{1}{x}}}=\lim _{x\to 0}e^{\frac{\ln (a^{x}+b^{x}+c^{x})-ln3}{x}}$ $=\lim _{x\to 0}e^{\frac{a^{x}\ln a+b^{x}\ln b+c^{x}\ln c}{a^{x}+b^{x}+c^{x}}}=e^{\frac{\ln abc}{3}}=\sqrt[3]{abc}.$

三 解 由导数的定义可知

$$ \begin{aligned} 原极限&=\lim_{x\to 0}\frac{f(\sin ^{2}x+\cos x)-f(1)}{\sin ^{2}x+\cos x-1}\cdot \frac{\sin ^{2}x+\cos x-1}{x^{2}+xtanx} \\ &=f^{'}(1)\cdot \lim_{x\to 0}\frac{\sin ^{2}x+\cos x-1}{x^{2}+xtanx}=2\lim_{x\to 0}\frac{\sin ^{2}x+\cos x-1}{x^{2}}\cdot \frac{1}{(1+\frac{\tan x}{x})}=\frac{1}{2}. \end{aligned} $$

四解 因 $f(x)$ 连续, 则 $F(x)=\int f(t)dt$ 是 $f(x)$ 的原函数. 由积分 $\int f(x)dx$ 收敛可知存在着极限 $\lim _{x\to +\infty }F(x)=A$ . 由分部积分公式和洛必达法则可知

$$ \lim_{y\to +\infty }\frac{1}{y}\int xf(x)dx=\lim_{y\to +\infty }\frac{yF(y)-\int F(x)dx}{y}=\lim_{y\to +\infty }[F(y)-\frac{\int F(x)dx}{y}]=A-A=0. $$

五证 (1) 设 $F(x)=f(x)-x,x\in [0,1]$ , 由于 $F(\frac{1}{2})=f(\frac{1}{2})-\frac{1}{2}=1-\frac{1}{2}=\frac{1}{2}>0$ , $F(1)=f(1)-1=0-1<0$ , 有零点定理, 存在 $\xi \in (\frac{1}{2},1)$ , 使得 $F(\xi )=0$ , 即 $f(\xi )=\xi $ .

- 设 $G(x)=(f(x)-x)e^{-x}$ , 由于 $G(0)=0=G(\xi ),G(x)$ 在区间 $[0,\xi ]$ 上连续, 在 $(0,\xi )$ 内可微, 且 $G^{'}(x)=((f^{'}(x)-1)-(f(x)-x))e^{-x}$ . 由罗尔定理可知存在 $\eta \in (0,\xi )$ , 使得 $G^{'}(\eta )=0$ , 即 $f^{'}(\eta )=f(\eta )-\eta +1$ .

六证 只需证明 $F(\frac{n}{2})<\frac{n}{2}$ 且 $F(n)>\frac{n}{2}$ ，则由 $F(x)$ 的连续性及介值定理可知结论

成立.

当 $t>0$ 时，对于任何 $n$ ，由泰勒公式

$$ e^{t}=1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!}+\frac{e^{\xi }}{(n+1)!}t^{n+1}>1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!}, $$

其中 $0<\xi <t$ . 故

$$ F(\frac{n}{2})=\int e^{-t}(1+\frac{t}{1!}+\frac{t^{2}}{2!}+\ldots +\frac{t^{n}}{n!})dt<\int e^{-t}\cdot e^{t}dt=\frac{n}{2}. $$

利用分部积分法可以计算出 $F(n)=n+1-e^{-n}\sum \sum \frac{n^{m}}{m!}$ ，由显然的不等式 1<n< $\frac{n^{2}}{2!}<\cdots <\frac{n^{n}}{n!}$ 可以得到

$$ e^{-n}\sum \sum \frac{n^{m}}{m!}<e^{-n}\cdot \frac{1}{2}\sum \sum \frac{n^{m}}{m!}=\frac{n+1}{2}\cdot e^{-n}\sum \frac{n^{m}}{m!}<\frac{n+1}{2}, $$

因此 $F(n)>\frac{n}{2}$ .

七 解 假设这样的函数 $f(x)$ 存在. 则必有 $f(1)=1$ . 事实上, 此时有

$$ f(f(f(x)))=1+f^{2}(x)+f^{4}(x)-f^{3}(x)-f^{5}(x). $$

由 $f(f(1))=1$ ，在上式中令 $x=1$ 可得

$$ f(1)=1+f^{2}(1)+f^{4}(1)-f^{3}(1)-f^{5}(1), $$

于是 $(1-f(1))(1+f^{2}(1)+f^{4}(1))=0$ ，进而 $f(1)=1$

在题设中等式的两端求导数得到

$$ f^{'}(f(x))f^{'}(x)=2x+4x^{3}-3x^{2}-5x^{4}, $$

令 $x=1$ 得到 $(f^{'}(1))^{2}=-2$ ，不可能！因此满足条件的函数 $f(x)$ 不存在.

八证 对于给定的正数 $\varepsilon >0$ ，由于 $f(x)$ 在 $[0,\infty )$ 上一致连续，故有正整数 $k$ ，当 $|x_{1}-x_{2}|<\frac{1}{k}$ 时，就有 $|f(x_{1})-f(x_{2})|<\frac{\varepsilon }{2}$ 成立。考虑 $k$ 个数列 $\{f(\frac{l}{k}+n):n=1,2,\cdots \},l=0,1,2,\cdots ,k-1$ ，由条件知道这 $k$ 个数列当 $n\to +\infty $ 时都趋向于零。因此存在正整数 $N$ ，使得当 $n>N$ 时就有 $|f(\frac{l}{k}+n)|<\frac{\varepsilon }{2}$ 对所有的 $l$ 都成立。这时，若 $x\in [0,1)$ ，则有整数 $l^{'},0\le l^{'}\le k-1$ ，使得 $\frac{l^{'}}{k}\le x<\frac{l^{'}+1}{k}$ ，当 $n>N$ 时就有 $|f(x+n)|\le |f(x+n)-f(\frac{l^{'}}{k}+n)|+|f(\frac{l^{'}}{k}+n)|<\varepsilon $ 。于是，函数序列 $\{f(x+n):n=1,2,\cdots \}$ 在 $[0,1]$ 上一致收敛于 0。

数学类,2010

一 填空题(共8分,每空2分)

- 设 $\beta >\alpha >0$ ，则 $\int \frac{e^{-\alpha x^{2}}-e^{-\beta x^{2}}}{x^{2}}dx=$ ____ .

- 若关于 x 的方程 $kx+\frac{1}{x^{2}}=1(k>0)$ 在区间 $(0,+\infty )$ 内有唯一实数解，则常数 k = ____.

- 设函数 $f(x)$ 在区间 $[a,b]$ 上连续. 由积分中值公式有 $\int f(t)dt=(x-a)f(\xi )$ ( $a\le \xi \le x\le b$ ). 若导数 $f_{+}^{'}(a)$ 存在且非零, 则 $\lim _{x\to a^{+}}\frac{\xi -a}{x-a}$ 的值等于 ____.

- 设 $(a\times b)\cdot c=6$ ，则 $((a+b)\times (b+c))\cdot (a+c)=$ ____.

二（10分）设 $f(x)$ 在 $(-1,1)$ 上有定义，在 $x=0$ 处可导，且 $f(0)=0$ . 证明：

$$ \lim_{n\to \infty }\sum f(\frac{k}{n^{2}})=\frac{f^{'}(0)}{2}. $$

三（12分）设 $f(x)$ 在 $[0,\infty ]$ 上一致连续，且对于固定的 $x\in [0,\infty )$ ，当自然数 $n\to \infty $ 时 $f(x+n)\to 0$ 。证明：函数序列 $\{f(x+n):n=1,2,\cdots \}$ 在 $[0,1]$ 上一致收敛于 0。

四（12分）设 $D=\{(x,y)|x^{2}+y^{2}<1\}$ , $f(x,y)$ 在 $D$ 内连续, $g(x,y)$ 在 $D$ 内连续有界, 且满足条件: (1) 当 $x^{2}+y^{2}\to 1$ 时, $f(x,y)\to +\infty $ ; (2) 在 $D$ 中 $f$ 与 $g$ 有二阶偏导数, $\frac{\partial ^{2}f}{\partial x^{2}}+\frac{\partial ^{2}f}{\partial y^{2}}=e^{f}$ , $\frac{\partial ^{2}g}{\partial x^{2}}+\frac{\partial ^{2}g}{\partial y^{2}}\ge e^{g}$ . 证明: $f(x,y)\ge g(x,y)$ 在 $D$ 内处处成立.

五（10分）设 $R=\{(x,y)|0\le x\le 1;0\le y\le 1\}$ , $R_{\varepsilon }=\{(x,y)|0\le x\le 1-\varepsilon ;0\le y\le 1-\varepsilon \}$ . 考虑积分 $I=\iint \frac{dx dy}{1-xy},I_{\varepsilon }=\iint \frac{dx dy}{1-xy}$ . 定义 $I=\lim _{\varepsilon \to 0^{+}}I_{\varepsilon }$ .

- 证明 $I=\sum \frac{1}{n^{2}}$ ;

- 利用变量替换: ${\begin{array}{l} u=\frac{1}{2}(x+y) \\ v=\frac{1}{2}(x+y) \end{array}$ , 计算积分 $I$ 的值, 并由此推出 $\frac{\pi }{6}=\sum \frac{1}{n^{2}}$ .

六（13分）已知两直线的方程： $L:x=y=z,L^{'}:\frac{x}{1}=\frac{y}{a}=\frac{z-b}{1}$ .

- 问：参数 a, b 满足什么条件时，L 与 $L^{'}$ 是异面直线？

- 当 $L$ 与 $L^{'}$ 不重合时, 求 $L^{'}$ 绕旋 $L$ 转所生成的旋转面 $\pi $ 的方程, 并指出曲面 $\pi $ 的类型.

七 (20 分) 设 $A,B$ 均为 $n$ 阶半正定实对称矩阵，且满足 $n-1\le rankA\le n$ . 证明：存在实可逆矩阵 $C$ 使得 $C^{T}AC$ 和 $C^{T}BC$ 均为对角阵.

八（15分）设 $V$ 是复数域 $C$ 上的 $n$ 维线性空间， $f_{j}:V\to C(j=1,2)$ 是非零的线性函数，且线性无关。证明：任意的 $\alpha \in V$ 都可表为 $\alpha =\alpha _{1}+\alpha _{2}$ ，使得 $f_{1}(\alpha )=f_{1}(\alpha _{2}),f_{2}(\alpha )=$

$$ f_{2}(\alpha _{1}) $$

参考答案

一 填空题(共8分,每小题2分)

解 (1)

$$ \begin{aligned} \int \frac{e^{-ax^{2}}-e^{-\beta x^{2}}}{x^{2}}dx&=\int dx\int e^{-tx^{2}}dt=\int dt\int e^{-tx^{2}}dx=\int \frac{dt}{\sqrt{t}}\int e^{-x^{2}}dx \\ &=\frac{\sqrt{\pi }}{2}\int \frac{dt}{\sqrt{t}}=\sqrt{\pi }(\sqrt{\beta }-\sqrt{\alpha }). \end{aligned} $$

由于在 $[\alpha ,\beta ]$ 上总有 $0<e^{-tx^{2}}\le e^{-ax^{2}}$ , 且积分 $\int e^{-ax^{2}}dx$ 收敛, 因此积分 $\int e^{-tx^{2}}dx$ 在 $t\in [\alpha ,\beta ]$ 上一致收敛, 因此上面计算过程中的第二个等号是正确的.

- 设 $f(x)=kx+\frac{1}{x^{2}}$ ，则 $f^{'}(x)=k-\frac{2}{x^{3}}$ .

经过对 $f(x)$ 的性态分析（如试题一(2)图）可知， $f(x)$ 在驻点 $x_{0}=\sqrt[3]{\frac{2}{k}}$ 处取得最小值 $f(x_{0})=3\cdot \sqrt[3]{\frac{k^{2}}{4}}$ 。因此只有在 $f(x_{0})=1$ 时才有唯一解，解得 $k=\frac{2\sqrt{3}}{9}$ 。

![](jj_v2/rId168.jpg)

试题一(2)图

$$ \begin{aligned} &\lim_{x\to a^{+}}\frac{\xi -a}{x-a}=\lim_{x\to a^{+}}\frac{\xi -a}{f(\xi )-f(a)}\cdot \frac{f(\xi )-a}{x-a}=\frac{1}{f_{+}^{'}(a)}\lim_{x\to a^{+}}\frac{f(\xi )-f(a)}{x-a} \\ &  =\frac{1}{f_{+}^{'}(a)}\lim_{x\to a^{+}}\frac{\int f(t)dt-(x-a)f(a)}{(x-a)^{2}}=\frac{1}{f_{+}^{'}(a)}\cdot \lim_{x\to a^{+}}\frac{f(x)-f(a)}{2(x-a)}=\frac{1}{2}. \\ &(4) 解((a+b)\times (b+c))\cdot (a+c)=(a\times b+a\times c+b\times c)\cdot (a+c) \\ &  =(b\times c)\cdot a+(a\times b)\cdot c=2(a\times b)\cdot c=12. \end{aligned} $$

二 证 由有限增量公式 $f(x)=f(x)-f(0)=f^{'}(0)x+o(x)$ ，得到在 $1\le k\le n$ 时， $f(\frac{k}{n^{2}})=f^{'}(0)\cdot \frac{k}{n^{2}}+o(\frac{k}{n^{2}})$ ，因此 $\sum f(\frac{k}{n^{2}})=f^{'}(0)\cdot \frac{n+1}{2n}+o(1)\to \frac{f^{'}(0)}{2}$ .

三 证 对于给定的正数 $\varepsilon >0$ ，由于 $f(x)$ 在 $[0,\infty ]$ 上一致连续，故有正整数 $k$ ，当 $|x_{1}-x_{2}|<\frac{1}{k}$ 时，就有 $|f(x_{1})-f(x_{2})|<\frac{\epsilon }{2}$ 成立。考虑 $k$ 个数列 $\{f(\frac{l}{k}+n):n=1,2,\ldots \},l=0,1,2,\ldots ,k-1$ ，由条件知道这 $k$ 个数列当 $n\to +\infty $ 时都趋向于零。因此存在正整数 $N$ ，使得当 $n>N$ 时就有 $|f(\frac{l}{k}+n)|<\frac{\epsilon }{2}$ 对所有的 $l$ 都成立。这时，若 $x\in [0,1)$ ，则有整数 $l^{'},0\le l^{'}\le k-1$ ，使得 $\frac{l^{'}}{k}\le x<\frac{l^{'}+1}{k}$ ，当 $n>N$ 时就有 $|f(x+n)|\le |f(x+n)-f(\frac{l^{'}}{k}+n)|+$ $|f(\frac{l^{'}}{k}+n)|<\epsilon .$ 于是，函数序列 $\{f(x+n):n=1,2,\cdots \}$ 在 $[0,1]$ 上一致收敛于0.

四证 考虑函数 $h=f-g$ ，那么由条件有 $\lim _{x^{2}+y^{2}\to 1}h=+\infty $ ，因此函数 $h$ 在区域 $D$ 内某点 $P(x_{0},y_{0})$ 会取得最小值，并且这个最小值也一定是极小值。下面证明在点 $P$ 的这个极小值非负。如若不然， $h(x_{0},y_{0})=f(x_{0},y_{0})-g(x_{0},y_{0})<0$ ，那么由于 $\frac{\partial ^{2}h}{\partial x^{2}}+\frac{\partial ^{2}h}{\partial y^{2}}\le e^{f}-e^{g}$ ，因此在极值点 $P(x_{0},y_{0})$ 会有 $\frac{\partial ^{2}h}{\partial x^{2}}+\frac{\partial ^{2}h}{\partial y^{2}}|_{(x_{0},y_{0})}<0|$ ，因此 $\frac{\partial ^{2}h}{\partial x^{2}}|_{(x_{0},y_{0})}与\frac{\partial ^{2}h}{\partial y^{2}}|_{(x_{0},y_{0})}$ 至少有一个是负数，因此 $h$ 在点 $P$ 的黑赛矩阵不可能是半正定的，进而 $P$ 不可能是最小值点。矛盾。

五证 (1) 在 $R_{\epsilon }$ 上有 $|xy|\le (1-\varepsilon )^{2}<1$ ，因此 $\frac{1}{1-xy}=\sum x^{n}y^{n}$ 。因此， $I_{\epsilon }=\iint \frac{dxdy}{1-xy}=\iint (\sum x^{n}y^{n})dxdy=\sum \iint x^{n}y^{n}dxdy=\sum \frac{(1-\varepsilon )^{2n+2}}{(n+1)^{2}}$ 显然级数 $\sum \frac{(1-\varepsilon )^{2n+2}}{(n+1)^{2}}$ 在[0,1]一致收敛，因此 $I=\lim _{\varepsilon \to 0}I_{\epsilon }=\sum \frac{1}{n^{2}}$ .

- 对二重积分 $I=\iint \frac{dx dy}{1-xy}$ 作变量替换 ${\begin{array}{l} u=\frac{1}{2}(x+y), \\ v=\frac{1}{2}(y-x). \end{array}$ 这时 $|\frac{\partial (u,v)}{\partial (x,y)}|=\frac{1}{2},$ ${\begin{array}{l} x=u+v, \\ y=u-v. \end{array}$ 积分区域变为 $D:0\le u+v\le 1,0\le u-v\le 1.$ 于是有

$$ \begin{aligned} \iint \frac{dxdy}{1-xy}&=\iint \frac{2dudv}{1-u^{2}+v^{2}}=4\iint \frac{dudv}{1-u^{2}+v^{2}} \\ &=4\int du\int \frac{dv}{1-u^{2}+v^{2}}+4\int du\int \frac{dv}{1-u^{2}+v^{2}} \\ &=4\int \frac{1}{\sqrt{1-u^{2}}}\arctan \frac{u}{\sqrt{1-u^{2}}}du+4\int \frac{1}{\sqrt{1-u^{2}}}\arctan \frac{1-u}{\sqrt{1-u^{2}}}du. \end{aligned} $$

在第一个积分中作变量替换 $u=\sin t,t\in [0,\frac{\pi }{6}]$ , 则 $\arctan \frac{u}{\sqrt{1-u^{2}}}=t$ ; 在第二个积分中作变量替换 $u=\cos t,t\in [0,\frac{\pi }{3}]$ , 则 $\arctan \frac{1-u}{\sqrt{1-u^{2}}}=\frac{t}{2}$ , 因此 $\iint \frac{dx dy}{1-xy}=4\int t dt+2\int t dt=\frac{\pi ^{2}}{6}$ . 结合(1)的结论就有 $\frac{\pi ^{2}}{6}=\sum \frac{1}{n^{2}}$ .

六 解 （1）要求是异面直线，所以 $a\ne 1$ ，否则两条直线重合或平行； $b\ne 0$ ，否则两直线相交.

- 设曲面上点 $P$ 的坐标为 $(x,y,z)$ , 过点 $P$ 与直线 $L$ 垂直的平面的方程为 $\Pi :X+Y+Z=x+y+z$ . 平面 $\Pi $ 与直线 $L^{'}:\frac{X}{1}=\frac{Y}{a}=\frac{Z-b}{1}$ 的交点为 $Q$ , 由题意知, $P$ 与 $Q$ 到直线 $L$ 的距离相等. 下面以此为依据建立该旋转曲面方程.

首先，直线 $L^{'}$ 的参数形式为 $L^{'}:X=t,Y=at,Z=t+b$ ，代入平面 $\Pi $ 的方程得到点 $Q$ 对应的参数 $t=\frac{x+y+z-b}{a+2}$ . 由等距条件可知 $\frac{|(x,y,z)\times (1,1,1)|}{|(1,1,1)|}=\frac{|(t,at,t+b)\times (1,1,1)|}{|(1,1,1)|}$ ，化简为

$$ (a-1)^{2}t^{2}-b(a-1)t+b^{2}=x^{2}+y^{2}+z^{2}-xy-yz-zx. $$

将 $t=\frac{x+y+z-b}{a+2}$ 代入进一步化简为

$$ \begin{array}{l} (2a+1)(x^{2}+y^{2}+z^{2})-(a^{2}+2)(xy+yz+zx) \\ +ab(a-1)(x+y+z)-b^{2}(a^{2}+a+1)=0. \end{array} $$

曲面的形状有如下一些情况：

情况 1, $a=1,b\ne 0$ ，此时 $L^{'}$ ： $x=y=z-b$ 与 $L$ ： $x=y=z$ 平行，旋转曲面为圆柱面.

情形 $2,a\ne 1,-2,b=0$ ，此时 $L^{'}:\frac{x}{1}=\frac{y}{a}=\frac{z}{1}$ 与 $L:x=y=z$ 相交且不垂直，交点为原点，旋转曲面为圆锥面。

情形 3, a = -2, b = 0, 此时 $L^{'}$ : $\frac{x}{1}=\frac{y}{-2}=\frac{z}{1}$ 与 L: x = y = z 相交且垂直, 旋转曲面退化为平面 $x+y+z=0$ .

情形 $4,a\ne 1,-2,b\ne 0$ ，此时 $L^{'}:\frac{x}{1}=\frac{y}{a}=\frac{z-b}{1}$ 与 $L:x=y=z$ 为异面直线且不垂直，旋转曲面为单叶双曲面。

情形 5, a = -2, b \ne  0, 此时 $L^{'}$ : $\frac{x}{1}=\frac{y}{-2}=\frac{z-b}{1}$ 与 L: x = y = z 为异面直线且垂直, 旋转 曲面退化为平面的一部分 ${\begin{aligned} &x+y+z+b=0, \\ &x^{2}+y^{2}+z^{2}-xy-yz-zx\ge b^{2}. \end{aligned}$

七证 若 $rankA=n$ ，则 $A$ 是正定矩阵，因此可以找到可逆矩阵 $P$ ，使得 $P^{T}AP=E$ 。这时，考虑矩阵 $P^{T}BP$ ，由于 $B$ 是半正定矩阵，因此 $P^{T}BP$ 也是半正定的。于是存在正交矩阵 $O$ ，使得 $O^{T}P^{T}BPO$ 是对角形矩阵。取 $C=PO$ ，则 $C^{T}AC$ 与 $C^{T}BC$ 均为对角阵。

若 $rankA=n-1$ ，这时可以分两种情况讨论。情形 1, $rank(A+B)=n$ 。这时， $A+B$ 正定，由上知存在可逆矩阵 $C$ ，使得 $C^{T}(A+B)C$ 与 $C^{T}AC$ 同时为对角阵，显然 $C^{T}BC$ 也是对角阵。情形 2, $rank(A+B)=n-1$ 。由条件 $A+B$ 是半正定矩阵，因此存在可逆矩阵 $P$ ，使得 $P^{T}(A+B)P=(\begin{matrix} E_{n-1} &  \\  & 0 \end{matrix})$ 。把矩阵 $P^{T}AP,P^{T}BP$ 分块，分块方法是前 $n-1$ 行 $n-1$ 列为一块，得到 $P^{T}AP=(\begin{matrix} A_{1} & \alpha  \\ \alpha ^{T} & a \end{matrix}),P^{T}BP=(\begin{matrix} B_{1} & \beta  \\ \beta ^{T} & b \end{matrix})$ ，这时应有 $P^{T}(A+B)P=P^{T}AP+P^{T}BP=$ $(\begin{matrix} A_{1} & \alpha  \\ \alpha ^{T} & a \end{matrix})+(\begin{matrix} B_{1} & \beta  \\ \beta ^{T} & b \end{matrix})=(\begin{matrix} E_{n-1} & 0 \end{matrix})$ 。比较得到 $a+b=0$ ，但是矩阵 $P^{T}AP,P^{T}BP$ 正定，因此 a， $b\ge 0$ ，于是 a=b=0。再由 $P^{T}AP$ 正定，可以得到 $\alpha =0$ ，进一步有 $\beta =0$ 。于是 $rankA_{1}=n-1$ 且正定，由前面的结论存在可逆矩阵 $P_{1}$ ，使得 $P_{1}^{T}A_{1}P_{1},P_{1}^{T}B_{1}P_{1}$ 都是对角阵。取 $C=P(\frac{P_{1}}{1})$ ，则显然 C 可逆且 $C^{T}AC$ 与 $C^{T}BC$ 均为对角阵。

八证 方法1 任取 $V$ 的一组基 $\varepsilon _{1},\varepsilon _{2},\ldots ,\varepsilon _{n}$ ，记 $f_{1}(\varepsilon _{i})=a_{i},f_{2}(\varepsilon _{i})=b_{i}$ ，由于 $f_{1},f_{2}$ 是非零函数且线性无关，因此 $n>1$ 且向量 $(a_{1},a_{2},\ldots ,a_{n})$ 与 $(b_{1},b_{2},\ldots ,b_{n})$ 线性无关。对 $V$ 中向量 $\alpha =\sum x_{i}\varepsilon _{i}$ ，把 $\alpha $ 写成形式 $\alpha =\sum y_{i}\varepsilon _{i}+\sum z_{i}\varepsilon _{i}$ ，并记 $\alpha _{1}=\sum y_{i}\varepsilon _{i},\alpha _{2}=\sum z_{i}\varepsilon _{i}$ ，则有 $f_{1}(\alpha )=\sum x_{i}a_{i},f_{2}(\alpha )=\sum x_{i}b_{i},f_{1}(\alpha _{1})=\sum y_{i}a_{i},f_{1}(\alpha _{2})=\sum z_{i}a_{i},f_{2}(\alpha _{1})=\sum y_{i}b_{i},f_{2}(\alpha _{2})=\sum z_{i}b_{i}$ 。问题的结论等价于对任意的一组复数 $x_{1},x_{2},\ldots ,x_{n}$ ，都可以找到一组复数 $y_{1},\ldots ,y_{n},z_{1},\ldots ,z_{n}$ 使得 $\sum y_{i}a_{i}=0,\sum z_{i}a_{i}=\sum x_{i}a_{i},\sum y_{i}b_{i}=\sum x_{i}b_{i},\sum z_{i}b_{i}=0.$ 这是一个线性方程组，其系数矩阵与增广矩阵的秩都为4，因此必然有解。

方法2 由条件 $f_{1},f_{2}$ 非零且线性无关有 $n>1$ . 考虑 $V_{1}=kerf_{1},V_{2}=kerf_{2}$ , 则有 $V_{1},V_{2}$ 是 $V$ 的 $n-1$ 维子空间, 且 $V_{1}\ne V_{2}$ , 因此 $V=V_{1}+V_{2}$ , 故对任意的 $\alpha \in V$ , 总有 $\alpha _{1}\in V_{1},\alpha _{2}\in V_{2}$ 使得 $\alpha =\alpha _{1}+\alpha _{2}$ , 且满足命题要求.

附录 4 记号与常用公式

- 阶乘公式记 $n!=n(n-1)(n-2)\cdots 3\cdot 2\cdot 1$ ，规定 $0!=1$ .

记 $(2n+1)!!=(2n+1)(2n-1)\ldots 5\cdot 3\cdot 1,$

$$ (2n)!!=(2n)(2n-2)\cdot \ldots \cdot 6\cdot 4\cdot 2. $$

并有公式 $(2n)!=(2n+1)!!\times (2n)!!,(2n)!!=2^{n}n!$ .

- 组合公式 $C_{n}^{k}=\frac{n!}{k!(n-k)!}=\frac{n(n-1)\cdots (n-k+1)}{k!}$ ，规定 $C_{n}^{0}=1$ .

并有公式 $C_{n+1}^{k}=C_{n}^{k}+C_{n}^{k-1}, (a+b)^{n}=\sum C_{n}^{k}a^{k}b^{n-k}.$

- 向量记号如 $n=(A,B,C)$ ; 空间点的坐标如 $(1,2,3)$ .

- 常用不等式

- 柯西不等式 $|\sum a_{k}b_{k}|\le \sqrt{\sum a_{k}^{2}}\cdot \sqrt{\sum b_{k}^{2}}$ .

- 闵可夫斯基不等式 $\sqrt{\sum (a_{k}+b_{k})^{2}}\le \sqrt{\sum a_{k}^{2}}+\sqrt{\sum b_{k}^{2}}$ .

- 平均值不等式

$$ \frac{a_{1}+a_{2}+\cdots +a_{n}}{n}\ge \sqrt[n]{a_{1}a_{2}\cdots a_{n}}, 其中 a_{k}>0(k=1,2,\ldots ,n). $$

- 三角函数不等式

① 对于任何实数 $x$ ，都有 $|\sin x|\le |x|$ 。② $0<x<\frac{\pi }{2}$ 时， $\sin x<x<\tan x$ 。

③ $0<x<\frac{\pi }{2}$ 时， $\frac{2}{\pi }<\frac{\sin x}{x}<1.$

- 三角公式

① 两角和或差

$$ \sin (\alpha \pm \beta )=\sin \alpha \cos \beta \pm \cos \alpha \sin \beta , \cos (\alpha \pm \beta )=\cos \alpha \cos \beta \mp \sin \alpha \sin \beta , $$

$$ \tan (\alpha \pm \beta )=\frac{\tan \alpha \pm \tan \beta }{1\mp \tan \alpha \tan \beta }, \cot (\alpha \pm \beta )=\frac{\cot \alpha \cot \beta \mp 1}{\cot \beta \pm \cot \alpha }. $$

② 和差化积

$$ \sin \alpha +\sin \beta =2\sin \frac{\alpha +\beta }{2}\cos \frac{\alpha -\beta }{2}, \sin \alpha -\sin \beta =2\cos \frac{\alpha +\beta }{2}\sin \frac{\alpha -\beta }{2}, $$

$$ \cos \alpha +\cos \beta =2\cos \frac{\alpha +\beta }{2}\cos \frac{\alpha -\beta }{2}, \cos \alpha -\cos \beta =-2\sin \frac{\alpha +\beta }{2}\sin \frac{\alpha -\beta }{2}. $$

③ 积化和差

$$ \sin \alpha \sin \beta =-\frac{1}{2}[\cos (\alpha +\beta )-\cos (\alpha -\beta )], $$

$$ \cos \alpha \cos \beta =\frac{1}{2}[\cos (\alpha +\beta )+\cos (\alpha -\beta )], $$

$$ \sin \alpha \sin \beta =\frac{1}{2}[\sin (\alpha +\beta )+\sin (\alpha -\beta )]. $$

- 欧拉公式： $e^{iy}=(\cos y+isiny)$ ，其中 $i=\sqrt{-1}$ ， $y$ 是实数。

- 由此可推出 $\cos y=\frac{e^{iy}+e^{-iy}}{2}$ , $\sin y=\frac{e^{iy}-e^{-iy}}{2i}$ , 也称为欧拉公式.

- 如果复数 $z\ne 0$ ，它可表示为 $z=r(\cos \theta +isin\theta )=re^{i\theta }$ ，称为该复数的复指数形式，其中 $r=|z|$ ， $\theta $ 是 z 的辐角。

- 棣莫弗公式 $z^{n}=r^{n}e^{in\theta }=r^{n}(\cos n\theta +isinn\theta )$ .

（4）如果 $z=x+iy$ ，则 $e^{x}=e^{x}(\cos y+isiny)$ ，其中 $x,y$ 都是实数．此时 $|e^{x}|=e^{x}$ ，共轭复数 $\overline{e^{x}}=e^{\overline{x}}=e^{x}(\cos y-isiny)$

7. 双曲函数

双曲正弦 $shx=\frac{e^{x}-e^{-x}}{2}$ ,

双曲余弦 $chx=\frac{e^{x}+e^{-x}}{2}$ ,

双曲正切 $thx=\frac{shx}{chx}=\frac{e^{x}-e^{-x}}{e^{x}+e^{-x}}$

双曲余切 $cthx=\frac{chx}{shx}=\frac{e^{x}+e^{-x}}{e^{x}-e^{-x}}$ .

8. 反双曲函数

反双曲正弦 $arshx=\ln (x+\sqrt{x^{2}+1}),x\in (-\infty ,+\infty )$ ,

反双曲余弦 $archx=\ln (x+\sqrt{x^{2}-1}),x\in [1,+\infty )$ ,

反双曲正切 $arthx=\frac{1}{2}\ln \frac{1+x}{1-x},x\in (-1,1)$ ,

反双曲余切 $arcthx=\frac{1}{2}\ln \frac{x+1}{x-1},x\in (-\infty ,-1)\cup (1,+\infty )$ .

- 函数 $f(x)$ 在点 $x_{0}$ 处的左、右极限分别记为 $f(x_{0}^{-}),f(x_{0}^{+})$ ; 函数 $f(x)$ 在点 $x_{0}$ 处的左、右导数分别记为 $f_{-}(x_{0}),f_{+}(x_{0})$ .

参考文献

- 同济大学数学系. 高等数学(第5版). 北京：高等教育出版社. 2002

- 李心灿等. 大学生数学竞赛试题 研究生入学考试难题 解析选编. 北京：机械工业出版社. 2005

- 毛京中. 高等数学竞赛与提高. 北京：北京理工大学出版社. 2004

- 孙洪祥, 王晓红. 高等数学典型例题与方法选讲. 北京: 机械工业出版社

- 吉米多维奇. 数学分析习题集. 北京: 人民教育出版社. 1979

- 菲赫金哥尔茨. 微积分学教程. 北京：高等教育出版社. 2006

- 龚成通等. 大学数学应用题精讲. 上海：华东理工大学出版社. 2006

- 普特南大学生数学竞赛..http://www.unl.edu/amc/a-activities/a7-problems/putnamindex.shtml

- [苏] B. A. 萨多夫尼奇等. 大学奥林匹克数学竞赛试题解答集. 长沙: 湖南科学技术出版社. 1982

- 国际大学生数学竞赛. http://www.imc-math.org.uk/index
