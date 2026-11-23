# 卡片: zhidao_vol1_ch004_p4
来源书名: 《大学数学竞赛指导》
章节: 曲线积分与曲面积分 第3讲
卷/分册: vol1 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\mid x_{n - 1} + 2x_{n} - 3a \mid = \mid 2(x_{n} - a) + (x_{n - 1} - a) \mid < \varepsilon.$
- $\mid x_{n} - a \mid < \frac{\varepsilon}{2} + \frac{1}{2} \mid x_{n - 1} - a \mid ,\quad n = N,N + 1,\ldots.$
- $\mid x_{N + 1} - a \mid < \frac{\varepsilon}{2} + \frac{1}{2} \mid x_{N} - a \mid ,\quad \mid x_{N + 2} - a \mid < \frac{\varepsilon}{2} + \frac{1}{2} \mid x_{N + 1} - a \mid ,\ldots,$
- $\mid x_{N + k} - a \mid < \frac{\varepsilon}{2} + \frac{1}{2} \mid x_{N + k - 1} - a \mid ,$
- $y_{n} = x_{n - 1} + x_{n} = 0,\quad n = 2,3,\ldots.$
- $$
\begin{aligned}
 & \sum_{k = 2}^{n}( - 2)^{k - 1}y_{k} = \sum_{k = 2}^{n}\lbrack( - 2)^{k - 1}x_{k - 1} - ( - 2)^{k}x_{k}\rbrack = - 2x_{1} - ( - 2)^{n}x_{n}. \\
 & \quad\quad\text{以}\quad\quad x_{n} = \frac{- 2x_{1} - \sum_{k = 2}^{n}( - 2)^{k - 1}y_{k}}{( - 2)^{n}},\quad n = 2,3,\ldots,
\end{aligned}
$$
- $$
\begin{aligned}
\lim_{n \rightarrow \infty}x_{2n} & = \lim_{n \rightarrow \infty}\frac{- 2x_{1} - \sum_{k = 2}^{2n}( - 2)^{k - 1}y_{k}}{2^{2n}} \\
 & = \lim_{n \rightarrow \infty}\frac{- ( - 2)^{2n - 1}y_{2n} - ( - 2)^{2n - 2}y_{2n - 1}}{2^{2n} - 2^{2n - 2}} \\
 & = \lim_{n \rightarrow \infty}\frac{2y_{2n} - y_{2n - 1}}{3} = a.
\end{aligned}
$$
- $\lim_{n \rightarrow \infty}\frac{y_{n} - y_{n - 1}}{x_{n} - x_{n - 1}} = a(a \in \mathbb{R}),\quad + \infty\text{或} - \infty,$
- $\lim_{n \rightarrow \infty}\frac{y_{n}}{x_{n}} = \lim_{n \rightarrow \infty}\frac{y_{n} - y_{n - 1}}{x_{n} - x_{n - 1}}.$
- $\lim_{n \rightarrow \infty}\frac{y_{n} - y_{n - 1}}{x_{n} - x_{n - 1}} = a(a \in \mathbb{R}),\quad + \infty\text{或} - \infty,$
- $\lim_{n \rightarrow \infty}\frac{y_{n}}{x_{n}} = \lim_{n \rightarrow \infty}\frac{y_{n} - y_{n - 1}}{x_{n} - x_{n - 1}}.$
- $\lim_{n \rightarrow \infty}\left( \frac{1}{x_{1} + 1} + \frac{1}{x_{2} + 1} + \ldots + \frac{1}{x_{n} + 1} \right).$
- $\frac{1}{x_{n} + 1} = \frac{x_{n}}{x_{n + 1}} = \frac{x_{n}^{2}}{x_{n + 1}x_{n}} = \frac{x_{n + 1} - x_{n}}{x_{n + 1}x_{n}} = \frac{1}{x_{n}} - \frac{1}{x_{n + 1}},$
- $$
\begin{aligned}
S_{n} & = \frac{1}{x_{1} + 1} + \frac{1}{x_{2} + 1} + \ldots + \frac{1}{x_{n} + 1} \\
 & = \left( \frac{1}{x_{1}} - \frac{1}{x_{2}} \right) + \left( \frac{1}{x_{2}} - \frac{1}{x_{3}} \right) + \ldots + \left( \frac{1}{x_{n}} - \frac{1}{x_{n + 1}} \right) = \frac{1}{x_{1}} - \frac{1}{x_{n + 1}}.
\end{aligned}
$$
- $\lim_{n \rightarrow \infty}S_{n} = \lim_{n \rightarrow \infty}\left( \frac{1}{x_{1}} - \frac{1}{x_{n}} \right) = \frac{1}{x_{1}} - A = \frac{1}{x_{1}}.$
- $a = \frac{3(1 + a)}{3 + a}.$
- $$
\begin{aligned}
|x_{n} - \sqrt{3}| & = \left| \frac{3(1 + x_{n - 1})}{3 + x_{n - 1}} - \sqrt{3} \right| = \frac{(3 - \sqrt{3})|x_{n - 1} - \sqrt{3}|}{3 + x_{n - 1}} \\
 & \leq \frac{3 - \sqrt{3}}{3}|x_{n - 1} - \sqrt{3}| \leq \ldots \leq \left( \frac{3 - \sqrt{3}}{3} \right)^{n - 1}|x_{1} - \sqrt{3}|,
\end{aligned}
$$
- $0 < x_{n + 1} = \frac{3(1 + x_{n})}{3 + x_{n}} = 3 - \frac{6}{3 + x_{n}} \leq 3 - \frac{6}{3 + \sqrt{3}} = \sqrt{3},$
- $x_{n + 1} = \frac{3(1 + x_{n})}{3 + x_{n}} = 3 - \frac{6}{3 + x_{n}} \geq 3 - \frac{6}{3 + \sqrt{3}} = \sqrt{3},$
- $\frac{x_{n} - \sqrt{3}}{x_{n} + \sqrt{3}} = \frac{3 - \sqrt{3}}{3 + \sqrt{3}} \cdot \frac{x_{n - 1} - \sqrt{3}}{x_{n - 1} + \sqrt{3}}.$

## 二级结论与解题套路
- 方法2（1）设 $\lim_{n \rightarrow \infty}y_{n} = 3a$ ，由 $y_{n} = x_{n - 1} + 2x_{n}$ 知， $( - 2)^{n - 1}y_{n} = ( - 2)^{n - 1}$ $x_{n - 1} - ( - 2)^{n}x_{n}$ ，于是
- 注 施托尔茨公式 (1) 设 $\{ x_{n}\}$ 严格单调增加，且 $\lim_{n \rightarrow \infty}x_{n} = + \infty$ ，如果
- 解 方法1 易知 $x_{n} > 0(n = 1,2,\ldots)$ , 若极限 $\lim_{n \rightarrow \infty}x_{n}$ 存在, 记 $a = \lim_{n \rightarrow \infty}x_{n}$ , 由极限的保号性知 $a = \lim_{n \rightarrow \infty}x_{n} \geq 0$ . 再对 $x_{n + 1} = \frac{3(1 + x_{n})}{3 
- 因为 $\lim_{n \rightarrow \infty}\left( \frac{3 - \sqrt{3}}{3} \right)^{n - 1} = 0$ ，由夹逼定理知， $\lim_{n \rightarrow \infty}|x_{n} - \sqrt{3}| = 0$ ，所以 $\lim_{n \rightarrow \infty}x_{n} = \sqrt{3}$
- 方法2 前同方法1. 再证 $\{ x_{n}\}$ 收敛.
- 方法3 前同方法1.再证 $\lim_{n \rightarrow \infty}x_{n} = \sqrt{3}$ 事实上，由 $\{ x_{n}\}$ 的通项公式容易得出
- 注 在方法3中，因为 $\frac{x_{n} - \sqrt{3}}{x_{n} + \sqrt{3}} = \frac{3 - \sqrt{3}}{3 + \sqrt{3}} \cdot \frac{x_{n - 1} - \sqrt{3}}{x_{n - 1} + \sqrt{3}}$ ，所以易知级数 $\sum_{n = 1}^{\infty}\frac{x_{n} - \sqrt{3}}{x_{n} + \sqrt{3}}$ 

## 典型例题一句话思路索引 (书名 | 章节)
- 例 4.3 设 $x_{1} > 0,x_{n + 1} = x_{n}^{2} + x_{n}(n = 1,2,\cdots)$ ，试计算 — 由 $x_{n + 1} = x_{n}(x_{n} + 1)$ 知 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.4 设 $x_{1} > 0,x_{n + 1} = \frac{3(1 + x_{n})}{3 + x_{n}}(n = 1,2,\cdots)$ ，求 $\lim_{n \rightarrow \infty}x_{n}$ — 方法1 易知 $x_{n} > 0(n = 1,2,\ldots)$ , 若极限 $\lim_{n \rightarrow \infty}x_{n}$ 存在, 记 $a = \lim_{n \rightarrow \infty}x_{n}$ , 由极限的保号性知 $a = \lim_{n \righ [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.5 已知 $a_{0} + a_{1} + \cdots + a_{k} = 0$ ， — 明： [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例4.6 设 $a_{1},b_{1}$ 是任意取定的实数，令 — 明数列 $\{ a_{n}\},\{ b_{n}\}$ 都收敛，并求 $\lim_{n \rightarrow \infty}a_{n}$ 和 $\lim_{n \rightarrow \infty}b_{n}$ [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.7 回答下面的问题,并说明理由(给出 — 明或举出反例). [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]

---
*字符数: 11666 | 切片: zhidao_vol1_ch004_p4*