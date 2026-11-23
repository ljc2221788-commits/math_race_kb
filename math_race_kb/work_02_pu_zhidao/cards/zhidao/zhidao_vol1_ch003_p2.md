# 卡片: zhidao_vol1_ch003_p2
来源书名: 《大学数学竞赛指导》
章节: 定积分与重积分
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId34.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\frac{\sqrt{nk - 1}}{nk} < \frac{1}{\sqrt{nk}} = \frac{1}{n\sqrt{\frac{k}{n}}},$
- $\frac{\sqrt{nk - 1}}{nk} > \frac{\sqrt{nk - k}}{nk} = \sqrt{\frac{n - 1}{n}}\frac{1}{n\sqrt{\frac{k}{n}}},$
- $\sqrt{\frac{n - 1}{n}}\sum_{k = 1}^{n}\frac{1}{\sqrt{\frac{k}{n}}} < A_{n} = \sum_{k = 1}^{n}\frac{\sqrt{nk - 1}}{nk} < \frac{1}{n}\sum_{k = 1}^{n}\frac{1}{\sqrt{\frac{k}{n}}}.$
- $I_{n} \leq \int_{0}^{n^{2}}\frac{dx}{1 + x^{2}} = \arctan n^{2} \rightarrow \frac{\pi}{2},\quad n \rightarrow \infty,$
- $\sum_{j = 1}^{nk}\frac{1}{1 + \left( \frac{k}{nk}j \right)^{2}}\frac{k}{nk} = \sum_{j = 1}^{nk}\frac{n}{n^{2} + j^{2}} < I_{n},$
- $f(x) + xf'(x) - 1 = f(x),$
- $f'(x)\int_{0}^{1}f(x)dx = 25,$
- $A = \int_{0}^{1}f(x)dx,$
- $A = \int_{0}^{1}\frac{25}{A}xdx = \frac{25}{2}\frac{1}{A},$
- $\frac{1}{2}\int_{0}^{x}\lbrack g(t)\rbrack^{2}dt = \frac{1}{x}\left( \int_{0}^{x}g(t)dt \right)^{2}.$
- $\left( \int_{0}^{x}g(t)dt \right)^{2} - 2xg(x)\int_{0}^{x}g(t)dt + \frac{x^{2}}{2}g^{2}(x) = 0,$
- $\int_{0}^{x}g(t)dt = \left( 1 \pm \frac{\sqrt{2}}{2} \right)xg(x).$
- $\frac{\mp \sqrt{2}}{2 \pm \sqrt{2}} \cdot \frac{1}{x} = \frac{g'(x)}{g(x)},$
- $\int_{0}^{1}f(x)dx = 1,\quad\int_{0}^{1}xf(x)dx = a,\quad\int_{0}^{1}x^{2}f(x)dx = a^{2}$
- $\int_{0}^{1}(x - a)^{2}f(x)dx > 0.$
- $\int_{0}^{1}(x - a)^{2}f(x)dx = \int_{0}^{1}x^{2}f(x)dx - 2a\int_{0}^{1}xf(x)dx + a^{2}\int_{0}^{1}f(x)dx = 0,$
- $f\left( \frac{a + b}{2} \right) \leq \frac{1}{2}\lbrack f(a) + f(b)\rbrack.$
- $F\left( \frac{a + b}{2} \right) \leq \frac{1}{2}\lbrack F(a) + F(b)\rbrack.$
- $$
\begin{aligned}
F\left( \frac{a + b}{2} \right) & = \frac{2}{a + b}\int_{0}^{\frac{a + b}{2}}f(t)dt = \int_{0}^{1}f\left( \frac{a + b}{2}u \right)du \leq \frac{1}{2}\int_{0}^{1}\lbrack f(au) + f(bu)\rbrack du \\
 & = \frac{1}{2}\left\lbrack \frac{1}{a}\int_{0}^{a}f(x)dx + \frac{1}{b}\int_{0}^{b}f(x)dx \right\rbrack = \frac{1}{2}\lbrack F(a) + F(b)\rbrack.
\end{aligned}
$$
- $\int_{0}^{1}f(x)dx = \frac{1}{2}\int_{0}^{1}x(x - 1)f^{''}(x)dx;$

## 二级结论与解题套路
- 由条件 $f(0) = f(1) = 0$ 知结论成立.
- 证 记 $M = \max_{0 \leq x \leq 1}f(x)$ , 则存在 $x_{0} \in (0,1)$ 使得 $f(x_{0}) = M$ , 且 $f'(x_{0}) = 0$ . 由微分中值定理, $\exists a,b(a < b)$ 使
- 解 方法 1 上述曲线方程去掉绝对值后为
- 方法2 令 $\ln x = u,\ln y = v$ ，则

## 典型例题一句话思路索引 (书名 | 章节)
- 例2.16 计算极限 $\lim_{n \rightarrow \infty}\left( \frac{\sqrt{n - 1}}{n} + \frac{\sqrt{2n - 1}}{2n} + \ldots + \frac{\sqrt{n \cdot n - 1}}{n \cdot n} \right) — 记 $A_{n} = \sum_{k = 1}^{n}\frac{\sqrt{nk - 1}}{nk}$ . 一方面, [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.17 求 $\lim_{n \rightarrow \infty}\sum_{j = 1}^{n^{2}}\frac{n}{n^{2} + j^{2}} — 记 $I_{n} = \sum_{j = 1}^{n^{2}}\frac{n}{n^{2} + j^{2}}$ . 一方面, [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.18 设函数 $f(x)$ 在 $\lbrack 0, + \infty)$ 上连续，且 $f(x) = 1 + \frac{1}{x}\int_{1}^{x}f(t)dt,$ 求 $f(x)$ — 对等式 $xf(x) - x = \int_{1}^{x}f(t)dt$ 两边求导数，得 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.19 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上可导，且 $f(0) = 0$ ，又 $f(x)$ 满足关系 — 令 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.20 求所有 $(0, + \infty)$ 上的正连续函数 $g(x)$ ，使 $\forall x > 0$ 有 — 对题设等式两边求导并整理得 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.21 问：是否存在区间\[0,1\]上连续的正函数 $f(x)$ ，使 — 一方面， [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.22  — 明：不等式 $0 < \frac{\pi}{2} - \int_{0}^{\frac{\pi}{2}}\frac{\sin x}{x}\, dx < \frac{\pi^{3}}{144}$ 成立. [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.23  — 明：不等式 $\frac{1}{2} - \frac{1}{2e} < \int_{0}^{\infty}e^{- x^{2}}dx < 1 + \frac{1}{2e}$ 成立. [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.24 设 $f(x)$ 在 $\lbrack 0, + \infty)$ 上连续，且 $\forall a,b > 0$ 满足 — 明： $\forall a,b > 0$ ，有 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.25 设 $f''(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，且 $f(0) = f(1) = 0$ ，求证 — $$\int_{0}^{1}f(x)dx = \frac{1}{2}\int_{0}^{1}x(x - 1)f^{''}(x)dx;$$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.26 设 $f(x)$ 在 $\lbrack 0,2\pi\rbrack$ 上具有一阶连续导数，且 $f'(x) \geq 0$ ，求证：对任意自然数 $n$ 有 — 对任意自然数 $n$ 有 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.27 设 $f(x)$ 为 $\lbrack 0,1\rbrack$ 上的非负连续函数，且 $f^{2}(x) \leq 1 +$ $2\int_{0}^{x}f(t)dt$ ， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.28 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上可导， $0 \leq f'(x) \leq 1$ 且 $f(0) = 0$ ， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.29 设 $f:\lbrack 0,1\rbrack \rightarrow \mathbb{R}$ 具有二阶连续导数，又设 $f(0) = f(1) = 0$ ，且对一切 $x \in (0,1)$ 有 $f(x) > 0$ ， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.30 设 $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续可导， $f(a) = 0$ ， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.31 试证： $2\int_{a}^{b}|\sin x|dx\int_{a}^{b}|\cos x|dx \leq (b - a)^{2} — $2\int_{a}^{b}|\sin x|dx\int_{a}^{b}|\cos x|dx \leq (b - a)^{2}.$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.32 设 $f$ 为 $\lbrack 0,1\rbrack$ 上的正连续函数， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.33 设 $|a| \leq 1$ ，求 $I(a) = \int_{- 1}^{1}|x - a|e^{x}dx$ 的最大值 — $\forall x \in \lbrack 0,L\rbrack,\exists\theta \in (0,1)$ 使 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.34 设 $f(x)$ 在 $\lbrack - L,L\rbrack$ 上连续，在 $x = 0$ 处可导，且 $f'(0) \neq 0$ — $\forall x \in \lbrack 0,L\rbrack,\exists\theta \in (0,1)$ 使 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.35 设 $a(x),b(x),c(x),d(x)$ 为 $n$ 次多项式， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.36 求曲线 $|\ln x| + |\ln y| = 1$ 所围成的平面图形的面积 — 方法 1 上述曲线方程去掉绝对值后为 [《大学数学竞赛指导》 | 定积分与重积分]

---
*字符数: 11612 | 切片: zhidao_vol1_ch003_p2*