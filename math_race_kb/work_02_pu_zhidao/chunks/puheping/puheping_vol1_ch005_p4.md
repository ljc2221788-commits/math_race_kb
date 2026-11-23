chars=11500 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第4章 多元函数微分学 | part=4/7
$$\frac{\partial z}{\partial y} = z\left( 1 + 2y \cdot \frac{\partial w}{\partial u} - \frac{1}{y^{2}} \cdot \frac{\partial w}{\partial v} \right).$$

将 $\frac{\partial z}{\partial x},\ \frac{\partial z}{\partial y}$ 代入所给方程，化简得

$$z\left( \frac{x}{y^{2}} - \frac{y}{x^{2}} \right) \cdot \frac{\partial w}{\partial v} = 0$$

由题设知， $z\left( \frac{x}{y^{2}} - \frac{y}{x^{2}} \right) = \frac{z(x^{3} - y^{3})}{x^{2}y^{2}} \neq 0$ ，故原方程可化为 $\frac{\widehat{\sigma}w}{\widehat{\sigma}\nu} = 0$

方法2 在等式 $z = \mathbf{e}^{w + x + y}$ $w = w(u,\nu)$ $u = x^{2} + y^{2}$ ， $\nu = \frac{1}{x} + \frac{1}{y}$ 两边取微分得

$$\left\{ \begin{matrix}
dz = e^{w + x + y}(dw + dx + dy) \\
dw = \frac{\partial w}{\partial u}du + \frac{\partial w}{\partial v}dv \\
du = 2xdx + 2ydy \\
dv = - \frac{1}{x^{2}}dx - \frac{1}{y^{2}}dy
\end{matrix} \right.\ $$

将后三式代入第一式化简得

$$dz = e^{w + x + y}\left\lbrack \left( 1 + 2x\frac{\partial w}{\partial u} - \frac{1}{x^{2}}\frac{\partial w}{\partial v} \right)dx + \left( 1 + 2y\frac{\partial w}{\partial u} - \frac{1}{y^{2}}\frac{\partial w}{\partial v} \right)dy \right\rbrack,$$

由此可求得 $\frac{\partial z}{\partial x}$ 与 $\frac{\partial z}{\partial y}$ ，以下同方法1.

评注 由于微分运算是将各变量地位平等对待，所以对函数结构较复杂（方程组所确定的隐函数）的求导问题，采用微分运算会更为简洁. 读者可考虑对例15用微分运算的方法.

例 17 设函数 $z = f(x,y)$ 具有二阶连续偏导数， $\frac{\partial f}{\partial y} \neq 0,$ ,C，证明：对任意常数 $f(x,y) = C$ 为一直线的充分必要条件是 $f_{xx}(f_{y})^{2} - 2f_{x}f_{y}f_{xy} + f_{yy}(f_{x})^{2} = 0$

分析 由于 $\frac{\partial f}{\partial y} \neq 0$ ，则由方程 $f(x,y) = C$ 可确定隐函数 $y = y(x)$ . 关键在于由题中的条件得到$\frac{d^{2}y}{dx^{2}} = 0$ ，从而 $f(x,y) = C$ 就是一个线性方程.

## 证明 必要性显然.

因为当 $f(x,y) = C$ ,为直线时 $\frac{\partial f}{\partial x},\frac{\partial f}{\partial y}$ ,均为常数 故 $f_{xx} = f_{yy} = f_{xy} = 0$ ，从而等式成立.

充分性：

因为 $f_{y} \neq 0,$ , 方程 f ( , ) x y C= 两边对 x 求导得 $f_{x} + f_{y}\frac{dy}{dx} = 0.$ , 两边再对 求导得x

$$f_{xx} + f_{xy}\frac{dy}{dx} + \left( f_{yx} + f_{yy}\frac{dy}{dx} \right)\frac{dy}{dx} + f_{y}\frac{d^{2}y}{dx^{2}} = 0$$

代入 $\frac{d\mathbf{y}}{d\mathbf{x}} = - \frac{f_{\mathbf{x}}}{f_{\mathbf{y}}}$ ，即有

$$\begin{matrix}
f_{xx} - \frac{2f_{x}f_{xy}}{f_{y}} + \frac{f_{yy}\left( f_{x} \right)^{2}}{\left( f_{y} \right)^{2}} + f_{y}\frac{d^{2}y}{dx^{2}} = 0, \\
\frac{d^{2}y}{dx^{2}} = - \frac{f_{xx}\left( f_{y} \right)^{2} - 2f_{x}f_{y}f_{xy} + f_{yy}\left( f_{x} \right)^{2}}{\left( f_{y} \right)^{3}}
\end{matrix}$$

由题设条件可得 $\frac{d^{2}y}{dx^{2}} = 0$ ，所以 $y = y(x)$ ,为线性函数 故方程 为一直线.f x y C( , )=

例18 已知函数 $z = f(x,y)$ 有连续的二阶偏导数，且 $f_{x}(x,y) \neq 0,\frac{{\widehat{o}}^{2}z}{\widehat{o}x^{2}}\frac{{\widehat{o}}^{2}z}{\widehat{o}y^{2}} - (\frac{{\widehat{o}}^{2}z}{\widehat{o}x\widehat{o}y})^{2} = 0$ ，又设$x = x(y,z)$ 是由 $z = f(x,y)$ 所确定的函数，求证： $\frac{\partial^{2}x}{\partial y^{2}}\frac{\partial^{2}x}{\partial z^{2}} - \left( \frac{\partial^{2}x}{\partial y\partial z} \right)^{2} = 0$

分析 将 $z = f(x,y)$ 视为隐函数方程（x为y, z的函数），由此计算 $\frac{\partial x}{\partial y}$ 与 $\frac{\widehat{\alpha}x}{\widehat{\alpha}z}$ ，再计算 $\frac{\partial^{2}x}{\partial y^{2}},\frac{\partial^{2}x}{\partial z^{2}}$ 与$\frac{{\widehat{\sigma}}^{2}x}{\widehat{\sigma}y\widehat{\sigma}z}$ ，最后利用已知方程即可得证.

证明 记 $F(x,y,z) = f(x,y) - z$ ，则 $F_{x} = f_{x},F_{y} = f_{y},F_{z} = - 1$ ，由隐函数的偏导公式得

$$\frac{\partial x}{\partial y} = - \frac{F_{y}}{F_{x}} = - \frac{f_{y}}{f_{x}},\quad\frac{\partial x}{\partial z} = - \frac{F_{z}}{F_{x}} = \frac{1}{f_{x}}$$

对上式再求偏导数得

$$\begin{aligned}
\frac{\partial^{2}x}{\partial y^{2}} & = \frac{\left( f_{yx}\frac{\partial x}{\partial y} + f_{yy} \right)f_{x} - \left( f_{xx}\frac{\partial x}{\partial y} + f_{xy} \right)f_{y}}{\left( f_{x} \right)^{2}} \\
 & = - \frac{2f_{yx}f_{x}f_{y} - f_{xx}\left( f_{y} \right)^{2} - f_{yy}\left( f_{x} \right)^{2}}{\left( f_{x} \right)^{3}},
\end{aligned}$$

$$\frac{\partial^{2}x}{\partial z^{2}} = - \frac{f_{xx}\frac{\partial x}{\partial z}}{\left( f_{x} \right)^{2}} = - \frac{f_{xx}}{\left( f_{x} \right)^{3}},$$

$$\frac{\partial^{2}x}{\partial y\partial z} = \frac{\partial^{2}x}{\partial z\partial y} = - \frac{f_{xx}\frac{\partial x}{\partial y} + f_{xy}}{\left( f_{x} \right)^{2}} = \frac{f_{xx}f_{y} - f_{xy}f_{x}}{\left( f_{x} \right)^{3}}$$

由已知条件 $\frac{\partial^{2}z}{\partial x^{2}}\frac{\partial^{2}z}{\partial y^{2}} - \left( \frac{\partial^{2}z}{\partial x\partial y} \right)^{2} = 0$ ，故

$$\begin{aligned}
\frac{\partial^{2}x}{\partial y^{2}}\frac{\partial^{2}x}{\partial z^{2}} - \left( \frac{\partial^{2}x}{\partial y\partial z} \right)^{2} & = \frac{2f_{yx}f_{x}f_{y} - f_{xx}(f_{y})^{2} - f_{yy}(f_{x})^{2}}{(f_{x})^{3}} \cdot \frac{f_{xx}}{(f_{x})^{3}} - \frac{(f_{xx}f_{y} - f_{xy}f_{x})^{2}}{(f_{x})^{6}} \\
 & = - \frac{(f_{x})^{2}f_{xx}f_{yy} - (f_{xy})^{2}(f_{x})^{2}}{(f_{x})^{6}} = 0
\end{aligned}$$

例 19 设 $u = f(z)$ ，而 z 是由方程 $z = x + y\varphi(z)$ 确定. $\varphi,f$ 都是任意次可微的函数，则$\frac{{\widehat{\sigma}}^{n}u}{\widehat{\sigma}y^{n}} = \frac{{\widehat{\sigma}}^{n - 1}}{\widehat{\sigma}x^{n - 1}}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\widehat{\sigma}u}{\widehat{\sigma}x} \right\}$

分析 n阶偏导数问题，可用归纳法证明.

证明 $z = x + y\varphi(z)$ 的两边分别对 $x,y$ 求偏导数后，解得

$$\frac{\partial z}{\partial x} = \frac{1}{1 - y\varphi'(z)},\quad\frac{\partial z}{\partial y} = \frac{\varphi(z)}{1 - y\varphi'(z)} = \varphi(z)\frac{\partial z}{\partial x}$$

于是

$$\frac{\partial u}{\partial x} = f'(z)\frac{\partial z}{\partial x},\frac{\partial u}{\partial y} = f'(z)\frac{\partial z}{\partial y} = f'(z)\varphi(z)\frac{\partial z}{\partial x} = \varphi(z)\frac{\partial u}{\partial x}$$

由此知，当 $n = 1$ 时，等式成立.

设 $\frac{{\widehat{\sigma}}^{n}u}{\widehat{\sigma}y^{n}} = \frac{{\widehat{\sigma}}^{n - 1}}{\widehat{\sigma}x^{n - 1}}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\widehat{\sigma}u}{\widehat{\sigma}x} \right\}$ ，对y 求偏导得

$$\begin{aligned}
\frac{\partial^{n + 1}u}{\partial y^{n + 1}} & = \frac{\partial}{\partial y}\frac{\partial^{n - 1}}{\partial x^{n - 1}}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial u}{\partial x} \right\} = \frac{\partial^{n - 1}}{\partial x^{n - 1}}\frac{\partial}{\partial y}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial u}{\partial x} \right\} \\
 & = \frac{\partial^{n - 1}}{\partial x^{n - 1}}\left\{ n\left\lbrack \varphi(z) \right\rbrack^{n - 1}\varphi'(z)\frac{\partial z}{\partial y}\frac{\partial u}{\partial x} + \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial^{2}u}{\partial x\partial y} \right\} \\
 & = \frac{\partial^{n - 1}}{\partial x^{n - 1}}\frac{\partial}{\partial x}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial u}{\partial y} \right\} = \frac{\partial^{n}}{\partial x^{n}}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n}\frac{\partial u}{\partial y} \right\} = \frac{\partial^{n}}{\partial x^{n}}\left\{ \left\lbrack \varphi(z) \right\rbrack^{n + 1}\frac{\partial u}{\partial x} \right\}
\end{aligned}$$

由归纳法知对任意n等式成立.

例20 设二元函数 $f(u,\nu)$ 具有连续的偏导数，且对任意实数t满足 $f(tu,t\nu) = t^{2}f(u,\nu)\ ,\ f(1,2) = 0$ 和 $f_{u}(1,2) = 3$ ，求极限 $\lim_{x \rightarrow 0}\frac{1}{x}\int_{0}^{x}\lbrack 1 + f(t - \sin t + 1,\sqrt{1 + t^{3}} + 1)\rbrack^{\frac{1}{\ln(1 + t^{3})}}dt.$

分析 这是一元函数的极限问题. 极限为 $\frac{0}{0}$ 型，可考虑用洛必达法则与等价无穷小代替等方法计算. 求导时要注意利用具有多个中间变量的全导数公式

解 极限为 $\frac{0}{0}$ 型，由洛必达法则

$$\begin{matrix}
\lim_{x \rightarrow 0}\frac{1}{x}\int_{0}^{x}\lbrack 1 + f(t - \sin t + 1,\sqrt{1 + t^{3}} + 1)\rbrack^{\frac{1}{\ln(1 + t^{3})}}dt \\
 = \lim_{x \rightarrow 0}\lbrack 1 + f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\rbrack^{\frac{1}{\ln(1 + x^{3})}} = e^{\lim_{x \rightarrow 0}\frac{\ln\lbrack 1 + f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\rbrack}{\ln(1 + x^{3})}},
\end{matrix}$$

由于 $f(1,2) = 0$ ，且 $f$ 具有连续的偏导数，所以

$$\begin{matrix}
\lim_{x \rightarrow 0}\frac{\ln\lbrack 1 + f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\rbrack}{\ln(1 + x^{3})} = \lim_{x \rightarrow 0}\frac{f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)}{x^{3}} \\
 = \frac{1}{3}\lim_{x \rightarrow 0}\frac{\frac{d}{dx}f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)}{x^{2}} \\
 = \frac{1}{3}\lim_{x \rightarrow 0}\frac{f_{u}(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)(1 - \cos x) + f_{v}(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\frac{3x^{2}}{2\sqrt{1 + x^{3}}}}{x^{2}} \\
 = \frac{1}{3}\left\lbrack \lim_{x \rightarrow 0}f_{u}(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\frac{1 - \cos x}{x^{2}} + \lim_{x \rightarrow 0}f_{v}(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\frac{3}{2\sqrt{1 + x^{3}}} \right\rbrack \\
 = \frac{1}{3}\left\lbrack f_{u}(1,2) \times \frac{1}{2} + f_{v}(1,2) \times \frac{3}{2} \right\rbrack
\end{matrix}$$

为计算 $f_{\nu}(1,2)$ ，在等式 $f(tu,t\nu) = t^{2}f(u,\nu)$ 的两边对t求导得

$$f_{1}(tu,tv)u + f_{2}(tu,tv)v = 2tf(u,v)$$

令 $t = 1,u = 1,\nu = 2$ 得

$$f_{1}(1,2) \cdot 1 + f_{2}(1,2) \cdot 2 = 2f(1,2)$$

即

$$f_{v}(1,2) = f_{2}(1,2) = f(1,2) - \frac{1}{2}f_{1}(1,2) = 0 - \frac{1}{2} \times 3 = - \frac{3}{2}$$

代 \$\\lambda \\textcircled { 2 } \\textcircled { \\tt I R }\$ 可得

$$\lim_{x \rightarrow 0}\frac{\ln\lbrack 1 + f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)\rbrack}{\ln(1 + x^{3})} = \frac{1}{3}\left\lbrack 3 \times \frac{1}{2} + \left( - \frac{3}{2} \right) \times \frac{3}{2} \right\rbrack = - \frac{1}{4}$$

将③式代入①式得

$$\lim_{x \rightarrow 0}\frac{1}{x}\int_{0}^{x}\lbrack 1 + f(t - \sin t + 1,\sqrt{1 + t^{3}} + 1)\rbrack^{\frac{1}{\ln\left( 1 + t^{3} \right)}}dt = e^{- \frac{1}{4}}.$$

评注 极限 $\lim_{x \rightarrow 0}\frac{f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)}{x^{3}}$ 也可利用泰勒公式作计算.

由 $f$ 在点(1,2)的一阶泰勒公式有

$$\begin{aligned}
f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1) & = f(1,2) + f_{u}(1,2)(x - \sin x) + f_{v}(1,2)(\sqrt{1 + x^{3}} - 1) + o(\rho) \\
 & = 3(x - \sin x) - \frac{3}{2}(\sqrt{1 + x^{3}} - 1) + o(\rho)
\end{aligned}$$

其中 $\rho = \sqrt{(x - \sin x)^{2} + (\sqrt{1 + x^{3}} - 1)^{2}} \sim \sqrt{\frac{5}{18}}x^{3}$

所以

$$\lim_{x \rightarrow 0}\frac{f(x - \sin x + 1,\sqrt{1 + x^{3}} + 1)}{x^{3}} = = \lim_{x \rightarrow 0}\frac{3(x - \sin x) - \frac{3}{2}(\sqrt{1 + x^{3}} - 1)}{x^{3}} = 3 \cdot \frac{1}{6} - \frac{3}{2} \cdot \frac{1}{2} = - \frac{1}{4}.$$

## 习题 4.2

1.  设 $S = \mathbf{R}^{2}\backslash\left\{ (x,y)|x = 0,y \geq 0 \right\}$ $D = \left\{ (x,y)|x > 0,y > 0 \right\}$ $f(x,y) = \left\{ \begin{matrix}
    y^{2},(x,y) \in D \\
    0,(x,y) \in S\backslash D
    \end{matrix} \right.\$ . 试求$f_{x}(x,y),f_{y}(x,y)$ ；并说明f x y( , )是否与x无关.

2.  证明： $f(x,y) = \sqrt{|xy|}$ 在点(0,0)连续， $f_{x}(0,0),f_{y}(0,0)$ 存在，但在点(0,0)不可微.

3.  设函数 $f(x,y) = |x - y|g(x,y)$ ，其中g( , )x y 在点(0,0) 的某邻域内连续，试问：

（1） g(0,0) 为何值时，偏导数 $f_{x}(0,0),f_{y}(0,0)$ 存在？

（2）g(0,0) 为何值时， $f(x,y)$ 在点(0,0) 处可微？

4.  设 $P(x,y,z)$ 为曲面S上一点，n为S在点P处的法向量，点 $A(a,b,c)$ 为空间中一定点（不在S上）. 试证函数 $r = \sqrt{(x - a)^{2} + (y - b)^{2} + (z - c)^{2}}$ 在点P处沿n方向的方向导数等于n 与 $\overrightarrow{PA}$ 夹角余弦的相反数，即 $\frac{\partial r}{\partial\mathbf{n}} = - \cos(\overrightarrow{n},\overrightarrow{PA})$

5.  设 $f(x,y)$ 在 $\mathbf{R}^{2}$ 上可微， $\overrightarrow{l_{1}}\ ,\ \overrightarrow{l_{2}}$ 是两个给定的方向，它们之间的夹角为 $\varphi(0 < \varphi < \pi)$ . 试证：$\left( \frac{\partial f}{\partial x} \right)^{2} + \left( \frac{\partial f}{\partial y} \right)^{2} \leq \frac{2}{\sin^{2}\varphi}\left\lbrack \left( \frac{\partial f}{\partial l_{1}} \right)^{2} + \left( \frac{\partial f}{\partial l_{2}} \right)^{2} \right\rbrack$

6.  设 $\bigtriangleup ABC$ 的外接圆半径为一定值，且 $\angle A,\angle B,\angle C$ 所对的边长分别为 $^{a,b,c}$ ，试证

$$\frac{da}{\cos A} + \frac{db}{\cos B} + \frac{dc}{\cos C} = 0.$$

7.  设 $f(x,y)$ 可微， $\mathbf{l}_{1}$ 与 $\mathbf{l}_{2}$ 是 $\mathbf{R}^{2}$ 上一组线性无关的向量，试证：若 $\frac{\partial f(x,y)}{\partial I_{i}} \equiv 0(i = 1,2)$ ，则$f(x,y) \equiv$ .常数