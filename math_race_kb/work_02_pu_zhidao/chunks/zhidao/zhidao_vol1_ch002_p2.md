chars=11693 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 高等数学 | part=2/5
$$\mid f^{''}(x) \mid \leq \mid f(x + 1) \mid + 2 \mid f(x) \mid + \mid f(x - 1) \mid + \frac{1}{6}\lbrack \mid f^{'''}(\xi) \mid + \mid f^{'''}(\eta) \mid \rbrack$$

$$\leq 4M_{0} + \frac{M_{3}}{3}.$$

再由两式相减,整理得

$$f'(x) = \frac{1}{2}\lbrack f(x + 1) - f(x - 1)\rbrack - \frac{1}{6}\lbrack f^{'''}(\xi) + f^{'''}(\eta)\rbrack,$$

所以，

$$\begin{aligned}
|f'(x)| & \leq \frac{1}{2}\lbrack|f(x + 1)| + |f(x - 1)|\rbrack + \frac{1}{6}\lbrack|f^{'''}(\xi)| + |f^{'''}(\eta)|\rbrack \\
 & \leq M_{0} + \frac{M_{3}}{3}.
\end{aligned}$$

综上所述，函数 $f'(x)$ 和 $f''(x)$ 在 $( - \infty, + \infty)$ 内有界.

例1.11 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 内有二阶导数，并且

$$\mid f(x) \mid \leq M_{0},\quad \mid f^{''}(x) \mid \leq M_{2},\quad - \infty < x < + \infty.$$

证明： $|f'(x)| \leq \sqrt{2M_{0}M_{2}}, - \infty < x < + \infty.$

证 由泰勒公式

$f(x) = f(x_{0}) + f'(x_{0})(x - x_{0}) + \frac{f''(\xi)}{2!}(x - x_{0})^{2},\quad\xi$ 介于 $x_{0}$ 与 $x$ 之间.

任取 $h > 0$ ，分别令 $x = x_{0} - h$ 与 $x_{0} + h$ ，那么

$$f(x_{0} - h) = f(x_{0}) - f'(x_{0})h + \frac{f^{''}(\xi_{1})}{2!}h^{2},\quad x_{0} - h < \xi_{1} < x_{0},$$

$$f(x_{0} + h) = f(x_{0}) + f'(x_{0})h + \frac{f^{''}(\xi_{2})}{2!}h^{2},\quad x_{0} < \xi_{2} < x_{0} + h,$$

于是，由以上两式得

$$2f'(x_{0})h = f(x_{0} + h) - f(x_{0} - h) + \left\lbrack \frac{f^{''}(\xi_{1})}{2!} - \frac{f^{''}(\xi_{2})}{2!} \right\rbrack h^{2},$$

从而由题设条件知

$$\mid f'(x_{0}) \mid h \leq M_{0} + \frac{M_{2}}{2}h^{2}.$$

如果 $M_{2} = 0$ ，则 $\mid f'(x_{0}) \mid \leq \frac{M_{0}}{h}(h > 0)$ ，令 $h \rightarrow + \infty$ ，得 $f'(x_{0}) = 0.$

如果 $M_{2} > 0$ ，则二次三项式 $M_{2}h^{2} - |f'(x_{0})|h + 2M_{0} \geq 0(h > 0)$ ，故其判别式

$$\mid f'(x_{0}) \mid^{2} - 2M_{0}M_{2} \leq 0.$$

由此得不等式 $|f'(x_{0})| \leq \sqrt{2M_{0}M_{2}}$ ，其中 $x_{0}$ 为任意实数。

例1.12 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，在 $(0,1)$ 内二阶可导，且 $f''(x) \neq 0$ 满足

$$\int_{0}^{1}f(x)dx = \int_{0}^{1}xf(x)dx = 0.$$

证明： $f(x)$ 在 $\lbrack 0,1\rbrack$ 上恰好有两个零点.

证 因为 $\int_{0}^{1}f(x)dx = 0$ ，则 $f(x)$ 在(0,1)内不能同号，从而由闭区间上连续函数的性质知， $f(x)$ 在(0,1)内至少有一个零点.

假定 $x = \alpha$ 是 $f(x)$ 在(0,1)内的唯一零点，不妨设当 $0 < x < \alpha$ 时， $f(x) < 0$ 当 $\alpha < x < 1$ 时， $f(x) > 0$ ，则 $\int_{0}^{1}(x - \alpha)f(x)dx > 0$ ，但是 $\int_{0}^{1}(x - \alpha)f(x)dx = 0$ 矛盾。所以， $f(x)$ 在(0,1)内至少有两个零点。

如果 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上至少有3个零点，设为 $x_{1},x_{2},x_{3}(x_{1} < x_{2} < x_{3})$ ，则 $f(x_{1}) = f(x_{2}) = f(x_{3}) = 0$ ，由罗尔定理知，存在点 $a \in (x_{1},x_{2}),b \in (x_{2},x_{3})$ ，使 $f'(a) = 0,f'(b) = 0.$ 对 $f'(x)$ 在 $\lbrack a,b\rbrack$ 上应用罗尔定理知，存在 $\xi \in (a,b) \subset (0,1)$ ，使得 $f''(\xi) = 0$ ，这与 $f''(x) \neq 0$ 矛盾。所以， $f(x)$ 在 $\lbrack 0,1\rbrack$ 上恰好有两个零点。

例1.13 设 $y = f(x)$ 是区间\[0,1\]上的正值连续函数.

(1) 试证：存在 $\xi \in (0,1)$ ，使得在区间 $\lbrack 0,\xi\rbrack$ 上以 $f(\xi)$ 为高的矩形面积，等于在区间 $\lbrack\xi,1\rbrack$ 上以 $y = f(x)$ 为曲边的曲边梯形面积；

(2) 如果 $f(x)$ 在 $(0,1)$ 内可导，且 $f'(x) > - \frac{2f(x)}{x}$ ，证明：(1) 中的 $\xi$ 是唯一的。

证（1）问题等价于证明方程

$$\int_{x}^{1}f(t)dt - xf(x) = 0$$

在区间 $(0,1)$ 内有实数根.作辅助函数

$$F(x) = x\int_{x}^{1}f(t)dt,\quad 0 \leq x \leq 1,$$

则 $F(x)$ 在 $\lbrack 0,1\rbrack$ 上可导，且

$$F'(x) = \int_{x}^{1}f(t)dt - xf(x).$$

又因为 $F(0) = F(1) = 0$ ，则至少存在一点 $\xi \in (0,1)$ ，使得 $F'(\xi) = 0$ ，即 $\xi f(\xi) = \int_{\xi}^{1}f(x)dx.$

(2) 依条件知, $F''(x) = - 2f(x) - xf'(x) < 0(0 < x < 1)$ , 所以 $F'(x)$ 在区间\[0,1\]上严格单调减少, 从而 $F'(x)$ 在区间\[0,1\]上只有唯一的零点.

例1.14 设在 $( - \infty, + \infty)$ 内，函数 $f(x)$ 连续， $g(x) = f(x)\int_{0}^{x}f(t)dt$ 单调减少，证明： $f(x) \equiv 0$ .

证 作辅助函数

$$F(x) = \left( \int_{0}^{x}f(t)dt \right)^{2},$$

则

$$F'(x) = 2f(x)\int_{0}^{x}f(t)dt = 2g(x)$$

在 $( - \infty, + \infty)$ 内单调减少. 因为, $F'(0) = 0$ , 则当 $x \leq 0$ 时,

$$F'(x) \geq F'(0) = 0,$$

当 $x > 0$ 时，

$$F'(x) \leq F'(0) = 0.$$

所以， $F(x)$ 在 $( - \infty,0\rbrack$ 内单调增加，在 $(0, + \infty)$ 内单调减少，所以 $F(x)$ 在 x=0 处取最大值。从而，对于任意 $x \in ( - \infty, + \infty)$ ，恒有

$$F(x) \leq F(0) = 0,$$

但 $F(x) \geq 0$ ，所以， $F(x) \equiv 0.$ 于是，

$$\int_{0}^{x}f(t)dt \equiv 0,$$

所以， $f(x) \equiv 0.$

例1.15 设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上具有一阶连续导函数， $f(a) = f(b) = 0$ ，证明：存在 $\xi \in \lbrack a,b\rbrack$ ，使得

$$\mid f'(\xi) \mid \geq \frac{4}{(b - a)^{2}}\int_{a}^{b}f(x)dx.$$

证 记 $F(x) = \int_{a}^{x}f(t)\, dt$ ，则 $F(a) = 0,F'(a) = F'(b) = 0,F'(x) = f(x)$ . 由泰勒公式有

$$F\left( \frac{a + b}{2} \right) = F(a) + \frac{1}{2}F^{''}(\xi_{1})\frac{(b - a)^{2}}{4},\quad a < \xi_{1} < \frac{a + b}{2},$$

$$F\left( \frac{a + b}{2} \right) = F(b) + \frac{1}{2}F^{''}(\xi_{2})\frac{(b - a)^{2}}{4},\quad\frac{a + b}{2} < \xi_{2} < b.$$

于是，

$$\begin{aligned}
F(b) & = \frac{(b - a)^{2}}{8}\lbrack F^{''}(\xi_{1}) - F^{''}(\xi_{2})\rbrack \\
 & \leq \frac{(b - a)^{2}}{8}\lbrack|F^{''}(\xi_{1})| + |F^{''}(\xi_{2})|\rbrack \\
 & \leq \frac{(b - a)^{2}}{4}|F^{''}(\xi)| = \frac{(b - a)^{2}}{4}|f'(\xi)|.
\end{aligned}$$

其中， $|F''(\xi)| = \max\{|F''(\xi_{1})|,|F''(\xi_{2})|\}$ . 即

$$\mid f'(\xi) \mid \geq \frac{4}{(b - a)^{2}}\int_{a}^{b}f(x)dx.$$

例1.16 设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上二阶连续可导，证明：存在 $\xi \in (a,b)$ ，使

$$\int_{a}^{b}f(x)dx = (b - a)f\left( \frac{a + b}{2} \right) + \frac{(b - a)^{3}}{24}f^{''}(\xi).$$

证 设 $F(x) = \int_{a}^{x}f(t)\, dt$ ，将 $F(x)$ 在 $x = \frac{a + b}{2}$ 处展开成三阶泰勒公式，得

$$\begin{aligned}
 & F(x) = F\left( \frac{a + b}{2} \right) + F'\left( \frac{a + b}{2} \right)\left( x - \frac{a + b}{2} \right) + \frac{1}{2!}F^{''}\left( \frac{a + b}{2} \right)(x - \frac{a + b}{2})^{2} \\
 & \quad\quad + \frac{1}{3!}F^{'''}(\eta)(x - \frac{a + b}{2})^{3},\quad\text{其中}\eta\text{在}x\text{与}\frac{a + b}{2}\text{之间}.
\end{aligned}$$

令 $x = a$ 和 $x = b$ 得

$$\begin{aligned}
F(a) = F\left( \frac{a + b}{2} \right) - F'\left( \frac{a + b}{2} \right)\frac{b - a}{2} + \frac{1}{2!}F^{''}\left( \frac{a + b}{2} \right)(\frac{b - a}{2})^{2} \\
 & - \frac{1}{3!}F^{'''}(\eta_{1})(\frac{b - a}{2})^{3},\quad\text{其中}a < \eta_{1} < \frac{a + b}{2},
\end{aligned}$$

$$\begin{aligned}
F(b) = F\left( \frac{a + b}{2} \right) + F'\left( \frac{a + b}{2} \right)\frac{b - a}{2} + \frac{1}{2!}F^{''}\left( \frac{a + b}{2} \right)(\frac{b - a}{2})^{2} \\
 & + \frac{1}{3!}F^{'''}(\eta_{2})(\frac{b - a}{2})^{3},\quad\text{其中}\frac{a + b}{2} < \eta_{2} < b,
\end{aligned}$$

将以上两式相减，并注意到 $F(a) = 0,F(b) = \int_{a}^{b}f(x)dx,F'(x) = f(x)$ ，有

$$\int_{a}^{b}f(x)dx = (b - a)f\left( \frac{a + b}{2} \right) + \frac{(b - a)^{3}}{24} \cdot \frac{1}{2}\lbrack f^{''}(\eta_{1}) + f^{''}(\eta_{2})\rbrack.$$

由于 $f(x)$ 在 $\lbrack a,b\rbrack$ 上二阶连续可导，由介值定理， $\exists\xi \in (\eta_{1},\eta_{2}) \subset (a,b)$ ，使得

$$\frac{1}{2}\left\lbrack f^{''}(\eta_{1}) + f^{''}(\eta_{2}) \right\rbrack = f^{''}(\xi),$$

从而

$$\int_{a}^{b}f(x)dx = (b - a)f\left( \frac{a + b}{2} \right) + \frac{(b - a)^{3}}{24}f^{''}(\xi).$$

例1.17 设 $0 < a < b$ ，证明：不等式 $\frac{2a}{a^{2} + b^{2}} < \frac{\ln b - \ln a}{b - a} < \frac{1}{\sqrt{ab}}$ 成立.

证 原不等式等价于

$$\frac{2\left( \frac{b}{a} - 1 \right)}{1 + \left( \frac{b}{a} \right)^{2}} < \ln\frac{b}{a} < \sqrt{\frac{b}{a}} - \sqrt{\frac{a}{b}}.$$

对于右边的不等式，令 $\sqrt{\frac{b}{a}} = t > 1$ ，只需考虑 $\ln t^{2} < t - \frac{1}{t},t > 1.$

移项构造辅助函数，令 $f(t) = \ln t^{2} - t + \frac{1}{t}(t \geq 1)$ ，则 $f(1) = 0$ ，且

$$f'(t) = \frac{2}{t} - 1 - \frac{1}{t^{2}} = - \frac{t^{2} - 2t + 1}{t^{2}} = - \frac{(t - 1)^{2}}{t^{2}} < 0,$$

从而 $f(t)$ 在 $\lbrack 1, + \infty)$ 上单调递减，故当 $t > 1$ 时， $f(t) < f(1) = 0$ ，即右侧不等式成立.

再考虑左边的不等式,下面用3种方法进行证明.

方法1 令 $\frac{b}{a} = t > 1$ ，左侧不等式变为 $\ln t > \frac{2(t - 1)}{1 + t^{2}}$ . 移项构造辅助函数，令

$$g(t) = (1 + t^{2})\ln t - 2(t - 1),\quad t \geq 1,$$

则 $g(1) = 0$ ，且 $g'(t) = 2t\ln t + \left( \frac{1}{t} + t \right) - 2 \geq 2t\ln t > 0$ （注意这里用到均值不等式 $\frac{1}{t} + t - 2 > 0)$ ，于是 $g(t)$ 在 $\lbrack 1, + \infty)$ 上单调递增，从而当 $t > 1$ 时， $g(t) >$

$g(1) = 0$ , 即左侧不等式成立.

方法2 取一个参数(例如 $b$ )为变量,令

$$h(x) = \left( a^{2} + x^{2} \right)(\ln x - \ln a) - 2x(x - a),\quad x \geq a > 0,$$

则 $h(a) = 0,h'(x) = 2x(\ln x - \ln a) + \frac{1}{x}(a^{2} + x^{2}) - 2a > 2x \cdot \ln\frac{x}{a} + \frac{1}{x} \cdot 2ax - 2a > 0$ ，于是 $h(x)$ 在 $\lbrack a, + \infty)$ 上单调递增，从而当 $x > a$ 时， $h(x) > h(a) = 0$ ，即左侧不等式成立。

方法 3 由拉格朗日中值定理得

$$\frac{\ln b - \ln a}{b - a} = \frac{1}{\xi},\quad a < \xi < b,$$

注意到 $\frac{1}{a} > \frac{1}{\xi} > \frac{1}{b}$ ，则由平均值不等式得到

$$\frac{1}{\xi} > \frac{1}{b} > \frac{1}{b} \cdot \frac{2ab}{a^{2} + b^{2}} = \frac{2a}{a^{2} + b^{2}},$$

即左侧不等式成立.

注（1）考虑等式或不等式证明问题时，一般说来都是先将所给表达式变形，构造合适的辅助函数，再根据题目的要求，研究辅助函数的连续性及零点、单调性，或最大、最小值等.涉及的知识点包括：极限与连续函数的性质、微分中值定理、积分性质和泰勒公式等.

## (2) 常用方法

① 初(终)值加单调性分析法：若 $\forall x \in \lbrack a,b\rbrack,f'(x) > 0$ ，则当 $f(a) = 0$ 时， $f(x) > 0$ ；当 $f(b) = 0$ 时， $f(x) < 0$ ；

② 拉格朗日中值定理法：若函数 $f(x)$ 在 $x \in \lbrack a,b\rbrack$ 上满足拉格朗日中值定理的条件，则至少存在一点 $\xi \in (a,b)$ ，使得 $f(\xi) = \frac{f(b) - f(a)}{b - a}$ ，再根据 $a < \xi < b$ 对等式进行适当的放大或缩小；

③ 常数变易法：将区间 $\lbrack a,b\rbrack$ 的某一端点视为变量，构造辅助函数，再根据初(终)值加单调性分析法来证明；

④ 泰勒公式法：在处理等式或不等式证明问题中，若条件含有二阶或二阶以上导数时，可考虑使用泰勒公式.

例1.18 设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上有连续导数，在 $(a,b)$ 内二阶可导，且 $f(a) = f(b) = 0,\int_{a}^{b}f(x)dx = 0$ ，证明：（1）在 $(a,b)$ 内至少存在一点 $\xi$ ，使得 $f'(\xi) = f(\xi)$ ；（2）在 $(a,b)$ 内至少存在一点 $\eta,\eta \neq \xi$ ，使得 $f''(\eta) = f(\eta)$ .

证（1）由积分中值定理知，至少存在一点 $c \in (a,b)$ ，使得

$$f(c) = \frac{1}{b - a}\int_{a}^{b}f(x)dx = 0.$$

设 $G(x) = e^{- x}f(x)$ ，则 $G(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内可导，且

$$G(a) = G(b) = G(c) = 0,\quad G'(x) = e^{- x}f'(x) - e^{- x}f(x) = e^{- x}\lbrack f'(x) - f(x)\rbrack.$$

由罗尔定理知，分别存在 $\xi_{1} \in (a,c)$ 和 $\xi_{2} \in (c,b)$ ，使得 $G'(\xi_{1}) = G'(\xi_{2}) = 0$ ，从而 $f'(\xi_{1}) = f(\xi_{1}),f'(\xi_{2}) = f(\xi_{2}).$

(2) 设 $F(x) = e^{x}\lbrack f'(x) - f(x)\rbrack$ ，则 $F(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内可导，且

$$F(\xi_{1}) = F(\xi_{2}) = 0,$$

$$F'(x) = e^{x}\lbrack f^{''}(x) - f'(x)\rbrack + e^{x}\lbrack f'(x) - f(x)\rbrack = e^{x}\lbrack f^{''}(x) - f(x)\rbrack.$$

对 $F(x)$ 在区间 $\lbrack\xi_{1},\xi_{2}\rbrack$ 上应用罗尔定理，即存在 $\eta \in (\xi_{1},\xi_{2})$ ，使得 $F'(\eta) = 0$ ，故有 $f''(\eta) = f(\eta)$ ，且 $\eta \neq \xi_{i}(i = 1,2)$ .

例1.19 设函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上有连续的导数，且 $f(0) = f(1) = 0$ 。证明：

$$\left| \int_{0}^{1}f(x)dx \right| \leq \frac{1}{4}\max_{x \in \lbrack 0,1\rbrack}\{ \mid f'(x) \mid \}.$$

证 方法1 设 $k = \max_{x \in \lbrack 0,1\rbrack}\{|f'(x)|\}$ ，则 $- k \leq f'(x) \leq k,x \in \lbrack 0,1\rbrack$ .

引进辅助函数 $g_{1}(x) = f(x) - kx,0 \leq x \leq 1$ ，则

$$g_{1}'(x) = f'(x) - k \leq 0,$$

由 $g_{1}(0) = f(0) = 0$ ，故 $g_{1}(x) \leq g_{1}(0)$ ，即

$$f(x) \leq kx,\quad x \in \lbrack 0,1\rbrack.$$

类似地，作辅助函数

$$\begin{matrix}
g_{2}(x) = f(x) + kx, \\
g_{3}(x) = f(x) - k(x - 1), \\
g_{4}(x) = f(x) + k(x - 1),
\end{matrix}$$

可证 $f(x) \geq - kx,f(x) \geq k(x - 1),f(x) \leq - k(x - 1)$ ，从而有

$$|f(x)| \leq kx\quad\text{且}\quad|f(x)| \leq k(1 - x),$$

故

$$\left| \int_{0}^{1}f(x)dx \right| \leq \int_{0}^{1}|f(x)|dx \leq \frac{k}{4} = \frac{1}{4}\max_{x \in \lbrack 0,1\rbrack}\{|f'(x)|\}.$$

方法2 设 $k = \max_{x \in \lbrack 0,1\rbrack}\{|f'(x)|\}$ , 因 $f(x)$ 是 $f'(x)$ 的原函数, 且 $f(0) = f(1) = 0$ , 对

$$- k \leq f'(x) \leq k$$

两边同时在区间 $\lbrack 0,x\rbrack(0 \leq x \leq 1)$ 上积分，得

$$\int_{0}^{x}( - k)dx \leq \int_{0}^{x}f'(x)dx \leq \int_{0}^{x}kdx,$$

即

$$- kx \leq f(x) \leq kx,\quad x \in \lbrack 0,1\rbrack.$$

同样，两边同时在区间 $\lbrack x,1\rbrack(0 \leq x \leq 1)$ 上积分，得

$$- k(1 - x) \leq f(x) \leq k(1 - x),\quad x \in \lbrack 0,1\rbrack.$$

故有

$$\left| \int_{0}^{1}f(x)dx \right| \leq \int_{0}^{1}|f(x)|dx \leq \frac{k}{4} = \frac{1}{4}\max_{x \in \lbrack 0,1\rbrack}\{|f'(x)|\}.$$

方法3 设 $k = \max_{x \in \lbrack 0,1\rbrack}\{|f'(x)|\},x \in (0,1)$ , 在 $\lbrack 0,x\rbrack$ 及 $\lbrack x,1\rbrack$ 上使用拉格朗日中值定理, 得

$$f(x) = f(0) + f'(\xi_{1})x = f'(\xi_{1})x,\quad 0 < \xi_{1} < x,$$

$$f(x) = f(1) + f'(\xi_{2})(x - 1) = f'(\xi_{2})(x - 1),\quad 0 < \xi_{2} < x.$$

从而

$$|f(x)| \leq kx\quad\text{且}\quad|f(x)| \leq k(1 - x).$$

由于 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，故