# 卡片: zhidao_vol2_ch008_p2
来源书名: 《大学数学竞赛指导》
章节: 非数学类模拟试题 3 参考解答
卷/分册: vol2 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId69.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\mathbf{F}_{i} = \begin{bmatrix}
0 & & & & - a_{in_{i}} \\
1 & 0 & & & - a_{in_{i - 1}} \\
 & 1 & \ddots & & \\
 & & \ddots & 0 & - a_{i2} \\
 & & & 1 & - a_{i1}
\end{bmatrix},
$$
- $$
\mathbf{F} = \begin{bmatrix}
\mathbf{F}_{1} & & & \\
 & \mathbf{F}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{F}_{k}
\end{bmatrix},
$$
- $\frac{2 \cdot 4\cdots(2k)}{1 \cdot 3\cdots(2k + 1)} = \int_{0}^{\frac{\pi}{2}}\sin^{2k + 1}xdx,$
- $$
\begin{matrix}
\sum_{k = 1}^{n}\frac{2 \cdot 4\cdots(2k)}{1 \cdot 3\cdots(2k + 1)} \cdot \frac{1}{2^{k}} \\
 = \sum_{k = 1}^{n}{\int_{0}^{\frac{\pi}{2}}\frac{\sin^{2k + 1}x}{2^{k}}}dx = \int_{0}^{\frac{\pi}{2}}{\sum_{k = 1}^{n}\frac{\sin^{2k + 1}x}{2^{k}}}dx \\
 = \int_{0}^{\frac{\pi}{2}}\frac{\sin^{3}x - \frac{1}{2^{n}}\sin^{2n + 3}x}{1 + \cos^{2}x}dx.
\end{matrix}
$$
- $\frac{1}{2^{n}}\int_{0}^{\frac{\pi}{2}}\frac{\sin^{2n + 3}x}{1 + \cos^{2}x}dx \leq \frac{1}{2^{n}} \cdot \frac{\pi}{2},$
- $$
\begin{matrix}
\sum_{n = 1}^{\infty}\frac{2 \cdot 4\cdots(2n)}{1 \cdot 3\cdots(2n + 1)} \cdot \frac{1}{2^{n}} \\
 = \int_{0}^{\frac{\pi}{2}}\frac{\sin^{3}x}{1 + \cos^{2}x}dx = \int_{0}^{\frac{\pi}{2}}\frac{- \sin^{2}x}{1 + \cos^{2}x}d\cos x \\
 = \int_{0}^{1}\frac{1 - t^{2}}{1 + t^{2}}dt = \frac{\pi}{2} - 1.
\end{matrix}
$$
- $x = u + v,\quad y = u - v,$
- $x^{2} + xy + y^{2} = 3u^{2} + v^{2}.$
- $$
\left\{ \begin{matrix}
x = \frac{r}{\sqrt{3}}(\cos\theta - \sqrt{3}\sin\theta), & \\
 & 0 \leq \theta \leq 2\pi, \\
y = \frac{r}{\sqrt{3}}(\cos\theta + \sqrt{3}\sin\theta), & 
\end{matrix} \right.\
$$
- $$
\begin{aligned}
f(r,t) & = \int_{0}^{2\pi}\frac{2\frac{\sqrt{3}}{3}r^{2}d\theta}{\left\lbrack \frac{2r^{2}}{3}(\cos^{2}\theta + 3\sin^{2}\theta) \right\rbrack^{t}} = \sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{2\pi}\frac{d\theta}{(\cos^{2}\theta + 3\sin^{2}\theta)^{t}} \\
 & = 4\sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{\frac{\pi}{2}}\frac{d\tan\theta}{(1 + 3\tan^{2}\theta)^{t}} = 4\sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{\infty}\frac{dx}{(1 + 3x^{2})^{t}},
\end{aligned}
$$
- $$
\lim_{r \rightarrow \infty}f(r,t) = \left\{ \begin{matrix}
0, & t > 1, \\
2\pi, & t = 1, \\
\infty, & t < 1.
\end{matrix} \right.\
$$
- $\tan(a_{n + 1} - a_{n}) = \frac{1}{n^{2} + n + 1},\quad n = 1,2,\ldots,$
- $\frac{\tan a_{n + 1} - \tan a_{n}}{1 + \tan a_{n}\tan a_{n + 1}} = \frac{1}{n^{2} + n + 1},\quad n = 1,2,\ldots,$
- $\frac{b_{n + 1} - b_{n}}{1 + b_{n + 1}b_{n}} = \frac{1}{n^{2} + n + 1},\quad n = 1,2,\ldots,$
- $\sum_{n = 1}^{\infty}\arctan\frac{1}{n^{2} + n + 1} = \lim_{n \rightarrow \infty}\sum_{k = 1}^{n}(a_{n + 1} - a_{n}) = \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}.$
- $$
\begin{aligned}
\left| \frac{xf(x)}{e^{x^{2}}} \right| & = \left| \frac{xf(x) - f(1)}{e^{x^{2}}} + \frac{f(1)}{e^{x^{2}}} \right| \\
 & \leq \left| \frac{xf(x) - f(1)}{e^{x^{2}} - e} \right| + \frac{|f(1)|}{e} \\
 & = \left| \frac{(xf(x))'}{(e^{x^{2}})'} \right|_{x = \xi} + \frac{|f(1)|}{e}.
\end{aligned}
$$
- $\left| \frac{(xf(x))'}{\left( e^{x^{2}} \right)'} \right|_{x = \xi} \leq \frac{1}{2}\left| e^{- \xi^{2}}f'(\xi) \right| + \frac{1}{2}\left| e^{- \xi^{2}}\frac{f(\xi) - f(0)}{\xi - 0} \right| + \frac{1}{2}\left| \frac{f(0)}{\xi e^{\xi^{2}}} \right|$
- $\leq \frac{1}{2}\left| e^{- \xi^{2}}f'(\xi) \right| + \frac{1}{2}\left| e^{- \xi^{2}}f'(\eta) \right| + \frac{1}{2}\left| e^{- \xi^{2}}\frac{f(0)}{\xi} \right|$
- $\leq \frac{1}{2}\left| e^{- \xi^{2}}f'(\xi) \right| + \frac{1}{2}\left| e^{- \xi^{2}}f'(\eta) \right| + \frac{1}{2}|f(0)|,$
- $n \leq H(\varphi(n)) \leq n + \frac{1}{\varphi(n)}\quad\text{及}\quad\lim_{n \rightarrow \infty}\frac{1}{\varphi(n)} = 0,$

## 二级结论与解题套路
- ## 一、(10 分) 解 注意到
- 注意到 $\varphi_{i}(\lambda) \mid \varphi_{i + 1}(\lambda),i = 1,2,\cdots,k - 1$ ，可知 F 的不变因子为

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 9431 | 切片: zhidao_vol2_ch008_p2*