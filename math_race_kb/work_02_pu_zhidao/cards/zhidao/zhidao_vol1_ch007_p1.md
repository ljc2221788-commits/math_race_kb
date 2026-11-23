# 卡片: zhidao_vol1_ch007_p1
来源书名: 《大学数学竞赛指导》
章节: 数学分析
卷/分册: vol1 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId85.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
\lim_{n \rightarrow \infty}\sin(n + 1)^{2} = \alpha, & \lim_{n \rightarrow \infty}\sin(n - 1)^{2} = \alpha, \\
\lim_{n \rightarrow \infty}\sin(n + 2)^{2} = \alpha, & \lim_{n \rightarrow \infty}\sin(n - 2)^{2} = \alpha.
\end{matrix}
$$
- $$
\begin{aligned}
 & \lim_{n \rightarrow \infty}\sin(n^{2} + 1)\cos(2n) \\
 & = \lim_{n \rightarrow \infty}\frac{1}{2}\lbrack\sin(n + 1)^{2} + \sin(n - 1)^{2}\rbrack = \alpha, \\
 & \lim_{n \rightarrow \infty}\sin(n^{2} + 4)\cos(4n) \\
 & = \lim_{n \rightarrow \infty}\frac{1}{2}\lbrack\sin(n + 2)^{2} + \sin(n - 2)^{2}\rbrack = \alpha, \\
 & \lim_{n \rightarrow \infty}\cos(n^{2} + 1)\sin(2n) \\
 & = \lim_{n \rightarrow \infty}\frac{1}{2}\lbrack\sin(n + 1)^{2} - \sin(n - 1)^{2}\rbrack = 0, \\
 & \lim_{n \rightarrow \infty}\cos(n^{2} + 4)\sin(4n) \\
 & = \lim_{n \rightarrow \infty}\frac{1}{2}\lbrack\sin(n + 2)^{2} - \sin(n - 2)^{2}\rbrack = 0.
\end{aligned}
$$
- $$
\begin{aligned}
\cos(n^{2} + 4)\sin(4n) & = 2\sin(2n)\cos(2n)\lbrack\cos(n^{2} + 1)\cos 3 \\
 & - \sin(n^{2} + 1)\sin 3\rbrack,
\end{aligned}
$$
- $\sin 4 = \sin(2n + 2)\cos(2n - 2) - \cos(2n + 2)\sin(2n - 2),$
- $\sin 2 = \alpha_{n}\sin(n + 1)^{2} + \beta_{n}\sin(n - 1)^{2} + \gamma_{n}\sin n^{2},$
- $\inf\left\{ \mid \sin n^{2} \mid + \mid \sin(n + 1)^{2} \mid + \mid \sin(n + 2)^{2} \mid :n \in \mathbb{N} \right\} = 0,$
- $\lim_{n \rightarrow \infty}\sin k_{n}^{2} = \lim_{n \rightarrow \infty}\sin(k_{n} + 1)^{2} = \lim_{n \rightarrow \infty}\sin(k_{n} + 2)^{2} = 0.$
- $\sin 2 = \alpha_{n}\sin k_{n}^{2} + \beta_{n}\sin(k_{n} + 1)^{2} + \gamma_{n}\sin(k_{n} + 2)^{2},$
- $\mid \sin\alpha \mid + \mid \sin\beta \mid \geq \mid \sin(\alpha - \beta) \mid ,$
- $$
\begin{matrix}
 \cdot |\sin(n + 1)^{2}| + |\sin(n - 1)^{2}| + |\sin n^{2}| \\
 \geq \frac{1}{2}\lbrack|\sin(n + 1)^{2}| + |\sin(n - 1)^{2}| + 2|\sin n^{2}|\rbrack \\
 \geq \frac{1}{2}\{|\sin\lbrack(n + 1)^{2} - n^{2}\rbrack| + |\sin\lbrack n^{2} - (n - 1)^{2}\rbrack|\} \\
 \geq \frac{1}{2}|\sin\lbrack(n + 1)^{2} + (n - 1)^{2} - 2n^{2}\rbrack| \\
 = \frac{1}{2}\sin 2.
\end{matrix}
$$
- $\inf\left\{ \mid \sin n^{p} \mid + \mid \sin(n + 1)^{p} \mid + \ldots + \mid \sin(n + p)^{p} \mid :n \in \mathbb{N} \right\} > 0$
- $\sum_{i = 0}^{p}( - 1)^{i}C_{p}^{i}(n + p - i)^{p} = p!.$
- $I_{y} = - \int_{0}^{\frac{\pi}{2}}\sin^{y - 1}td\cos t = \int_{0}^{\frac{\pi}{2}}(y - 1)\sin^{y - 2}t\cos^{2}tdt$
- $= (y - 1)I_{y - 2} - (y - 1)I_{y}.$
- $I_{2n + x} = \frac{2n - 1 + x}{2n + x} \cdot \frac{2n - 3 + x}{2n - 2 + x} \cdot \ldots \cdot \frac{1 + x}{2 + x} \cdot I_{x},$
- $I_{2n + x + 1} = \frac{2n + x}{2n + 1 + x} \cdot \frac{2n - 2 + x}{2n - 1 + x} \cdot \ldots \cdot \frac{2 + x}{3 + x} \cdot I_{1 + x}.$
- $1 \leq \frac{I_{2n + x}}{I_{2n + 1 + x}} \leq \frac{I_{2n - 1 + x}}{I_{2n + 1 + x}} = \frac{2n + 1 + x}{2n + x},$
- $\lim_{n \rightarrow \infty}\left\lbrack \frac{(1 + x) \cdot (3 + x) \cdot \cdots \cdot (2n - 1 + x)}{(2 + x) \cdot (4 + x) \cdot \cdots \cdot (2n + x)} \right\rbrack^{2}(2n + 1 + x) = (1 + x)\frac{I_{1 + x}}{I_{x}}.$
- $(1 + x)(2 + x)\ldots(n + x) = \frac{\sqrt{2\pi}}{\Gamma(1 + x)}(n + x)^{n + x + \frac{1}{2}}e^{- (n + x) + \frac{\theta(x)}{12(n + x)}},$
- $e^{n} = 1 + n + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} + \frac{1}{n!}\int_{0}^{n}e^{x}(n - x)^{n}dx,$

## 二级结论与解题套路
- ## 证 方法1 反设
- 方法 2 注意到对任意的 $\alpha,\beta,$
- 注 一般地,对任何自然数 p,
- 若令 $x = 0$ 即得沃利斯（Wallis）公式，若令 $x = \frac{1}{2}$ 整理后即得本题的结论.
- 注 此题的证明方式与沃利斯公式的经典证明方式完全一样, 只是将沃利斯公式中的离散参数改成了连续参数. 利用同一方法可以证明下面的广义斯特林(Stirling)公式
- 首先，注意到 $e^{- \frac{x^{2}}{2}} \geq (1 - x)e^{x}(x \geq 0)$ ，于是
- 注 利用这里提供的方法可以证明欧拉-高斯公式
- 当然,首先需将欧拉-高斯公式的左侧化为一个用积分表达的式子.此公式在证明例7.3的注记中提到的广义斯特林公式也许要用到.另外,因为
- 注 由于开始时尚未确定 $\lim_{n \rightarrow \infty}n\ln\int_{0}^{1}f^{\frac{1}{n}}(x)dx$ 是否存在，因而只能考虑上下极限.
- 注 利用上下极限及确界, 结合施托尔茨定理, 常是求解这类问题的一般方法.
- 证 由施托尔茨定理, 只需证明 $\lim_{n \rightarrow \infty}\frac{\varphi_{n}(x)}{n}$ 存在并与 $x$ 的取值无关即可, 容易验证

## 典型例题一句话思路索引 (书名 | 章节)
- 例7.1  — 明： $\lim_{n \rightarrow \infty}\sin n^{2}$ 不存在. [《大学数学竞赛指导》 | 数学分析]
- 例7.2  — 明： $\inf\{|\sin n^{2}| + |\sin(n + 1)^{2}| + |\sin(n + 2)^{2}|:n \in \mathbb{N}\} > 0.$ [《大学数学竞赛指导》 | 数学分析]
- 例7.3  — 明： $\lim_{n \rightarrow \infty}\left\lbrack \frac{3 \cdot 7 \cdot \cdots \cdot (4n - 1)}{5 \cdot 9 \cdot \cdots \cdot (4n + 1)} \right\rbrack^{2}(4n + [《大学数学竞赛指导》 | 数学分析]
- 例7.4  — 明： $\lim_{n \rightarrow \infty}\frac{1 + n + \frac{n^{2}}{2!} + \cdots + \frac{n^{n}}{n!}}{e^{n}} = \frac{1}{2}.$ [《大学数学竞赛指导》 | 数学分析]
- 例7.3 的注记中提到的广义斯特林公式也许要用到 — 明. [《大学数学竞赛指导》 | 数学分析]
- 例7.5 设 $f(x)$ 为 $\lbrack 0,1\rbrack$ 上的正值连续函数 — 明： [《大学数学竞赛指导》 | 数学分析]
- 例7.6 设 $\{ a_{n}\}$ 为任意正数列，满足 $a_{m + n} \leq a_{m} + a_{n}$ ，试 — 明： $\lim_{n \rightarrow \infty}\frac{a_{n}}{n}$ 存在 [《大学数学竞赛指导》 | 数学分析]
- 例7.7 设 $f(x)$ 是周期为1的函数， $f(x)$ 在直线上可导，且 $\left| f'(x) \right| < 1$ — 由施托尔茨定理, 只需证明 $\lim_{n \rightarrow \infty}\frac{\varphi_{n}(x)}{n}$ 存在并与 $x$ 的取值无关即可, 容易验证 [《大学数学竞赛指导》 | 数学分析]

---
*字符数: 11711 | 切片: zhidao_vol1_ch007_p1*