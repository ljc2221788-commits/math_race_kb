# 卡片: zhidao_vol1_ch002_p3
来源书名: 《大学数学竞赛指导》
章节: 高等数学
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & \left| \int_{0}^{1}f(x)dx \right| \leq \int_{0}^{1}|f(x)|dx = \int_{0}^{\frac{1}{2}}|f(x)|dx + \int_{\frac{1}{2}}^{1}|f(x)|dx \\
 & \quad \leq \int_{0}^{\frac{1}{2}}kxdx + \int_{\frac{1}{2}}^{1}k(1 - x)dx = \frac{k}{4} = \frac{1}{4}\max_{x \in \lbrack 0,1\rbrack}\{|f'(x)|\}.
\end{aligned}
$$
- $\left| \int_{a}^{b}f(x)dx \right| \leq \frac{(b - a)^{2}}{4}\max_{x \in \lbrack a,b\rbrack}\{|f'(x)|\}.$
- $\mid F(b) - F(a) \mid \leq \frac{(b - a)^{2}}{4}\max_{x \in \lfloor a,b\rfloor}\{ \mid f'(x) \mid \}.$
- $\max_{x \in \lbrack a,b\rbrack}\{ \mid f'(x) \mid \} \geq \frac{4}{(b - a)^{2}} \mid F(b) - F(a) \mid .$
- $f'(a) = f'(b) = 0,$
- $f^{''}(c) \geq \frac{4}{(b - a)^{2}}|f(b) - f(a)|.$
- $f(x) = f(a) + \frac{f^{''}(\xi_{1})}{2!}(x - a)^{2},\quad a < \xi_{1} < x,$
- $f(x) = f(\dot{b}) + \frac{f^{''}(\xi_{2})}{2!}(x - b)^{2},\quad x < \xi_{2} < b.$
- $f\left( \frac{a + b}{2} \right) = f(a) + \frac{f^{''}(\xi_{1})}{2!}\left( \frac{b - a}{2} \right)^{2},a < \xi_{1} < \frac{a + b}{2},$
- $f\left( \frac{a + b}{2} \right) = f(b) + \frac{f^{''}(\xi_{2})}{2!}\left( \frac{a - b}{2} \right)^{2},\frac{a + b}{2} < \xi_{2} < b.$
- $0 = f(a) - f(b) + \frac{1}{2!}\left( \frac{b - a}{2} \right)^{2}\left\lbrack f^{''}(\xi_{1}) - f^{''}(\xi_{2}) \right\rbrack,$
- $\frac{2! \times 2^{2}}{(b - a)^{2}}|f(b) - f(a)| = |f^{''}(\xi_{1}) - f^{''}(\xi_{2})| \leq |f^{''}(\xi_{1})| + |f^{''}(\xi_{2})|$
- $\leq 2\max\left\{ \mid f^{''}(\xi_{1}) \mid , \mid f^{''}(\xi_{2}) \mid \right\} = 2 \mid f^{''}(c) \mid .$
- $f^{''}(c) \geq \frac{4}{(b - a)^{2}}|f(b) - f(a)|,\quad a < c < b.$
- $f^{(k)}(a) = f^{(k)}(b) = 0,\quad k = 1,2,\ldots,n - 1,$
- $f^{(n)}(c) \geq \frac{2^{n - 1} \cdot n!}{(b - a)^{n}}|f(b) - f(a)|.$
- $\left\lbrack e^{x}f(x) \right\rbrack' = g(x)e^{x},$
- $e^{x}f(x) = \int_{a}^{x}g(x)e^{x}dx + C.$
- $\mid f(x) \mid \leq \varepsilon(1 - e^{a - x}) + \mid C \mid e^{- x}.$
- $\left( 1 + \frac{1}{2n + 1} \right)\left( 1 + \frac{1}{n} \right)^{n} < e < \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n}.$

## 二级结论与解题套路
- 注（1）在本题中，区间 $\lbrack 0,1\rbrack$ 是非本质的，如果将区间 $\lbrack 0,1\rbrack$ 改为 $\lbrack a,b\rbrack$ 的话，问题可重新表述为：函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上有连续的导数，且 $f(a) = f(b) = 0$ 则有
- (2) 若 $F'(x) = f(x)$ ，上述结论又可表示为
- 证 方法 1 欲证右端不等式, 即证
- 方法 2 欲证题中不等式, 只需证
- 解 方法1 令 $G(x,y,z) = (x^{2}y + y^{2}z + z^{2}x)^{2} + (x - y + z)$ ，则其在点 $(0,0,0)$ 处的切平面的法向量为
- 方法2 方法1所得的 $\pi$ 的方程写成 $z = y - x$ ，将其代入到 $u(x,y,z)$ 中得 $u(x,y) = (x - 2)^{2} + (x + 3)^{2} + 2(y - 1)^{2} + (y - x - 2)^{2} + (y - x + 2)^{2}$

## 典型例题一句话思路索引 (书名 | 章节)
- 例1.20 设函数 $f(x)$ 在 $(0, + \infty)$ 内可微，且 $\lim_{x \rightarrow + \infty}\lbrack f(x) + f'(x)\rbrack = 0$ ， — 明： $\lim_{x \rightarrow + \infty}f(x) = 0$ [《大学数学竞赛指导》 | 高等数学]
- 例1.21 设 $n$ 为自然数，试证 — $$\left( 1 + \frac{1}{2n + 1} \right)\left( 1 + \frac{1}{n} \right)^{n} < e < \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n}.$$ [《大学数学竞赛指导》 | 高等数学]
- 例1.22 设 $z = z(x,y)$ 二阶连续可微，并且满足方程 — 将 $x,y$ 看成自变量， $u,v$ 看成中间变量，利用链式法则，得 [《大学数学竞赛指导》 | 高等数学]
- 例1.23 在曲面 $(x^{2}y + y^{2}z + z^{2}x)^{2} + (x - y + z) = 0$ 上点 $(0,0,0)$ 处的切平面 $\pi$ 内求一点 $P$ ，使点 $P$ 到点 $A(2,1,2)$ 和点 $B( - 3,1, - 2)$ 的距离的平方和为最小值 — 方法1 令 $G(x,y,z) = (x^{2}y + y^{2}z + z^{2}x)^{2} + (x - y + z)$ ，则其在点 $(0,0,0)$ 处的切平面的法向量为 [《大学数学竞赛指导》 | 高等数学]

---
*字符数: 11749 | 切片: zhidao_vol1_ch002_p3*