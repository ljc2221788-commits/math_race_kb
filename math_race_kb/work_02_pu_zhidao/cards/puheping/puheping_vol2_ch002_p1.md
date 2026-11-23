# 卡片: puheping_vol2_ch002_p1
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId122.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId125.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $p > 1$
- $r:1 < r < p$
- $\lim_{n \rightarrow \infty}\left( \frac{\ln^{q}n}{n^{p}}/\frac{1}{n^{r}} \right) = \lim_{n \rightarrow \infty}\frac{\ln^{q}n}{n^{p - r}} = 0,$
- $\lim_{n \rightarrow \infty}\frac{u_{n}}{1/3^{\ln n}} = \frac{1}{3^{\lim_{n \rightarrow \infty}\left( 1 + \frac{1}{2} + \cdots + \frac{1}{n} - \ln n \right)}} = \frac{1}{3^{C}},$
- $\frac{n - 2}{n^{\alpha}} < u_{n} < \frac{n\ln n}{n^{\alpha}} = \frac{\ln n}{n^{\alpha - 1}}$
- $q - \varepsilon < \frac{\ln a_{n}}{\ln n} < q + \varepsilon,\quad\text{即}\frac{1}{n^{- q + \varepsilon}} < a_{n} < \frac{1}{n^{- (q + \varepsilon)}}.$
- $$
\begin{aligned}
S_{n} & = \frac{x}{x + 1} + \frac{x^{2}}{(x + 1)(x^{2} + 1)} + \ldots + \frac{x^{2^{n}}}{(x + 1)(x^{2} + 1)\cdots(x^{2^{n}} + 1)} \\
\frac{S_{n}}{x - 1} & = \frac{x}{x^{2} - 1} + \frac{x^{2}}{x^{4} - 1} + \ldots + \frac{x^{2^{n}}}{x^{2^{n + 1}} - 1} \\
 & = \left( \frac{1}{x - 1} - \frac{1}{x^{2} - 1} \right) + \left( \frac{1}{x^{2} - 1} - \frac{1}{x^{4} - 1} \right) + \ldots + \left( \frac{1}{x^{2^{n}} - 1} - \frac{1}{x^{2^{n + 1}} - 1} \right) = \frac{1}{x - 1} - \frac{1}{x^{2^{n + 1}} - 1}.
\end{aligned}
$$
- $$
\begin{matrix}
a_{n} = C_{n + m}^{n} = \frac{(n + 1)\cdots(n + m)}{m!},\quad\sum_{n = 0}^{\infty}\frac{1}{a_{n}} = m!\sum_{n = 0}^{\infty}\frac{1}{(n + 1)(n + 2)\cdots(n + m)} \\
S_{n} = \sum_{k = 0}^{n - 1}\frac{1}{(k + 1)(k + 2)\cdots(k + m)} = \frac{1}{m - 1}\sum_{k = 0}^{n - 1}\left\lbrack \frac{1}{(k + 1)\cdots(k + m - 1)} - \frac{1}{(k + 2)\cdots(k + m)} \right\rbrack \\
 = \frac{1}{m - 1}\left( \frac{1}{1 \cdot 2\cdots(m - 1)} - \frac{1}{(n + 1)\cdots(n + m - 1)} \right) \rightarrow \frac{1}{(m - 1) \cdot (m - 1)!}(n \rightarrow \infty)
\end{matrix}
$$
- $\frac{1}{(k + 1)(k + 2)\cdots(k + m)} = \frac{1}{(k + 1)\cdots(k + m - 1)} - \frac{1}{(k + 2)\cdots(k + m)}$
- $a_{1} \geq a_{2} \geq a_{3} \geq \ldots \geq a_{n} \geq \ldots \geq 0\quad\text{或有}\quad a_{1} \leq a_{2} \leq a_{3} \leq \ldots \leq a_{n} \leq \ldots \leq 0$
- $S_{n} = a_{1} + a_{2}(2 - 1) + \ldots + a_{n}(n - (n - 1)) - na_{n + 1} = \sum_{k = 1}^{n}a_{k} - na_{n + 1}(*)$
- $$
\begin{matrix}
\sum_{n = 1}^{\infty}\ln n(n + 1)^{a}(n + 2)^{b} = \sum_{n = 1}^{\infty}\ln\frac{n}{n + 1}\left( \frac{n + 2}{n + 1} \right)^{b} \\
 = \lim_{n \rightarrow \infty}\ln\left( \frac{1}{2} \cdot \frac{3}{2}\ldots\frac{n}{n + 1} \right)\left( \frac{3}{2} \cdot \frac{4}{3}\ldots\frac{n + 2}{n + 1} \right)^{b} \\
 = \lim_{n \rightarrow \infty}\ln\left( \frac{1}{n + 1} \right)\left( \frac{n + 2}{2} \right)^{b}
\end{matrix}
$$
- $$
\begin{matrix}
u_{n} = \ln n(n + 1)^{a}(n + 2)^{b} = \ln n + a\ln(n + 1) + b\ln(n + 2) \\
 = (1 + a + b)\ln n + a\ln\left( 1 + \frac{1}{n} \right) + b\ln\left( 1 + \frac{2}{n} \right) \\
 = (1 + a + b)\ln n + a\left( \frac{1}{n} - \frac{1}{2n^{2}} + o\left( \frac{1}{n^{2}} \right) \right) + b\left( \frac{2}{n} - \frac{1}{2}\left( \frac{2}{n} \right)^{2} + o\left( \frac{1}{n^{2}} \right) \right) \\
 = (1 + a + b)\ln n + (a + 2b)\frac{1}{n} - \frac{1}{2}(a + 4b)\frac{1}{n^{2}} + o\left( \frac{1}{n^{2}} \right)
\end{matrix}
$$
- $$
\begin{aligned}
\lim_{n \rightarrow \infty} & \left( \frac{n}{1^{\alpha} + 2^{\alpha} + \cdots + n^{\alpha}}/\frac{1}{n^{\alpha}} \right) = \lim_{n \rightarrow \infty}\frac{1}{\left\lbrack \left( \frac{1}{n} \right)^{\alpha} + \left( \frac{2}{n} \right)^{\alpha} + \cdots + \left( \frac{n}{n} \right)^{\alpha} \right\rbrack\frac{1}{n}} \\
 & = \frac{1}{\lim_{n \rightarrow \infty}\sum_{i = 1}^{n}\left( \frac{i}{n} \right)^{\alpha} \cdot \frac{1}{n}} = \frac{1}{\int_{0}^{1}x^{\alpha}dx} = \frac{1}{\frac{1}{\alpha + 1}} = \alpha + 1.
\end{aligned}
$$

## 二级结论与解题套路
- 常数项级数的敛散性与和是级数研究中最基本的问题，将函数项级数中的变量相对固定，都可视为常数项级数。级数是否收敛表现为其部分和数列是否有极限，所以在第1章中有关数列极限的理论与方法对本节内容的学习是很有帮助的。
- 正项级数的显著特点是其部分和数列 $\{ S_{n}\}$ 单调增加. 因此, 级数是否收敛就取决于 $\{ S_{n}\}$ 是否有上界. 基于这个原理就产生了很多审敛法 (充分条件). 读者要熟记各种方法的条件与结论以及所适用的类型, 做到知识的灵活应用.
- 评注（1）级数是否收敛取决于其通项趋于零的速度. 若通项是 $1^{\infty}$ 类型，则其极限一般不会为零，级数是发散的；
- 解（1） $u_{n} = \frac{1}{3^{\frac{1 + \frac{1}{2} + \cdots + \frac{1}{n}}{n}}}$ 方法1由 $\frac{1}{n} > \ln\left( 1 + \frac{1}{n} \right)$ ，有 $1 + \frac{1}{2} + \ldots + \frac{1}{n} > \ln(1 + 1) + \ln\left( 1 + \frac{1}{2} \ri
- 方法 2 由于 $\lim_{n \rightarrow \infty}\left( 1 + \frac{1}{2} + \cdots + \frac{1}{n} - \ln n \right) = C$ （C 为欧拉常数，见 1.2 例 4），则
- 评注 使用比较审敛法的关键在于选取适当的比较标准，这可通过对级数一般项的适当放缩去寻找，或通过同阶（等价）无穷小（大）去寻找.
- 评注 求数项级数的和通常有以下四种方式:
- 评注 注意拆分式:
- 在（\*）式两边取极限，并注意 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，所以 $\lim_{n \rightarrow \infty}S_{n}$ 存在，原级数收敛.
- 分析 可以有不同思路. 一是利用对数的性质化简部分和, 再讨论极限存在的情况; 二是利用泰勒公式将级数的通项展开, 再用比较法作讨论.
- 解 方法1 若级数收敛，则 $a_{n} = \ln n(n + 1)^{a}(n + 2)^{b} \rightarrow 0$ ， $(n \rightarrow \infty)$ ，必有 $a + b = - 1$
- 方法 2 将级数的通项变形，并由泰勒公式得
- 评注 利用泰勒公式展开的目的是要找到通项 $u_{n}$ 关于无穷小 $\frac{1}{n}$ 的阶 $p$ ，以便于与 $\frac{1}{n^{p}}$ 作比较。确定通项 $u_{n}$ 关于无穷小 $\frac{1}{n}$ 的阶的常用方法是：等价无穷小，泰勒公式。

## 典型例题一句话思路索引 (书名 | 章节)
- 例1 判别下列级数的敛散性：(1) $\sum_{n = 1}^{\infty}\frac{n^{n + \frac{1}{n}}}{\left( n + \frac{1}{n} \right)^{n}}$ ; (2) $\sum_{n = 3}^{\infty}\frac{\ln^{q}n}{n^{p}}(p,q > 0)$ — （1） $u_{n} = \frac{n^{n} \cdot n^{\frac{1}{n}}}{\left( n + \frac{1}{n} \right)^{n}} = \frac{n^{\frac{1}{n}}}{\left( 1 + \frac{1}{n^{2}} \right)^{n}},$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 2 判别下列级数的敛散性: (1) $\frac{1}{3} + \frac{1}{3\sqrt{3}} + \frac{1}{3\sqrt{3}\sqrt[3]{3}} + \cdots + \frac{1}{3\sqrt{3}\sqrt[3]{3}\cdots\sqrt[n]{3}};$ (2) $\sum_{n = 1}^{\infty}\frac{\ln(n!)}{n^{\alpha}} — 两道题都不宜用比值法或根值法（极限为 1），可考虑用比较审敛法. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 4 ），则 — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例1 中（2）知，级数 $\sum_{n = 1}^{\infty}\frac{\ln n}{n^{\alpha - 1}}$ 收敛，所以 $\sum_{n = 1}^{\infty}u_{n}$ 收敛 — 令 $A_{1} = \sqrt{2},A_{n} = \sqrt{2 + A_{n - 1}}(n = 1,2,\ldots)$ ，则原级数可表示为 $\sqrt{2} + \sum_{n = 1}^{\infty}\sqrt{2 - A_{n}}$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 3 研究级数 $\sqrt{2} + \sqrt{2 - \sqrt{2}} + \sqrt{2 - \sqrt{2 + \sqrt{2}}} + \sqrt{2 - \sqrt{2 + \sqrt{2 + \sqrt{2}}}} + \cdots$ 的收敛性 — 令 $A_{1} = \sqrt{2},A_{n} = \sqrt{2 + A_{n - 1}}(n = 1,2,\ldots)$ ，则原级数可表示为 $\sqrt{2} + \sum_{n = 1}^{\infty}\sqrt{2 - A_{n}}$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例4 设正项级数 $\{ a_{n}\}$ 满足条件： $\lim_{n \rightarrow \infty}\frac{\ln a_{n}}{\ln n} = q$ ， — 明：当 $q < - 1$ 时，级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 5 对于 x \> 1， — 明级数 $\frac{x}{x + 1} + \frac{x^{2}}{(x + 1)(x^{2} + 1)} + \frac{x^{4}}{(x + 1)(x^{2} + 1)(x^{4} + 1)} + \cdots$ 收敛，并求级数的和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例24 ，8 — 明级数 $\sum_{n = 0}^{\infty}\frac{1}{a_{n}}$ 收敛，并求其和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例12 ）; — 明级数 $\sum_{n = 0}^{\infty}\frac{1}{a_{n}}$ 收敛，并求其和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例11 、13） — 明级数 $\sum_{n = 0}^{\infty}\frac{1}{a_{n}}$ 收敛，并求其和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 6 设 $m \geq 1$ 为正整数， $a_{n}$ 是 $(1 + x)^{n + m}$ 中 $x^{n}$ 的系数， — 明级数 $\sum_{n = 0}^{\infty}\frac{1}{a_{n}}$ 收敛，并求其和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例7 设数列 $\{ a_{n}\}$ 是单调的，而且 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，试证： $\sum_{n = 1}^{\infty}n(a_{n} - a_{n + 1})$ 收敛 — $\sum_{n = 1}^{\infty}n(a_{n} - a_{n + 1})$ 收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例8 设 $\sum_{n = 1}^{\infty}\ln n(n + 1)^{a}(n + 2)^{b}$ ，问 $a,b$ 取何值时该级数收敛 — 方法1 若级数收敛，则 $a_{n} = \ln n(n + 1)^{a}(n + 2)^{b} \rightarrow 0$ ， $(n \rightarrow \infty)$ ，必有 $a + b = - 1$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 9 设实常数 $\alpha > 1$ ， — 明：级数 $\sum_{n = 1}^{\infty}\frac{n}{1^{\alpha} + 2^{\alpha} + \cdots + n^{\alpha}}$ 收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 10 设级数 $\sum_{n = 1}^{\infty}u_{n}$ 的各项 $u_{n} > 0,n = 1,2,\cdots,\{ v_{n}\}$ 为一正实数列，记 $a_{n} = \frac{u_{n}v_{n}}{u_{n + 1}} - v_{n + 1}$ — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11703 | 切片: puheping_vol2_ch002_p1*