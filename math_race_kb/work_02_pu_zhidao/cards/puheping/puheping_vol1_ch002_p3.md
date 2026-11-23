# 卡片: puheping_vol1_ch002_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第1章 函数、极限、连续
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId21.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $1 \geq \frac{x}{\lbrack x\rbrack} \geq \frac{x}{x - 1}$
- $\lim_{x \rightarrow \infty}\frac{x}{\lbrack x\rbrack} = \lim_{x \rightarrow \infty}\frac{\lbrack x\rbrack + r}{\lbrack x\rbrack} = 1$
- $\frac{1 + 2 + \cdots + n}{n^{2} + n + n} < x_{n} < \frac{1 + 2 + \cdots + n}{n^{2} + n + 1}$
- $(n + 1 - k)\left( nC_{n}^{k} \right)^{- 1} = n^{- 2}\frac{k!}{(n - 1)\cdots(n - k + 2)} \leq 2n^{- 2}$
- $0 < \sum_{k = 1}^{n}(n + 1 - k)\left( nC_{n}^{k} \right)^{- 1} \leq 2\sum_{k = 1}^{n - 1}n^{- 2} + \frac{1}{n} < \frac{2}{n} + \frac{1}{n} = \frac{3}{n} \rightarrow 0(n \rightarrow \infty)$
- $\int_{k}^{k + 1}\frac{1}{x}dx \leq \frac{1}{k} \leq \int_{k - 1}^{k}\frac{1}{x}dx$
- $\int_{1}^{n + 1}\frac{1}{x}dx = \sum_{k = 1}^{n}{\int_{k}^{k + 1}\frac{1}{x}}dx \leq \sum_{k = 1}^{n}\frac{1}{k} \leq \sum_{k = 2}^{n}{\int_{k - 1}^{k}\frac{1}{x}}dx + 1 = \int_{1}^{n}\frac{1}{x}dx + 1$
- $\ln(n + 1) \leq \sum_{k = 1}^{n}\frac{1}{k} \leq \ln n + 1 \Rightarrow \frac{\ln(n + 1)}{\ln n} \leq \frac{\sum_{k = 1}^{n}\frac{1}{k}}{\ln n} \leq \frac{\ln n + 1}{\ln n}$
- $\frac{1}{2 - x} - x = \frac{(1 - x)^{2}}{2 - x} > 0$
- $(1 - b_{n})(1 + b_{n + 1}) = 1 \Rightarrow \frac{1}{b_{n + 1}} - \frac{1}{b_{n}} = - 1 \Rightarrow b_{n} = \frac{1}{\frac{1}{b_{1}} + 1 - n} \rightarrow 0,$
- $f(y - x) = (y - x)^{2} + 9,\quad F(x,y) = \frac{(y - x)^{2} + 9}{2x}$
- $x_{1} = \frac{\left( 2x_{0} - x_{0} \right)^{2} + 9}{2x_{0}} = \frac{x_{0}^{2} + 9}{2x_{0}},\ldots,x_{n + 1} = \frac{x_{n}^{2} + 9}{2x_{n}} = \frac{1}{2}\left( x_{n} + \frac{9}{x_{n}} \right) \geq \sqrt{x_{n} \cdot \frac{9}{x_{n}}} = 3,(\text{有下界})$
- $\frac{x_{n + 1}}{x_{n}} = \frac{1}{2}\left( 1 + \frac{9}{x_{n}^{2}} \right) \leq \frac{1}{2}\left( 1 + \frac{9}{3^{2}} \right) = 1,$
- $A = \frac{A^{2} + 9}{2A} \Rightarrow A = 3,(A = - 3\text{舍去}),\text{所以}\lim_{n \rightarrow \infty}x_{n} = 3.$
- $x_{n + 1} = \frac{1}{4}\left( x_{n} + x_{n} + x_{n} + \frac{a}{x_{n}^{3}} \right) \geq \sqrt[4]{x_{n} \cdot x_{n} \cdot x_{n} \cdot \frac{a}{x_{n}^{3}}} = \sqrt[4]{a}(\text{有下界})$
- $x_{2k + 3} = 1 + \frac{1}{1 + x_{2k + 2}} > 1 + \frac{1}{1 + x_{2k}} = x_{2k + 1}$
- $x_{2k + 4} = 1 + \frac{1}{x_{2k + 3} + 1} < 1 + \frac{1}{x_{2k + 1} + 1} = x_{2k + 2}$
- $(\sqrt{2} - 1)^{2}\left| x_{n - 2} - \sqrt{2} \right| < \ldots < (\sqrt{2} - 1)^{n - 1}\left| x_{1} - \sqrt{2} \right| = (\sqrt{2} - 1)^{n} \rightarrow 0.$
- $\lim_{n \rightarrow \infty}x_{n} = \sqrt{2}.$
- $A = A + \ln(a - A) \Rightarrow \ln(a - A) = 0.\text{所以}\quad\lim_{n \rightarrow \infty}x_{n} = A = a - 1$

## 二级结论与解题套路
- 方法 2 因为 $x = \lbrack x\rbrack + r,(0 \leq r < 1)$ ，所以
- 评注 （1）用夹逼原理求极限 $\lim_{n \rightarrow \infty}c_{n}$ 的关键是将数列 $c_{n}$ 作适当的缩小与放大来得到 $a_{n}$ 与 $b_{n}$ ，即 $a_{n} \leq c_{n} \leq b_{n}$ , 且 $a_{n}$ 与 $b_{n}$ 有相同的极限.
- 分析 分母是lnn，分子最好能用对应的函数形式来估计. 由于 $(\ln x)'|_{x = k} = \frac{1}{k}$ ，所以想到用定积分的不等式性质来对分子作放大与缩小.
- 证明 方法1 记 $f(x) = \frac{1}{2 - x}$ ，则有 $a_{n + 1} = f(a_{n})$
- 设 $1 < a_{1} < 3/2$ . 可断言对某个n，必有 $a_{n} \geq \frac{3}{2}$ . 假若不然，由①式可得1≤ $a_{1}$ ≤ $a_{2} \leq \cdots \leq \frac{3}{2}$ ，所以$\left\{ a_{n} \right\}$ 是收敛的，设收敛于 L，则 $1 < L \leq \frac{3}{2}$ ，且 $f(L) = L$ ，但这样的 L 并不存在，因此有 $a
- 方法 2 $a_{n + 1} - a_{n} = \frac{1}{2 - a_{n}} - a_{n} = \frac{\left( 1 - a_{n} \right)^{2}}{2 - a_{n}}$
- 若有某个 $a_{n} > 2$ ，由 $a_{n + 1} = \frac{1}{2 - a_{n}}$ 知，存在 $p > n$ ， 使 $a_{p} \leq a_{p + 1} \leq a_{p + 2} \leq \cdots \leq 1$ $\left\{ a_{n} \right\}$ 也收敛.方法3 若 $\exists m \in \mathbf{N}$ ，使 $a_{m} = 1$ ，则对 $\forall n 
- 评注 单调有界原理多用于求递推关系式给出的数列极限. 在证明单调性和有界性时，有时先证明有界性，再利用有界性来证明单调性；有时先证明单调性，再利用单调性来证明有界性；有时互不利用而各自独立证明.
- 证明有界性常用的方法有：从数列的递推关系式观察；用已知不等式推出；用归纳法证明；利用单调性证明；由递推式 $x_{n + 1} = f(x_{n})$ 中函数 $f(x)$ 的有界性（或最大最小值）得到.
- 证明单调性的常用方法有：比值法------讨论 $x_{n + 1} \mid x_{n}$ 与1的大小；差值法------讨论 $x_{n + 1} - x_{n}$ 与0的大小；由递推式 $x_{n + 1} = f(x_{n})$ 中函数 $f(x)$ 的单调性得到（如果 $f'(x) > 0$ ，则当 $x_{0}$ ≤ $x_{1}$ 时， $\{ x_{n}\}$ 单增；否则，单减）；用数学归纳法或其他方法直接比较 $x_{
- 解 方法1 $x_{1} = 1,x_{2} = \frac{3}{2},x_{3} = \frac{7}{5},x_{4} = \frac{17}{12},\cdots$ ，数列不具有单调性.
- 方法2 解方程 $x = 1 + \frac{1}{1 + x}$ , 得 $x = \pm \sqrt{2}$
- 评注 （1）若数列由递推公式 $x_{n} = f(x_{n - 1})$ 给出，而方程 $x = f(x)$ 有根 $x = a$ （称a为f x( )的不动点），用上面的方法2（夹逼原理）证明 $\lim_{n \rightarrow \infty}x_{n} = a$ 更为简便.
- 评注 从几何上看，数列 $\{ x_{n}\}$ 的极限即为直线 $y = x$ 与曲线 $y = f(x)$ 交点的横（纵）坐标. 本例中的 $f(x) = x + \ln(a - x)$ （见图1.1），其有向折线表示了 $x_{n}$ 的递推过程.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 17 求 $\lim_{n \rightarrow \infty}\left( \frac{1}{n^{2} + n + 1} + \frac{2}{n^{2} + n + 2} + \cdots + \frac{n}{n^{2} + n + n} \right)$ — 记 $x_{n} = \frac{1}{n^{2} + n + 1} + \frac{2}{n^{2} + n + 2} + \cdots + \frac{n}{n^{2} + n + n}$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例18 求极限 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}(n + 1 - k)\lbrack nC_{n}^{k}\rbrack^{- 1}$ — $C_{n}^{k} = \frac{n(n - 1)\cdots(n - k + 1)}{k!}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例19 求极限 $\lim_{n \rightarrow \infty}\frac{\sum_{k = 1}^{n}\frac{1}{k}}{\ln n}$ — 由于 $y = \frac{1}{x}\overleftarrow{\mathcal{\{}\mathcal{E}}x > 0$ 时单调减少，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例20 设数列 $\left\{ a_{n} \right\}$ 满足条件 $(2 - a_{n})a_{n + 1} = 1,n \geq 1$ — 当 $n \rightarrow \infty$ 时 $\lim a_{n}$ 存在且等于1. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 21 设 $:F(x,y) = \frac{f(y - x)}{2x},F(1,y) = \frac{y^{2}}{2} - y + 5,x_{0} > 0,x_{1} = F(x_{0},2x_{0}),\cdots,x_{n + 1} = F(x_{n},2x_{n}),$ $(n = 1,2,\cdots)$ — 明 $\lim_{n \rightarrow \infty}x_{n}$ 存在，并求该极限. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 22 设 $x_{1} = 1,x_{n} = 1 + \frac{1}{1 + x_{n - 1}},(n = 2,3,\cdots)$ — 明 $\lim_{n \rightarrow \infty}x_{n}$ 存在，并求该极限. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 23 设 $x_{1} = \ln a\ ,x_{n} = \sum_{i = 1}^{n - 1}\ln(a - x_{i}),n > 1$ — 明： $\lim_{n \rightarrow \infty}x_{n} = a - 1$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例24  — 明数列 $x_{n} = 1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} - \ln n$ .的极限存在 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 25  — 明 $\lim_{n \rightarrow \infty}\underset{n \uparrow}{\underbrace{\cos\mathbf{c}\mathbf{o}\mathbf{s}\cdots\mathbf{c}\mathbf{o}\mathbf{s}x}}$ 存在，且其极限是方程 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]

---
*字符数: 11534 | 切片: puheping_vol1_ch002_p3*