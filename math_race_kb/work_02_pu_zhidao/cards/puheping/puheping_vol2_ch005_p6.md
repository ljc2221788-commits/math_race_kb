# 卡片: puheping_vol2_ch005_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $f^{''}(x)f^{'''}(x) \leq f(x)f^{''}(x) < f(x)f^{''}(x) + \left( f'(x) \right)^{2}$
- $(f^{''}(x))^{2}f^{'''}(x) \leq 2(f(x))^{2}f'(x)$
- $\frac{1}{3}\left( f^{''}(x) \right)^{3} \leq \frac{2}{3}\left( \left( f(x) \right)^{3} - c^{3} \right) \leq \frac{2}{3}(f(x))^{3}$
- $h(x) = h\left( x_{1} \right) + \left( x - x_{1} \right)h'\left( x_{1} \right) + \frac{1}{2}\left( x - x_{1} \right)^{2}h^{''}(\xi)$
- $h^{''}(\xi) = \left( \xi^{3} + a\xi \right)h(\xi) < - h(\xi) < - h\left( x_{0} \right)$
- $h(x) < h\left( x_{1} \right) + \left( x - x_{1} \right)h'\left( x_{1} \right) - \frac{1}{2}\left( x - x_{1} \right)^{2}h\left( x_{0} \right)$
- $f\left( \frac{T}{2} \right) = f(0) + \frac{T}{2}f'(0) + \frac{T^{2}}{8}f^{''}(\xi) = \frac{T^{2}}{8}f^{''}(\xi)$
- $f\left( \frac{T}{2} \right) = f(T) - \frac{T}{2}f'(T) + \frac{T^{2}}{8}f^{''}(\eta) = S + \frac{T^{2}}{8}f^{''}(\eta)$
- $|S| = \frac{T^{2}}{8}|f^{''}(\xi) - f^{''}(\eta)| \leq \frac{T^{2}}{8}\lbrack|f^{''}(\xi)| + |f^{''}(\eta)|\rbrack \leq \frac{T^{2}}{4}\max_{t \in \lbrack 0,T\rbrack}\{|f^{''}(t)|\}$
- $$
\begin{aligned}
\text{原式} & = \int\arctan xd\left\lbrack \frac{1}{2}(1 + x^{2})\ln(1 + x^{2}) - \frac{1}{2}x^{2} \right\rbrack \\
 & = \frac{1}{2}\lbrack(1 + x^{2})\ln(1 + x^{2}) - x^{2}\rbrack\arctan x - \frac{1}{2}\int\left\lbrack \ln(1 + x^{2}) - \frac{x^{2}}{1 + x^{2}} \right\rbrack dx \\
 & = \frac{1}{2}\lbrack(1 + x^{2})\ln(1 + x^{2}) - x^{2} - 3\rbrack\arctan x - \frac{x}{2}\ln(1 + x^{2}) + \frac{3}{2}x + C
\end{aligned}
$$
- $I = \int_{0}^{\pi}\left| x - \frac{\pi}{2} \right|\cos^{3}xdx + \int_{\pi}^{3\pi}\left( x - \frac{\pi}{2} \right)\cos^{3}xdx$
- $= \int_{0}^{\pi}\left| x - \frac{\pi}{2} \right|\cos^{3}xdx + \int_{\pi}^{3\pi}x\cos^{3}xdx - \frac{\pi}{2}\int_{\pi}^{3\pi}\cos^{3}xdx$
- $\int_{0}^{\pi}\left| x - \frac{\pi}{2} \right|\cos^{3}xdx = \int_{- \frac{\pi}{2}}^{\frac{\pi}{2}}|t|\sin^{3}tdt = 0$
- $\int_{\pi}^{3\pi}x\cos^{3}xdx = \int_{\pi}^{3\pi}(x - 2\pi)\cos^{3}xdx + 2\pi\int_{\pi}^{3\pi}\cos^{3}xdx = 0 + 2\pi\int_{\pi}^{3\pi}\cos^{3}xdx$
- $I = \left( 2\pi - \frac{\pi}{2} \right)\int_{\pi}^{3\pi}\cos^{3}xdx = \frac{3\pi}{2}\left\lbrack \sin x - \frac{1}{3}\sin^{3}x \right\rbrack_{\pi}^{3\pi} = 0$
- $$
\begin{aligned}
\int_{0}^{1}\frac{\arctan x}{1 + x}dx & = - \int_{1}^{0}\frac{\pi/4 - \arctan t}{1 + (1 - t)/(1 + t)} \cdot \frac{2}{(1 + t)^{2}}dt \\
 & = \int_{0}^{1}\frac{\pi/4 - \arctan t}{(1 + t)}dt = \frac{\pi}{8} \cdot \int_{0}^{1}\frac{dt}{1 + t} - \int_{0}^{1}\frac{\arctan x}{1 + x}dx \\
 & \int_{0}^{1}\frac{\arctan x}{1 + x}dx = \frac{\pi}{8} \cdot \int_{0}^{1}\frac{dt}{1 + t} = \frac{\pi}{8}\ln 2
\end{aligned}
$$
- $\int_{0}^{1}\frac{\arctan x}{1 + x}dx = \arctan x \cdot \ln(1 + x)|_{0}^{1} - \int_{0}^{1}\frac{\ln(1 + x)}{1 + x^{2}}dx(\text{余下积分见3.2例17})$
- $$
\begin{matrix}
I = \frac{1}{2}\int_{0}^{\pi}\left( \frac{q - \cos x}{1 - 2q\cos x + q^{2}} + \frac{q + \cos x}{1 + 2q\cos x + q^{2}} \right)dx = 2q\int_{0}^{\frac{\pi}{2}}\frac{1 + q^{2} - 2\cos^{2}x}{(1 + q^{2})^{2} - 4q^{2}\cos^{2}x}dx \\
 = 2q\int_{0}^{+ \infty}\frac{(1 + q^{2})(1 + t^{2}) - 2}{(1 + q^{2})^{2}(1 + t^{2}) - 4q^{2}} \cdot \frac{dt}{1 + t^{2}}(t = \tan x) \\
 = \frac{1}{q}\int_{0}^{+ \infty}\left( \frac{1}{1 + t^{2}} + \frac{a}{a^{2} + t^{2}} \right)dt\left( a = \frac{q^{2} - 1}{q^{2} + 1} \right) = \frac{\pi}{2q}\left( 1 + \frac{q^{2} - 1}{|q^{2} - 1|} \right)
\end{matrix}
$$
- $I_{n} = \int_{0}^{\frac{\pi}{2}}\cos^{n}x\sin n\left( \frac{\pi}{2} - x \right)dx = \sin\frac{n\pi}{2}J_{n} - \cos\frac{n\pi}{2}K_{n}$
- $K_{n} = \int_{0}^{\frac{\pi}{2}}\cos^{n}x\sin nxdx = \frac{1}{2}K_{n - 1} + \frac{1}{2n}(\text{见}3.2\text{节例}26)$

## 二级结论与解题套路
- 方法 2 令 $c \geq 0$ 是 $f(x)$ 对所有 x 的最大下界. 由于 $f'(x) > 0$ ，则 $f(x)$ 在 $x \rightarrow - \infty$ 时单调下降趋于 c. 同样的理由， $f'(x)$ 在 $x \rightarrow - \infty$ 时，下降趋于它的渐近值. 因为 $f(x)$ 是正的，所以 $f'(x)$ 的这个水平渐近值必定是 y = 0. 同样，在 $x \rightarro
- 再次使用积分并取极限这一技巧，即可证明 $(f'(x))^{2} \leq \sqrt[3]{2}(f(x))^{2}$ 对一切 $x$ 成立. 取平方根得到最后结果： $f'(x) \leq \sqrt[6]{2}f(x) < 2f(x)$ .
- 用反证法. 设结论非真，则有一解 $h(x)$ 在 $( - \infty,x_{0}\rbrack$ 上不变号，必要时可改变 $h(x)$ 的符号，不妨假定 $h(x)$ 在此区间为正. 则对于任取的 $x_{1} \leq x_{0}$ ，由泰勒公式有
- 4.  解 方法1 令 $\arctan x = \frac{\pi}{4} - \arctan t$ ，由 $\arctan x + \arctan t = \frac{\pi}{4}$ ，得
- 方法 2 用分部积分法

## 典型例题一句话思路索引 (书名 | 章节)
- 例17 })$$ — 利用公式 $\int_{0}^{a}f(x)dx = \frac{1}{2}\int_{0}^{a}\lbrack f(x) + f(a - x)\rbrack dx$ ，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录B 各章综合题解答]

---
*字符数: 11141 | 切片: puheping_vol2_ch005_p6*