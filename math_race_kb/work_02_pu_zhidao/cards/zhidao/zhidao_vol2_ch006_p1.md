# 卡片: zhidao_vol2_ch006_p1
来源书名: 《大学数学竞赛指导》
章节: 非数学类模拟试题 1 参考解答
卷/分册: vol2 | 片段: _p1
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & I = \lim_{h \rightarrow 0}\frac{1}{h^{3}}\sum_{i = 0}^{3}( - 1)^{i + 1}C_{3}^{i}f(x + ih) \\
 & = \lim_{h \rightarrow 0}\frac{f(x + 3h) - 3f(x + 2h) + 3f(x + h) - f(x)}{h^{3}} \\
 & \overset{\frac{0}{0}}{=}\lim_{h \rightarrow 0}\frac{3f'(x + 3h) - 6f'(x + 2h) + 3f'(x + h)}{3h^{2}} \\
 & = \lim_{h \rightarrow 0}\frac{f'(x + 3h) - 2f'(x + 2h) + f'(x + h)}{h^{2}} \\
 & \overset{\frac{0}{0}}{=}\lim_{h \rightarrow 0}\frac{3f^{''}(x + 3h) - 4f^{''}(x + 2h) + f^{''}(x + h)}{2h} \\
 & = \frac{1}{2}\lim_{h \rightarrow 0}\left\{ \frac{9\lbrack f^{''}(x + 3h) - f^{''}(x)\rbrack}{3h} - \frac{8\lbrack f^{''}(x + 2h) - f^{''}(x)\rbrack}{2h} + \frac{\lbrack f^{''}(x + h) - f^{''}(x)\rbrack}{h} \right\} \\
 & = \frac{1}{2}\lbrack 9f^{'''}(x) - 8f^{'''}(x) + f^{'''}(x)\rbrack = f^{'''}(x).
\end{aligned}
$$
- $$
\begin{aligned}
f(X) & = f(x) + f'(x)(X - x) + \frac{1}{2!}f^{''}(x)(X - x)^{2} \\
 & \quad + \frac{1}{3!}f^{'''}(x)(X - x)^{3} + o((X - x)^{3}),
\end{aligned}
$$
- $$
\begin{aligned}
 & f(x + h) = f(x) + f'(x)h + \frac{1}{2!}f^{''}(x)h^{2} + \frac{1}{3!}f^{'''}(x)h^{3} + o(h^{3}), \\
 & f(x + 2h) = f(x) + f'(x) \cdot 2h + \frac{1}{2!}f^{''}(x) \cdot 4h^{2} + \frac{1}{3!}f^{'''}(x) \cdot 8h^{3} + o(h^{3}),
\end{aligned}
$$
- $f(x + 3h) = f(x) + f'(x) \cdot 3h + \frac{1}{2!}f^{''}(x) \cdot 9h^{2} + \frac{1}{3!}f^{'''}(x) \cdot 27h^{3} + o(h^{3}),$
- $$
\begin{aligned}
I & = \lim_{h \rightarrow 0}\frac{1}{h^{3}}\sum_{i = 0}^{3}( - 1)^{i + 1}C_{3}^{i}f(x + ih) \\
 & = \lim_{h \rightarrow 0}\frac{f(x + 3h) - 3f(x + 2h) + 3f(x + h) - f(x)}{h^{3}} \\
 & = \lim_{h \rightarrow 0}\left\lbrack f^{'''}(x) + \frac{o(h^{3})}{h^{3}} \right\rbrack = f^{'''}(x).
\end{aligned}
$$
- $$
\begin{aligned}
 & \frac{1}{2}\oint_{c}^{}(bz - cy)dx + (cx - az)dy + (ay - bx)dz \\
 & = \iint_{\Sigma}^{}adydz + bdzdx + cdxdy \\
 & = \iint_{\Sigma}^{}\frac{a^{2} + b^{2} + c^{2}}{\sqrt{a^{2} + b^{2} + c^{2}}}dS \\
 & = \iint_{\Sigma}^{}dS \\
 & = \text{曲线}C\text{所包围的平面面积}.
\end{aligned}
$$
- $a = \iint_{\Sigma}^{}f(x,y,z)dydz + x^{2}dxdy,$
- $f(x,y,z) = (x + y + z)^{2} + a.$
- $$
\begin{matrix}
\iint_{\Sigma + \Sigma_{1}}^{}((x + y + z)^{2} + a)dydz + x^{2}dxdy \\
 = \iiint_{\Omega}^{}2(x + y + z)dV = 0 + 0 + 2\iiint_{\Omega}^{}zdV \\
 = 2\int_{0}^{1}zdz\iint_{D_{z}}^{}d\sigma = 10\pi\int_{0}^{1}z^{2}dz = \frac{10}{3}\pi, \\
\iint_{\Sigma_{1}}^{}f(x,y,z)dydz + x^{2}dxdy = \iint_{\Sigma_{1}}^{}x^{2}dxdy = \frac{1}{2}\iint_{D}^{}(x^{2} + y^{2})d\sigma \\
 = \frac{1}{2}\int_{0}^{2\pi}d\theta\int_{0}^{\sqrt{5}}\rho^{2}\rho d\rho = \frac{25}{4}\pi,
\end{matrix}
$$
- $a = \iint_{\Sigma}^{}f(x,y,z)dydz + x^{2}dxdy = \frac{10}{3}\pi - \frac{25}{4}\pi = - \frac{35}{12}\pi.$
- $$
\begin{aligned}
a_{n} & = \frac{1}{\pi}\int_{0}^{n\pi}x|\sin x|dx = \frac{1}{\pi}\int_{0}^{n\pi}(n\pi - t)|\sin t|dt \\
 & = n\int_{0}^{n\pi}|\sin t|dt - \frac{1}{\pi}\int_{0}^{n\pi}t|\sin t|dt,
\end{aligned}
$$
- $$
\begin{aligned}
S_{n} & = \sum_{k = 1}^{n}\frac{1}{4k^{2} - 1} = \frac{1}{2}\sum_{k = 1}^{n}\left( \frac{1}{2k - 1} - \frac{1}{2k + 1} \right) \\
 & = \frac{1}{2}\left\lbrack \left( 1 - \frac{1}{3} \right) + \left( \frac{1}{3} - \frac{1}{5} \right) + \ldots + \left( \frac{1}{2n - 1} - \frac{1}{2n + 1} \right) \right\rbrack \\
 & = \frac{1}{2}\left( 1 - \frac{1}{2n + 1} \right),
\end{aligned}
$$
- $$
\begin{aligned}
(2)\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{4a_{n} - 1} & = \sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{4n^{2} - 1} = \frac{1}{2}\sum_{n = 1}^{\infty}\left( \frac{( - 1)^{n}}{2n - 1} - \frac{( - 1)^{n}}{2n + 1} \right) \\
 & = \sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{2n - 1} + \frac{1}{2}.
\end{aligned}
$$
- $\varphi'(x) = \sum_{n = 1}^{\infty}( - 1)^{n}x^{2n - 2} = \frac{- 1}{1 + x^{2}}, - 1 < x < 1,$
- $\varphi(x) = \varphi(0) + \int_{0}^{x}\varphi'(x)dx = \int_{0}^{x}\frac{- 1}{1 + t^{2}}dt = - \arctan x,\quad - 1 \leq x \leq 1,$
- $$
\left\{ \begin{matrix}
y_{1}C_{1}'(x) + y_{2}C_{2}'(x) = 0, \\
y_{1}'C_{1}'(x) + y_{2}'C_{2}'(x) = f(x),
\end{matrix} \right.\
$$
- $$
\left\{ \begin{matrix}
e^{- x}C_{1}'(x) + e^{- 2x}C_{2}'(x) = 0, \\
e^{- x}C_{1}'(x) + 2e^{- 2x}C_{2}'(x) = - f(x),
\end{matrix} \right.\
$$
- $y = C_{1}e^{- x} + C_{2}e^{- 2x} + e^{- x}\int_{0}^{x}e^{t}f(t)dt - e^{- 2x}\int_{0}^{x}e^{2t}f(t)dt.$
- $\left| e^{- x}\int_{0}^{x}e^{t}f(t)dt \right| \leq e^{- x}\int_{0}^{x}e^{t}|f(t)|dt \leq Me^{- x}\int_{0}^{x}e^{t}dt \leq M,$
- $\left| e^{- 2x}\int_{0}^{x}e^{2t}f(t)dt \right| \leq e^{- 2x}\int_{0}^{x}e^{2t}|f(t)|dt \leq Me^{- 2x}\int_{0}^{x}e^{2t}dt \leq \frac{M}{2}.$

## 二级结论与解题套路
- ## 1. 证 方法1
- 注意,使用罗必达法则时应验证使用条件.
- 方法2 因为 $f(x)$ 在点 $x$ 处具有三阶导数，故可将 $f(x)$ 展开成三阶带佩亚诺余项的泰勒公式

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11747 | 切片: zhidao_vol2_ch006_p1*