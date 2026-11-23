chars=11621 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 高等数学 | part=1/5
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 高等数学 -->
# 高等数学

第1部分

大学数学竞赛指导

第1讲 导数与偏导数

第2讲 定积分与重积分

第3讲 曲线积分与曲面积分

第4讲 数列与级数

第5讲 常微分方程

第6讲 空间解析几何

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId22.jpg){width="6.0in" height="5.948862642169729in"}

## 导数与偏导数

第1讲

例1.1 设函数 $f(x)$ 在点 $x = 0$ 处有定义， $f(0) = 1$ ，且 $\lim_{x \rightarrow 0}\frac{\ln(1 - x) + \sin x \cdot f(x)}{e^{x^{2}} - 1} = 0$ . 证明：函数 $f(x)$ 在 $x = 0$ 处可导，并求 $f'(0)$ .

证 由已知条件,知

$$\begin{aligned}
 & 0 = \lim_{x \rightarrow 0}\frac{\ln(1 - x) + \sin x \cdot f(x)}{e^{x^{2}} - 1} \\
 & = \lim_{x \rightarrow 0}\frac{\lbrack\ln(1 - x) + x\rbrack + \sin x\lbrack f(x) - 1\rbrack + \lbrack\sin x - x\rbrack}{x^{2}},
\end{aligned}$$

其中

$$\begin{aligned}
 & \lim_{x \rightarrow 0}\frac{\ln(1 - x) + x}{x^{2}} = - \frac{1}{2},\quad\lim_{x \rightarrow 0}\frac{\sin x - x}{x^{2}} = 0, \\
 & \lim_{x \rightarrow 0}\frac{\sin x\lbrack f(x) - 1\rbrack}{x^{2}} = \lim_{x \rightarrow 0}\frac{f(x) - 1}{x},
\end{aligned}$$

故

$$\lim_{x \rightarrow 0}\frac{f(x) - 1}{x} = \frac{1}{2},$$

即

$$\lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = \frac{1}{2}.$$

大学数学竞赛指导

所以，函数 $f(x)$ 在 $x = 0$ 处可导，且 $f'(0) = \frac{1}{2}$ .

注（1）等价无穷小代换是指在乘积型极限中，一个无穷小因式可以用与它等价的无穷小因式代替. 在其他形式中使用会导致错误. 如下面的计算中错误地使用了等价无穷小代换：

$$\begin{aligned}
0 & = \lim_{x \rightarrow 0}\frac{\ln(1 - x) + \sin x \cdot f(x)}{e^{x^{2}} - 1} \\
 & = \lim_{x \rightarrow 0}\frac{- x + x \cdot f(x)}{x^{2}} = \lim_{x \rightarrow 0}\frac{f(x) - 1}{x}.
\end{aligned}$$

(2) 常用的等价无穷小包括：当 $x \rightarrow 0$ 时，

$$\sin x \sim x;\quad\tan x \sim x;\quad 1 - \cos x \sim \frac{x^{2}}{2};$$

$$\ln(1 + x) \sim x;\quad e^{x} - 1 \sim x;\quad(1 + x)^{\alpha} \sim \alpha x.$$

例1.2 设函数 $f(x) = (1 + x)^{\frac{1}{x}}(x > 0)$ ，证明：存在常数 $A,B$ ，使得当 $x \rightarrow 0^{+}$ 时，恒有

$$f(x) = e + Ax + Bx^{2} + o(x^{2}),$$

并求常数 A, B.

证 先将函数 $f(x)$ 展开为带佩亚诺 (Peano) 余项的二阶麦克劳林 (Maclaurin) 公式, 得

$$\begin{aligned}
f(x) & = (1 + x)^{\frac{1}{x}} = e^{\frac{1}{x}\ln(1 + x)} \\
 & = e^{\frac{1}{x}\lbrack x - \frac{x^{2}}{2} + \frac{x^{3}}{3} + o(x^{3})\rbrack} = e^{1 - \frac{x}{2} + \frac{x^{2}}{3} + o(x^{2})} \\
 & = e \cdot e^{- \frac{x}{2} + \frac{x^{2}}{3} + o(x^{2})} \\
 & = e \cdot \left\lbrack 1 + \left( - \frac{x}{2} + \frac{x^{2}}{3} + o(x^{2}) \right) + \frac{1}{2!}\left( - \frac{x}{2} + \frac{x^{2}}{3} + o(x^{2}) \right)^{2} + o(x^{2}) \right\rbrack \\
 & = e \cdot \left\lbrack 1 - \frac{x}{2} + \frac{x^{2}}{3} + \frac{1}{2!}\frac{x^{2}}{4} + o(x^{2}) \right\rbrack = e - \frac{e}{2}x + \frac{11}{24}ex^{2} + o(x^{2}).
\end{aligned}$$

由此得 $A = - \frac{e}{2},B = \frac{11}{24}e$ .

例 1.3 设 $f(x)$ 在 $( - \infty, + \infty)$ 内二阶可导，且 $f''(x) \neq 0$ .

(1) 证明：对于任何非零实数 x，存在唯一的 $\theta(x)(0 < \theta(x) < 1)$ ，使得

$$f(x) = f(0) + xf'(x\theta(x)).$$

(2) 求 $\lim_{x \rightarrow 0}\theta(x)$ .

证（1）对于任何非零实数 $x$ ，由拉格朗日中值定理知，存在 $\theta(x)(0 < \theta(x) < 1)$ ，使得

$$f(x) = f(0) + xf'(x\theta(x)).$$

如果这样的 $\theta(x)$ 不唯一, 则存在 $\theta_{1}(x)$ 与 $\theta_{2}(x)(\theta_{1}(x) < \theta_{2}(x))$ , 使得 $f'(x\theta_{1}(x)) = f'(x\theta_{2}(x))$ , 由罗尔定理, 存在一点 $\xi$ , 使得 $f''(\xi) = 0$ . 这与 $f''(x) \neq 0$ 矛盾, 所以 $\theta(x)$ 是唯一的.

(2) 因为 $f''(0) = \lim_{x \rightarrow 0}\frac{f'(x\theta(x)) - f'(0)}{x\theta(x)}$ ，且

$$\begin{aligned}
\lim_{x \rightarrow 0}\frac{f'(x\theta(x)) - f'(0)}{x} & = \lim_{x \rightarrow 0}\frac{\frac{f(x) - f(0)}{x} - f'(0)}{x} \\
 & = \lim_{x \rightarrow 0}\frac{f(x) - f(0) - xf'(0)}{x^{2}} \\
 & = \lim_{x \rightarrow 0}\frac{f'(x) - f'(0)}{2x} = \frac{f^{''}(0)}{2},
\end{aligned}$$

所以 $\lim_{x \rightarrow 0}\theta(x) = \frac{1}{2}.$

例1.4 求使不等式 $\left( 1 + \frac{1}{n} \right)^{n + \alpha} \leq e \leq \left( 1 + \frac{1}{n} \right)^{n + \beta}$ 对所有的自然数 $n$ 都成立的最大的数 $\alpha$ 和最小的数 $\beta$ .

解 已知不等式等价于

$$(n + \alpha)\ln\left( 1 + \frac{1}{n} \right) \leq 1 \leq (n + \beta)\ln\left( 1 + \frac{1}{n} \right),$$

所以

$$\alpha \leq \frac{1}{\ln\left( 1 + \frac{1}{n} \right)} - n \leq \beta.$$

令 $f(x) = \frac{1}{\ln(1 + x)} - \frac{1}{x},x \in \lbrack 0,1\rbrack$ ，则

$$f'(x) = - \frac{\frac{1}{1 + x}}{\ln^{2}(1 + x)} + \frac{1}{x^{2}} = \frac{(1 + x)\ln^{2}(1 + x) - x^{2}}{x^{2}(1 + x)\ln^{2}(1 + x)}.$$

再令 $g(x) = (1 + x)\ln^{2}(1 + x) - x^{2},x \in \lbrack 0,1\rbrack$ ，则 $g(0) = 0$ ，且

$$g'(x) = \ln^{2}(1 + x) + 2\ln(1 + x) - 2x,\quad g'(0) = 0,$$

$$g^{''}(x) = \frac{2\ln(1 + x)}{1 + x} + \frac{2}{1 + x} - 2 = \frac{2\lbrack\ln(1 + x) - x\rbrack}{1 + x} < 0,$$

故 $g'(x)$ 在 $\lbrack 0,1\rbrack$ 上严格单调递减，所以 $g'(x) < g'(0) = 0$ 。同理， $g(x)$ 在 $\lbrack 0,1\rbrack$ 上也严格单调递减，故 $g(x) < g(0) = 0$ ，即 $(1 + x)\ln^{2}(1 + x) - x^{2} < 0$ ，从而 $f'(x) < 0(0 < x \leq 1)$ ，因此 $f(x)$ 在 $(0,1\rbrack$ 上也严格单调递减。

令 $x = \frac{1}{n}$ ，则 $\alpha \leq f(x) \leq \beta$

$$\begin{aligned}
 & \max_{\alpha =}\lim_{x \rightarrow 1^{-}}\left\lbrack \frac{1}{\ln(1 + x)} - \frac{1}{x} \right\rbrack = \frac{1}{\ln 2} - 1, \\
 & \min_{\beta =}\lim_{x \rightarrow 0^{+}}\left\lbrack \frac{1}{\ln(1 + x)} - \frac{1}{x} \right\rbrack = \lim_{x \rightarrow 0^{+}}\frac{x - \ln(1 + x)}{x\ln(1 + x)}
\end{aligned}$$

$$\begin{matrix}
 = \lim_{x \rightarrow 0^{+}}\frac{1 - \frac{1}{1 + x}}{\ln(1 + x) + \frac{x}{1 + x}} = \lim_{x \rightarrow 0^{+}}\frac{x}{x + (1 + x)\ln(1 + x)} \\
 = \lim_{x \rightarrow 0^{+}}\frac{1}{1 + \ln(1 + x) + 1} = \frac{1}{2}.
\end{matrix}$$

因此，使不等式对所有的自然数 $n$ 都成立的最大的数 $\alpha$ 为 $\frac{1}{\ln 2} - 1$ ，最小的数 $\beta$ 为 $\frac{1}{2}$ .

例1.5 设函数 $f(x)$ 在区间 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内可导，且 $f(a)f(b) > 0,f(a)f\left( \frac{a + b}{2} \right) < 0$ ，证明：至少存在一点 $\xi \in (a,b)$ ，使得 $f'(\xi) = f(\xi)$ .

证 因为函数 $f(x)$ 在区间 $\lbrack a,b\rbrack$ 上连续， $f(a)f(b) > 0,f(a)f\left( \frac{a + b}{2} \right) < 0$ ，故 $f\left( \frac{a + b}{2} \right)f(b) < 0$ ，则由零点定理知，至少存在点 $x_{1} \in \left( a,\frac{a + b}{2} \right)$ 及 $x_{2} \in \left( \frac{a + b}{2},b \right)$ ，使得 $f(x_{1}) = 0,f(x_{2}) = 0$ 。

作辅助函数 $F(x) = e^{- x}f(x)$ ，则 $F(x)$ 在 $\lbrack x_{1},x_{2}\rbrack$ 上可导，且 $F'(x) = e^{- x}\lbrack f'(x) - f(x)\rbrack$ ，因为 $F(x_{1}) = F(x_{2}) = 0$ ，由罗尔定理知，存在点 $\xi \in (x_{1},x_{2}) \subset (a,b)$ ，使得 $F'(\xi) = 0$ ，从而 $f'(\xi) = f(\xi)$ .

例1.6（1）设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内二阶可导，且 $|f''(x)| \geq m > 0$ （ $m$ 为常数），又 $f(a) = f(b) = 0$ ，证明： $\max_{a \leq x \leq b}|f(x)| \geq \frac{m}{8}(b - a)^{2}$ .

(2) 设函数 $g(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内二阶可导，且 $|g''(x)| \geq 1$ ，则在曲线段 $y = g(x)(a \leq x \leq b)$ 上，存在3个点 $A,B,C$ ，使得 $S_{\bigtriangleup ABC} \geq \frac{(b - a)^{3}}{16}$ .

证（1）因函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续，则 $|f(x)|$ 在 $\lbrack a,b\rbrack$ 上连续，故存在 $x_{0} \in \lbrack a,b\rbrack$ ，使

$$\max_{a \leq x \leq b}|f(x)| = |f(x_{0})|.$$

由于 $f(a) = f(b) = 0$ ，且 $f(x)$ 在 $\lbrack a,b\rbrack$ 上不是常数，故 $x_{0} \neq a,x_{0} \neq b$ ，即 $x_{0} \in (a,b)$ .从而， $f(x)$ 在点 $x_{0}$ 处取得极值，因此 $f'(x_{0}) = 0.$ 由泰勒公式， $\forall x \in (a,b)$ ，恒有

$$f(x) = f(x_{0}) + \frac{1}{2}f^{''}(\xi)(x - x_{0})^{2},$$

其中 $\xi$ 在 $x$ 与 $x_{0}$ 之间，故

$$\mid f(x_{0}) - f(x) \mid \geq \frac{m}{2}(x - x_{0})^{2}.$$

分别令 $x = a$ 和 $x = b$ ，利用 $f(a) = f(b) = 0$ ，得

$$\mid f(x_{0}) \mid \geq \frac{m}{2}(x_{0} - a)^{2},\quad \mid f(x_{0}) \mid \geq \frac{m}{2}(b - x_{0})^{2},$$

从而， $|f(x_{0})| \geq \max\left\{ \frac{m}{2}(x_{0} - a)^{2},\frac{m}{2}(b - x_{0})^{2} \right\} \geq \frac{m}{8}(b - a)^{2}.$

(2) 方法 1 令

$$\varphi(x) = \frac{g(b) - g(a)}{b - a}(x - a) + g(a) - g(x),$$

则 $\varphi(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内二阶可导，且 $|\varphi''(x)| = |g''(x)| \geq 1,\varphi(a) = \varphi(b) = 0$ ，由 (1) 知，存在 $x_{0} \in (a,b)$ ，使得

$$\mid \varphi(x_{0}) \mid \geq \frac{1}{8}(b - a)^{2}.$$

令 $\bigtriangleup ABC$ 的顶点为 $A(a,g(a)),B(b,g(b)),C(x_{0},g(x_{0}))$ ，设联结 $AB$ 的直线与 $x$ 轴正向的夹角为 $\theta$ ，则点 $C$ 到直线 $AB$ 的距离

$$h = |\cos\theta||\varphi(x_{0})| \geq \frac{b - a}{\overline{AB}} \cdot \frac{(b - a)^{2}}{8},$$

故 $\bigtriangleup ABC$ 的面积 $= \frac{1}{2}\overline{AB} \cdot h \geq \frac{1}{16}(b - a)^{3}$ .

方法2 令

$$G(x) = \frac{1}{2}\left| \begin{matrix}
1 & 1 & 1 \\
a & b & x \\
g(a) & g(b) & g(x)
\end{matrix} \right|,\quad a \leq x \leq b,$$

则 $G(a) = G(b) = 0,|G''(x)| = \left| \frac{1}{2}(b - a)g''(x) \right| \geq \frac{b - a}{2}$ , 由(1)知, 存在 $x_{0} \in (a,b)$ , 使得

$$\mid G(x_{0}) \mid = \max_{a \leq x \leq b} \mid G(x) \mid \geq \frac{b - a}{2} \cdot \frac{(b - a)^{2}}{8} = \frac{(b - a)^{3}}{16},$$

而 $|G(x_{0})|$ 在几何上表示以 $A(a,g(a)),B(b,g(b)),C(x_{0},g(x_{0}))$ 为顶点的三角形面积.

例1.7 已知函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上三阶可导，且 $f(0) = - 1,f(1) = 0$ ， $f'(0) = 0$ ，证明： $\forall x \in (0,1),\exists\xi \in (0,1)$ ，使 $f(x) = - 1 + x^{2} + \frac{x^{2}(x - 1)}{3!}f'''(\xi)$ .

证 $\forall x \in (0,1)$ ，作函数 $g(t) = f(t) + 1 - t^{2} - \frac{f(x) + 1 - x^{2}}{x^{2}(x - 1)}t^{2}(t - 1),$ $t \in \lbrack 0,1\rbrack$ . 因为函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上三阶可导， $f(0) = - 1,f(1) = 0$ ，故 $g(x) = g(0) = g(1) = 0$ ，从而 $\exists\xi_{1} \in (0,x),\xi_{2} \in (x,1)$ ，使得 $g'(\xi_{1}) = g'(\xi_{2}) = 0$ ，且 $0 < \xi_{1} < x < \xi_{2} < 1$ ，同时

$$g'(t) = f'(t) - 2t - \frac{f(x) + 1 - x^{2}}{x^{2}(x - 1)}(3t^{2} - 2t),$$

由 $f'(0) = 0$ 知， $g'(0) = 0$ 。由 $g'(0) = g'(\xi_{1}) = 0$ 知， $\exists\eta_{1} \in (0,\xi_{1})$ ，使得 $g''(\eta_{1}) = 0$ ；由 $g'(\xi_{1}) = g'(\xi_{2}) = 0$ 和 $\xi_{1} < \xi_{2}$ 知， $\exists\eta_{2} \in (\xi_{1},\xi_{2})$ ，使得 $g''(\eta_{2}) = 0$ ；再由 $g''(\eta_{1}) = g''(\eta_{2}) = 0$ 知， $\exists\xi \in (\eta_{1},\eta_{2})$ ，使得 $g'''(\xi) = 0$ 。

又 $g''(t) = f''(t) - 2 - \frac{f(x) + 1 - x^{2}}{x^{2}(x - 1)}(6t - 2),$

$$g^{'''}(t) = f^{'''}(t) - 6\frac{f(x) + 1 - x^{2}}{x^{2}(x - 1)},$$

由 $g'''(\xi) = 0$ ，得 $f'''(\xi) = 6\frac{f(x) + 1 - x^{2}}{x^{2}(x - 1)}$ ，即 $f(x) = - 1 + x^{2} + \frac{x^{2}(x - 1)}{3!}f'''(\xi).$

例1.8 设函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上二阶可导，且满足 $|f''(x)| \leq 1,f(x)$ 在区间 $(0,1)$ 内取得最大值 $\frac{1}{4}$ . 证明： $|f(0)| + |f(1)| \leq 1$ .

证 设函数 $f(x)$ 在区间(0,1)内点 $x_{0}$ 处取得最大值 $\frac{1}{4}$ ，则 $f'(x_{0}) = 0$ . 由泰勒公式知

$$f(0) = f\left( x_{0} \right) - f'\left( x_{0} \right)x_{0} + \frac{1}{2}f^{''}\left( \xi_{1} \right)x_{0}^{2},\quad 0 < \xi_{1} < x_{0},$$

$$f(1) = f(x_{0}) + f'(x_{0})(1 - x_{0}) + \frac{1}{2}f^{''}(\xi_{2})(1 - x_{0})^{2},\quad x_{0} < \xi_{2} < 1.$$

因为 $|f''(x)| \leq 1$ ，所以

$$\mid f(0) \mid + \mid f(1) \mid \leq \frac{1}{2} + \frac{1}{2}\lbrack x_{0}^{2} + (1 - x_{0})^{2}\rbrack.$$

又当 $0 < x_{0} < 1$ 时， $x_{0}^{2} + (1 - x_{0})^{2} = 2\left( x_{0} - \frac{1}{2} \right)^{2} + \frac{1}{2} \leq 1$ ，所以，结论成立。

例 1.9 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 内二阶可导，且 $f(x)$ 和 $f''(x)$ 在 $( - \infty, + \infty)$ 内有界，证明： $f'(x)$ 在 $( - \infty, + \infty)$ 内有界。

证 依题意, 存在正常数 $M_{0},M_{2}$ , 使得 $\forall x \in ( - \infty, + \infty)$ , 恒有

$$\mid f(x) \mid \leq M_{0},\quad \mid f^{''}(x) \mid \leq M_{2}.$$

由泰勒公式，有

$f(x + 1) = f(x) + f'(x) + \frac{1}{2!}f''(\xi)$ ，其中 $\xi$ 介于 $x$ 与 $x + 1$ 之间，

整理得 $f'(x) = f(x + 1) - f(x) - \frac{1}{2}f^{''}(\xi)$ ，所以，

$$\mid f'(x) \mid \leq \mid f(x + 1) \mid + \mid f(x) \mid + \frac{1}{2} \mid f^{''}(\xi) \mid \leq 2M_{0} + \frac{M_{2}}{2}.$$

所以，函数 $f'(x)$ 在 $( - \infty, + \infty)$ 内有界.

例 1.10 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 内三阶可导，且 $f(x)$ 和 $f'''(x)$ 在 $( - \infty, + \infty)$ 内有界，证明： $f'(x)$ 和 $f''(x)$ 在 $( - \infty, + \infty)$ 内有界。

证 依题意, 存在正常数 $M_{0},M_{3}$ , 使得 $\forall x \in ( - \infty, + \infty)$ , 恒有

$$\mid f(x) \mid \leq M_{0},\quad \mid f^{'''}(x) \mid \leq M_{3}.$$

由泰勒公式，有

$f(x + 1) = f(x) + f'(x) + \frac{1}{2!}f''(x) + \frac{1}{3!}f'''(\xi)$ , 其中 $\xi$ 介于 $x$ 与 $x + 1$ 之间,

$f(x - 1) = f(x) - f'(x) + \frac{1}{2!}f''(x) - \frac{1}{3!}f'''(\eta)$ , 其中 $\eta$ 介于 $x$ 与 $x - 1$ 之间,

上述两式相加，整理得

$$f^{''}(x) = f(x + 1) - 2f(x) + f(x - 1) - \frac{1}{6}\lbrack f^{'''}(\xi) - f^{'''}(\eta)\rbrack,$$

所以，