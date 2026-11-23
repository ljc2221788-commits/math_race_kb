# 卡片: puheping_vol3_ch001_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId47.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\text{ 原式 } = \frac{19}{3}\pi + 2\pi = \frac{25}{3}\pi$
- $f(x + 2) = \min|(x + 2) - 2k| = \min|x - 2(k - 1)| = f(x),(k = 1,2,\ldots)$
- $$
f(x) = \min|x - 2k| = \left\{ \begin{matrix}
x, & 0 \leq x < 1,(k = 0) \\
2 - x, & 1 \leq x \leq 2,(k = 1)
\end{matrix} \right.\
$$
- $\lim_{x \rightarrow 2^{-}}f(x) = \lim_{x \rightarrow 2^{-}}(2 - x) = 0 = f(2),\quad\lim_{x \rightarrow 2^{+}}f(x) = \lim_{x \rightarrow 0^{+}}x = 0$
- $\int_{0}^{1}f(nx)dx\overset{nx = t}{=}\frac{1}{n}\int_{0}^{n}f(t)dt$
- $\int_{0}^{1}f(nx)dx = \frac{1}{n}\int_{0}^{n}f(t)dt = \frac{1}{2k}\int_{0}^{2k}f(t)dt = \frac{k}{2k}\int_{0.}^{2}f(t)dt = \frac{1}{2}\left\lbrack \int_{0.}^{1}tdt + \int_{1.}^{2}(2 - t)dt \right\rbrack = \frac{1}{2}$
- $$
\begin{aligned}
\int_{0}^{1}f(nx)dx & = \frac{1}{n}\int_{0}^{n}f(t)dt = \frac{1}{2k + 1}\int_{0}^{2k + 1}f(t)dt = \frac{1}{2k + 1}\left\lbrack \int_{0}^{2k}f(t)dt + \int_{0}^{1}f(t)dt \right\rbrack \\
 & = \frac{1}{2k + 1}\left\lbrack k\int_{0}^{2}f(t)dt + \frac{1}{2} \right\rbrack = \frac{1}{2k + 1}\left( k + \frac{1}{2} \right) = \frac{1}{2}
\end{aligned}
$$
- $n\ln^{2}(n + 1) - (n + 1)\ln^{2}n < 0,\text{即}n\ln^{2}(n + 1) < (n + 1)\ln^{2}n$
- $\sqrt{n}\ln(n + 1) < \sqrt{n + 1}\ln n$
- $$
\begin{matrix}
(\sqrt{n + 1})^{\sqrt{n}} < (\sqrt{n})^{\sqrt{n + 1}} \\
(\sqrt{n + 1})^{\sqrt{n}} < (\sqrt{n})^{\sqrt{n + 1}}
\end{matrix}
$$
- $$
\begin{aligned}
\int_{\pi}^{+ \infty}\frac{x\cos x}{x^{p} + x^{q}}dx & = - \left. \ \frac{x\sin x}{x^{p} + x^{q}} \right|_{\pi}^{+ \infty} + \int_{\pi}^{+ \infty}\frac{(1 - p)x^{p} + (1 - q)x^{q}}{\left( x^{p} + x^{q} \right)^{2}}\sin xdx \\
 & = \int_{\pi}^{+ \infty}\frac{(1 - p)x^{p} + (1 - q)x^{q}}{\left( x^{p} + x^{q} \right)^{2}}\sin xdx
\end{aligned}
$$
- $\left| \frac{(1 - p)x^{p} + (1 - q)x^{q}}{\left( x^{p} + x^{q} \right)^{2}}\sin x \right| \leq \frac{2(p - 1)x^{p}}{\left( x^{p} \right)^{2}} = \frac{2(p - 1)}{x^{p}}$
- $\int_{2n\pi}^{2n\pi + \frac{\pi}{4}}\frac{x\cos x}{x^{p} + x^{q}}dx > \frac{\sqrt{2}}{2}\int_{2n\pi}^{2n\pi + \frac{\pi}{4}}\frac{x}{x^{p} + x^{q}}dx > \frac{\sqrt{2}}{2} \cdot \frac{\pi}{\pi^{p} + \pi^{q}} \cdot \frac{\pi}{4} = \text{常数} > 0,$
- $I = \int_{L + L_{1} + L_{2}}^{} - \int_{L_{1}}^{} - \int_{L_{2}}^{} = \iint_{D}^{}2dxdy - \int_{t^{2}}^{0}dy - \int_{0}^{t}dx = t^{3} + t^{2} - t\quad(t > 0)$
- $y = \left( x - x_{k} \right)\tan\alpha - \frac{g\left( x - x_{k} \right)^{2}}{2V_{k}^{2}\cos^{2}\alpha}$
- $$
\begin{matrix}
x_{1} = x_{0} + CV_{0}^{2} = CV_{0}^{2} \\
x_{2} = x_{1} + CV_{1}^{2} = C(V_{0}^{2} + V_{1}^{2}) \\
 \vdots \\
x_{n} = C(V_{0}^{2} + V_{1}^{2} + V_{2}^{2} + \ldots + V_{n - 1}^{2})
\end{matrix}
$$
- $V_{1} = \sqrt{\frac{1}{2.3}}V_{0},\quad V_{2} = \sqrt{\frac{1}{2^{2} \cdot 5}}V_{0},\quad V_{3} = \sqrt{\frac{1}{2^{3} \cdot 7}}V_{0},\ldots,V_{n - 1} = \sqrt{\frac{1}{2^{n - 1}(2n - 1)}}V_{0}$
- $x_{n} = CV_{0}^{2}\left( 1 + \frac{1}{2 \cdot 3} + \frac{1}{2^{2} \cdot 5} + \frac{1}{2^{3} \cdot 7} + \ldots + \frac{1}{2^{n - 1}(2n - 1)} \right) = CV_{0}^{2}\sum_{k = 1}^{n}\frac{1}{2^{k - 1}(2k - 1)}$
- $\left( \sum_{k = 1}^{\infty}\frac{x^{2k - 1}}{2k - 1} \right)' = \sum_{k = 1}^{\infty}\left( \frac{x^{2k - 1}}{2k - 1} \right)' = \sum_{k = 1}^{\infty}x^{2k - 2} = \frac{1}{1 - x^{2}}$
- $\sum_{k = 1}^{\infty}\frac{x^{2k - 1}}{2k - 1} = \int_{0}^{x}\frac{dx}{1 - x^{2}} = \frac{1}{2}\ln\left| \frac{1 + x}{1 - x} \right|$

## 二级结论与解题套路
- 注：当 $\max(p,q) > 1$ ，也可用狄利克雷判别法，证明如下：
- （2）作幂级数 $\sum_{k = 1}^{\infty}\frac{x^{2k - 1}}{2k - 1}$ ，易知该级数的收敛半径为1.利用逐项微分性质

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11778 | 切片: puheping_vol3_ch001_p6*