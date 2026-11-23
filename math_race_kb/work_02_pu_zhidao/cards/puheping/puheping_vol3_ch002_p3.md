# 卡片: puheping_vol3_ch002_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 D 全国大学生数学竞赛试题（非数学类）
卷/分册: vol3 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\frac{1}{y}\int_{0}^{y}xf(x)dx = \frac{1}{y}\int_{0}^{y}xdF(x) = \frac{1}{y}xF(x)|_{x = 0}^{x = y} - \frac{1}{y}\int_{0}^{y}F(x)dx = F(y) - \frac{1}{y}\int_{0}^{y}F(x)dx$
- $\lim_{y \rightarrow + \infty}\frac{1}{y}\int_{0}^{y}F(x)dx = \lim_{y \rightarrow + \infty}F(y) = l$
- $e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right) < 1,(\forall t > 0)$
- $F\left( \frac{n}{2} \right) = \int_{0}^{\frac{n}{2}}e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right)dt < \frac{n}{2}$
- $$
\begin{aligned}
F(n) & = \int_{0}^{n}e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right)dt = - \int_{0}^{n}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right){de}^{- t} \\
 & = 1 - e^{- n}\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} \right) + \int_{0}^{n}e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n - 1}}{(n - 1)!} \right)dt
\end{aligned}
$$
- $$
\begin{matrix}
F(n) = \int_{0}^{n}e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right)dt \\
 = 1 - e^{- n}\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} \right) + 1 - e^{- n}\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n - 1}}{(n - 1)!} \right) \\
 + \ldots + 1 - e^{- n}\left( 1 + \frac{n}{1!} \right) + 1 - e^{- n}
\end{matrix}
$$
- $$
\begin{pmatrix}
a_{0} & 0 & \ldots & 0 \\
a_{0} & a_{1} & \ldots & 0 \\
 \vdots & \vdots & \ddots & 0 \\
a_{0} & a_{1} & \ldots & a_{n}
\end{pmatrix} + \begin{pmatrix}
a_{0} & a_{1} & \ldots & a_{n} \\
0 & a_{1} & \ldots & a_{n} \\
0 & \vdots & \ddots & \vdots \\
0 & 0 & 0 & a_{n}
\end{pmatrix} = \begin{pmatrix}
2a_{0} & a_{1} & \ldots & a_{n} \\
a_{0} & 2a_{1} & \ldots & a_{n} \\
 \vdots & \vdots & \vdots & \vdots \\
a_{0} & a_{1} & \ldots & 2a_{n}
\end{pmatrix}
$$
- $(n + 2)\left( 1 + a_{1} + a_{2} + \ldots + a_{n} \right) = (n + 2)\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} \right)$
- $F(n) > n + 1 - \frac{(2 + n)}{2}e^{- n}\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} \right) > n + 1 - \frac{n + 2}{2} = \frac{n}{2},$
- $f(f(x)) = 1 + x^{2} + x^{4} - x^{3} - x^{5}$
- $\lim_{x \rightarrow + \infty}f(x) = \infty$
- $\lim_{x \rightarrow + \infty}f(x) = + \infty$
- $\lim_{x \rightarrow + \infty}f(x) = - \infty$
- $|f(x_{1}) - f(x_{2})| < \frac{\varepsilon}{2},\text{只要}|x_{1} - x_{2}| < \delta(x_{1} \geq 0,x_{2} \geq 0)$
- $x_{1} = 0 < x_{2} < \ldots < x_{m} = 1$
- $\left| f(x_{j} + n) \right| < \frac{\varepsilon}{2},\text{只要}n > N_{j}.$
- $\left| f(x_{j} + n) \right| < \frac{\varepsilon}{2},\text{只要}n > N.(j = 1,2,\ldots,m)$
- $\left| f\left( x_{j} + n \right) - f(x + n) \right| < \frac{\varepsilon}{2}(\forall n = 1,2,\ldots)$
- $\left| f(x_{j} + n) \right| < \frac{\varepsilon}{2},\text{只要}n > N.$
- $|f(x + n)| < \varepsilon,\text{只要}n > N,x \in \lbrack 0,1\rbrack$

## 二级结论与解题套路
- 七、解 方法1 不存在. 假设存在 $\mathbf{R}^{1}$ 中的可微函数 $f(x)$ 使得
- 方法 2 不存在.
- 注意到这里的 N 的选取与点 x 无关，这就证明了函数序列 $\{ f(x + n):n = 1,2,\cdots\}$ 在 $\lbrack 0,1\rbrack$ 上一致收敛于 0.
- 二、证明 方法 1 由 $\lim_{x \rightarrow - \infty}f'(x) = \alpha > 0$ 知必有一个充分大的 $a > x_{0}$ ，使得 $f'(a) > 0$ 。由 $f''(x) > 0$ 知 $y = f(x)$ 是凹函数，
- 也可用反证法. 假设方程 $f(x) = 0$ 在 $( - \infty, + \infty)$ 内有三个实根，不妨设为 $x_{1},x_{2},x_{3}$ ，且 $x_{1} < x_{2} < x_{3}$ ，对 $f(x)$ 在区间 $\lbrack x_{1},x_{2}\rbrack$ 和 $\lbrack x_{2},x_{3}\rbrack$ 上分别应用罗尔定理，则各至少存在一点 $\xi_{1}(x_{1} < \
- ## 方法 2 先证明方程 $f(x) = 0$ 至少有两个实根.
- 因 $f(x)$ 在 $( - \infty, + \infty)$ 上具有二阶导数，故 $f'(x)$ 及 $f''(x)$ 在 $( - \infty, + \infty)$ 均连续，由拉格朗日中值定理知，对于 x \> a 有
- 其中 $a < \xi < x$ ， $a < \eta < x$ ，注意到 $f''(\eta) > 0$ （因为 $f''(x) > 0$ ），则
- 又已知 $f(x_{0}) < 0$ ，由连续函数的中间值定理知，至少存在一点 $x_{1}(x_{0} < x_{1} < b)$ 使得 $f(x_{1}) = 0$ ，即方程 $f(x) = 0$ 在 $(x_{0}, + \infty)$ 上至少有一个根 $x_{1}$ .
- 再证明方程 $f(x) = 0$ 在 $( - \infty, + \infty)$ 只有两个实根，（同方法 1）

## 典型例题一句话思路索引 (书名 | 章节)
- 例17 ） — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]

---
*字符数: 11789 | 切片: puheping_vol3_ch002_p3*