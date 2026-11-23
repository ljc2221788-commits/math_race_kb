# 卡片: zhidao_vol1_ch008_p3
来源书名: 《大学数学竞赛指导》
章节: 级数与不等式
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId98.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\left| \frac{xf(x)}{e^{x^{2}}} \right| & = \left| \frac{xf(x) - f(1)}{e^{x^{2}}} + \frac{f(1)}{e^{x^{2}}} \right| \leq \left| \frac{xf(x) - f(1)}{e^{x^{2}} - e} \right| \\
 & + \frac{|f(1)|}{e} = \left| \frac{(xf(x))'}{(e^{x^{2}})'} \right|_{x = \xi} + \frac{|f(1)|}{e},
\end{aligned}
$$
- $$
\begin{aligned}
\left| \frac{(xf(x))'}{(e^{x^{2}})'} \right|_{x = \xi} & \leq \frac{1}{2}|e^{- \xi^{2}}f'(\xi)| + \frac{1}{2}\left| e^{- \xi^{2}}\frac{f(\xi) - f(0)}{\xi - 0} \right| + \frac{1}{2}\left| \frac{e^{- \xi^{2}}}{\xi}f(0) \right| \\
 & \leq \frac{1}{2}|e^{- \xi^{2}}f'(\xi)| + \frac{1}{2}|e^{- \xi^{2}}f'(\eta)| + \frac{1}{2} \\
 & \leq \frac{1}{2}|e^{- \xi^{2}}f'(\xi)| + \frac{1}{2}|e^{- \xi^{2}}f'(\eta)| + \frac{1}{2}|f(0)|.
\end{aligned}
$$
- $x_{k} = \cos\frac{k\pi}{n} + i\sin\frac{k\pi}{n},\quad k = 1,2,\ldots,2n,$
- $x_{n} = - 1,\quad x_{2n} = 1,\quad x_{2n - k} = {\bar{x}}_{k},\quad k = 1,2,\ldots,n - 1,$
- $$
\begin{aligned}
\frac{x^{2n} - 1}{x^{2} - 1} & = 1 + x^{2} + \ldots + x^{2n - 2} \\
 & = \prod_{k = 1}^{n - 1}(x - x_{k})(x - \bar{x_{k}}) = \prod_{k = 1}^{n - 1}\left( x^{2} - 2\cos\frac{k\pi}{n}x + 1 \right).
\end{aligned}
$$
- $n = \prod_{k = 1}^{n - 1}\left( 2 - 2\cos\frac{k\pi}{n} \right) = \prod_{k = 1}^{n - 1}\left( 4\sin^{2}\frac{k\pi}{2n} \right),$
- $\sin\frac{\pi}{2n}\sin\frac{2\pi}{2n}\ldots\sin\frac{n\pi}{2n} = \frac{\sqrt{n}}{2^{n - 1}},\quad n \in \mathbb{N}.$

## 二级结论与解题套路
- 证 注意到方程 $x^{2n} - 1 = 0$ 的根为

## 典型例题一句话思路索引 (书名 | 章节)
- 例 9.21  — 明： $\sin\frac{\pi}{2n}\sin\frac{2\pi}{2n}\cdots\sin\frac{n\pi}{2n} = \frac{\sqrt{n}}{2^{n - 1}}(n \in \mathbb{N})$ . [《大学数学竞赛指导》 | 级数与不等式]

---
*字符数: 1866 | 切片: zhidao_vol1_ch008_p3*