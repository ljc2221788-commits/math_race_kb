# 卡片: zhidao_vol1_ch002_p1
来源书名: 《大学数学竞赛指导》
章节: 高等数学
卷/分册: vol1 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId22.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & 0 = \lim_{x \rightarrow 0}\frac{\ln(1 - x) + \sin x \cdot f(x)}{e^{x^{2}} - 1} \\
 & = \lim_{x \rightarrow 0}\frac{\lbrack\ln(1 - x) + x\rbrack + \sin x\lbrack f(x) - 1\rbrack + \lbrack\sin x - x\rbrack}{x^{2}},
\end{aligned}
$$
- $$
\begin{aligned}
 & \lim_{x \rightarrow 0}\frac{\ln(1 - x) + x}{x^{2}} = - \frac{1}{2},\quad\lim_{x \rightarrow 0}\frac{\sin x - x}{x^{2}} = 0, \\
 & \lim_{x \rightarrow 0}\frac{\sin x\lbrack f(x) - 1\rbrack}{x^{2}} = \lim_{x \rightarrow 0}\frac{f(x) - 1}{x},
\end{aligned}
$$
- $\lim_{x \rightarrow 0}\frac{f(x) - 1}{x} = \frac{1}{2},$
- $\lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = \frac{1}{2}.$
- $$
\begin{aligned}
0 & = \lim_{x \rightarrow 0}\frac{\ln(1 - x) + \sin x \cdot f(x)}{e^{x^{2}} - 1} \\
 & = \lim_{x \rightarrow 0}\frac{- x + x \cdot f(x)}{x^{2}} = \lim_{x \rightarrow 0}\frac{f(x) - 1}{x}.
\end{aligned}
$$
- $\sin x \sim x;\quad\tan x \sim x;\quad 1 - \cos x \sim \frac{x^{2}}{2};$
- $\ln(1 + x) \sim x;\quad e^{x} - 1 \sim x;\quad(1 + x)^{\alpha} \sim \alpha x.$
- $f(x) = e + Ax + Bx^{2} + o(x^{2}),$
- $$
\begin{aligned}
f(x) & = (1 + x)^{\frac{1}{x}} = e^{\frac{1}{x}\ln(1 + x)} \\
 & = e^{\frac{1}{x}\lbrack x - \frac{x^{2}}{2} + \frac{x^{3}}{3} + o(x^{3})\rbrack} = e^{1 - \frac{x}{2} + \frac{x^{2}}{3} + o(x^{2})} \\
 & = e \cdot e^{- \frac{x}{2} + \frac{x^{2}}{3} + o(x^{2})} \\
 & = e \cdot \left\lbrack 1 + \left( - \frac{x}{2} + \frac{x^{2}}{3} + o(x^{2}) \right) + \frac{1}{2!}\left( - \frac{x}{2} + \frac{x^{2}}{3} + o(x^{2}) \right)^{2} + o(x^{2}) \right\rbrack \\
 & = e \cdot \left\lbrack 1 - \frac{x}{2} + \frac{x^{2}}{3} + \frac{1}{2!}\frac{x^{2}}{4} + o(x^{2}) \right\rbrack = e - \frac{e}{2}x + \frac{11}{24}ex^{2} + o(x^{2}).
\end{aligned}
$$
- $f(x) = f(0) + xf'(x\theta(x)).$
- $f(x) = f(0) + xf'(x\theta(x)).$
- $$
\begin{aligned}
\lim_{x \rightarrow 0}\frac{f'(x\theta(x)) - f'(0)}{x} & = \lim_{x \rightarrow 0}\frac{\frac{f(x) - f(0)}{x} - f'(0)}{x} \\
 & = \lim_{x \rightarrow 0}\frac{f(x) - f(0) - xf'(0)}{x^{2}} \\
 & = \lim_{x \rightarrow 0}\frac{f'(x) - f'(0)}{2x} = \frac{f^{''}(0)}{2},
\end{aligned}
$$
- $(n + \alpha)\ln\left( 1 + \frac{1}{n} \right) \leq 1 \leq (n + \beta)\ln\left( 1 + \frac{1}{n} \right),$
- $\alpha \leq \frac{1}{\ln\left( 1 + \frac{1}{n} \right)} - n \leq \beta.$
- $f'(x) = - \frac{\frac{1}{1 + x}}{\ln^{2}(1 + x)} + \frac{1}{x^{2}} = \frac{(1 + x)\ln^{2}(1 + x) - x^{2}}{x^{2}(1 + x)\ln^{2}(1 + x)}.$
- $g'(x) = \ln^{2}(1 + x) + 2\ln(1 + x) - 2x,\quad g'(0) = 0,$
- $g^{''}(x) = \frac{2\ln(1 + x)}{1 + x} + \frac{2}{1 + x} - 2 = \frac{2\lbrack\ln(1 + x) - x\rbrack}{1 + x} < 0,$
- $$
\begin{aligned}
 & \max_{\alpha =}\lim_{x \rightarrow 1^{-}}\left\lbrack \frac{1}{\ln(1 + x)} - \frac{1}{x} \right\rbrack = \frac{1}{\ln 2} - 1, \\
 & \min_{\beta =}\lim_{x \rightarrow 0^{+}}\left\lbrack \frac{1}{\ln(1 + x)} - \frac{1}{x} \right\rbrack = \lim_{x \rightarrow 0^{+}}\frac{x - \ln(1 + x)}{x\ln(1 + x)}
\end{aligned}
$$
- $$
\begin{matrix}
 = \lim_{x \rightarrow 0^{+}}\frac{1 - \frac{1}{1 + x}}{\ln(1 + x) + \frac{x}{1 + x}} = \lim_{x \rightarrow 0^{+}}\frac{x}{x + (1 + x)\ln(1 + x)} \\
 = \lim_{x \rightarrow 0^{+}}\frac{1}{1 + \ln(1 + x) + 1} = \frac{1}{2}.
\end{matrix}
$$
- $\max_{a \leq x \leq b}|f(x)| = |f(x_{0})|.$

## 二级结论与解题套路
- 注（1）等价无穷小代换是指在乘积型极限中，一个无穷小因式可以用与它等价的无穷小因式代替. 在其他形式中使用会导致错误. 如下面的计算中错误地使用了等价无穷小代换：
- 证（1）对于任何非零实数 $x$ ，由拉格朗日中值定理知，存在 $\theta(x)(0 < \theta(x) < 1)$ ，使得
- 如果这样的 $\theta(x)$ 不唯一, 则存在 $\theta_{1}(x)$ 与 $\theta_{2}(x)(\theta_{1}(x) < \theta_{2}(x))$ , 使得 $f'(x\theta_{1}(x)) = f'(x\theta_{2}(x))$ , 由罗尔定理, 存在一点 $\xi$ , 使得 $f''(\xi) = 0$ . 这与 $f''(x) \neq 0$ 矛盾, 所以 $\theta(x)$ 是
- 证 因为函数 $f(x)$ 在区间 $\lbrack a,b\rbrack$ 上连续， $f(a)f(b) > 0,f(a)f\left( \frac{a + b}{2} \right) < 0$ ，故 $f\left( \frac{a + b}{2} \right)f(b) < 0$ ，则由零点定理知，至少存在点 $x_{1} \in \left( a,\frac{a + b}{2} \right)$ 及 $x_{2} \in \le
- 作辅助函数 $F(x) = e^{- x}f(x)$ ，则 $F(x)$ 在 $\lbrack x_{1},x_{2}\rbrack$ 上可导，且 $F'(x) = e^{- x}\lbrack f'(x) - f(x)\rbrack$ ，因为 $F(x_{1}) = F(x_{2}) = 0$ ，由罗尔定理知，存在点 $\xi \in (x_{1},x_{2}) \subset (a,b)$ ，使得 $F'(\xi) = 0$ ，从而
- (2) 方法 1 令
- 又当 $0 < x_{0} < 1$ 时， $x_{0}^{2} + (1 - x_{0})^{2} = 2\left( x_{0} - \frac{1}{2} \right)^{2} + \frac{1}{2} \leq 1$ ，所以，结论成立。

## 典型例题一句话思路索引 (书名 | 章节)
- 例1.1 设函数 $f(x)$ 在点 $x = 0$ 处有定义， $f(0) = 1$ ，且 $\lim_{x \rightarrow 0}\frac{\ln(1 - x) + \sin x \cdot f(x)}{e^{x^{2}} - 1} = 0$ — 明：函数 $f(x)$ 在 $x = 0$ 处可导，并求 $f'(0)$ . [《大学数学竞赛指导》 | 高等数学]
- 例1.2 设函数 $f(x) = (1 + x)^{\frac{1}{x}}(x > 0)$ ， — 明：存在常数 $A,B$ ，使得当 $x \rightarrow 0^{+}$ 时，恒有 [《大学数学竞赛指导》 | 高等数学]
- 例 1.3 设 $f(x)$ 在 $( - \infty, + \infty)$ 内二阶可导，且 $f''(x) \neq 0$ — 明：对于任何非零实数 x，存在唯一的 $\theta(x)(0 < \theta(x) < 1)$ ，使得 [《大学数学竞赛指导》 | 高等数学]
- 例1.4 求使不等式 $\left( 1 + \frac{1}{n} \right)^{n + \alpha} \leq e \leq \left( 1 + \frac{1}{n} \right)^{n + \beta}$ 对所有的自然数 $n$ 都成立的最大的数 $\alpha$ 和最小的数 $\beta$ — 已知不等式等价于 [《大学数学竞赛指导》 | 高等数学]
- 例1.5 设函数 $f(x)$ 在区间 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内可导，且 $f(a)f(b) > 0,f(a)f\left( \frac{a + b}{2} \right) < 0$ ， — 明：至少存在一点 $\xi \in (a,b)$ ，使得 $f'(\xi) = f(\xi)$ . [《大学数学竞赛指导》 | 高等数学]
- 例1.6 （1）设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在 $(a,b)$ 内二阶可导，且 $|f''(x)| \geq m > 0$ （ $m$ 为常数），又 $f(a) = f(b) = 0$ ， — 明： $\max_{a \leq x \leq b}|f(x)| \geq \frac{m}{8}(b - a)^{2}$ . [《大学数学竞赛指导》 | 高等数学]
- 例1.7 已知函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上三阶可导，且 $f(0) = - 1,f(1) = 0$ ， $f'(0) = 0$ ， — 明： $\forall x \in (0,1),\exists\xi \in (0,1)$ ，使 $f(x) = - 1 + x^{2} + \frac{x^{2}(x - 1)}{3!}f'''(\xi)$ . [《大学数学竞赛指导》 | 高等数学]
- 例1.8 设函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上二阶可导，且满足 $|f''(x)| \leq 1,f(x)$ 在区间 $(0,1)$ 内取得最大值 $\frac{1}{4}$ — 明： $|f(0)| + |f(1)| \leq 1$ . [《大学数学竞赛指导》 | 高等数学]
- 例 1.9 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 内二阶可导，且 $f(x)$ 和 $f''(x)$ 在 $( - \infty, + \infty)$ 内有界， — 明： $f'(x)$ 在 $( - \infty, + \infty)$ 内有界 [《大学数学竞赛指导》 | 高等数学]
- 例 1.10 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 内三阶可导，且 $f(x)$ 和 $f'''(x)$ 在 $( - \infty, + \infty)$ 内有界， — 明： $f'(x)$ 和 $f''(x)$ 在 $( - \infty, + \infty)$ 内有界 [《大学数学竞赛指导》 | 高等数学]

---
*字符数: 11685 | 切片: zhidao_vol1_ch002_p1*