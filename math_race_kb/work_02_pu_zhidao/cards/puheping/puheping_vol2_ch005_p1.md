# 卡片: puheping_vol2_ch005_p1
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $y\lbrack y_{1}^{2} - y_{1}y_{2} + y_{2}^{2}\rbrack = y_{1}^{3} + y_{2}^{3}$
- $f(2x_{0}) \leq f(0) - 2\lbrack f(0) - f(x_{0})\rbrack$
- $f(2^{n}x_{0}) \leq f(0) - 2^{n}\lbrack f(0) - f(x_{0})\rbrack$
- $x = Vt\cos\alpha,\quad y = Vt\sin\alpha - \frac{1}{2}gt^{2}$
- $u = Vt\cos a,\quad h = Vt\sin a - \frac{1}{2}gt^{2}$
- $u^{2} + (h + (1/2)gt^{2})^{2} = V^{2}t^{2}$
- $\frac{1}{4}g^{2}t^{4} + (gh - V^{2})t^{2} + h^{2} + u^{2} = 0$
- $g^{2}u^{2} \leq V^{2}(V^{2} - 2gh),\text{必有}V^{2} \geq 2gh\text{与}u \leq \frac{V}{g}\sqrt{V^{2} - 2gh}$
- $\left| \sin(n + 1)x \right| = \left| \sin nx\cos x + \cos nx\sin x \right| \leq \left| \sin nx \right| + \left| \sin x \right| \leq (n + 1)|\sin x|$
- $(2 + \sqrt{2})^{n} = A_{n} + B_{n}$
- $A_{n} > B_{n} > 0$
- $A_{n} - B_{n} < 10^{- 2014}$
- $\lbrack B_{n}\rbrack = A_{n} - 1\text{(符号[ ]表示取整运算)}$
- $$
\begin{aligned}
 & (2 + \sqrt{2})^{n}\text{的小数部分的值} = (A_{n} + B_{n}) - \lbrack A_{n} + B_{n}\rbrack = B_{n} - \lbrack B_{n}\rbrack \\
 & \quad\quad = B_{n} - (A_{n} - 1) = 1 - (A_{n} - B_{n}) > 1 - 10^{- 2014} = 0.\underset{2014\text{个}9}{\underbrace{99\cdots 9}}
\end{aligned}
$$
- $a_{2} = \sqrt{\frac{1 + \cos\frac{\theta}{2}}{2}} = \cos\frac{\theta}{2^{2}},\ldots,a_{n} = \sqrt{\frac{1 + \cos\frac{\theta}{2^{n - 1}}}{2}} = \cos\frac{\theta}{2^{n}}$
- $\lim_{n \rightarrow \infty}a_{1}a_{2}\ldots a_{n} = \lim_{n \rightarrow \infty}\cos\frac{\theta}{2}\cos\frac{\theta}{4}\ldots\cos\frac{\theta}{2^{n}} = \lim_{n \rightarrow \infty}\frac{\cos\frac{\theta}{2}\cos\frac{\theta}{4}\cdots\cos\frac{\theta}{2^{n}} \cdot \sin\frac{\theta}{2^{n}}}{\sin\frac{\theta}{2^{n}}} = \lim_{n \rightarrow \infty}\frac{\frac{1}{2^{n}}\sin\theta}{\sin\frac{\theta}{2^{n}}} = \frac{\sin\theta}{\theta} = \frac{2}{\pi}$
- $$
\begin{aligned}
\lim_{x \rightarrow \infty}\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}\sqrt{x^{2} + k} & = \lim_{x \rightarrow \infty}\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}(\sqrt{x^{2} + k} - |x|) \\
 & = \lim_{x \rightarrow \infty}\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}\frac{k}{\sqrt{x^{2} + k} + |x|} = 0
\end{aligned}
$$
- $$
\begin{matrix}
\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}\frac{\sum_{k = 0}^{n}\ln C_{n}^{k} - \sum_{k = 0}^{n - 1}\ln C_{n - 1}^{k}}{n^{2} - (n - 1)^{2}} = \lim_{n \rightarrow \infty}\frac{\sum_{k = 0}^{n - 1}\ln\left( C_{n}^{k}/C_{n - 1}^{k} \right)}{2n - 1} = \lim_{n \rightarrow \infty}\frac{\sum_{k = 0}^{n - 1}\ln\frac{n}{n - k}}{2n - 1} \\
 = \lim_{n \rightarrow \infty}\frac{n\ln n - \sum_{k = 1}^{n}\ln k}{2n - 1} = \lim_{n \rightarrow \infty}\frac{\left( n\ln n - \sum_{k = 1}^{n}\ln k \right) - \left( (n - 1)\ln(n - 1) - \sum_{k = 1}^{n - 1}\ln k \right)}{(2n - 1) - (2n - 3)} \\
 = \lim_{n \rightarrow \infty}\frac{\ln(1 + 1/n)^{n}}{2} = \frac{1}{2}
\end{matrix}
$$
- $f'(x) = \frac{1}{1 + x} - 1 = - \frac{x}{1 + x} < 0$
- $\lim_{n \rightarrow \infty}\frac{x_{n}}{\frac{1}{n}} = \lim_{n \rightarrow \infty}\frac{n}{\frac{1}{x_{n}}} = \lim_{n \rightarrow \infty}\frac{n + 1 - n}{\frac{1}{x_{n + 1}} - \frac{1}{x_{n}}} = \lim_{n \rightarrow \infty}\frac{x_{n + 1}x_{n}}{x_{n} - x_{n + 1}} = \lim_{n \rightarrow \infty}\frac{x_{n}\ln(1 + x_{n})}{x_{n} - \ln(1 + x_{n})} = 2$

## 二级结论与解题套路
- 上面的结论说明当 $x_{1} > 0$ 时，数列 $x_{n + 1} = \ln(1 + x_{n})$ 是单调递减的，且以零为下界.因此 $\{ x_{n}\}$ 必收敛，记该极限为 $A$ ，那么一定有 $A \geq 0$ .在 $x_{n + 1} = \ln(1 + x_{n})$ 中令 $n \rightarrow + \infty$ ，则得到 $A = \ln(1 + A)$ ，因此 $A = 0$
- 11. 证明 方法 1 任给 $\varepsilon > 0$ ，则存在自然数 $N$ ，使 $n > N$ 时，有 $|x_{n} - x_{n - 2}| < \frac{\varepsilon}{2}$ 。由于
- 方法 2 用施笃兹公式直接可得.
- 从而结论成立.
- 事实上 $c_{1} = 0,c_{2} = 1/2,c_{3} = 2/3$ 。假定结论对于 $n = k - 1$ 成立，则
- 当 $n = 1$ 时易证结论成立. 假定 $n = k$ 时结论成立，即 $\lim_{x \rightarrow 0^{+}}f_{2k - 1}(x) = 0,\lim_{x \rightarrow 0^{+}}f_{2k}(x) = 1$ 都成立. 当 $n = k + 1$ 时，由归纳假定可知 $\lim_{x \rightarrow 0^{+}}f_{2k + 1}(x) = \lim_{x \rightarrow 0^{+
- 由夹逼定理知 $\lim_{n \rightarrow \infty}x_{n} = A = \sqrt{2}$ （存在）
- 记 $f(x) = \sqrt{7 - \sqrt{7 + x}}$ ，则有 $x_{n + 2} = f(x_{n})$ ．由微分中值定理，有

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11757 | 切片: puheping_vol2_ch005_p1*