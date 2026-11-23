# 卡片: zhidao_vol1_ch003_p1
来源书名: 《大学数学竞赛指导》
章节: 定积分与重积分
卷/分册: vol1 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
I & = \int_{0}^{\frac{\pi}{4}}\ln(1 + \tan\theta)d\theta = \int_{0}^{\frac{\pi}{4}}\ln(\cos\theta + \sin\theta)d\theta - \int_{0}^{\frac{\pi}{4}}\ln\cos\theta d\theta \\
 & = I_{1} - I_{2},
\end{aligned}
$$
- $I_{1} = \frac{\pi}{8}\ln 2 + I_{2},$
- $$
\begin{aligned}
I & = \int_{0}^{\frac{\pi}{2}}\frac{f(x)}{\sqrt{x}}dx = 2\int_{0}^{\frac{\pi}{2}}f(x)d\sqrt{x} = 2\left\lbrack \sqrt{x}f(x)|_{0}^{\frac{\pi}{2}} - \int_{0}^{\frac{\pi}{2}}\sqrt{x}f'(x)dx \right\rbrack \\
 & = - 2\int_{0}^{\frac{\pi}{2}}\sqrt{x}f'(x)dx,
\end{aligned}
$$
- $I = - \int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + \tan x} = - \frac{\pi}{4}.$
- $$
\begin{aligned}
I & = \int_{0}^{\frac{\pi}{2}}\frac{f(x)}{\sqrt{x}}dx = \int_{0}^{\frac{\pi}{2}}\frac{dx}{\sqrt{x}}\int_{\sqrt{\frac{\pi}{2}}}^{\sqrt{x}}\frac{du}{1 + \tan u^{2}} \\
 & = - \int_{0}^{\frac{\pi}{2}}\frac{dx}{\sqrt{x}}\int_{\sqrt{x}}^{\sqrt{\frac{\pi}{2}}}\frac{du}{1 + \tan u^{2}} = - \int_{0}^{\sqrt{\frac{\pi}{2}}}\frac{du}{1 + \tan u^{2}}\int_{0}^{u^{2}}\frac{dx}{\sqrt{x}} \\
 & = - \int_{0}^{\sqrt{\frac{\pi}{2}}}\frac{2udu}{1 + \tan u^{2}} = - \int_{0}^{\frac{\pi}{2}}\frac{dt}{1 + \tan t} = - \frac{\pi}{4}.
\end{aligned}
$$
- $I_{1} + I_{2} = \int_{0}^{\frac{\pi}{2}}dx = \frac{\pi}{2},$
- $I_{1} - I_{2} = \int_{0}^{\frac{\pi}{2}}\frac{\sin x - \cos x}{\sin x + \cos x}dx = - \ln(\sin x + \cos x)|_{0}^{\frac{\pi}{2}} = 0,$
- $\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}\frac{1}{k + m + 1} = \sum_{k = 0}^{m}( - 1)^{k}C_{m}^{k}\frac{1}{k + n + 1}.$
- $f(x) = f(a - x),\quad g(x) + g(a - x) = k,$
- $$
\begin{aligned}
I_{2n} & = \int_{0}^{\frac{\pi}{4}}\frac{\sin^{2n}x}{\cos^{2n}x}dx = \frac{1}{2n - 1}\int_{0}^{\frac{\pi}{4}}\sin^{2n - 1}xd\frac{1}{\cos^{2n - 1}x} \\
 & = \frac{1}{2n - 1} - \frac{1}{2n - 1}\int_{0}^{\frac{\pi}{4}}\frac{(2n - 1)\sin^{2n - 2}x\cos x}{\cos^{2n - 1}x}dx = \frac{1}{2n - 1} - I_{2(n - 1)},
\end{aligned}
$$
- $I_{2n} = \frac{1}{2n - 1} - \frac{1}{2n - 3} + \frac{1}{2n - 5} - \ldots + ( - 1)^{n + 1} + ( - 1)^{n}\frac{\pi}{4}.$
- $$
\begin{aligned}
I_{n} & = \frac{1}{m + 1}\int_{0}^{1}(\ln x)^{n}dx^{m + 1} = - \frac{n}{m + 1}\int_{0}^{1}\frac{x^{m + 1}(\ln x)^{n - 1}}{x}dx \\
 & = - \frac{n}{m + 1}\int_{0}^{1}x^{m}(\ln x)^{n - 1}dx = - \frac{n}{m + 1}I_{n - 1},
\end{aligned}
$$
- $I_{n} = ( - 1)\frac{n}{m + 1}I_{n - 1} = \ldots = \frac{( - 1)^{n}n!}{(m + 1)^{n}}\int_{0}^{1}x^{m}dx = \frac{( - 1)^{n}n!}{(m + 1)^{n + 1}}.$
- $\int_{0}^{\frac{\pi}{2}}\frac{\sin(2n + 1)\theta}{\sin\theta}d\theta = \frac{\pi}{2};$
- $\int_{0}^{\frac{\pi}{2}}\frac{\sin 2n\theta}{\sin\theta}d\theta = 2\left\lbrack 1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \ldots + \frac{( - 1)^{n - 1}}{2n - 1} \right\rbrack.$
- $\sin n\theta = 2\sin\theta\cos(n - 1)\theta + \sin(n - 2)\theta,$
- $$
\begin{aligned}
I_{n} & = \int_{0}^{\frac{\pi}{2}}\frac{\sin 2n\theta}{\sin\theta}d\theta = 2\int_{0}^{\frac{\pi}{2}}\cos(2n - 1)\theta d\theta + \int_{0}^{\frac{\pi}{2}}\frac{\sin(2n - 2)\theta}{\sin\theta}d\theta \\
 & = 2\frac{( - 1)^{n - 1}}{2n - 1} + \int_{0}^{\frac{\pi}{2}}\frac{\sin(2n - 2)\theta}{\sin\theta}d\theta = 2\frac{( - 1)^{n - 1}}{2n - 1} + I_{n - 1}, \\
I_{n} & = \int_{0}^{\frac{\pi}{2}}\frac{\sin(2n + 1)\theta}{\sin\theta}d\theta \\
 & = 2\int_{0}^{\frac{\pi}{2}}\cos 2n\theta d\theta + \int_{0}^{\frac{\pi}{2}}\frac{\sin(2n - 1)\theta}{\sin\theta}d\theta = I_{n - 1} = \ldots = I_{0} = \frac{\pi}{2}.
\end{aligned}
$$
- $\frac{n - 1}{2(n + 1)}.$
- $\int_{\frac{i - 1}{n}}^{\frac{i}{n}}x^{n}dx < \frac{1}{2}\frac{1}{n}\left\lbrack \left( \frac{i}{n} \right)^{n} + \left( \frac{i - 1}{n} \right)^{n} \right\rbrack,\quad i = 1,2,\ldots,n,$
- $\int_{0}^{1}x^{n}dx < \frac{1}{2n}\sum_{i = 1}^{n}\left\lbrack \left( \frac{i - 1}{n} \right)^{n} + \left( \frac{i}{n} \right)^{n} \right\rbrack = \frac{1}{n}\sum_{i = 1}^{n - 1}\left( \frac{i}{n} \right)^{n} + \frac{1}{2n},$

## 二级结论与解题套路
- 解 方法1 利用分部积分法计算.
- 方法 2 利用二次积分交换次序计算.
- 注 (1) 关于 $J = \int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + \tan x}$ 的计算.
- 方法1 记 $I_{1} = \int_{0}^{\frac{\pi}{2}}\frac{\sin x}{\sin x + \cos x}dx,I_{2} = \int_{0}^{\frac{\pi}{2}}\frac{\cos x}{\sin x + \cos x}dx$ ，则
- 方法2 令 $u = \frac{\pi}{2} - x$ ，得 $J = \int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + \tan x} = \int_{\frac{\pi}{2}}^{0}\frac{- du}{1 + \cot u} = \int_{0}^{\frac{\pi}{2}}\frac{\tan x}{1 + \tan x}dx,$ 则 $J = \frac{1}{2}\int_{0}^{\f
- 证 $\int_{0}^{a}f(x)g(x)dx\overset{x = a - u}{=}\int_{0}^{a}f(a - u)g(a - u)du = k\int_{0}^{a}f(x)dx -$ $\int_{0}^{a}f(x)g(x)dx.$ 整理即得结论.

## 典型例题一句话思路索引 (书名 | 章节)
- 例2.1 计算反常积分 $\int_{0}^{+ \infty}\frac{e^{- x^{2}}}{\left( x^{2} + \frac{1}{2} \right)^{2}}dx — $\int\frac{e^{- x^{2}}}{(x^{2} + 1/2)^{2}}dx = \int\frac{e^{- x^{2}}}{2x}d\left( \frac{- 1}{x^{2} + 1/2} \right)$ $= \frac{e^{- x^{2}}}{2x} \cdot \fra [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.2 计算定积分 $I = \int_{0}^{1}\frac{\ln(1 + x)}{1 + x^{2}}dx — 令 $x = \tan\theta$ ，则 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.3 计算 $\int_{0}^{\frac{\pi}{2}}\frac{f(x)}{\sqrt{x}}dx$ ，其中 $f(x) = \int_{\sqrt{\frac{\pi}{2}}}^{\sqrt{x}}\frac{du}{1 + \tan u^{2}} — 方法1 利用分部积分法计算. [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.4 设 $A = \int_{0}^{\pi}\frac{\cos x}{(x + 2)^{2}}dx$ ，将积分 $\int_{0}^{\frac{\pi}{2}}\frac{\sin x\cos x}{x + 1}dx$ 表示成 $A$ 的表达式 — $I = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\frac{1 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.5 求定积分 $\int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\frac{1 + \sin x}{1 + \cos x}e^{x}dx — $I = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\frac{1 + 2\sin\frac{x}{2}\cos\frac{x}{2}}{2\cos^{2}\frac{x}{2}}e^{x}dx = \frac{1}{2}\int_{\frac{\pi}{4}}^{\f [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.6 设 $m,n$ 为自然数， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.7 设 $f(x),g(x)$ 都是 $\lbrack 0,a\rbrack$ 上的连续函数，且对任意 $x \in \lbrack 0,a\rbrack$ ，恒有 — 明： $\int_{0}^{a}f(x)g(x)dx = \frac{k}{2}\int_{0}^{a}f(x)dx.$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.8 求定积分 $I_{2n} = \int_{0}^{\frac{\pi}{4}}\tan^{2n}xdx — $$\begin{aligned} [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.9 求定积分 $I_{n} = \int_{0}^{1}x^{m}(\ln x)^{n}dx$ （其中 $m,n$ 为正整数） — $$\begin{aligned} [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.10 设 $n$ 是正整数，试证 — $$\int_{0}^{\frac{\pi}{2}}\frac{\sin(2n + 1)\theta}{\sin\theta}d\theta = \frac{\pi}{2};$$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.11 设 $n$ 为自然数， — 明： $\left( \frac{1}{n} \right)^{n} + \left( \frac{2}{n} \right)^{n} + \ldots + \left( \frac{n - 1}{n} \right)^{n} >$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例 2.12 计算极限 $\lim_{n \rightarrow \infty}\frac{1}{n^{3}}\left\lbrack \sqrt{n^{2} - 1} + 2\sqrt{n^{2} - 2^{2}} + \cdots + (n - 1) \cdot \sqrt{n^{2} - (n - 1)^{2}} \right\rbrack$ — $$\begin{aligned} [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.13 求 $\lim_{n \rightarrow \infty}\frac{1}{n^{4}}\prod_{i = 1}^{2n}(n^{2} + i^{2})^{\frac{1}{n}} — 令 $I_{n} = \frac{1}{n^{4}}\prod_{i = 1}^{2n}(n^{2} + i^{2})^{\frac{1}{n}}$ ，则 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.14 求 $\lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}\left( \left\lbrack \frac{2n}{k} \right\rbrack - 2\left\lbrack \frac{n}{k} \right\rbrack \right) — 令 $I = \int_{0}^{1}\left( \left\lbrack \frac{2}{x} \right\rbrack - 2\left\lbrack \frac{1}{x} \right\rbrack \right)dx.$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.15 求 $\sum_{n = 1}^{10^{9}}n^{- \frac{2}{3}}$ 的整数部分 — (思路待提炼) [《大学数学竞赛指导》 | 定积分与重积分]

---
*字符数: 11493 | 切片: zhidao_vol1_ch003_p1*