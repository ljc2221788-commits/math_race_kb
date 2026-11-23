# 卡片: puheping_vol2_ch005_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId153.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $a_{n} \geq \int_{0}^{1}xdx = \frac{1}{2},b_{n} \leq \int_{0}^{1}xdx = \frac{1}{2},n = 2,3,4,\ldots$
- $a_{n + 1} = \int_{0}^{1}\max\left( b_{n},x \right)dx = \int_{0}^{\frac{1}{2}}\max\left( b_{n},x \right)dx + \int_{\frac{1}{2}}^{1}\max\left( b_{n},x \right)dx \leq \int_{0}^{\frac{1}{2}}\frac{1}{2}dx + \int_{\frac{1}{2}}^{1}xdx = \frac{5}{8},n = 2,3,4,\ldots$
- $b_{n + 1} = \int_{0}^{1}\min\left( a_{n},x \right)dx = \int_{0}^{\frac{1}{2}}\min\left( a_{n},x \right)dx + \int_{\frac{1}{2}}^{1}\min\left( a_{n},x \right)dx \geq \int_{0}^{\frac{1}{2}}xdx + \int_{\frac{1}{2}}^{1}\frac{1}{2}dx = \frac{3}{8},n = 2,3,4,\ldots$
- $\frac{1}{2} \leq a_{n} \leq \frac{5}{8},\frac{3}{8} \leq b_{n} \leq \frac{1}{2},n = 3,4,5,\ldots$
- $a_{n + 1} = \int_{0}^{b_{n}}\max\left( b_{n},x \right)dx + \int_{b_{n}}^{1}\max\left( b_{n},x \right)dx = \int_{0}^{b_{n}}b_{n}dx + \int_{b_{n}}^{1}xdx = \frac{1}{2} + \frac{b_{n}^{2}}{2},n = 3,4,5,\ldots$
- $b_{n + 1} = \int_{0}^{a_{n}}\min(a_{n},x)dx + \int_{a_{n}}^{1}\min(a_{n},x)dx = \int_{0}^{a_{n}}xdx + \int_{a_{n}}^{1}a_{n}dx = a_{n} - \frac{a_{n}^{2}}{2},n = 3,4,5,\ldots$
- $2a_{n + 1} = 1 + b_{n}^{2},2b_{n + 1} = 2a_{n} - a_{n}^{2},n = 3,4,5,\ldots$
- $a_{n + 2} - a_{n + 1} = \frac{1}{2}(b_{n + 1}^{2} - b_{n}^{2}),\quad b_{n + 1} - b_{n} = \frac{1}{2}(a_{n} - a_{n - 1})\lbrack 2 - (a_{n} + a_{n - 1})\rbrack$
- $a_{n + 2} - a_{n + 1} = \frac{1}{2}\left( b_{n + 1} + b_{n} \right)\left( b_{n + 2} - b_{n} \right) = \frac{1}{4}\left( b_{n + 1} + b_{n} \right)\left( a_{n} - a_{n - 1} \right)\left\lbrack 2 - \left( a_{n} + a_{n - 1} \right) \right\rbrack$
- $\frac{3}{4} \leq b_{n + 1} + b_{n} \leq 1,\frac{3}{4} \leq 2 - (a_{n} + a_{n - 1}) \leq 1$
- $\mid a_{n + 2} - a_{n + 1} \mid \leq \frac{1}{4} \mid a_{n} - a_{n - 1} \mid ,n = 4,5,6,\ldots$
- $\left| a_{2m} - a_{2m - 1} \right| \leq \frac{1}{4^{m - 2}}\left| a_{4} - a_{3} \right|,\left| a_{2m + 1} - a_{2m} \right| \leq \frac{1}{4^{m - 2}}\left| a_{5} - a_{4} \right|,\quad m = 3,4,5,\ldots$
- $2a = 1 + b^{2},2b = 2a - a^{2}$
- $0 = (1 - 2b + b^{2}) - a^{2} = (1 - b)^{2} - a^{2} = \lbrack(1 - b) + a\rbrack\lbrack(1 - b) - a\rbrack$
- $$
\begin{aligned}
\left| a_{n} - (2 - \sqrt{2}) \right| & = \left| \frac{1}{2}b_{n - 1}^{2} + \frac{1}{2} - 2 + \sqrt{2} \right| = \frac{1}{2}\left| b_{n - 1}^{2} - (3 - 2\sqrt{2}) \right| = \frac{1}{2}\left| b_{n - 1} - (\sqrt{2} - 1) \right|\left| b_{n - 1} + \sqrt{2} - 1 \right| \\
 & \left| b_{n - 1} - (\sqrt{2} - 1) \right| = \left| \frac{1}{2}a_{n - 1}^{2} + a_{n - 1} - (\sqrt{2} - 1) \right| = \left| - \frac{1}{2}(a_{n - 1}^{2} - 2) + (a_{n - 1} - \sqrt{2}) \right| \\
 & = \frac{1}{2}\left| (a_{n - 1} - \sqrt{2})(a_{n - 1} - (2 - \sqrt{2})) \right| = \frac{1}{2}\left| a_{n - 1} - \sqrt{2} \right|\left| a_{n - 1} - (2 - \sqrt{2}) \right|
\end{aligned}
$$
- $$
\begin{matrix}
\left| a_{n} - (2 - \sqrt{2}) \right| = \frac{\left| b_{n - 1} + \sqrt{2} - 1 \right|\left| a_{n - 1} - \sqrt{2} \right|}{4}\left| a_{n - 1} - (2 - \sqrt{2}) \right| \\
 \leq \frac{\left( \sqrt{2} - \frac{1}{2} \right)^{2}}{4}\left| a_{n - 1} - (2 - \sqrt{2}) \right|\quad\left( \because\frac{1}{2} \leq a_{n} \leq \frac{5}{8},\frac{3}{8} \leq b_{n} \leq \frac{1}{2} \right) \\
 \leq \ldots \leq \frac{\left( \sqrt{2} - \frac{1}{2} \right)^{2(n - 3)}}{4^{n - 3}}\left| a_{3} - (2 - \sqrt{2}) \right| \rightarrow 0(n \rightarrow \infty)
\end{matrix}
$$
- $x_{1} = 8\% - k \cdot 8\% \cdot \frac{d}{n} = 8\%\left( 1 - k \cdot \frac{d}{n} \right)$
- $x_{2} = x_{1} - k \cdot x_{1} \cdot \frac{d}{n} = 8\%\left( 1 - k \cdot \frac{d}{n} \right)^{2}$
- $a = \lim_{n \rightarrow \infty}x_{n} = \lim_{n \rightarrow \infty}8\%\left( 1 - k \cdot \frac{d}{n} \right)^{n} = 8\% e^{- kd}$
- $f_{n}\left( x_{2} \right) - f_{n}\left( x_{1} \right) = \left( x_{2}^{n} - x_{1}^{n} \right) + \left( x_{2}^{n - 1} - x_{1}^{n - 1} \right) + \ldots + \left( x_{2}^{2} - x_{1}^{2} \right) + \left( x_{2} - x_{1} \right) > 0$

## 二级结论与解题套路
- 27. 证明 方法1 先求两数列的界. 因为
- 当 $n = 1$ 时结论显然成立. 假定 $n = k$ 时结论成立, 当 $n = k + 1$ 时, 有
- 则结论对于任何有理数成立.
- 从而对于所有的 t， $f(\sin t) = 0$ ．因此结论成立.
- 33. 证明 反证法. 如果结论不成立，则连续函数 $F(x) = f(x) - g(x)$ 在 $\lbrack a,b\rbrack$ 上恒不为零. 于是 $F(x)$ 恒大于零或恒小于零. 不妨设恒有 $F(x) > 0$ ，则它在 $\lbrack a,b\rbrack$ 上的最小值 $m > 0$ . 由

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11746 | 切片: puheping_vol2_ch005_p3*