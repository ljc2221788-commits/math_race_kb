# 卡片: puheping_vol1_ch002_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第1章 函数、极限、连续
卷/分册: vol1 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId30.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $x_{n} - x_{1} = 3\left\lbrack 1 - \frac{1}{2} + \frac{1}{2^{2}} + \ldots + \left( - \frac{1}{2} \right)^{n - 2} \right\rbrack$
- $\lim_{n \rightarrow \infty}x_{n} = \sum_{n = 2}^{\infty}3\left( - \frac{1}{2} \right)^{n - 2} + x_{1} = \frac{3}{1 + \frac{1}{2}} + 1 = 3.$
- $$
\begin{aligned}
\left| x_{n + 1} - x_{n} \right| & = \left| \frac{1}{x_{n}^{3} + 4} - \frac{1}{x_{n - 1}^{3} + 4} \right| = \frac{\left| x_{n}^{3} - x_{n - 1}^{3} \right|}{(x_{n}^{3} + 4)(x_{n - 1}^{3} + 4)} \\
 & < \frac{\left| x_{n} - x_{n - 1} \right|\left| x_{n}^{2} + x_{n}x_{n - 1} + x_{n - 1}^{2} \right|}{4^{2}} < \frac{3\left| x_{n} - x_{n - 1} \right|}{16}
\end{aligned}
$$
- $< \left( \frac{3}{16} \right)^{2}\left| x_{n - 1} - x_{n - 2} \right| < \ldots < \left( \frac{3}{16} \right)^{n}\left| x_{1} - x_{0} \right| = \frac{4}{5}\left( \frac{3}{16} \right)^{n}.$
- $\left| x_{n} - a \right| = \left| \frac{1}{x_{n - 1}^{3} + 4} - \frac{1}{a^{3} + 4} \right| < \frac{3}{16}\left| x_{n - 1} - a \right| < \ldots < \left( \frac{3}{16} \right)^{n - 1}\left| x_{1} - a \right| \rightarrow 0(n \rightarrow \infty).$
- $$
\begin{matrix}
\frac{1}{x_{n}} = \prod_{k = 1}^{n}\frac{2k}{2k - 1} = \prod_{k = 1}^{n}\left( 1 + \frac{1}{2k - 1} \right) = e^{\sum_{k = 1}^{n}\ln\left( 1 + \frac{1}{2k - 1} \right)}, \\
\lim_{n \rightarrow \infty}\frac{1}{x_{n}} = e^{\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\ln\left( 1 + \frac{1}{2k - 1} \right)},
\end{matrix}
$$
- $\lim_{n \rightarrow \infty}\frac{(2n - 1)!!}{(2n)!!} = \lim_{n \rightarrow \infty}x_{n} = 0.$
- $$
\text{间断点}x_{0}\left\{ \begin{matrix}
\text{第一类间断点} & \left\{ \begin{matrix}
\text{可去间断点} \\
f(x_{0} - 0) = f(x_{0} + 0) \\
\text{即}\lim_{x \rightarrow x_{0}}f(x),\text{存在} \\
 & \text{跳跃间断点} \\
f(x_{0} - 0) \neq f(x_{0} + 0)
\end{matrix} \right.\  \\
\text{第二类间断点} & \left\{ \begin{matrix}
\text{无穷间断点} \\
f(x_{0} - 0) = \infty\text{或}f(x_{0} + 0) = \infty \\
 & \text{振荡间断点} \\
\lim_{x \rightarrow x_{0}}f(x),\text{不存在}( = \infty)
\end{matrix} \right.\  \\
(\text{非第一类}) & 
\end{matrix} \right.\
$$
- $f(x) = \lim_{n \rightarrow \infty}\frac{\ln\left( e^{n} + x^{n} \right)}{n} = \lim_{n \rightarrow \infty}\frac{\ln e^{n}\left( 1 + \frac{x^{n}}{e^{n}} \right)}{n} = \lim_{n \rightarrow \infty}\frac{n + \ln\left\lbrack 1 + \left( \frac{x}{e} \right)^{n} \right\rbrack}{n} = 1$
- $$
\begin{matrix}
f(x) = \lim_{n \rightarrow \infty}\frac{\ln\left( e^{n} + x^{n} \right)}{n} = \lim_{n \rightarrow \infty}\frac{\ln x^{n}\left( \frac{e^{n}}{x^{n}} + 1 \right)}{n} = \lim_{n \rightarrow \infty}\frac{n\ln x + \ln\left\lbrack \left( \frac{e}{x} \right)^{n} + 1 \right\rbrack}{n} = \ln x \\
f(x) = \left\{ \begin{matrix}
1, & 0 < x \leq e \\
\ln x, & x > e
\end{matrix} \right.\ 
\end{matrix}
$$

## 二级结论与解题套路
- 评注 若本例采用先证明 $\lim_{n \rightarrow \infty}x_{n}$ 存在，再对等式两边取极限的方法，则无法求得极限值
- 评注 （1）数列 $\{ x_{n}\}$ 与级数 $\sum_{n = 1}^{\infty}(x_{n + 1} - x_{n})$ 有相同的敛散性. 要善于利用两者间的相互转化
- （2）该题还可用以下两种方法证明有极限：
- $2^{0}$ 利用介值定理及函数的单调性说明方程 $x^{4} + 4x - 1 = 0$ 在区间(0, 1)内有唯一根，设为a. 则有
- 证明 方法1 记 $x_{n} = \frac{(2n - 1)!!}{(2n)!!} = \frac{1}{2} \cdot \frac{3}{4} \cdot \frac{5}{6} \cdot \cdots\frac{2n - 1}{2n}$
- 方法 2 由于 $\frac{2k - 1}{2k} < \sqrt{\frac{(2k - 1)^{2}}{(2k)^{2} - 1}} = \sqrt{\frac{2k - 1}{2k + 1}}(k = 1,2,\cdots)$
- 函数的连续性是微积分的重要基础. 连续函数有许多良好的性质，它为问题的研究带来方便. 如，函数在连续点局部有界、局部保号，这对我们做出某些判断很有帮助；连续函数与极限符号可交换，这对极限的计算十分方便；闭区间上的连续函数具有良好的整体性质，如有界性定理、最值定理、介值定理和一致连续定理均成立. 连续是函数可微的必要条件，是可积的充分条件，函数的很多性质都与其连续性有关.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 45 已知 $x_{0} = 1$ $x_{1} = \frac{1}{x_{0}^{3} + 4},\cdots,x_{n + 1} = \frac{1}{x_{n}^{3} + 4}$ ，求证 — （1）数列 $\{ x_{n}\}$ 收敛 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 46 求证 $\lim_{n\infty}\frac{(2n - 1)!!}{(2n)!!} = 0 — $\lim_{n\infty}\frac{(2n - 1)!!}{(2n)!!} = 0.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 1 设 $f(x) = \lim_{n \rightarrow \infty}\frac{\ln(e^{n} + x^{n})}{n}(x > 0)$ , ( )f x讨论 在定义域内是否连续 — 当 $0 < x \leq \mathsf{e}$ 时 有 , [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例2 已知 f (x) 是三次多项式，且有 $\lim_{x \rightarrow 2a}\frac{f(x)}{x - — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]

---
*字符数: 11778 | 切片: puheping_vol1_ch002_p6*