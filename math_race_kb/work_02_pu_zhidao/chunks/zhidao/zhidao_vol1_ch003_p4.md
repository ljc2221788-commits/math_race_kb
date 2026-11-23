chars=9902 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 定积分与重积分 | part=4/4
$$F(t) = \int_{0}^{t}f^{2}(x)dx\int_{0}^{t}xf(x)dx - \int_{0}^{t}f(x)dx\int_{0}^{t}xf^{2}(x)dx,\quad 0 \leq t \leq 1.$$

则

$$\begin{aligned}
F'(t) & = f^{2}(t)\int_{0}^{t}xf(x)dx + tf(t)\int_{0}^{t}f^{2}(x)dx - f(t)\int_{0}^{t}xf^{2}(x)dx - tf^{2}(t)\int_{0}^{t}f(x)dx \\
 & = f(t)\int_{0}^{t}(x - t)\lbrack f(t) - f(x)\rbrack f(x)dx.
\end{aligned}$$

因 $f(x)$ 为区间 $\lbrack 0,1\rbrack$ 上的正值单调减函数，则对于区间 $\lbrack 0,1\rbrack$ 中的任何 $x,t$ 都有

$$(x - t)\lbrack f(t) - f(x)\rbrack f(x) \geq 0,\quad f(t) > 0,$$

从而 $F'(t) \geq 0$ ，故 $F(t)$ 在 $\lbrack 0,1\rbrack$ 上单调增加.又 $F(0) = 0$ ，故 $F(1) \geq F(0) = 0$ 所以结论成立.

例2.47 设 $D = \{(x,y)|0 \leq x \leq 2,0 \leq y \leq 2\}$ , (1) 计算 $B = \iint_{D}^{}|xy - 1|$ $dxdy$ ; (2) 设 $f(x,y)$ 在 $D$ 上连续, 且有 $\iint_{D}^{}f(x,y)dxdy = 0,\iint_{D}^{}xyf(x,y)dxdy = 1$ , 试证: 存在 $(\xi,\eta) \in D$ , 使得 $|f(\xi,\eta)| \geq \frac{1}{B}$ .

$$\begin{aligned}
B & = \iint_{D_{1}}^{}(1 - xy)dxdy + \iint_{D_{2}}^{}(xy - 1)dxdy \\
 & = \int_{0}^{\frac{1}{2}}dx\int_{0}^{2}(1 - xy)dy + \int_{\frac{1}{2}}^{2}dx\int_{0}^{\frac{1}{x}}(1 - xy)dy + \int_{\frac{1}{2}}^{2}dx\int_{\frac{1}{x}}^{2}(xy - 1)dy \\
 & = \frac{3}{2} + \ln 2.
\end{aligned}$$

(2) 由条件知 $\iint_{D}^{}(xy - 1)f(x,y)dxdy = 1$ ，从而由二重积分的性质知 $\iint_{D}^{}|xy - 1||f(x,y)|dxdy \geq 1.$

又由二重积分中值定理知，存在 $(\xi,\eta) \in D$ ，使得

$\iint_{D}^{}|xy - 1||f(x,y)|dxdy = |f(\xi,\eta)|\iint_{D}^{}|xy - 1|dxdy = |f(\xi,\eta)|B.$ 故存在 $(\xi,\eta) \in D$ ，使得 $|f(\xi,\eta)| \geq \frac{1}{B}$

例2.48 计算 $\iint_{D}^{}\frac{(x + y)\ln\left( 1 + \frac{y}{x} \right)}{\sqrt{1 - x - y}}dxdy$ ，其中 $D:x + y \leq 1,x \geq 0,y \geq 0$ .

解 方法1 令 $u = x + y,v = \frac{y}{x}$ , 则 $x = \frac{u}{1 + v},y = \frac{uv}{1 + v},D':0 \leq u \leq 1$ , $v \geq 0$ , 且

$$J = \frac{\partial(x,y)}{\partial(u,v)} = \left| \begin{matrix}
x_{u}' & x_{v}' \\
y_{u}' & y_{v}'
\end{matrix} \right| = \left| \begin{matrix}
\frac{1}{1 + v} & - \frac{u}{(1 + v)^{2}} \\
\frac{v}{1 + v} & \frac{u}{(1 + v)^{2}}
\end{matrix} \right| = \frac{u}{(1 + v)^{2}}.$$

于是，有

$$\begin{aligned}
\iint_{D}^{}\frac{(x + y)\ln\left( 1 + \frac{y}{x} \right)}{\sqrt{1 - x - y}}dxdy & = \int_{0}^{1}du\int_{0}^{+ \infty}\frac{u\ln(1 + v)}{\sqrt{1 - u}}\frac{u}{(1 + v)^{2}}dv \\
 & = \int_{0}^{1}\frac{u^{2}}{\sqrt{1 - u}}du\int_{0}^{+ \infty}\frac{\ln(1 + v)}{(1 + v)^{2}}dv = \frac{16}{15} \cdot 1 = \frac{16}{15}.
\end{aligned}$$

其中

\$\$ \\int\_ {0} \^ {1} \\frac {u \^ {2}}{\\sqrt {1 - u}} \\mathrm{d} u \\xlongequal {t = \\sqrt {1 - u}} \\int\_ {0} \^ {1} 2 (1 - t) \^ {2} \\mathrm{d} t = \\frac {1 6}{1 5}, \$\$

$$\begin{aligned}
 & \int_{0}^{+ \infty}\frac{\ln(1 + v)}{(1 + v)^{2}}dv = - \int_{0}^{+ \infty}\ln(1 + v)d\frac{1}{1 + v} \\
 & \quad\quad = - \left. \ \frac{\ln(1 + v)}{1 + v} \right|_{0}^{+ \infty} + \int_{0}^{+ \infty}\frac{1}{(1 + v)^{2}}dv = 1.
\end{aligned}$$

方法2 令 $u = x + y,v = x$ ，则

$$x = v,y = u - v,D':0 \leq u \leq 1,0 \leq v \leq u,J = \frac{\partial(x,y)}{\partial(u,v)} = \left| \begin{matrix}
0 & - 1 \\
1 & - 1
\end{matrix} \right| = - 1.$$

于是，有

$$\iint_{D}^{}\frac{(x + y)\ln\left( 1 + \frac{y}{x} \right)}{\sqrt{1 - x - y}}dxdy = \int_{0}^{1}du\int_{0}^{u}\frac{u}{\sqrt{1 - u}}\ln\frac{u}{v}dv = \int_{0}^{1}\frac{u^{2}}{\sqrt{1 - u}}du = \frac{16}{15}.$$

例2.49 设函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，证明： $\int_{0}^{1}e^{f(x)}dx\int_{0}^{y}e^{- f(y)}dy \geq 1.$

证 方法 1 将二次积分化为累次积分: $I = \int_{0}^{1}e^{f(x)}dx\int_{0}^{y}e^{- f(y)}dy = \iint_{D}^{}e^{f(x) - f(y)}dxdy$ . 由对称性, 知 $I = \iint_{D}^{}e^{f(y) - f(x)}dxdy = \frac{1}{2}\iint_{D}^{}\left( \frac{e^{f(y)}}{e^{f(x)}} + \frac{e^{f(x)}}{e^{f(y)}} \right)dxdy \geq$

1.（最后一步用到均值不等式）

方法2 由泰勒公式知， $\forall x \in \mathbb{R}$ ，恒有

$e^{x} = 1 + x + \frac{e^{\xi}}{2!}x^{2} \geq 1 + x,\quad$ 其中 $\xi$ 介于0和x之间，

所以，有

$$e^{f(x) - f(y)} \geq 1 - f(x) - f(y).$$

从而

$$\begin{aligned}
 & \int_{0}^{1}e^{f(x)}dx\int_{0}^{1}e^{- f(y)}dy \geq \int_{0}^{1}dx\int_{0}^{1}(1 - f(x) - f(y))dy \\
 & \quad\quad = 1 - \int_{0}^{1}dx\int_{0}^{1}f(x)dy - \int_{0}^{1}dx\int_{0}^{1}f(y)dy = 1.
\end{aligned}$$

注 练习：试证明 $\iint_{D}^{}\frac{\ln(2 + x^{2})}{\ln(2 + y^{2})}dxdy \geq 1,D:0 \leq x \leq 1,0 \leq y \leq 1.$

例2.50 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，且 $0 \leq f(x) < 1$ ，试证：

$$\int_{0}^{1}\frac{f(x)}{1 - f(x)}dx \geq \frac{\int_{0}^{1}f(x)dx}{1 - \int_{0}^{1}f(x)dx}.$$

证 因 $0 \leq f(x) < 1$ ，且 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，则 $0 \leq \int_{0}^{1}f(x)dx < 1$ 。原不等式等价于

$$\int_{0}^{1}f(x) \bullet \left\lbrack \frac{1}{1 - f(x)} - 1 \right\rbrack dx - \int_{0}^{1}\frac{f(x)}{1 - f(x)}dx\int_{0}^{1}f(x)dx \geq 0,$$

等价于

$$\int_{0}^{1}\frac{f^{2}(x)}{1 - f(x)}dxdy - \int_{0}^{1}\frac{f(x)f(y)}{1 - f(x)}dxdy \geq 0,$$

即证

$$I = \int_{0}^{1}\frac{f(x)}{1 - f(x)}\lbrack f(x) - f(y)\rbrack dxdy \geq 0.$$

事实上，由二重积分的对称性，得

$$\begin{aligned}
I & = \frac{1}{2}\int_{0}^{1}\lbrack f(x) - f(y)\rbrack\left\lbrack \frac{f(x)}{1 - f(x)} - \frac{f(y)}{1 - f(y)} \right\rbrack dxdy \\
 & = \frac{1}{2}\int_{0}^{1}\frac{\lbrack f(x) - f(y)\rbrack^{2}}{\lbrack 1 - f(x)\rbrack\lbrack 1 - f(y)\rbrack}dxdy \geq 0.
\end{aligned}$$

原不等式得证.

例2.51 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，且 $1 \leq f(x) \leq 2$ ，证明：

$$\int_{0}^{1}f(x)dx\int_{0}^{1}\frac{1}{f(x)}dx \leq \frac{9}{8}.$$

证 因为

$$\int_{0}^{1}\frac{\lbrack f(x) - 1\rbrack\lbrack f(x) - 2\rbrack}{f(x)}dx \leq 0,$$

即

$$\int_{0}^{1}f(x)dx + 2\int_{0}^{1}\frac{1}{f(x)}dx \leq 3,$$

由均值不等式, 得

$$2\sqrt{2\int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{1}{f(x)}dx} \leq 3,$$

从而

$$\int_{0}^{1}f(x)dx\int_{0}^{1}\frac{1}{f(x)}dx \leq \frac{9}{8}.$$

注 此结论可推广为康托罗维奇(Kantorovich)不等式：设 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的一个正值连续函数，记 $m = \min_{x \in \lbrack a,b\rbrack}f(x),M = \max_{x \in \lbrack a,b\rbrack}f(x)$ ，那么有

$$\int_{a}^{b}f(x)dx\int_{a}^{b}\frac{1}{f(x)}dx \leq \frac{(M + m)^{2}}{4Mm}(b - a)^{2}.$$

例2.52 设 $u(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，且 $u(x) = 1 + \lambda\int_{x}^{1}u(y)u(y - x)dy$ 证明 $\lambda \leq \frac{1}{2}$ .

证 记 $a = \int_{0}^{1}u(x)dx$ ，则

$$\begin{aligned}
 & a = 1 + \lambda\int_{0}^{1}dx\int_{x}^{1}u(y)u(y - x)dy = 1 + \lambda\int_{0}^{1}dy\int_{0}^{y}u(y)u(y - x)dx \\
 & \quad = 1 + \lambda\int_{0}^{1}u(y)dy\int_{0}^{y}u(y - x)dx\frac{\text{令}t = y - x}{\text{令}}1 - \lambda\int_{0}^{1}u(y)dy\int_{y}^{0}u(t)dt \\
 & \quad = 1 + \lambda\int_{0}^{1}u(y)dy\int_{0}^{y}u(t)dt = 1 + \lambda\int_{0}^{1}u(y)\left\lbrack \int_{0}^{y}u(t)dt \right\rbrack dy \\
 & \quad = 1 + \frac{1}{2}\lambda\lbrack\int_{0}^{y}u(t)dt\rbrack^{2}|_{0}^{1} = 1 + \frac{1}{2}\lambda a^{2},
\end{aligned}$$

因此，方程 $\frac{1}{2}\lambda x^{2} - x + 1 = 0$ 有实根 $a$ ，从而 $\Delta = 1 - 2\lambda \geq 0$ ，故 $\lambda \leq \frac{1}{2}$

注 在计算积分 $\int_{0}^{1}u(y)dy\int_{0}^{y}u(y - x)dx$ 时，可采用以下方法：

$$\begin{aligned}
 & \int_{0}^{1}u(y)dy\int_{0}^{y}u(t)dt = \iint_{D_{1}}^{}u(t)u(y)dtdy \\
 & \quad\quad = \int_{0}^{1}u(t)dt\int_{0}^{x}u(y)dy = \iint_{D_{2}}^{}u(t)u(y)dtdy \\
 & \quad\quad = \frac{1}{2}\left\lbrack \iint_{D_{1}}^{}u(t)u(y)dtdy + \iint_{D_{2}}^{}u(t)u(y)dtdy \right\rbrack. \\
 & \quad\quad = \frac{1}{2}\iint_{D:0 \leq x,y \leq 1}^{}u(t)u(y)dtdy = \frac{1}{2}\left\lbrack \int_{0}^{y}u(t)dt \right\rbrack^{2} = \frac{a^{2}}{2}.
\end{aligned}$$

例2.53 求由方程 $\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \right)^{2} + \frac{z^{4}}{c^{4}} = z$ 所确定的曲面 $\Sigma$ 所围空间立体 $\Omega$ 的体积，其中 $a,b,c$ 为正常数.

解 方法1 用截面法. 任取平面 $z = z(0 \leq z \leq 1)$ 截立体 $\Omega$ 得截面

$$D_{z}:\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \leq \sqrt{z - \frac{z^{4}}{c^{4}}},$$

于是

\$\$ \\begin{array}{l} V = \\int\_ {0} \^ {1} \\mathrm{d} z \\iint\_ {D \_ {z}} \\mathrm{d} \\sigma = \\pi a b \\int\_ {0} \^ {c} \\sqrt {z - \\frac {z \^ {4}}{c \^ {4}}} \\mathrm{d} z \\xlongequal {t = z \^ {\\frac {1}{2}}} \\frac {2 \\pi}{3} a b \\int\_ {0} \^ {c} \\sqrt {1 - \\frac {t \^ {2}}{c \^ {4}}} \\mathrm{d} t \\\\ = \\frac {2 \\pi}{3} a b \\cdot \\frac {\\pi}{4} c \^ {2} = \\frac {\\pi\^ {2}}{6} a b c \^ {2}. \\end{array} \$\$

方法2 作广义球坐标变换： $x = ar\sin\varphi\cos\theta,y = br\sin\varphi\sin\theta,z = cr\cos\varphi$ ，则

$$\Omega:0 \leq \theta \leq 2\pi,\quad 0 \leq \varphi \leq \pi,\quad 0 \leq r \leq \left( \frac{c\cos\varphi}{\sin^{4}\varphi + \cos^{4}\varphi} \right)^{\frac{1}{3}}.$$

于是

\$\$ \\begin{array}{l} V = \\iiint\_ {\\Omega} \\mathrm{d} V = \\int\_ {0} \^ {2 \\pi} \\mathrm{d} \\theta \\int\_ {0} \^ {\\frac {\\pi}{2}} \\mathrm{d} \\varphi \\int\_ {0} \^ {\\left(\\frac {c \\cos \\varphi}{\\sin\^ {4} \\varphi + \\cos\^ {4} \\varphi}\\right) \^ {\\frac {1}{3}}} a b c r \^ {2} \\sin \\varphi \\mathrm{d} r = \\frac {2 \\pi}{3} a b c \^ {2} \\int\_ {0} \^ {\\frac {\\pi}{2}} \\frac {\\sin \\varphi \\cos \\varphi}{\\sin\^ {4} \\varphi + \\cos\^ {4} \\varphi} \\mathrm{d} \\varphi \\\\ \\xlongequal {t = \\sin\^ {2} \\varphi} \\frac {\\pi}{3} a b c \^ {2} \\int\_ {0} \^ {1} \\frac {1}{t \^ {2} + (1 - t) \^ {2}} \\mathrm{d} t \\xlongequal {u = \\frac {1}{t}} \\frac {\\pi}{3} a b c \^ {2} \\int\_ {1} \^ {+ \\infty} \\frac {1}{1 + (u - 1) \^ {2}} \\mathrm{d} u \\\\ \\xlongequal {v = u - 1} \\frac {\\pi}{3} a b c \^ {2} \\int\_ {0} \^ {+ \\infty} \\frac {1}{1 + v \^ {2}} \\mathrm{d} v = \\frac {\\pi\^ {2}}{6} a b c \^ {2}. \\end{array} \$\$

注 推广：由方程 $\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \right)^{n} + \frac{z^{2n}}{c^{2n}} = \left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \right)^{n}z$ 所确定的曲面 $\Sigma$ 所围空间立体 $\Omega$ 的体积，其中 $a,b,c$ 为正常数.

类似地，利用广义球坐标变换并化简得

$$V = \frac{\pi}{3}abc^{2}\int_{0}^{+ \infty}\frac{1}{1 + v^{n}}dv.$$

其中，

\$\$ \\begin{array}{r l} \\int\_ {0} \^ {+ \\infty} \\frac {1}{1 + v \^ {n}} \\mathrm{d} v & = \\frac {1}{n} \\int\_ {0} \^ {+ \\infty} \\frac {t \^ {\\frac {1}{n} - 1}}{1 + t} \\mathrm{d} t \\xlongequal {u = \\frac {1}{1 + t}} \\frac {1}{n} \\int\_ {0} \^ {1} u \^ {\\frac {1}{n}} (1 - u) \^ {\\frac {1}{n}} \\mathrm{d} t \\\\ & = \\frac {1}{n} \\Gamma \\left(\\frac {1}{n}\\right) \\Gamma \\left(1 - \\frac {1}{n}\\right) = \\frac {\\pi}{\\sin \\frac {\\pi}{n}}. \\end{array} \$\$