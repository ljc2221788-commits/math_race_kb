chars=11593 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 曲线积分与曲面积分 第3讲 | part=4/6
$$\mid x_{n - 1} + 2x_{n} - 3a \mid = \mid 2(x_{n} - a) + (x_{n - 1} - a) \mid < \varepsilon.$$

因 $|2(x_{n} - a) + (x_{n - 1} - a)| \geq |2(x_{n} - a)| - |x_{n - 1} - a|$ , 故有

$$\mid x_{n} - a \mid < \frac{\varepsilon}{2} + \frac{1}{2} \mid x_{n - 1} - a \mid ,\quad n = N,N + 1,\ldots.$$

于是，有

$$\mid x_{N + 1} - a \mid < \frac{\varepsilon}{2} + \frac{1}{2} \mid x_{N} - a \mid ,\quad \mid x_{N + 2} - a \mid < \frac{\varepsilon}{2} + \frac{1}{2} \mid x_{N + 1} - a \mid ,\ldots,$$

$$\mid x_{N + k} - a \mid < \frac{\varepsilon}{2} + \frac{1}{2} \mid x_{N + k - 1} - a \mid ,$$

从而 $|x_{N + k} - a| < \frac{\varepsilon}{2}\sum_{i = 1}^{k}\frac{1}{2^{i - 1}} + \frac{1}{2^{k}}|x_{N} - a| < \frac{\varepsilon}{2} + \frac{1}{2^{k}}|x_{N} - a|$

故当 $k$ 充分大时，由 $\frac{1}{2^{k}}|x_{N} - a| < \frac{\varepsilon}{2}$ 可得 $|x_{N + k} - a| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon$ ，这说明 $\{ x_{n}\}$ 收敛.

(2) $\{ x_{n}\}$ 未必收敛. 例如, 取 $x_{n} = ( - 1)^{n},n = 1,2,\cdots$ , 则

$$y_{n} = x_{n - 1} + x_{n} = 0,\quad n = 2,3,\ldots.$$

此时， $\{ y_{n}\}$ 收敛，但 $\{ x_{n}\}$ 不收敛.

方法2（1）设 $\lim_{n \rightarrow \infty}y_{n} = 3a$ ，由 $y_{n} = x_{n - 1} + 2x_{n}$ 知， $( - 2)^{n - 1}y_{n} = ( - 2)^{n - 1}$ $x_{n - 1} - ( - 2)^{n}x_{n}$ ，于是

所以

$$\begin{aligned}
 & \sum_{k = 2}^{n}( - 2)^{k - 1}y_{k} = \sum_{k = 2}^{n}\lbrack( - 2)^{k - 1}x_{k - 1} - ( - 2)^{k}x_{k}\rbrack = - 2x_{1} - ( - 2)^{n}x_{n}. \\
 & \quad\quad\text{以}\quad\quad x_{n} = \frac{- 2x_{1} - \sum_{k = 2}^{n}( - 2)^{k - 1}y_{k}}{( - 2)^{n}},\quad n = 2,3,\ldots,
\end{aligned}$$

从而由施托尔茨(Stolz)公式知

$$\begin{aligned}
\lim_{n \rightarrow \infty}x_{2n} & = \lim_{n \rightarrow \infty}\frac{- 2x_{1} - \sum_{k = 2}^{2n}( - 2)^{k - 1}y_{k}}{2^{2n}} \\
 & = \lim_{n \rightarrow \infty}\frac{- ( - 2)^{2n - 1}y_{2n} - ( - 2)^{2n - 2}y_{2n - 1}}{2^{2n} - 2^{2n - 2}} \\
 & = \lim_{n \rightarrow \infty}\frac{2y_{2n} - y_{2n - 1}}{3} = a.
\end{aligned}$$

同理可证 $\lim_{n \rightarrow \infty}x_{2n - 1} = a.$ 所以， $\lim_{n \rightarrow \infty}x_{n} = a.$

注 施托尔茨公式 (1) 设 $\{ x_{n}\}$ 严格单调增加，且 $\lim_{n \rightarrow \infty}x_{n} = + \infty$ ，如果

$$\lim_{n \rightarrow \infty}\frac{y_{n} - y_{n - 1}}{x_{n} - x_{n - 1}} = a(a \in \mathbb{R}),\quad + \infty\text{或} - \infty,$$

则

$$\lim_{n \rightarrow \infty}\frac{y_{n}}{x_{n}} = \lim_{n \rightarrow \infty}\frac{y_{n} - y_{n - 1}}{x_{n} - x_{n - 1}}.$$

(2) 设 $\{ x_{n}\}$ 严格单调减少，且 $\lim_{n \rightarrow \infty}x_{n} = \lim_{n \rightarrow \infty}y_{n} = 0$ ，如果

$$\lim_{n \rightarrow \infty}\frac{y_{n} - y_{n - 1}}{x_{n} - x_{n - 1}} = a(a \in \mathbb{R}),\quad + \infty\text{或} - \infty,$$

则

$$\lim_{n \rightarrow \infty}\frac{y_{n}}{x_{n}} = \lim_{n \rightarrow \infty}\frac{y_{n} - y_{n - 1}}{x_{n} - x_{n - 1}}.$$

例 4.3 设 $x_{1} > 0,x_{n + 1} = x_{n}^{2} + x_{n}(n = 1,2,\cdots)$ ，试计算：

$$\lim_{n \rightarrow \infty}\left( \frac{1}{x_{1} + 1} + \frac{1}{x_{2} + 1} + \ldots + \frac{1}{x_{n} + 1} \right).$$

解 由 $x_{n + 1} = x_{n}(x_{n} + 1)$ 知

$$\frac{1}{x_{n} + 1} = \frac{x_{n}}{x_{n + 1}} = \frac{x_{n}^{2}}{x_{n + 1}x_{n}} = \frac{x_{n + 1} - x_{n}}{x_{n + 1}x_{n}} = \frac{1}{x_{n}} - \frac{1}{x_{n + 1}},$$

于是

$$\begin{aligned}
S_{n} & = \frac{1}{x_{1} + 1} + \frac{1}{x_{2} + 1} + \ldots + \frac{1}{x_{n} + 1} \\
 & = \left( \frac{1}{x_{1}} - \frac{1}{x_{2}} \right) + \left( \frac{1}{x_{2}} - \frac{1}{x_{3}} \right) + \ldots + \left( \frac{1}{x_{n}} - \frac{1}{x_{n + 1}} \right) = \frac{1}{x_{1}} - \frac{1}{x_{n + 1}}.
\end{aligned}$$

因为 $x_{1} > 0$ ，则由 $x_{n + 1} = x_{n}(x_{n} + 1) > x_{n} > 0$ 知，数列 $\{ x_{n}\}$ 递增，从而 $\left\{ \frac{1}{x_{n}} \right\}$ 递减，且有下界0，所以数列 $\left\{ \frac{1}{x_{n}} \right\}$ 收敛.记 $\lim_{n \rightarrow \infty}\frac{1}{x_{n}} = A$ ，若 $A \neq 0$ ，则由 $\frac{1}{x_{n} + 1} = \frac{1}{x_{n}}$ $- \frac{1}{x_{n + 1}}$ 两边取极限知 $\frac{A}{1 + \frac{1}{A}} = A - A$ ，这是不可能成立的，所以必然有 $A = 0$ 因此

$$\lim_{n \rightarrow \infty}S_{n} = \lim_{n \rightarrow \infty}\left( \frac{1}{x_{1}} - \frac{1}{x_{n}} \right) = \frac{1}{x_{1}} - A = \frac{1}{x_{1}}.$$

例 4.4 设 $x_{1} > 0,x_{n + 1} = \frac{3(1 + x_{n})}{3 + x_{n}}(n = 1,2,\cdots)$ ，求 $\lim_{n \rightarrow \infty}x_{n}$ .

解 方法1 易知 $x_{n} > 0(n = 1,2,\ldots)$ , 若极限 $\lim_{n \rightarrow \infty}x_{n}$ 存在, 记 $a = \lim_{n \rightarrow \infty}x_{n}$ , 由极限的保号性知 $a = \lim_{n \rightarrow \infty}x_{n} \geq 0$ . 再对 $x_{n + 1} = \frac{3(1 + x_{n})}{3 + x_{n}}$ 两边取极限知

$$a = \frac{3(1 + a)}{3 + a}.$$

解得 $a = \sqrt{3}$

往证 $\lim_{n \rightarrow \infty}x_{n} = \sqrt{3}$ 事实上

$$\begin{aligned}
|x_{n} - \sqrt{3}| & = \left| \frac{3(1 + x_{n - 1})}{3 + x_{n - 1}} - \sqrt{3} \right| = \frac{(3 - \sqrt{3})|x_{n - 1} - \sqrt{3}|}{3 + x_{n - 1}} \\
 & \leq \frac{3 - \sqrt{3}}{3}|x_{n - 1} - \sqrt{3}| \leq \ldots \leq \left( \frac{3 - \sqrt{3}}{3} \right)^{n - 1}|x_{1} - \sqrt{3}|,
\end{aligned}$$

因为 $\lim_{n \rightarrow \infty}\left( \frac{3 - \sqrt{3}}{3} \right)^{n - 1} = 0$ ，由夹逼定理知， $\lim_{n \rightarrow \infty}|x_{n} - \sqrt{3}| = 0$ ，所以 $\lim_{n \rightarrow \infty}x_{n} = \sqrt{3}$

方法2 前同方法1. 再证 $\{ x_{n}\}$ 收敛.

(1) 当 $0 < x_{1} \leq \sqrt{3}$ 时，设 $0 < x_{n} \leq \sqrt{3}$ ，则

$$0 < x_{n + 1} = \frac{3(1 + x_{n})}{3 + x_{n}} = 3 - \frac{6}{3 + x_{n}} \leq 3 - \frac{6}{3 + \sqrt{3}} = \sqrt{3},$$

则 $\{ x_{n}\}$ 有上界.

又 $x_{n + 1} - x_{n} = \frac{3(1 + x_{n})}{3 + x_{n}} - x_{n} = \frac{3 - x_{n}^{2}}{3 + x_{n}} \geq 0$ ，即 $\{ x_{n}\}$ 单调增加.因此， $\{ x_{n}\}$ 单调增加有上界，所以 $\{ x_{n}\}$ 收敛.

(2) 当 $x_{1} > \sqrt{3}$ 时，设 $x_{n} > \sqrt{3}$ ，则

$$x_{n + 1} = \frac{3(1 + x_{n})}{3 + x_{n}} = 3 - \frac{6}{3 + x_{n}} \geq 3 - \frac{6}{3 + \sqrt{3}} = \sqrt{3},$$

即 $\{ x_{n}\}$ 有下界.

又 $x_{n + 1} - x_{n} = \frac{3(1 + x_{n})}{3 + x_{n}} - x_{n} = \frac{3 - x_{n}^{2}}{3 + x_{n}} < 0$ ，即 $\{ x_{n}\}$ 单调减少.因此， $\{ x_{n}\}$ 单调减少有下界，所以 $\{ x_{n}\}$ 收敛.

方法3 前同方法1.再证 $\lim_{n \rightarrow \infty}x_{n} = \sqrt{3}$ 事实上，由 $\{ x_{n}\}$ 的通项公式容易得出

$$\frac{x_{n} - \sqrt{3}}{x_{n} + \sqrt{3}} = \frac{3 - \sqrt{3}}{3 + \sqrt{3}} \cdot \frac{x_{n - 1} - \sqrt{3}}{x_{n - 1} + \sqrt{3}}.$$

记 $y_{n} = \frac{x_{n} - \sqrt{3}}{x_{n} + \sqrt{3}},n = 1,2,\ldots$ ，则 $y_{n} = qy_{n - 1},n = 2,3,\ldots$ ，其中 $q = \frac{3 - \sqrt{3}}{3 + \sqrt{3}}$ . 于是， $\{ y_{n}\}$ 是公比为 $q$ 的等比数列，由于 $0 < q < 1$ ，所以 $\lim_{n \rightarrow \infty}y_{n} = 0$ . 从而

$$\lim_{n \rightarrow \infty}x_{n} = \lim_{n \rightarrow \infty}\sqrt{3}\frac{1 + y_{n}}{1 - y_{n}} = \sqrt{3}.$$

注 在方法3中，因为 $\frac{x_{n} - \sqrt{3}}{x_{n} + \sqrt{3}} = \frac{3 - \sqrt{3}}{3 + \sqrt{3}} \cdot \frac{x_{n - 1} - \sqrt{3}}{x_{n - 1} + \sqrt{3}}$ ，所以易知级数 $\sum_{n = 1}^{\infty}\frac{x_{n} - \sqrt{3}}{x_{n} + \sqrt{3}}$ 绝对收敛，从而由级数收敛的必要条件知 $\lim_{n \rightarrow \infty}\frac{x_{n} - \sqrt{3}}{x_{n} + \sqrt{3}} = 0$ ，所以 $\lim_{n \rightarrow \infty}x_{n} = \sqrt{3}.$

例 4.5 已知 $a_{0} + a_{1} + \cdots + a_{k} = 0$ ，证明：

$$\lim_{n \rightarrow \infty}(a_{0}\sqrt{n} + a_{1}\sqrt{n + 1} + \ldots + a_{k}\sqrt{n + k}) = 0.$$

证 依题意知 $a_{0} = - a_{1} - \ldots - a_{k}$ ，于是

$$\begin{aligned}
\text{原式} & = \lim_{n \rightarrow \infty}\left\lbrack a_{1}(\sqrt{n + 1} - \sqrt{n}) + \ldots + a_{k}(\sqrt{n + k} - \sqrt{n}) \right\rbrack \\
 & = \lim_{n \rightarrow \infty}\left\lbrack a_{1}\frac{1}{\sqrt{n + 1} + \sqrt{n}} + \ldots + a_{k}\frac{k}{\sqrt{n + k} + \sqrt{n}} \right\rbrack = 0.
\end{aligned}$$

例4.6 设 $a_{1},b_{1}$ 是任意取定的实数，令

$$a_{n} = \int_{0}^{1}\max(b_{n - 1},x)dx,\quad b_{n} = \int_{0}^{1}\min(a_{n - 1},x)dx,\quad n = 2,3,4,\ldots,$$

证明数列 $\{ a_{n}\},\{ b_{n}\}$ 都收敛，并求 $\lim_{n \rightarrow \infty}a_{n}$ 和 $\lim_{n \rightarrow \infty}b_{n}$

证 先求两数列的界. 因为

$$a_{n} \geq \int_{0}^{1}xdx = \frac{1}{2},\quad b_{n} \leq \int_{0}^{1}xdx = \frac{1}{2},\quad n = 2,3,4,\ldots,$$

利用上述结果,进一步有

$$\begin{aligned}
a_{n + 1} & = \int_{0}^{1}\max(b_{n},x)dx = \int_{0}^{\frac{1}{2}}\max(b_{n},x)dx + \int_{\frac{1}{2}}^{1}\max(b_{n},x)dx \\
 & \leq \int_{0}^{\frac{1}{2}}\frac{1}{2}dx + \int_{\frac{1}{2}}^{1}xdx = \frac{5}{8},\quad n = 2,3,4,\ldots, \\
b_{n + 1} & = \int_{0}^{1}\min(a_{n},x)dx = \int_{0}^{\frac{1}{2}}\min(a_{n},x)dx + \int_{\frac{1}{2}}^{1}\min(a_{n},x)dx \\
 & \geq \int_{0}^{\frac{1}{2}}xdx + \int_{\frac{1}{2}}^{1}\frac{1}{2}dx = \frac{3}{8},\quad n = 2,3,4,\ldots,
\end{aligned}$$

所以

$$\frac{1}{2} \leq a_{n} \leq \frac{5}{8},\quad\frac{3}{8} \leq b_{n} \leq \frac{1}{2},\quad n = 3,4,5,\ldots.$$

又

$$\begin{aligned}
a_{n + 1} & = \int_{0}^{b_{n}}\max(b_{n},x)dx + \int_{b_{n}}^{1}\max(b_{n},x)dx = \int_{0}^{b_{n}}b_{n}dx + \int_{b_{n}}^{1}xdx \\
 & = \frac{1}{2} + \frac{b_{n}^{2}}{2},\quad n = 3,4,5,\ldots, \\
b_{n + 1} & = \int_{0}^{a_{n}}\min(a_{n},x)dx + \int_{a_{n}}^{1}\min(a_{n},x)dx = \int_{0}^{a_{n}}xdx + \int_{a_{n}}^{1}a_{n}dx \\
 & = a_{n} - \frac{a_{n}^{2}}{2},\quad n = 3,4,5,\ldots,
\end{aligned}$$

即有

$$2a_{n + 1} = 1 + b_{n}^{2},\quad 2b_{n + 1} = 2a_{n} - a_{n}^{2},\quad n = 3,4,5,\ldots,$$

于是，当 $n = 4,5,6,\ldots$ 时，有

$$a_{n + 2} - a_{n + 1} = \frac{1}{2}(b_{n + 1}^{2} - b_{n}^{2}),$$

$$b_{n + 1} - b_{n} = \frac{1}{2}(a_{n} - a_{n - 1})\lbrack 2 - (a_{n} + a_{n - 1})\rbrack.$$

从而

$$\begin{aligned}
a_{n + 2} - a_{n + 1} & = \frac{1}{2}(b_{n + 1} + b_{n})(b_{n + 1} - b_{n}) \\
 & = \frac{1}{4}(b_{n + 1} + b_{n})(a_{n} - a_{n - 1})\lbrack 2 - (a_{n} + a_{n - 1})\rbrack,
\end{aligned}$$

由 $\frac{1}{2} \leq a_{n} \leq \frac{5}{8},\frac{3}{8} \leq b_{n} \leq \frac{1}{2},n = 3,4,5,\cdots,$ 知，

$$\frac{3}{4} \leq b_{n + 1} + b_{n} \leq 1,\quad\frac{3}{4} \leq 2 - (a_{n} + a_{n - 1}) \leq 1,$$

因此

$$\mid a_{n + 2} - a_{n + 1} \mid \leq \frac{1}{4} \mid a_{n} - a_{n - 1} \mid ,\quad n = 4,5,6,\ldots.$$

反复利用上式可得

$$\mid a_{2m} - a_{2m - 1} \mid \leq \frac{1}{4^{m - 2}} \mid a_{4} - a_{3} \mid ,\quad \mid a_{2m + 1} - a_{2m} \mid \leq \frac{1}{4^{m - 2}} \mid a_{5} - a_{4} \mid ,$$

$m = 3,4,5,\ldots.$

当记 $A = \max\{|a_{5} - a_{4}|,|a_{4} - a_{3}|\},k = \left\lbrack \frac{n}{2} \right\rbrack - 2$ 时，则有

$$\mid a_{n} - a_{n - 1} \mid \leq \frac{A}{4^{k}},\quad n = 6,7,8,\ldots,$$

因此，对任意的 $m > n$ ，记 $l = \left\lbrack \frac{m}{2} \right\rbrack - 2,k = \left\lbrack \frac{n}{2} \right\rbrack - 2$ ，则有

$$\begin{aligned}
|a_{m} - a_{n}| & = |(a_{m} - a_{m - 1}) + (a_{m - 1} - a_{m - 2}) + \ldots + (a_{n + 1} - a_{n})| \\
 & = |a_{m} - a_{m - 1}| + |a_{m - 1} - a_{m - 2}| + \ldots + |a_{n + 1} - a_{n}| \\
 & \leq \frac{A}{4^{l}} + \ldots + \frac{A}{4^{k}} < \frac{(m - n)A}{4^{k}},
\end{aligned}$$

因为 $\lim_{n \rightarrow \infty}\frac{(m - n)A}{4^{k}} = \lim_{n \rightarrow \infty}\frac{(m - n)A}{4\left\lbrack \frac{n}{2} \right\rbrack^{- 2}} = 0$ ，所以由柯西极限存在准则，知 $\lim_{n \rightarrow \infty}a_{n}$

存在. 再由 $2b_{n + 1} = 2a_{n} - a_{n}^{2}$ , 可得 $\lim b_{n}$ 也存在.

记 $\lim_{n \rightarrow \infty}a_{n} = a,\lim_{n \rightarrow \infty}b_{n} = b.$ 在式 $2a_{n + 1} = 1 + b_{n}^{2},2b_{n + 1} = 2a_{n} - a_{n}^{2}$ 两边取 $n \rightarrow \infty$ 时的极限，得

$$\left\{ \begin{matrix}
2a = 1 + b^{2}, \\
2b = 2a - a^{2}.
\end{matrix} \right.\ $$

由以上两式得 $2b = (1 + b^{2}) - a^{2}$ ，即有

$$0 = (1 - 2b + b^{2}) - a^{2} = (1 - b)^{2} - a^{2} = \lbrack(1 - b) + a\rbrack\lbrack(1 - b) - a\rbrack,$$

又由于 $a \geq \frac{1}{2}$ 且 $b \leq \frac{1}{2}$ , 故 $(1 - b) + a \geq 1$ , 于是

$$(1 - b) - a = 0\quad\text{或}\quad b = 1 - a,$$

从而 $a = 2 - \sqrt{2}$ ，且 $b = 1 - (2 - \sqrt{2}) = \sqrt{2} - 1$ ，所以

$$\lim_{n \rightarrow \infty}a_{n} = 2 - \sqrt{2},\quad\lim_{n \rightarrow \infty}b_{n} = \sqrt{2} - 1.$$

例 4.7 回答下面的问题,并说明理由(给出证明或举出反例).

(1) 如果级数 $\sum_{n = 1}^{(\infty)}a_{n},\quad\sum_{n = 1}^{(\infty)}b_{n}$ 都收敛，问： $\sum_{n = 1}^{(\infty)}a_{n}b_{n}$ 是否收敛？

(2) 如果级数 $\sum_{n = 1}^{(\infty)}a_{n}$ 收敛， $\sum_{n = 1}^{(\infty)}b_{n}$ 绝对收敛，问： $\sum_{n = 1}^{(\infty)}a_{n}b_{n}$ 是否收敛？