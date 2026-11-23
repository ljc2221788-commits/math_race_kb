# 卡片: zhidao_vol1_ch004_p5
来源书名: 《大学数学竞赛指导》
章节: 曲线积分与曲面积分 第3讲
卷/分册: vol1 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\mid a_{n}b_{n} \mid \leq M \mid b_{n} \mid ,\quad n = 1,2,\ldots.$
- $f(x) = f(0) + f'(0)x + \frac{f^{''}(\theta x)}{2!}x^{2} = \frac{f^{''}(\theta x)}{2}x^{2},\quad 0 < \theta < 1$
- $S_{2n} = \sum_{k = 2}^{2n}\frac{( - 1)^{k}}{\sqrt{k + ( - 1)^{k}}} = \left( \frac{1}{\sqrt{3}} - \frac{1}{\sqrt{2}} \right) + \left( \frac{1}{\sqrt{5}} - \frac{1}{\sqrt{4}} \right) + \ldots + \left( \frac{1}{\sqrt{2n + 1}} - \frac{1}{\sqrt{2n}} \right)$
- $$
\begin{aligned}
S_{2n} & > \left( \frac{1}{\sqrt{4}} - \frac{1}{\sqrt{2}} \right) + \left( \frac{1}{\sqrt{6}} - \frac{1}{\sqrt{4}} \right) + \ldots + \left( \frac{1}{\sqrt{2n + 2}} - \frac{1}{\sqrt{2n}} \right) \\
 & = \frac{1}{\sqrt{2n + 2}} - \frac{1}{\sqrt{2}} > - \frac{1}{\sqrt{2}},
\end{aligned}
$$
- $\lim_{n \rightarrow \infty}S_{2n + 1} = \lim_{n \rightarrow \infty}(S_{2n} + u_{n}) = S + 0 = S.$
- $a_{n} = - \int_{n\pi}^{0}(n\pi - t)|\sin t|dt = n\pi\int_{0}^{n\pi}|\sin x|dx - \int_{0}^{n\pi}x|\sin x|dx,$
- $\sum_{n = 1}^{\infty}x^{n} = \frac{1}{1 - x},\quad - 1 < x < 1,$
- $\sum_{n = 0}^{\infty}nx^{n - 1} = \frac{1}{(1 - x)^{2}},\quad - 1 < x < 1,$
- $\sum_{n = 1}^{\infty}nx^{n} = \frac{x}{(1 - x)^{2}},\quad - 1 < x < 1.$
- $\sum_{n = 1}^{\infty}n^{2}x^{n - 1} = \frac{1 + x}{(1 - x)^{3}},\quad - 1 < x < 1,$
- $S(x) = \sum_{n = 1}^{\infty}n^{2}x^{n} = \frac{x(1 + x)}{(1 - x)^{3}},\quad - 1 < x < 1.$
- $\sum_{n = 1}^{\infty}\frac{a_{n}}{2^{n}} = \pi\sum_{n = 1}^{\infty}\frac{n^{2}}{2^{n}} = \pi S\left( \frac{1}{2} \right) = 6\pi.$
- $1 - \frac{1}{2^{x}} + \frac{1}{3} - \frac{1}{4^{x}} + \ldots + \frac{1}{2n - 1} - \frac{1}{(2n)^{x}} + \ldots$
- $\left( 1 - \frac{1}{2^{x}} \right) + \left( \frac{1}{3} - \frac{1}{4^{x}} \right) + \ldots + \left( \frac{1}{2n - 1} - \frac{1}{(2n)^{x}} \right) + \ldots = \sum_{k = 1}^{\infty}\left( \frac{1}{2k - 1} - \frac{1}{(2k)^{x}} \right)$
- $1 - \left( \frac{1}{2^{x}} - \frac{1}{3} \right) - \left( \frac{1}{4^{x}} - \frac{1}{5} \right) - \ldots - \left( \frac{1}{(2n)^{x}} - \frac{1}{2n + 1} \right) - \ldots,$
- $$
\begin{aligned}
S_{2n} & = 1 - \frac{1}{2^{x}} + \frac{1}{3} - \frac{1}{4^{x}} + \ldots + \frac{1}{2n - 1} - \frac{1}{(2n)^{x}} \\
 & = \left( 1 + \frac{1}{3} + \ldots + \frac{1}{2n - 1} \right) - \left( \frac{1}{2^{x}} + \frac{1}{4^{x}} + \ldots + \frac{1}{(2n)^{x}} \right),
\end{aligned}
$$
- $A = \sum_{n = 1}^{\infty}\frac{n^{2}}{(1 + i)^{n}}.$
- $A = \sum_{n = 1}^{\infty}\frac{n^{2}}{(1 + i)^{n}} = \frac{(1 + i)(2 + i)}{i^{3}}.$
- $\sum_{n = 1}^{\infty}\frac{n}{a_{1} + a_{2} + \cdots + a_{n}}$
- $0 < \frac{1}{a_{n}} = \frac{n}{na_{n}} \leq \frac{n}{a_{1} + a_{2} + \cdots + a_{n}}.$

## 二级结论与解题套路
- 证 方法1 由洛必达法则， $\lim_{x \rightarrow 0}\frac{f(x)}{x^{2}} = \lim_{x \rightarrow 0}\frac{f'(x)}{2x} = \lim_{x \rightarrow 0}\frac{f''(x)}{2} = \frac{f''(0)}{2},$
- 方法2 因为函数 $f(x)$ 在 $x = 0$ 的某邻域内具有二阶连续导数，则 $f''(x)$ 在该邻域内的某闭子区间 $\lbrack - a,a\rbrack$ 上有界，即存在常数 $M > 0$ ，使得 $|f''(x)| \leq M$ . 由泰勒公式
- 注 问：级数 $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}}{\sqrt{n} + ( - 1)^{n}}$ 是否收敛？
- 注 对于 $x > 1$ 的情形, 可以使用部分和来证. 事实上, 因为

## 典型例题一句话思路索引 (书名 | 章节)
- 例4.8 设函数 $f(x)$ 在 $x = 0$ 的某邻域内具有二阶连续导数，且 $\lim_{x \rightarrow 0}\frac{f(x)}{x} = 0$ ， — 明：级数 $\sum_{n = 1}^{(x)}f\left( \frac{1}{n} \right)$ 绝对收敛. [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例4.9  — 明：级数 $\sum_{n = 2}^{(\infty)}\frac{( - 1)^{n}}{\sqrt{n + ( - 1)^{n}}}$ 条件收敛. [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.10 设 $a_{n} = \int_{0}^{n\pi}x \mid \sin x \mid dx,n = 1,2,\cdots$ ，试求 $\sum_{n = 1}^{\infty}\frac{a_{n}}{2^{n}}$ 的值 — 令 $x = n\pi - t$ ，则 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例4.11 讨论级数 — （1） $x = 1$ 时，级数为 $1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \ldots + \frac{1}{2n - 1} - \frac{1}{2n} + \ldots$ ，由莱布尼茨判别法知，该级数收敛 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.12 对实数 p，试讨论级数 $\sum_{n = 2}^{\infty}\frac{x^{n}}{n^{p}\ln n}$ 的收敛域 — 记 $a_{n} = \frac{1}{n^{p}\ln n}$ , 由 $L = \lim_{n \rightarrow \infty}\frac{a_{n + 1}}{a_{n}} = 1$ 知, 该幂级数的收敛半径为 $R = \frac{1}{L} = 1$ , 收敛区间为 $( - 1,1 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.13 设某人在银行存款 A 元, 假定银行存款的年利率为 i, 依复利计算, 如果他要在第一年末提取 1 元, 在第二年末提取 4 元 — 设 $A_{n}$ 是为了保证在第 $n$ 年末提取 $n^{2}$ 元所存 $n$ 年的本金, 那么这部分本金第 $n$ 年末的本利和为 $A_{n}(1 + i)^{n}$ , 于是有 $A_{n}(1 + i)^{n} = n^{2}$ , 得 $A_{n} = \frac{n^{2}}{(1 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例4.14 设正数列 $\{ a_{n}\}$ 单调增加， — 明：级数 $\sum_{n = 1}^{\infty}\frac{1}{a_{n}}$ 收敛的充分必要条件是级数 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.15  — 明：若级数 $\sum_{n = 1}^{\infty}\frac{1}{p_{n}}$ 收敛（其中 $p_{1},p_{2},\cdots,p_{n},\cdots$ 为正实数），则级数 $\sum_{n = 1}^{\infty}\frac{n^{2}}{(p_{1} + p_{2} + \cd [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.16 设 $a_{0} = 4,a_{1} = 1,a_{n - 2} = n(n - 1)a_{n},n \geq 2,$ (1) 求幂级数 $\sum_{n = 0}^{(\infty)}a_{n}x^{n}$ 的和函数 $S(x)$ ; (2) 求 $S(x)$ 的极值 — （1）设幂级数 $\sum_{n = 0}^{+ \infty}a_{n}x^{n}$ 的收敛区间为 $( - R,R)$ ，逐项求导得 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例4.17 求幂级数 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3n + 1}x^{3n}$ 的收敛域与和函数，并求 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3n + 1}$ 的和 — $\lim_{n \rightarrow \infty}\left| \frac{u_{n + 1}(x)}{u_{n}(x)} \right| = \lim_{n \rightarrow \infty}\left| \frac{x^{3n + 3}}{3n + 4}/\frac{x^{3n}}{3 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]

---
*字符数: 11659 | 切片: zhidao_vol1_ch004_p5*