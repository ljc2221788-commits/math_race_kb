# 卡片: puheping_vol1_ch002_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第1章 函数、极限、连续
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\lim_{x \rightarrow 0^{-}}\left( \frac{\ln\left( 1 + e^{\frac{2}{x}} \right)}{\ln\left( 1 + e^{\frac{1}{x}} \right)} - 2\lbrack x\rbrack \right) = \lim_{x \rightarrow 0^{-}}\left( \frac{\ln\left( 1 + e^{\frac{2}{x}} \right)}{\ln\left( 1 + e^{\frac{1}{x}} \right)} + 2 \right) = \lim_{x \rightarrow 0^{-}}\frac{e^{\frac{2}{x}}}{e^{\frac{1}{x}}} + 2 = \lim_{x \rightarrow 0^{-}}e^{\frac{1}{x}} + 2 = 2$
- $$
\begin{aligned}
\lim_{x \rightarrow 0^{+}} & \left( \frac{\ln(1 + e^{\frac{2}{x}})}{\ln(1 + e^{\frac{1}{x}})} - 2\lbrack x\rbrack \right) = \lim_{x \rightarrow 0^{+}}\left( \frac{\ln(1 + e^{\frac{2}{x}})}{\ln(1 + e^{\frac{1}{x}})} + 0 \right) = \lim_{x \rightarrow 0^{+}}\frac{\ln\left\lbrack e^{\frac{2}{x}}(e^{- \frac{2}{x}} + 1) \right\rbrack}{\ln\left\lbrack e^{\frac{1}{x}}(e^{- \frac{1}{x}} + 1) \right\rbrack} \\
 & = \lim_{x \rightarrow 0^{+}}\frac{\frac{2}{x} + \ln(1 + e^{- \frac{2}{x}})}{\frac{1}{x} + \ln(1 + e^{- \frac{1}{x}})} = \lim_{x \rightarrow 0^{+}}\frac{2 + x\ln(1 + e^{- \frac{2}{x}})}{1 + x\ln(1 + e^{- \frac{1}{x}})} = 2.
\end{aligned}
$$
- $a(x - 1)^{2} + b(x - 1) + c - \sqrt{x^{2} + 3} = o((x - 1)^{2})$
- $\left| \lim_{x \rightarrow 1}\left( a(x - 1)^{2} + b(x - 1) + c - \sqrt{x^{2} + 3} \right) = 0 \right.\$
- $\lim_{x \rightarrow 1}\frac{a(x - 1)^{2} + b(x - 1) + c - \sqrt{x^{2} + 3}}{x - 1} = 0$
- $b = \lim_{x \rightarrow 1}\frac{\sqrt{x^{2} + 3} - 2}{x - 1} = \lim_{x \rightarrow 1}\frac{x^{2} - 1}{(x - 1)(\sqrt{x^{2} + 3} + 2)} = \frac{1}{2}$
- $$
\begin{matrix}
a = - \lim_{x \rightarrow 1}\frac{\frac{1}{2}(x - 1) + 2 - \sqrt{x^{2} + 3}}{(x - 1)^{2}} = - \frac{1}{2}\lim_{x \rightarrow 1}\frac{x + 3 - 2\sqrt{x^{2} + 3}}{(x - 1)^{2}} \\
 = \frac{3}{2}\lim_{x \rightarrow 1}\frac{(x - 1)^{2}}{(x - 1)^{2}(x + 3 + 2\sqrt{x^{2} + 3})} = \frac{3}{16}.
\end{matrix}
$$
- $\lim_{n \rightarrow \infty}(x_{n} - x_{n - 1}) = \lim_{n \rightarrow \infty}(x_{n} - n\pi) - \lim_{n \rightarrow \infty}(x_{n - 1} - (n - 1)\pi) + \pi = \frac{\pi}{2} - \frac{\pi}{2} + \pi = \pi.$
- $n(1 + x)^{n - 1} = \sum_{k = 1}^{n}C_{n}^{k}kx^{k - 1}$
- $nx(1 + x)^{n - 1} = \sum_{k = 1}^{n}C_{n}^{k}kx^{k}$
- $n((1 + x)^{n - 1} + n(n - 1)x(1 + x)^{n - 2} = \sum_{k = 1}^{n}C_{n}^{k}k^{2}x^{k - 1}$
- $\sum_{k = 1}^{n}C_{n}^{k}k^{2} = n(n + 1)2^{n - 2}$
- $\lim_{n \rightarrow \infty}\frac{2^{- n}}{n(n + 1)}\sum_{k = 1}^{n}C_{n}^{k} \cdot k^{2} = \lim_{n \rightarrow \infty}\frac{2^{- n}}{n(n + 1)}n(n + 1)2^{n - 2} = \frac{1}{4}$
- $\lim_{f(x) \rightarrow 0}\frac{\sin f(x)}{f(x)} = 1,\quad\lim_{f(x) \rightarrow \infty}\left( 1 + \frac{1}{f(x)} \right)^{f(x)} = e$
- $x \sim \sin x \sim \arcsin x \sim \tan x \sim \arctan x \sim \ln(1 + x) \sim e^{x} - 1,(1 + x)^{\alpha} - 1 \sim \alpha x,1 - \cos x \sim \frac{1}{2}x^{2}.$
- $$
\begin{aligned}
\text{原式} & = \lim_{t \rightarrow 0}\frac{1 - \sqrt[n]{\cos 2n\pi t}}{t\lbrack(t + 1)^{t + 1} - 1\rbrack} = - \lim_{t \rightarrow 0}\frac{\lbrack 1 + (\cos 2n\pi t - 1)\rbrack^{\frac{1}{n}} - 1}{t\lbrack e^{(t + 1)\ln(t + 1)} - 1\rbrack} \\
 & = - \lim_{t \rightarrow 0}\frac{\frac{1}{n}(\cos 2n\pi t - 1)}{t(t + 1)\ln(t + 1)} = \lim_{t \rightarrow 0}\frac{\frac{1}{n} \cdot \frac{1}{2}(2n\pi t)^{2}}{t^{2}(t + 1)} = 2n\pi^{2}.
\end{aligned}
$$
- $$
\begin{aligned}
\text{原式} & = \lim_{x \rightarrow 0}x^{- 2}\left\lbrack (1 - \cos x) + \cos x \cdot (1 - \sqrt{\cos 2x}) + \cos x \cdot \sqrt{\cos 2x} \cdot (1 - \sqrt[3]{\cos 3x}) \right\rbrack \\
 & = \lim_{x \rightarrow 0}x^{- 2}(1 - \cos x) + \lim_{x \rightarrow 0}x^{- 2}(1 - \sqrt{\cos 2x}) + \lim_{x \rightarrow 0}x^{- 2}(1 - \sqrt[3]{\cos 3x}) \\
 & = \frac{1}{2} + \frac{1}{2}\lim_{x \rightarrow 0}x^{- 2}(1 - \cos 2x) + \frac{1}{3}\lim_{x \rightarrow 0}x^{- 2}(1 - \cos 3x) \\
 & = \frac{1}{2} + 1 + \frac{3}{2} = 3.
\end{aligned}
$$
- $(1 + a_{1}t)(1 + a_{2}t)\ldots(1 + a_{k}t) = 1 + \left( \sum_{i = 1}^{k}a_{i} \right)t + \left( \sum_{1 = i < j}^{k}a_{i}a_{j} \right)t^{2} + \ldots + (a_{1}a_{2}\ldots a_{k})t^{k},$
- $\sqrt[k]{(1 + a_{1}t)(1 + a_{2}t)\cdots(1 + a_{k}t)} - 1 = \sqrt[k]{1 + \left( \sum_{i = 1}^{k}a_{i} \right)t + o(t)} - 1 \sim \frac{1}{k}\left( \sum_{i = 1}^{k}a_{i} \right)t + o(t),$
- $\text{原式} = \lim_{t \rightarrow 0^{+}}\frac{\frac{1}{k}\left( \sum_{i = 1}^{k}a_{i} \right)t + o(t)}{t} = \frac{a_{1} + a_{2} + \cdots + a_{k}}{k}.$

## 二级结论与解题套路
- 评注 求分段函数在分段点的极限， 或 $x \rightarrow x_{0}$ 的极限式中含有 $\overset{1}{a^{x - x_{0}}}(a > 0,a \neq 1)$ ，或$\arctan\frac{1}{x - x_{0}} \cdot arccot\frac{1}{x - x_{0}}$ 的，要分别讨论左右极限.
- 评注 若一个 $\frac{0}{0}$ 型极限式中有几个待定常数，可利用分子、分母无穷小的比较以及原极限式建立与待定系数个数相同的等式（方程组），再解方程组求得所需的常数. 为得到不同的等式，常使用洛必达法则. 对不是 $\frac{0}{0}$ 型的不定式，可作恒等变形或变量代换化为 $\frac{0}{0}$ 型来求.
- 也可用以下方法求得极限：
- （2）等价无穷小替换定理：设 $\alpha \sim \alpha',\beta \sim \beta'$ , 则 $lim\frac{\beta}{\alpha} = lim\frac{\beta'}{\alpha'}$
- 评注 若极限式中有幂指函数 $f(x)^{g(x)}$ ，常用换底公式 $f(x)^{g(x)} = e^{g(x)\ln f(x)}$ 将其化为指数函数来处理.
- 评注 对1∞ 类型的极限 $\lim f(x)^{g(x)}$ ，通常有两种变形方式：一是化为 $\mathbf{e}^{\ln g(x) \cdot \ln f(x)}$ ，二是化为$\mathbf{e}^{\lim\left( f(x) - 1 \right) \cdot g(x)}$ ，后两者的指数均为的0·∞型不定式. 通常，第二种形式的计算更为简便.
- 评注 注意等价无穷小：若 $f(x)1$ ，则 $\sqrt[n]{f(x)} - 1 \sim \frac{1}{n}(f(x) - 1)$
- 3.利用无穷小的性质计算
- 评注 因为极限式中有函数 $e^{x}$ ，若直接计算，需分别讨论 $x \rightarrow - \infty$ 与 $x \rightarrow + \infty$ 的情形.
- 解 方法1 因为 $\lim_{x \rightarrow 0}\frac{f(x)}{1 - \cos x} = \lim_{x \rightarrow 0}\frac{f(x)}{\frac{1}{2}x^{2}} = 4$ ，则
- 方法 2 由 $\lim_{x \rightarrow 0}\frac{f(x)}{x^{2}} = 2$ ，得 $\lim_{x \rightarrow 0}\frac{f(x)}{x} = 0$ ，所以 $\lim_{x \rightarrow 0}\left( 1 + \frac{f(x)}{x} \right)^{\frac{1}{x}} = \mathbf{e}^{x \rightarrow 0\frac{f(x)}{x^{2
- 评注 利用已知极限得到极限式中抽象函数的局部表达式，再作相关运算，这是处理局部问题（如极限、极值等）较常用的方法.
- 分析 将\[ \]x 用x 去估计得到不等式，再用夹逼原理求极限；也可用\[ \]x 去表示x，再用无穷小的性质求极限.
- 解 方法1 因为 $x - 1 \leq \lbrack x\rbrack \leq x,(\forall x \in \mathbf{R})$ ，则

## 典型例题一句话思路索引 (书名 | 章节)
- 例5 计算 $\lim_{x \rightarrow 0}\left( \frac{\ln(1 + e^{\frac{2}{x}})}{\ln(1 + e^{\frac{1}{x}})} - 2\lbrack x\rbrack \right)$ ,\[ \]x x表示不超过 的最大整数 — $$\lim_{x \rightarrow 0^{-}}\left( \frac{\ln\left( 1 + e^{\frac{2}{x}} \right)}{\ln\left( 1 + e^{\frac{1}{x}} \right)} - 2\lbrack x\rbrack \right) = \ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例6 试确定a，b，c的值，使极限等式 $\lim_{x \rightarrow 1}\frac{a(x - 1)^{2} + b(x - 1) + c - \sqrt{x^{2} + 3}}{(x - 1)^{2}} = 0$ 成立 — 出所求的常数 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 7 设 $x_{1},x_{2},\cdots$ 为方程 $\tan x = x$ 的全体正根按增序排成的数列，求 $\lim_{n \rightarrow \infty}(x_{n} - x_{n - 1})$ — 令 $f(x) = \tan x - x$ ，由于 $\lim_{x \rightarrow \left( n\pi - \frac{\pi}{2} \right)^{+}}f(x) = - \infty\ ,\lim_{x \rightarrow \left( n\pi + \frac{\pi}{ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 8 求 $\lim_{n \rightarrow \infty}\frac{2^{- n}}{n(n + 1)}\sum_{k = 1}^{n}C_{n}^{k} \cdot k^{2} — 对二项公式 $(1 + x)^{n} = \sum_{k = 0}^{n}C_{n}^{k}x^{k}$ 两边求导得： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例9 求极限 $\lim_{x \rightarrow 0}\frac{1}{x^{3}}\left\lbrack \left( \frac{2 + \cos x}{3} \right)^{x} - 1 \right\rbrack$ — 原 $\overrightarrow{\mathfrak{x}}\overset{\vartriangle}{=}\lim_{\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 10 计算 $\lim_{n \rightarrow \infty}\tan^{n}\left( \frac{\pi}{4} + \frac{2}{n} \right)$ — 原式 $: = \lim_{n \rightarrow \infty}\left\lbrack \frac{1 + \tan\frac{2}{n}}{1 - \tan\frac{2}{n}} \right\rbrack^{n} = \lim_{n \rightarrow \infty}\left\l [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 11 求 $\lim_{x \rightarrow 1}\frac{1 - \sqrt[n]{\cos 2n\pi x}}{(x - 1)(x^{x} - 1)} — 令 $t = x - 1$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 12 计算 $\lim_{x \rightarrow 0}x^{- 2}\left( 1 - \cos x \cdot \sqrt{\cos 2x} \cdot \sqrt[3]{\cos 3x} \right)$ — $$\begin{aligned} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 13 求 $\lim_{x \rightarrow + \infty}\left\lbrack \sqrt[k]{(x + a_{1})(x + a_{2})\cdots(x + a_{k})} - x \right\rbrack$ — 令 $x = \frac{1}{t}$ ，则原 $\overrightarrow{\pm} \smallsetminus = \lim_{t0^{+}}\frac{\sqrt[k]{(1 + a_{1}t)(1 + a_{2}t)\cdots(1 + a_{k}t)} - 1}{t}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 14 求 $\lim_{x \rightarrow \infty}\frac{3x + \sqrt{e^{x}}\sin x}{x^{2}(1 + e^{x})}$ — $\frac{3x + \sqrt{e^{x}}\sin x}{x^{2}(1 + e^{x})} = \frac{3}{x} \cdot \frac{1}{1 + e^{x}} + \frac{1}{x^{2}}\frac{\sqrt{e^{x}}\sin x}{1 + e^{x}}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 15 已知 $\lim_{x \rightarrow 0}\frac{f(x)}{1 - \cos x} = 4 — 方法1 因为 $\lim_{x \rightarrow 0}\frac{f(x)}{1 - \cos x} = \lim_{x \rightarrow 0}\frac{f(x)}{\frac{1}{2}x^{2}} = 4$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 16 求 $\lim_{x \rightarrow \infty}\frac{x}{\lbrack x\rbrack}$ ，其中\[x\]为取整函数 — 方法1 因为 $x - 1 \leq \lbrack x\rbrack \leq x,(\forall x \in \mathbf{R})$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]

---
*字符数: 11735 | 切片: puheping_vol1_ch002_p2*