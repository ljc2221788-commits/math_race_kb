# 卡片: puheping_vol2_ch005_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $a - 1 \leq u_{n} \leq u_{n + 1} = u_{n}^{2} + (1 - 2a)u_{n} + a^{2} \leq a$
- $\frac{x_{n}}{n} \leq \frac{qx_{m} + x_{r}}{qm + r} = \frac{x_{m}}{m} \cdot \frac{qm}{qm + r} + \frac{x_{r}}{n}$
- $\alpha - \frac{\varepsilon}{2} < \frac{x_{n}}{n} < \left( \alpha + \frac{\varepsilon}{2} \right) \cdot \frac{qm}{qm + r} + \frac{x_{r}}{n} < \alpha + \frac{\varepsilon}{2} + \frac{x_{r}}{n}$
- $\sum_{k = N}^{\infty}\frac{1}{k^{2}} < \frac{\varepsilon}{2},x_{n} - s > - \frac{\varepsilon}{2},\text{且}x_{n} - s < \frac{\varepsilon}{2}$
- $$
\begin{matrix}
 - \frac{\varepsilon}{2} < x_{N + p} - s = (x_{N + p} - x_{N + p - 1}) + \ldots + (x_{N + 1} - x_{N}) + x_{N} - s \\
 < \frac{1}{(N + P - 1)^{2}} + \ldots + \frac{1}{N^{2}} + \frac{\varepsilon}{2} < \varepsilon
\end{matrix}
$$
- $\left( 1 + \frac{x}{n} \right)^{n} \leq e^{x},\text{且}\lim_{n \rightarrow \infty}\left( 1 + \frac{x}{n} \right)^{n} = e^{x}$
- $S_{n} \leq \sum_{r = 0}^{n - 1}\exp(a - r) < \sum_{r = 0}^{\infty}\exp(a - r) = \frac{e^{a + 1}}{e - 1},\text{所以}\lim_{n \rightarrow \infty}\sup S_{n} \leq \frac{e^{a + 1}}{e - 1}$
- $\lim_{n \rightarrow \infty}\inf S_{n} \geq \sum_{r = 0}^{k}\exp(a - r)$
- $\lim_{n \rightarrow \infty}\inf S_{n} \geq \sum_{r = 0}^{\infty}\exp(a - r) = \frac{e^{a + 1}}{e - 1}$
- $\sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n} \leq e^{a}\left( e^{1 - n} + e^{2 - n} + \ldots + e + e^{0} \right) = e^{a}\frac{e^{- n} - 1}{e^{- 1} - 1}$
- $\left( \frac{a + n}{n} \right)^{n} < \sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n} \leq e^{a}\frac{e^{- n} - 1}{e^{- 1} - 1}$
- $e^{a} < \lim_{n \rightarrow \infty}\sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n} \leq \frac{e^{a + 1}}{e - 1} < e^{a + 1}\quad\left( \sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n}\text{单调递增上有界，极限存在} \right)$
- $$
\begin{aligned}
u_{n} & = \sum_{k = 1}^{n}\left( \frac{1}{3k - 2} + \frac{1}{3k - 1} - \frac{2}{3k} \right) = \sum_{k = 1}^{n}\left( \frac{1}{3k - 2} + \frac{1}{3k - 1} + \frac{1}{3k} - \frac{3}{3k} \right) \\
 & = \sum_{k = 1}^{n}\left( \frac{1}{3k - 2} + \frac{1}{3k - 1} + \frac{1}{3k} \right) - \sum_{k = 1}^{n}\frac{1}{k} = \frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{3n} = \sum_{k = 1}^{2n}\frac{1}{n + 1} = \sum_{k = 1}^{2n}\frac{1}{1 + \frac{k}{n}}\frac{1}{n}
\end{aligned}
$$
- $\lim_{n \rightarrow \infty}u_{n} = \int_{0}^{2}\frac{1}{1 + x}dx = \ln 3$
- $\ln a_{n} = \frac{1}{n}\sum_{k = 1}^{n - 1}\ln\left( 1 + \frac{k}{n} \right) = \lim_{n \rightarrow \infty}\ln a_{n} = \lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n - 1}\ln\left( 1 + \frac{k}{n} \right) = \int_{0}^{1}\ln(1 + x)dx = 2\ln 2 - 1$
- $\lim_{n \rightarrow \infty}\frac{1}{n}\sqrt[n]{n(n + 1)(n + 2)\cdots(2n - 1)} = e^{2\ln 2 - 1} = \frac{4}{e}.$
- $\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}\left( 1 - \frac{1}{nk} \right) < \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \cdot \frac{1}{1 + \frac{1}{nk}} < \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}$
- $\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}\left( 1 - \frac{1}{nk} \right) = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} - \frac{1}{n}\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{nk}$
- $\sum_{k = 1}^{n}\frac{e^{\frac{k}{n}}}{n + \frac{1}{k}} = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \cdot \frac{1}{1 + \frac{1}{nk}} = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}(1 + o(1)) = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} + o(1)\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}$
- $(n + 1)x_{n + 1} = nx_{n} + x_{n} - (n + 1)x_{n}^{2} = nx_{n} + x_{n}(1 - (n + 1)x_{n})$

## 二级结论与解题套路
- 20. 证明 方法1 由于当 $n > 0$ 且 $1 + x/n > 0$ 时，有
- 方法2 因为 $\forall x \in ( - \infty, + \infty)$ ，有 $\mathfrak{e}^{x} \geq 1 + x$ ，所以 $e^{\frac{a + s}{n} - 1} \geq \frac{a + s}{n},e^{a + s - n} \geq \left( \frac{a + s}{n} \right)^{n},$
- （2）方法1 和式 $\sum_{k = 1}^{n}\frac{e^{\frac{k}{n}}}{n + \frac{1}{k}} = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \cdot \frac{1}{1 + \frac{1}{nk}}$
- 方法2 因为有皮亚诺形余项的泰勒公式 $\frac{1}{1 + x} = 1 + o(1)$ ，其中 $o(1)$ 是 $x \rightarrow 0$ 时的无穷小。因此原和式
- 23. 证明 方法1 以 $(n + 1)$ 乘给定的关系式得
- 方法2 由 $0 < x_{1} < 1$ ， $x_{n + 1} = x_{n}(1 - x_{n})$ ，用归纳法易得 $0 < x_{n} < 1$ ，从而 $0 < \frac{x_{n + 1}}{x_{n}} = 1 - x_{n} < 1 \Rightarrow \{ x_{n}\}$ 单调递减下有界，设 $\lim_{n \rightarrow \infty}x_{n} = A$ ，则有 $A = A(1 - A) \
- 显见 $(2 - \sqrt{3})^{n} = A_{n} - B_{n}$ ，由于 $0 < 2 - \sqrt{3} < 1$ ，则 $A_{n} > B_{n}$ ，且 $A_{n} - B_{n} \rightarrow 0$ ， $(n \rightarrow \infty)$ 。注意 $C_{n}^{k}$ 为整数，故 $A_{n} > 1$ 且为整数，因此 $B_{n}/A_{n} \rightarrow 1$ ， $(

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11779 | 切片: puheping_vol2_ch005_p2*