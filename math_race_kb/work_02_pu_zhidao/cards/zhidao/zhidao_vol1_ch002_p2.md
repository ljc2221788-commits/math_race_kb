# 卡片: zhidao_vol1_ch002_p2
来源书名: 《大学数学竞赛指导》
章节: 高等数学
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\mid f^{''}(x) \mid \leq \mid f(x + 1) \mid + 2 \mid f(x) \mid + \mid f(x - 1) \mid + \frac{1}{6}\lbrack \mid f^{'''}(\xi) \mid + \mid f^{'''}(\eta) \mid \rbrack$
- $\leq 4M_{0} + \frac{M_{3}}{3}.$
- $f'(x) = \frac{1}{2}\lbrack f(x + 1) - f(x - 1)\rbrack - \frac{1}{6}\lbrack f^{'''}(\xi) + f^{'''}(\eta)\rbrack,$
- $$
\begin{aligned}
|f'(x)| & \leq \frac{1}{2}\lbrack|f(x + 1)| + |f(x - 1)|\rbrack + \frac{1}{6}\lbrack|f^{'''}(\xi)| + |f^{'''}(\eta)|\rbrack \\
 & \leq M_{0} + \frac{M_{3}}{3}.
\end{aligned}
$$
- $\mid f(x) \mid \leq M_{0},\quad \mid f^{''}(x) \mid \leq M_{2},\quad - \infty < x < + \infty.$
- $f(x_{0} - h) = f(x_{0}) - f'(x_{0})h + \frac{f^{''}(\xi_{1})}{2!}h^{2},\quad x_{0} - h < \xi_{1} < x_{0},$
- $f(x_{0} + h) = f(x_{0}) + f'(x_{0})h + \frac{f^{''}(\xi_{2})}{2!}h^{2},\quad x_{0} < \xi_{2} < x_{0} + h,$
- $2f'(x_{0})h = f(x_{0} + h) - f(x_{0} - h) + \left\lbrack \frac{f^{''}(\xi_{1})}{2!} - \frac{f^{''}(\xi_{2})}{2!} \right\rbrack h^{2},$
- $\mid f'(x_{0}) \mid h \leq M_{0} + \frac{M_{2}}{2}h^{2}.$
- $\mid f'(x_{0}) \mid^{2} - 2M_{0}M_{2} \leq 0.$
- $\int_{0}^{1}f(x)dx = \int_{0}^{1}xf(x)dx = 0.$
- $\int_{x}^{1}f(t)dt - xf(x) = 0$
- $F(x) = x\int_{x}^{1}f(t)dt,\quad 0 \leq x \leq 1,$
- $F'(x) = \int_{x}^{1}f(t)dt - xf(x).$
- $F(x) = \left( \int_{0}^{x}f(t)dt \right)^{2},$
- $F'(x) = 2f(x)\int_{0}^{x}f(t)dt = 2g(x)$
- $F'(x) \geq F'(0) = 0,$
- $F'(x) \leq F'(0) = 0.$
- $F(x) \leq F(0) = 0,$
- $\int_{0}^{x}f(t)dt \equiv 0,$

## 二级结论与解题套路
- 证 因为 $\int_{0}^{1}f(x)dx = 0$ ，则 $f(x)$ 在(0,1)内不能同号，从而由闭区间上连续函数的性质知， $f(x)$ 在(0,1)内至少有一个零点.
- 如果 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上至少有3个零点，设为 $x_{1},x_{2},x_{3}(x_{1} < x_{2} < x_{3})$ ，则 $f(x_{1}) = f(x_{2}) = f(x_{3}) = 0$ ，由罗尔定理知，存在点 $a \in (x_{1},x_{2}),b \in (x_{2},x_{3})$ ，使 $f'(a) = 0,f'(b) = 0.$ 对 $f'(x)$ 在 
- 将以上两式相减，并注意到 $F(a) = 0,F(b) = \int_{a}^{b}f(x)dx,F'(x) = f(x)$ ，有
- 由于 $f(x)$ 在 $\lbrack a,b\rbrack$ 上二阶连续可导，由介值定理， $\exists\xi \in (\eta_{1},\eta_{2}) \subset (a,b)$ ，使得
- 再考虑左边的不等式,下面用3种方法进行证明.
- 方法1 令 $\frac{b}{a} = t > 1$ ，左侧不等式变为 $\ln t > \frac{2(t - 1)}{1 + t^{2}}$ . 移项构造辅助函数，令
- 则 $g(1) = 0$ ，且 $g'(t) = 2t\ln t + \left( \frac{1}{t} + t \right) - 2 \geq 2t\ln t > 0$ （注意这里用到均值不等式 $\frac{1}{t} + t - 2 > 0)$ ，于是 $g(t)$ 在 $\lbrack 1, + \infty)$ 上单调递增，从而当 $t > 1$ 时， $g(t) >$
- 方法2 取一个参数(例如 $b$ )为变量,令
- 方法 3 由拉格朗日中值定理得
- 注意到 $\frac{1}{a} > \frac{1}{\xi} > \frac{1}{b}$ ，则由平均值不等式得到
- 注（1）考虑等式或不等式证明问题时，一般说来都是先将所给表达式变形，构造合适的辅助函数，再根据题目的要求，研究辅助函数的连续性及零点、单调性，或最大、最小值等.涉及的知识点包括：极限与连续函数的性质、微分中值定理、积分性质和泰勒公式等.
- ## (2) 常用方法
- ② 拉格朗日中值定理法：若函数 $f(x)$ 在 $x \in \lbrack a,b\rbrack$ 上满足拉格朗日中值定理的条件，则至少存在一点 $\xi \in (a,b)$ ，使得 $f(\xi) = \frac{f(b) - f(a)}{b - a}$ ，再根据 $a < \xi < b$ 对等式进行适当的放大或缩小；
- 证（1）由积分中值定理知，至少存在一点 $c \in (a,b)$ ，使得

## 典型例题一句话思路索引 (书名 | 章节)
- 例1.11 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 内有二阶导数，并且 — 明： $|f'(x)| \leq \sqrt{2M_{0}M_{2}}, - \infty < x < + \infty.$ [《大学数学竞赛指导》 | 高等数学]
- 例1.12 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，在 $(0,1)$ 内二阶可导，且 $f''(x) \neq 0$ 满足 — 明： $f(x)$ 在 $\lbrack 0,1\rbrack$ 上恰好有两个零点. [《大学数学竞赛指导》 | 高等数学]
- 例1.13 设 $y = f(x)$ 是区间\[0,1\]上的正值连续函数 — 存在 $\xi \in (0,1)$ ，使得在区间 $\lbrack 0,\xi\rbrack$ 上以 $f(\xi)$ 为高的矩形面积，等于在区间 $\lbrack\xi,1\rbrack$ 上以 $y = f(x)$ 为曲边的曲边梯形面积 [《大学数学竞赛指导》 | 高等数学]
- 例1.14 设在 $( - \infty, + \infty)$ 内，函数 $f(x)$ 连续， $g(x) = f(x)\int_{0}^{x}f(t)dt$ 单调减少， — 明： $f(x) \equiv 0$ . [《大学数学竞赛指导》 | 高等数学]
- 例1.15 设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上具有一阶连续导函数， $f(a) = f(b) = 0$ ， — 明：存在 $\xi \in \lbrack a,b\rbrack$ ，使得 [《大学数学竞赛指导》 | 高等数学]
- 例1.16 设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上二阶连续可导， — 明：存在 $\xi \in (a,b)$ ，使 [《大学数学竞赛指导》 | 高等数学]
- 例1.17 设 $0 < a < b$ ， — 明：不等式 $\frac{2a}{a^{2} + b^{2}} < \frac{\ln b - \ln a}{b - a} < \frac{1}{\sqrt{ab}}$ 成立. [《大学数学竞赛指导》 | 高等数学]
- 例1.18 设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上有连续导数，在 $(a,b)$ 内二阶可导，且 $f(a) = f(b) = 0,\int_{a}^{b}f(x)dx = 0$ ， — 明：（1）在 $(a,b)$ 内至少存在一点 $\xi$ ，使得 $f'(\xi) = f(\xi)$ [《大学数学竞赛指导》 | 高等数学]
- 例1.19 设函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上有连续的导数，且 $f(0) = f(1) = 0$ — 明： [《大学数学竞赛指导》 | 高等数学]

---
*字符数: 11757 | 切片: zhidao_vol1_ch002_p2*