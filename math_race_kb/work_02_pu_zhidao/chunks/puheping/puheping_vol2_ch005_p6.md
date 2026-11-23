chars=11049 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=6/14
$f(c + y) - f'(c + y)y + f(c + y)y^{3} > 0$ ，即有 $\frac{1 + y^{3}}{y}f(c + y) > f'(c + y)$

取 y=1 得 $2f(c + 1) > f'(c + 1)$ ，c 的任意性的，即得证.

方法 2 令 $c \geq 0$ 是 $f(x)$ 对所有 x 的最大下界. 由于 $f'(x) > 0$ ，则 $f(x)$ 在 $x \rightarrow - \infty$ 时单调下降趋于 c. 同样的理由， $f'(x)$ 在 $x \rightarrow - \infty$ 时，下降趋于它的渐近值. 因为 $f(x)$ 是正的，所以 $f'(x)$ 的这个水平渐近值必定是 y = 0. 同样，在 $x \rightarrow - \infty$ 时， $f''(x)$ 的水平渐近值是 y = 0.

已知对一切 $x$ ， $f'''(x) \leq f(x)$ ， $f'(x)$ 和 $f''(x)$ 是正的，因此有

$$f^{''}(x)f^{'''}(x) \leq f(x)f^{''}(x) < f(x)f^{''}(x) + \left( f'(x) \right)^{2}$$

将它从 $a$ 到 $x$ 积分，得到 $\frac{1}{2}\left\lbrack (f''(x))^{2} - (f''(a))^{2} \right\rbrack \leq f(x)f'(x) - f(a)f'(a),a < x$

令 $a \rightarrow - \infty$ ，就有 $\lbrack f''(x)\rbrack^{2} \leq 2f(x)f'(x)$ 对一切 $x$ 成立。接着，利用 $f'''(x) \leq f(x)$ ，得到

$$(f^{''}(x))^{2}f^{'''}(x) \leq 2(f(x))^{2}f'(x)$$

将它从 $a$ 到 $x$ 积分，再次令 $a \rightarrow - \infty$ ，得到

$$\frac{1}{3}\left( f^{''}(x) \right)^{3} \leq \frac{2}{3}\left( \left( f(x) \right)^{3} - c^{3} \right) \leq \frac{2}{3}(f(x))^{3}$$

即 $f''(x) \leq \sqrt[3]{2}f(x)$ 对一切 $x$ 对立，于是 $f'(x)f''(x) \leq \sqrt[3]{2}f(x)f'(x)$ .

再次使用积分并取极限这一技巧，即可证明 $(f'(x))^{2} \leq \sqrt[3]{2}(f(x))^{2}$ 对一切 $x$ 成立. 取平方根得到最后结果： $f'(x) \leq \sqrt[6]{2}f(x) < 2f(x)$ .

## 22. 证明 先证 $f(x)$ 的根有上界.

令 $\alpha$ 是当 $x \geq \alpha$ 时使 $x^{3} + ax > 0$ 的一个数．接下来证明，除了零解以外，微分方程 $y'' - (x^{3} + ax)y = 0$ ① 的解在 $\lbrack\alpha, + \infty)$ 内的根不多于一个.

用反证法. 设 $g(x)$ 是①式的非零解，且对于 $\alpha \leq x_{1} \leq x_{2}$ 有 $g(x_{1}) = g(x_{2}) = 0$ ，则 $g(x)$ 在 $\lbrack x_{1},x_{2}\rbrack$ 上不是处处为零，必要时改变 $g(x)$ 的符号，不妨假定 $g(x)$ 在 $\lbrack x_{1},x_{2}\rbrack$ 的某处为正. 设 $g(x)$ 在 $\lbrack x_{1},x_{2}\rbrack$ 内的 $x_{3}$ 处取得极大值，则由极值判别法有 $g(x_{3}) > 0$ ， $g'(x_{3}) = 0$ ， $g''(x_{3}) \leq 0$ . 但是 $g''(x_{3}) = (x_{3}^{3} + ax_{3})g(x_{3}) > 0$ ，矛盾.

这矛盾说明①式的一个非零解（特别地是 $f(x)$ ）在 $\lbrack\alpha, + \infty)$ 内至多有一根，所以 $f(x)$ 的根有上界。下面证明 $f(x)$ 的根下界。

下面证明 $f(x)$ 的根无下界.

令 $\beta$ 是当 $x \leq \beta$ 时使 $x^{3} + ax < - 1$ 的一个数. 我们来证明，对于任意选取的 $x_{0} \leq \beta$ ，①式的每个解都有一根在 $( - \infty,x_{0}\rbrack$ 内.

用反证法. 设结论非真，则有一解 $h(x)$ 在 $( - \infty,x_{0}\rbrack$ 上不变号，必要时可改变 $h(x)$ 的符号，不妨假定 $h(x)$ 在此区间为正. 则对于任取的 $x_{1} \leq x_{0}$ ，由泰勒公式有

$$h(x) = h\left( x_{1} \right) + \left( x - x_{1} \right)h'\left( x_{1} \right) + \frac{1}{2}\left( x - x_{1} \right)^{2}h^{''}(\xi)$$

式中， $\xi$ 在x与 $x_{1}$ 之间.

若 $x \leq x_{0}$ ，有 $\xi < x_{0}$ 及 $h''(\xi) = (\xi^{3} + a\xi)h(\xi) < 0$ ，从而 $h(x) < h(x_{1}) + (x - x_{1})h'(x_{1})$ 。如果能选取 $x_{1}$ 使得 $h'(x_{1}) > 0$ ，上式表明对于绝对值充分大的负数 $x$ ，有 $h(x) < 0$ ，与我们的假定矛盾。故对于所有的 $x \leq x_{0}$ 有 $h'(x) \leq 0$ ， $h(x)$ 单调减少，当 $x \leq x_{0}$ 时有 $h(x) \geq h(x_{0})$ 。

所以

$$h^{''}(\xi) = \left( \xi^{3} + a\xi \right)h(\xi) < - h(\xi) < - h\left( x_{0} \right)$$

则由②式得

$$h(x) < h\left( x_{1} \right) + \left( x - x_{1} \right)h'\left( x_{1} \right) - \frac{1}{2}\left( x - x_{1} \right)^{2}h\left( x_{0} \right)$$

这表明对于绝对值充分大的负数 $x,h(x)$ 为负. 这个矛盾说明①式的每个解（特殊地是 $f(x)$ ）有绝对值任意大的负根.

23. 证明 设在 $t$ 时刻质点 $M$ 距离点 $A$ 的距离为 $f(t),0 \leq t \leq T$ . 由条件知道 $f(0) = 0,f(T) = S$ 且 $f'(0) = f'(T) = 0$ .

利用泰勒公式把 $f\left( \frac{T}{2} \right)$ 在 $t = 0,T$ 分别展开有

$$f\left( \frac{T}{2} \right) = f(0) + \frac{T}{2}f'(0) + \frac{T^{2}}{8}f^{''}(\xi) = \frac{T^{2}}{8}f^{''}(\xi)$$

$$f\left( \frac{T}{2} \right) = f(T) - \frac{T}{2}f'(T) + \frac{T^{2}}{8}f^{''}(\eta) = S + \frac{T^{2}}{8}f^{''}(\eta)$$

其中 $\xi,\eta \in (0,T)$ . 两式相减得到 $S = \frac{T^{2}}{8}\lbrack f''(\xi) - f''(\eta)\rbrack$ ，利用绝对值不等式得到

$$|S| = \frac{T^{2}}{8}|f^{''}(\xi) - f^{''}(\eta)| \leq \frac{T^{2}}{8}\lbrack|f^{''}(\xi)| + |f^{''}(\eta)|\rbrack \leq \frac{T^{2}}{4}\max_{t \in \lbrack 0,T\rbrack}\{|f^{''}(t)|\}$$

这样就得到 $\max_{t \in \lbrack 0,T\rbrack}\left\{ \left| f''(t) \right| \right\} \geq \frac{4S}{T^{2}}$ .

24. 证明 易知 $\lim_{x \rightarrow + \infty}p(x) = + \infty,\lim_{x \rightarrow - \infty}p(x) = - \infty$ .且 $p'(x) = 3x^{2} + b$

当 b \> 0 时， $p'(x) > 0$ ， $p(x)$ 单调上升，方程 $p(x) = 0$ 有唯一实根.

当 $b < 0$ 时， $p(x)$ 有两个不同的驻点 $x = \pm \sqrt{\frac{- b}{3}}$ ，由 $p'(x)$ 的符号可以知道， $p(x)$ 在 $\left( - \infty, - \sqrt{\frac{- b}{3}} \right)$ 与 $\left( \sqrt{\frac{- b}{3}}, + \infty \right)$ 内单调上升，在 $\left( - \sqrt{\frac{- b}{3}},\sqrt{\frac{- b}{3}} \right)$ 内单调下降。因此 $p\left( - \sqrt{\frac{- b}{3}} \right) = c - \frac{2}{3}b\sqrt{\frac{- b}{3}}$ 是函数的极大值， $p\left( \sqrt{\frac{- b}{3}} \right) = c + \frac{2}{3}b\sqrt{\frac{- b}{3}}$ 是函数的极小值。

在 $c + \frac{2}{3}b\sqrt{\frac{- b}{3}} < 0 < c - \frac{2}{3}b\sqrt{\frac{- b}{3}}$ （极小 $< 0 <$ 极大），即 $27c^{2} + 4b^{3} < 0$ 时，方程 $p(x) = 0$ 有三个不等实根；

在 $c \mp \frac{2}{3}b\sqrt{\frac{- b}{3}} = 0$ 之一成立时，即 $27c^{2} + 4b^{3} = 0$ 时，方程 $p(x) = 0$ 有一个单根，一个二重实根；\
在 $c - \frac{2}{3}b\sqrt{\frac{- b}{3}} < 0$ 或者 $c + \frac{2}{3}b\sqrt{\frac{- b}{3}} > 0$ ，即 $27c^{2} + 4b^{3} > 0$ 时，方程 $p(x) = 0$ 有一个实根.

在 b=0 时， $p(x)$ 单调上升，若 $c \neq 0$ 则有一个实根；若 c=0 则有三个相等实根.

## 综合题3

1.  解 由于 $\int x\ln(1 + x^{2})dx = \frac{1}{2}\int\ln(1 + x^{2})d(1 + x^{2}) = \frac{1}{2}(1 + x^{2})\ln(1 + x^{2}) - \frac{1}{2}x^{2} + C$

则

$$\begin{aligned}
\text{原式} & = \int\arctan xd\left\lbrack \frac{1}{2}(1 + x^{2})\ln(1 + x^{2}) - \frac{1}{2}x^{2} \right\rbrack \\
 & = \frac{1}{2}\lbrack(1 + x^{2})\ln(1 + x^{2}) - x^{2}\rbrack\arctan x - \frac{1}{2}\int\left\lbrack \ln(1 + x^{2}) - \frac{x^{2}}{1 + x^{2}} \right\rbrack dx \\
 & = \frac{1}{2}\lbrack(1 + x^{2})\ln(1 + x^{2}) - x^{2} - 3\rbrack\arctan x - \frac{x}{2}\ln(1 + x^{2}) + \frac{3}{2}x + C
\end{aligned}$$

2.  解

\$\$ \\begin{array}{r l} & I = \\int \\mathrm{e} \^ {- \\sin x} \\frac {2 \\sin x \\cos x}{\\left\[ \\sin\^ {2} \\left(\\frac {\\pi}{4} - \\frac {x}{2}\\right) \\right\] \^ {2}} \\mathrm{d} x = \\int \\mathrm{e} \^ {- \\sin x} \\frac {2 \\sin x \\cos x}{\\left\[ \\frac {1 - \\cos \\left(\\frac {\\pi}{2} - x\\right)}{2} \\right\] \^ {2}} \\mathrm{d} x \\\\ & = 8 \\int \\mathrm{e} \^ {- \\sin x} \\frac {- \\sin x \\mathrm{d} (- \\sin x)}{(1 - \\sin x) \^ {2}} \\xlongequal {\\text {令} - \\sin x = v} 8 \\int \\mathrm{e} \^ {v} \\frac {v \\mathrm{d} v}{(1 + v) \^ {2}} \\\\ & = 8 \\int \\mathrm{e} \^ {v} \\left(\\frac {1}{1 + v} - \\frac {1}{(1 + v) \^ {2}}\\right) \\mathrm{d} v = 8 \\left\[ \\int \\mathrm{e} \^ {v} \\frac {1}{1 + v} \\mathrm{d} v - \\int \\mathrm{e} \^ {v} \\frac {1}{(1 + v) \^ {2}} \\mathrm{d} v \\right\] \\\\ & = 8 \\left\[ \\int \\mathrm{e} \^ {v} \\frac {1}{1 + v} \\mathrm{d} v + \\int \\mathrm{e} \^ {v} \\mathrm{d} \\frac {1}{1 + v} \\right\] = 8 \\left\[ \\int \\mathrm{e} \^ {v} \\frac {1}{1 + v} \\mathrm{d} v + \\mathrm{e} \^ {v} \\frac {1}{1 + v} - \\int \\frac {1}{1 + v} \\mathrm{de} \^ {v} \\right\] + C \\\\ & = \\frac {8 \\mathrm{e} \^ {v}}{1 + v} + C = \\frac {8 \\mathrm{e} \^ {- \\sin x}}{1 - \\sin x} + C \\end{array} \$\$

3.  解

$$I = \int_{0}^{\pi}\left| x - \frac{\pi}{2} \right|\cos^{3}xdx + \int_{\pi}^{3\pi}\left( x - \frac{\pi}{2} \right)\cos^{3}xdx$$

$$= \int_{0}^{\pi}\left| x - \frac{\pi}{2} \right|\cos^{3}xdx + \int_{\pi}^{3\pi}x\cos^{3}xdx - \frac{\pi}{2}\int_{\pi}^{3\pi}\cos^{3}xdx$$

对第一项积分，令 $x - \frac{\pi}{2} = t$ ，则

$$\int_{0}^{\pi}\left| x - \frac{\pi}{2} \right|\cos^{3}xdx = \int_{- \frac{\pi}{2}}^{\frac{\pi}{2}}|t|\sin^{3}tdt = 0$$

对第二项积分

$$\int_{\pi}^{3\pi}x\cos^{3}xdx = \int_{\pi}^{3\pi}(x - 2\pi)\cos^{3}xdx + 2\pi\int_{\pi}^{3\pi}\cos^{3}xdx = 0 + 2\pi\int_{\pi}^{3\pi}\cos^{3}xdx$$

所以

$$I = \left( 2\pi - \frac{\pi}{2} \right)\int_{\pi}^{3\pi}\cos^{3}xdx = \frac{3\pi}{2}\left\lbrack \sin x - \frac{1}{3}\sin^{3}x \right\rbrack_{\pi}^{3\pi} = 0$$

4.  解 方法1 令 $\arctan x = \frac{\pi}{4} - \arctan t$ ，由 $\arctan x + \arctan t = \frac{\pi}{4}$ ，得

$\tan(\arctan x + \arctan t) = 1$ ，故， $\frac{x + t}{1 - xt} = 1 \Rightarrow x = \frac{1 - t}{1 + t},\quad dx = \frac{- 2}{(1 + t)^{2}}dt$

于是

$$\begin{aligned}
\int_{0}^{1}\frac{\arctan x}{1 + x}dx & = - \int_{1}^{0}\frac{\pi/4 - \arctan t}{1 + (1 - t)/(1 + t)} \cdot \frac{2}{(1 + t)^{2}}dt \\
 & = \int_{0}^{1}\frac{\pi/4 - \arctan t}{(1 + t)}dt = \frac{\pi}{8} \cdot \int_{0}^{1}\frac{dt}{1 + t} - \int_{0}^{1}\frac{\arctan x}{1 + x}dx \\
 & \int_{0}^{1}\frac{\arctan x}{1 + x}dx = \frac{\pi}{8} \cdot \int_{0}^{1}\frac{dt}{1 + t} = \frac{\pi}{8}\ln 2
\end{aligned}$$

移向得

方法 2 用分部积分法

$$\int_{0}^{1}\frac{\arctan x}{1 + x}dx = \arctan x \cdot \ln(1 + x)|_{0}^{1} - \int_{0}^{1}\frac{\ln(1 + x)}{1 + x^{2}}dx(\text{余下积分见3.2例17})$$

5.  解 利用公式 $\int_{0}^{a}f(x)dx = \frac{1}{2}\int_{0}^{a}\lbrack f(x) + f(a - x)\rbrack dx$ ，有

$$\begin{matrix}
I = \frac{1}{2}\int_{0}^{\pi}\left( \frac{q - \cos x}{1 - 2q\cos x + q^{2}} + \frac{q + \cos x}{1 + 2q\cos x + q^{2}} \right)dx = 2q\int_{0}^{\frac{\pi}{2}}\frac{1 + q^{2} - 2\cos^{2}x}{(1 + q^{2})^{2} - 4q^{2}\cos^{2}x}dx \\
 = 2q\int_{0}^{+ \infty}\frac{(1 + q^{2})(1 + t^{2}) - 2}{(1 + q^{2})^{2}(1 + t^{2}) - 4q^{2}} \cdot \frac{dt}{1 + t^{2}}(t = \tan x) \\
 = \frac{1}{q}\int_{0}^{+ \infty}\left( \frac{1}{1 + t^{2}} + \frac{a}{a^{2} + t^{2}} \right)dt\left( a = \frac{q^{2} - 1}{q^{2} + 1} \right) = \frac{\pi}{2q}\left( 1 + \frac{q^{2} - 1}{|q^{2} - 1|} \right)
\end{matrix}$$

6.  解

$$I_{n} = \int_{0}^{\frac{\pi}{2}}\cos^{n}x\sin n\left( \frac{\pi}{2} - x \right)dx = \sin\frac{n\pi}{2}J_{n} - \cos\frac{n\pi}{2}K_{n}$$

其中

$$K_{n} = \int_{0}^{\frac{\pi}{2}}\cos^{n}x\sin nxdx = \frac{1}{2}K_{n - 1} + \frac{1}{2n}(\text{见}3.2\text{节例}26)$$

$$J_{n} = \int_{0}^{\frac{\pi}{2}}\cos^{n}x\cos nxdx = \frac{1}{2}J_{n - 1}(\text{仿}K_{n}\text{递推})$$

由上可得

$$I_{2m} = - \frac{1}{4}I_{2m - 2} + ( - 1)^{m - 1}\left( \frac{1}{8m - 4} + \frac{1}{4m} \right),I_{2m + 1} = - \frac{1}{4}I_{2m - 1}(m \geq 1)$$

7.  解 令 $f(a) = \int_{0}^{\frac{\pi}{2}}\ln(\cos^{2}x + a^{2}\sin^{2}x)\, dx(a > 0)$ ，则 $f(1) = 0$ ，且当 $a \neq 1$ 时，

\$\$ \\begin{array}{r l} f \^ {\\prime} (a) & = \\int\_ {0} \^ {\\frac {\\pi}{2}} \\frac {2 a \\sin\^ {2} x}{\\cos\^ {2} x + a \^ {2} \\sin\^ {2} x} \\mathrm{d} x \\xlongequal {t = \\tan x} \\int\_ {0} \^ {+ \\infty} \\frac {2 a t \^ {2}}{(1 + a \^ {2} t \^ {2}) (1 + t \^ {2})} \\mathrm{d} t = \\frac {2 a}{a \^ {2} - 1} \\int\_ {0} \^ {+ \\infty} \\left(\\frac {1}{1 + t \^ {2}} - \\frac {1}{1 + a \^ {2} t \^ {2}}\\right) \\mathrm{d} t \\\\ & = \\frac {2 a}{a \^ {2} - 1} \\left(\\arctan t - \\frac {1}{a} \\arctan (a t)\\right) \\Bigg \| \_ {0} \^ {+ \\infty} = \\frac {\\pi}{2} \\left(\\frac {2 a}{a \^ {2} - 1} - \\frac {2}{a \^ {2} - 1}\\right) \\\\ & f (a) = \\int\_ {1} \^ {a} f \^ {\\prime} (x) \\mathrm{d} x = \\frac {\\pi}{2} \\int\_ {1} \^ {a} \\left(\\frac {2 x}{x \^ {2} - 1} - \\frac {2}{x \^ {2} - 1}\\right) \\mathrm{d} x = \\pi \\ln \\frac {a + 1}{2} \\end{array} \$\$

所以

8.  解 由导数的几何意义知，曲线 $y = f(x)$ 在点 $(x,f(x))$ 处的切线为

$$Y - f(x) = f'(x)(X - x)$$

再求此切线在 $x$ 轴上的截距. 令 $Y = 0 \Rightarrow X = x - \frac{f(x)}{f'(x)}$ , 即 $u(x) = x - \frac{f(x)}{f'(x)}$ . 得 $u'(x) = \frac{f(x)f''(x)}{\lbrack f'(x)\rbrack^{2}}$ . 由于 $f(0) = f'(0) = 0$ , 由泰勒公式, 有

$$f(x) = \frac{1}{2}f^{''}(0)x^{2} + o(x^{2}),\quad f'(x) = f^{''}(0)x + o(x)$$

所以

$$u(x) = x - \frac{\frac{1}{2}f^{''}(0)x^{2} + o\left( x^{2} \right)}{f^{''}(0)x + o(x)} \sim x - \frac{1}{2}x = \frac{1}{2}x(x \rightarrow 0)$$

于是