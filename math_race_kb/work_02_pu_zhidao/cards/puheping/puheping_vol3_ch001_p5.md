# 卡片: puheping_vol3_ch001_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $xf'(x) + \left( 1 + x^{2} \right)f^{''}(x) = 0$
- $f^{(n + 2)}(0) = - n^{2}f^{(n)}(0)$
- $$
\begin{matrix}
f'(x) = \frac{1}{\sqrt{1 + x^{2}}} = (1 + x^{2})^{- \frac{1}{2}} = 1 + \sum_{n = 1}^{\infty}\frac{- \frac{1}{2}\left( - \frac{1}{2} - 1 \right)\cdots\left( - \frac{1}{2} - n + 1 \right)}{n!}x^{2n} \\
 = 1 + \sum_{n = 1}^{\infty}\frac{( - 1)^{n}(2n - 1)!!}{2^{n} \cdot n!}x^{2n},x \in \lbrack - 1,1\rbrack \\
f(x) = x + \sum_{n = 1}^{\infty}\frac{( - 1)^{n}(2n - 1)!!}{2^{n} \cdot n!(2n + 1)}x^{2n + 1} = \sum_{n = 0}^{\infty}\frac{f^{(n)}(0)}{n!}x^{n}. \\
f^{(k)}(0) = \left\{ \begin{matrix}
( - 1)^{n}\lbrack(2n - 1)!!\rbrack^{2}, & k = 2n + 1 \\
0, & k = 2n
\end{matrix}. \right.\ 
\end{matrix}
$$
- $$
\begin{aligned}
\iint_{\Sigma}^{}|z|dS & = 4\iint_{\Sigma_{1}}^{}zdS = 4\iint_{D_{xy}}^{}\frac{1}{a}xy \cdot \sqrt{1 + \frac{x^{2} + y^{2}}{a^{2}}}dxdy \\
 & = \frac{4}{a^{2}}\int_{0}^{\frac{\pi}{2}}\sin\varphi\cos\varphi d\varphi\int_{0}^{R}\rho^{3}\sqrt{a^{2} + \rho^{2}}d\rho \\
 & = \frac{2}{a^{2}}\int_{0}^{R}\rho^{3}\sqrt{a^{2} + \rho^{2}}d\rho\overset{t = a^{2} + \rho^{2}}{=}\frac{1}{a^{2}}\int_{a^{2}}^{a^{2} + \rho^{2}}(t - a^{2})\sqrt{t}dt \\
 & = \frac{2}{5a^{2}}(a^{2} + R^{2})^{\frac{5}{2}} - \frac{2}{3}(a^{2} + R^{2})^{\frac{3}{2}} + \frac{4}{15}a^{3}
\end{aligned}
$$
- $|\lambda I - A| = |\lambda I - B| = (\lambda - 1)(\lambda + 1)(\lambda - 2)$
- $\left| \mathbf{A}^{*} \right| = \left| \mathbf{A} \right|^{3 - 1} = ( - 2)^{2} = 4,\quad\mathbf{A}^{*} = \left| \mathbf{A} \right|\mathbf{A}^{- 1} = - 2\mathbf{A}^{- 1}$
- $\left| 2\mathbf{A}^{- 1} - \mathbf{A}^{*} \right| = \left| - \mathbf{A}^{*} - \mathbf{A}^{*} \right| = \left| - 2\mathbf{A}^{*} \right| = ( - 2)^{3}|\mathbf{A}^{*}| = - 32$
- $\lim_{x \rightarrow 8^{-}}\frac{g(x) - g(8)}{x - 8} = \lim_{x \rightarrow 8^{-}}\frac{\sqrt[3]{x} - 2}{x - 8} = \frac{1}{12},\quad\lim_{x \rightarrow 8^{+}}\frac{g(x) - g(8)}{x - 8} = \lim_{x \rightarrow 8^{+}}\frac{\sqrt{x - 4} - 2}{x - 8} = \frac{1}{4}.$
- $x_{n + 1} = \frac{2(1 + x_{n})}{2 + x_{n}} > 0$
- $$
\begin{aligned}
\left| x_{n + 1} - \sqrt{2} \right| & = \left| \frac{(2 - \sqrt{2})(x_{n} - \sqrt{2})}{2 + x_{n}} \right| \leq (2 - \sqrt{2})\left| x_{n} - \sqrt{2} \right| \\
 & \leq (2 - \sqrt{2})^{2}\left| x_{n - 1} - \sqrt{2} \right| \leq \ldots \leq (2 - \sqrt{2})^{n}\left| x_{1} - \sqrt{2} \right| \rightarrow 0
\end{aligned}
$$
- $\frac{\Delta y}{\Delta x} = \frac{1 - x}{\sqrt{2x - x^{2}}} + \frac{o(\Delta x)}{\Delta x}$
- $y' = \lim_{\Delta x \rightarrow \infty}\frac{\Delta y}{\Delta x} = \lim_{\Delta x \rightarrow 0}\left\lbrack \frac{1 - x}{\sqrt{2x - x^{2}}} + \frac{o(\Delta x)}{\Delta x} \right\rbrack = \frac{1 - x}{\sqrt{2x - x^{2}}}$
- $y(x) = \int\frac{1 - x}{\sqrt{2x - x^{2}}}dx = \sqrt{2x - x^{2}} + C$
- $\int_{1}^{2}y(x)dx = \int_{1}^{2}\sqrt{2x - x^{2}}dx = \int_{1}^{2}\sqrt{1 - (x - 1)^{2}}dx\overset{x - 1 = \sin t}{=}\int_{0}^{\frac{\pi}{2}}\cos^{2}tdt = \frac{\pi}{4}$
- $g'(x) = \frac{f'(x)}{1 + f^{2}(x)} + 1 \geq 0$
- $b - a \geq \pi$
- $$
\begin{aligned}
\int_{0}^{n\pi}x|\sin x|dx & = \int_{0}^{\pi}\pi\sin xdx - \int_{\pi}^{2\pi}x\sin xdx + \ldots + ( - 1)^{n - 1}\int_{(n - 1)}^{n\pi}x\sin xdx \\
 & = \sum_{k = 1}^{n}( - 1)^{k - 1}\int_{(k - 1)\pi}^{k\pi}x\sin xdx = \sum_{k = 1}^{n}( - 1)^{k}\int_{(k - 1)\pi}^{k\pi}xd(\cos x) \\
 & = \sum_{k = 1}^{n}( - 1)^{k}\lbrack x\cos x|_{(k - 1)\pi}^{k\pi} - \int_{(k - 1)\pi}^{k\pi}\cos xdx\rbrack \\
 & = \sum_{k = 1}^{n}( - 1)^{k}\lbrack k\pi\cos k\pi - (k - 1)\pi\cos(k - 1)\pi\rbrack \\
 & = \sum_{k = 1}^{n}( - 1)^{k}\lbrack k\pi( - 1)^{k} - (k - 1)\pi( - 1)^{k - 1}\rbrack = \pi\sum_{k = 1}^{n}(2k - 1) = n^{2}\pi
\end{aligned}
$$
- $\sum_{n = 1}^{\infty}( - 1)^{n - 1}a_{n} = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{n}{\int_{0}^{n\pi}x|\sin x|dx} = \frac{1}{\pi}\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{n}$
- $\sum_{n = 1}^{\infty}\frac{x^{n}}{n} = \sum_{n = 1}^{\infty}{\int_{0}^{x}t^{n - 1}}dt = \int_{0}^{x}\left( \sum_{n = 1}^{\infty}t^{n - 1} \right)dt = \int_{0}^{x}\frac{1}{1 - t}dt = - \ln|1 - x|( - 1 \leq x < 1)$
- $\sum_{n = 1}^{\infty}( - 1)^{n - 1}a_{n} = \frac{1}{\pi}\left\lbrack \sum_{n = 1}^{\infty}\frac{x^{n}}{n} \right\rbrack_{x = - 1} = \frac{1}{\pi}\lbrack - \ln|1 - x|\rbrack_{x = - 1} = - \frac{\ln 2}{\pi}$

## 二级结论与解题套路
- 3.  方法1 $f'(x) = \frac{1}{\sqrt{1 + x^{2}}} \Rightarrow (1 + x^{2})(f'(x))^{2} = 1$ ，两边再求导化简得

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11780 | 切片: puheping_vol3_ch001_p5*