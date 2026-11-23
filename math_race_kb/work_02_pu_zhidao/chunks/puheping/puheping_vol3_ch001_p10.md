chars=11541 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=10/11
$$\mathbf{P} = \begin{pmatrix}
 - 2 & 2 & 1 \\
1 & 0 & 2 \\
0 & 1 & - 2
\end{pmatrix},\quad\mathbf{P}^{- 1} = \frac{1}{9}\begin{pmatrix}
2 & 5 & 4 \\
2 & 4 & 5 \\
1 & 2 & - 2
\end{pmatrix},\quad\mathbf{\Lambda} = \begin{pmatrix}
0 & & \\
 & 0 & \\
 & & 9
\end{pmatrix}$$

所以

$$\mathbf{A} = \mathbf{P\Lambda}\mathbf{P}^{- 1} = \begin{pmatrix}
1 & 2 & - 2 \\
2 & 4 & - 4 \\
 - 2 & - 4 & 4
\end{pmatrix},\quad\mathbf{A}^{10} = \mathbf{P}\mathbf{\Lambda}^{10}\mathbf{P}^{- 1} = \mathbf{9}^{9}\mathbf{A} = \mathbf{9}^{9}\begin{pmatrix}
1 & 2 & - 2 \\
2 & 4 & - 4 \\
 - 2 & - 4 & 4
\end{pmatrix}.$$

二、解 由于 $\frac{e^{x} - 1}{x} = \frac{1}{x}\left\lbrack \sum_{n = 0}^{\infty}\frac{x^{n}}{n!} - 1 \right\rbrack = \sum_{n = 1}^{\infty}\frac{x^{n - 1}}{n!},(|x| < + \infty,x \neq 0)$ . 又 $\left( \sum_{n = 1}^{\infty}\frac{x^{n - 1}}{n!} \right)_{x = 0} = 1$ ，所以

$$g(x) = \sum_{n = 1}^{\infty}\frac{x^{n - 1}}{n!} = \sum_{n = 0}^{\infty}\frac{x^{n}}{(n + 1)!},\quad(|x| < + \infty)$$

$$f(x) = \frac{dg(x)}{dx} = \sum_{n = 1}^{\infty}\frac{nx^{n - 1}}{(n + 1)!} = \sum_{n = 0}^{\infty}\frac{(n + 1)x^{n}}{(n + 2)!}$$

逐项求导得

由幂级数展开式的唯一性，得

$$\frac{f^{(n)}(0)}{n!} = \frac{(n + 1)}{(n + 2)!} \Rightarrow f^{(n)}(0) = \frac{1}{n + 2}(n = 1,2,\ldots)$$

三、解

$$I = \int\frac{1 + \sqrt{x} - \sqrt{x + 1}}{2\sqrt{x}}dx = \sqrt{x} + \frac{x}{2} - \int\sqrt{x + 1}d\sqrt{x}$$

由于

$$\begin{aligned}
\int\sqrt{x + 1}d\sqrt{x} & \frac{\sqrt{x} = t}{\sqrt{t^{2} + 1}}\int\sqrt{t^{2} + 1}dt = t\sqrt{t^{2} + 1} - \int\frac{t^{2}}{\sqrt{t^{2} + 1}}dt \\
 & = t\sqrt{t^{2} + 1} - \int\sqrt{t^{2} + 1}dt + \int\frac{1}{\sqrt{t^{2} + 1}}dt \\
 & = t\sqrt{t^{2} + 1} - \int\sqrt{t^{2} + 1}dt + \ln(t + \sqrt{t^{2} + 1})
\end{aligned}$$

移项得

$$\int\sqrt{t^{2} + 1}dt = \frac{1}{2}\left\lbrack t\sqrt{t^{2} + 1} + \ln(t + \sqrt{t^{2} + 1}) \right\rbrack + C$$

即

$$\int\sqrt{x + 1}d\sqrt{x} = \frac{1}{2}\left\lbrack \sqrt{x(x + 1)} + \ln(\sqrt{x} + \sqrt{x + 1}) \right\rbrack + C$$

所以

$$I = \sqrt{x} + \frac{x}{2} - \frac{1}{2}\left\lbrack \sqrt{x(x + 1)} + \ln(\sqrt{x} + \sqrt{x + 1}) \right\rbrack + C$$

四、只需证 $f'''(x) \equiv 0$ 。由泰勒公式有：

$$f(x + h) - f(x) = f'(x)h + \frac{1}{2}f^{''}(x) + \frac{1}{6}f^{'''}(\xi)h^{3}$$

$$f'(x + \theta h) = f'(x) + f^{''}(x)\theta h + \frac{1}{2}f^{'''}(\eta)(\theta h)^{2}$$

其中 $\xi$ 介于 x 与 $x + h$ 之间， $\eta$ 介于 x 与 $x + \theta h$ 之间。由上面两式及 $f(x + h) - f(x) = f'(x + \theta h)h$ 可得

$$\left( \frac{1}{2} - \theta \right)f^{''}(x) = h\left\lbrack \frac{\theta^{2}}{2}f^{'''}(\eta) - \frac{1}{6}f^{'''}(\xi) \right\rbrack$$

令 $h \rightarrow 0$ 得 $\left( \frac{1}{2} - \theta \right)f''(x) = 0$ 。若 $\theta \neq \frac{1}{2}$ ，则 $f''(x) = 0$ ， $f$ 是不超过一次的多项式；若 $\theta = \frac{1}{2}$ ，则由①式得 $3f'''(\eta) = 4f'''(\xi)$ ，令 $h \rightarrow 0$ 则 $\xi \rightarrow x,\eta \rightarrow x$ ，所以 $4f'''(x) = 3f'''(x)$ ，即有 $f'''(x) = 0$ ，从而 $f$ 是不超过二次的多项式。

五、证明（1）使用反证法. 即假设当 $x \in \lbrack 0,1\rbrack$ 时，恒有 $|f(x)| \leq 4$ 成立，于是有

$$1 = \left| \int_{0}^{1}\left( x - \frac{1}{2} \right)f(x)dx \right| \leq \int_{0}^{1}\left| x - \frac{1}{2} \right||f(x)|dx \leq 4\int_{0}^{1}\left| x - \frac{1}{2} \right|dx \leq 1$$

因此有 $\int_{0}^{1}\left| x - \frac{1}{2} \right| \mid f(x) \mid dx = 1$ ，而 $4\int_{0}^{1}\left| x - \frac{1}{2} \right|dx = 1.$

所以 $\int_{0}^{1}\left| x - \frac{1}{2} \right|(4 - |f(x)|)dx = 0.$ 于是有 $|f(x)| \equiv 4$ ，即 $f(x) = \pm 4$ ，这显然与 $\int_{0}^{1}f(x)dx = 0$ 矛盾，故 $\exists x_{0} \in \lbrack 0,1\rbrack$ ，使得 $|f(x_{0})| > 4$ 为真.

(2) 仍然使用反证法.

只需证 $\exists x_{2} \in \lbrack 0,1\rbrack$ ，使得 $|f(x_{2})| < 4$ 即可。这是显然的，因为若不然，则由 $f(x)$ 在\[0,1\]上的连续性知，必有 $f(x) \geq 4$ 或 $f(x) \leq - 4$ 成立，这与 $\int_{0}^{1}f(x)\, dx = 0$ 矛盾。再由 $f(x)$ 的连续性及（1）的结果，利用介值定理即可证得 $\exists x_{1} \in \lbrack 0,1\rbrack$ ，使得 $|f(x_{1})| = 4$ 。

六、解 易得级数的收敛半径 $R = \frac{1}{2}$ 。当 $x = \frac{1}{2}$ 时，级数为

$$\sum_{n = 1}^{\infty}\frac{(2n - 2)!}{n!(n - 1)!}\left( \frac{1}{2} \right)^{2n - 1} = \sum_{n = 1}^{\infty}\frac{(2n - 3)!!}{(2n)!!}$$

由于

$$\frac{(2n - 3)!!}{(2n)!!} = \frac{1}{2n - 1} \cdot \frac{(2n - 1)!!}{(2n)!!} < \frac{1}{2n - 1} \cdot \frac{1}{\sqrt{2n + 1}}$$

(见 1.2 例 42 方法 2)

所以当 $x = \frac{1}{2}$ 时，级数收敛；同理，当 $x = - \frac{1}{2}$ 时，级数也收敛. 故幂级数的收敛域为 $|x| \leq \frac{1}{2}$ . 令 $a_{2n - 1} = \frac{(2n - 2)!}{n!(n - 1)!}$ ，则

$$(2n - 1)a_{2n - 1} = 4(2n - 3)a_{2n - 3} - a_{2n - 1}\quad(n \geq 2,a_{1} = 1)$$

于是

即

$$\begin{aligned}
S'(x) & = \sum_{n = 1}^{\infty}(2n - 1)a_{2n - 1}x^{2n - 2} = 2 + 4x^{2}\sum_{n = 2}^{\infty}(2n - 3)a_{2n - 3}x^{2n - 4} - \frac{1}{x}\sum_{n = 1}^{\infty}a_{2n - 1}x^{2n - 1} \\
 & = 2 + 4x^{2}S'(x) - \frac{1}{x}S(x) \\
 & S'(x) = \frac{S(x)}{x(4x^{2} - 1)} - \frac{2}{4x^{2} - 1}
\end{aligned}$$

解微分方程，并注意到 $S(0) = 0$ ，可得

$$S(x) = \frac{2x}{1 + \sqrt{1 - 4x^{2}}},\left( |x| \leq \frac{1}{2} \right)$$

七、证明 任取 A 的一个特征值 $\lambda$ ，考虑 $\lambda$ 的特征子空间 $V_{\lambda} = \{\xi \mid A\xi = \lambda\xi\}$ 设 $\dim V_{\lambda} = k$ ， $\varepsilon_{1},\varepsilon_{2},\cdots,\varepsilon_{k}$ 是 $V_{\lambda}$ 的一组基，则 $A\varepsilon_{i} = \lambda\varepsilon_{i}(i = 1,\cdots,k)$ .

$$\mathbf{\eta} = c_{1}\mathbf{\varepsilon}_{1} + c_{2}\mathbf{\varepsilon}_{2} + \ldots + c_{k}\mathbf{\varepsilon}_{k}$$

当 $c_{1},c_{2},\cdots,c_{k}$ 不全为零时， $\eta$ 也是A的特征向量.

由于 $A(B\varepsilon_{i}) = B(A\varepsilon_{i}) = \lambda(B\varepsilon_{i})$ ，故 $B\varepsilon_{i} \in V_{\lambda}(i = 1,\cdots,k)$ ，从而存在数 $l_{ij}(i,j = 1,\cdots,k)$ 使得

$$\mathbf{B}\mathbf{\varepsilon}_{i} = l_{1i}\mathbf{\varepsilon}_{1} + l_{2i}\mathbf{\varepsilon}_{2} + \ldots + l_{ki}\mathbf{\varepsilon}_{k},(i = 1,\ldots,k)$$

则

$$\begin{aligned}
\mathbf{B}\mathbf{\eta} & = c_{1}\mathbf{B}\mathbf{\varepsilon}_{1} + c_{2}\mathbf{B}\mathbf{\varepsilon}_{2} + \ldots + c_{k}\mathbf{B}\mathbf{\varepsilon}_{k} \\
 & = c_{1}(l_{11}\mathbf{\varepsilon}_{1} + l_{21}\mathbf{\varepsilon}_{2} + \ldots + l_{k1}\mathbf{\varepsilon}_{k}) + \ldots + c_{k}(l_{1k}\mathbf{\varepsilon}_{1} + l_{2k}\mathbf{\varepsilon}_{2} + \ldots + l_{kk}\mathbf{\varepsilon}_{k}) \\
 & = (c_{1}l_{11} + c_{2}l_{12} + \ldots + c_{k}l_{1k})\mathbf{\varepsilon}_{1} + \ldots + (c_{1}l_{k1} + c_{2}l_{k2} + \ldots + c_{k}l_{kk})\mathbf{\varepsilon}_{k}
\end{aligned}$$

若 $\eta$ 也是 B 的特征向量，即有 $B\eta = \mu\eta$ ，由 $\varepsilon_{1},\varepsilon_{2},\cdots,\varepsilon_{k}$ 线性无关，得

$$\left\{ \begin{matrix}
c_{1}l_{11} + c_{2}l_{12} + \ldots + c_{k}l_{1k} = \mu c_{1} \\
c_{1}l_{21} + c_{2}l_{22} + \ldots + c_{k}l_{2k} = \mu c_{2} \\
 \vdots \quad\quad\quad\quad\quad\quad\quad\quad \vdots \\
c_{1}l_{k1} + c_{2}l_{k2} + \ldots + c_{k}l_{kk} = \mu c_{k}
\end{matrix} \right.\ $$

记 $L = \begin{pmatrix}
l_{11} & l_{12} & \cdots & l_{1k} \\
l_{21} & l_{22} & \cdots & l_{2k} \\
 \vdots & \vdots & \vdots & \vdots \\
l_{k1} & l_{k2} & \cdots & l_{kk}
\end{pmatrix}$ ，上式写为

\$\$ (\\mu \\boldsymbol {I} - \\boldsymbol {L}) \\left( \\begin{array}{c} c \_ {1} \\\\ \\vdots \\\\ c \_ {k} \\end{array} \\right) = o\\tag{②} \$\$

这说明 $\mu$ 是矩阵 L 的特征值， $(c_{1},\cdots,c_{k})^{T}$ 是对应于 $\mu$ 的特征向量。由于矩阵的特征向量一定存在，即方程组②一定有非零解 $(c_{1},\cdots,c_{k})^{T} \neq \mathbf{o}$ ，代入①所确定的向量 $\eta$ 就是矩阵 A 和 B 公共的特征向量。

## 试题十 解答

一、解1. 因为

$$\begin{aligned}
f_{-}'(0) & = \lim_{x \rightarrow 0^{-}}\frac{f(x) - f(0)}{x} = \lim_{x \rightarrow 0^{-}}\frac{1}{x}\left\lbrack \frac{2}{x^{2}}(1 - \cos x) - 1 \right\rbrack \\
 & = \lim_{x \rightarrow 0^{-}}\frac{2(1 - \cos x) - x^{2}}{x^{3}} = \lim_{x \rightarrow 0^{-}}\frac{2\sin x - 2x}{3x^{2}} \\
 & = \lim_{x \rightarrow 0^{-}}\frac{2\cos x - 2}{6x} = \lim_{x \rightarrow 0^{-}}\frac{- \sin x}{3} = 0 \\
f_{+}'(0) & = \lim_{x \rightarrow 0^{+}}\frac{1}{x}\left\lbrack \frac{1}{x}\int_{0}^{x}\cos t^{2}dt - 1 \right\rbrack = \lim_{x \rightarrow 0^{+}}\frac{\int_{0}^{x}\cos t^{2}dt - x}{x^{2}} \\
 & = \lim_{x \rightarrow 0^{+}}\frac{\cos x^{2} - 1}{2x} = \lim_{x \rightarrow 0^{+}}\frac{- 2x\sin x^{2}}{2} = 0.
\end{aligned}$$

所以 $f'(0) = f_{+}'(0) = f_{-}'(0) = 0$ ，即 $f(x)$ 在 x=0 处可导.

2.  因为所给曲线为摆线，所以旋转体的体积公式为

$$\begin{aligned}
V & = \pi\int_{0}^{2\pi}\lbrack a(1 - \cos t)\rbrack^{2}d\lbrack a(t - \sin t)\rbrack = \pi a^{3}\int_{0}^{2\pi}a(1 - \cos t)^{3}dt \\
 & = \pi a^{3}\int_{0}^{2\pi}\left( 2\sin^{2}\frac{t}{2} \right)^{3}dt = 16\pi a^{3}\int_{0}^{\pi}\sin^{6}udu\left( u = \frac{t}{2} \right) \\
 & = 32\pi a^{3}\int_{0}^{\frac{\pi}{2}}\sin^{6}udu = 32\pi a^{3}\frac{5}{6} \cdot \frac{3}{4} \cdot \frac{1}{2} \cdot \frac{\pi}{2} = 5\pi^{2}a^{3}
\end{aligned}$$

3.  易知 $\lim_{n \rightarrow \infty}\frac{1}{b_{n + 1}}/\frac{1}{b_{n}} = \lim_{n \rightarrow \infty}\frac{b_{n}}{b_{n + 1}} = 1$ ，所以收敛半径为 $R = 1$

在 $x = - 1$ 时，级数为 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{b_{n}}$ ，是收敛的交错级数.

在 $x = 1$ 时，由于 $b_{n} < 2n$ ，即有 $\frac{1}{b_{n}} > \frac{1}{2n}$ ，所以级数 $\sum_{n = 1}^{\infty}\frac{1}{b_{n}}$ 发散.

所以，幂级数 $\sum_{n = 1}^{\infty}\frac{x^{n}}{b_{n}}$ 的收敛域为 $\lbrack - 1,1)$ .

4.  显然 $f(x)$ 为偶函数， $f(0) = 0$ ，只需考虑 t\>0。用球坐标，可得到

$$f(t) = 12\pi\int_{0}^{t}f(r)r^{2}dr + t^{3}$$

求导得

$$f'(t) = 12\pi t^{2}f(t) + 3t^{2}$$

解得 $f(t) = \frac{1}{4\pi}(e^{4\pi t^{3}} - 1)(t \geq 0)$ ，于是 $f(t) = \frac{1}{4\pi}(e^{4\pi|t|^{3}} - 1)(|t| < + \infty)$ .

5.  按第 1 列展开得 $\left| A_{n} \right| = 7\left| A_{n - 1} \right| - 2\left| \begin{matrix}
    5 & 0 & \cdots & 0 \\
    2 & & & \\
     \vdots & & A_{n - 2} & \\
    0 & & & 
    \end{matrix} \right|$ ，后一个行列式再按第一行展开得

$$\left| \mathbf{A}_{n} \right| = 7\left| \mathbf{A}_{n - 1} \right| - 2 \cdot 5\left| \mathbf{A}_{n - 2} \right| = (2 + 5)\left| \mathbf{A}_{n - 1} \right| - 2 \cdot 5\left| \mathbf{A}_{n - 2} \right|$$

于是

$$\begin{matrix}
\left| \mathbf{A}_{n} \right| - 2\left| \mathbf{A}_{n - 1} \right| = 5\left( \left| \mathbf{A}_{n - 1} \right| - 2\left| \mathbf{A}_{n - 2} \right| \right) \\
\left| \mathbf{A}_{n} \right| - 5\left| \mathbf{A}_{n - 1} \right| = 2\left( \left| \mathbf{A}_{n - 1} \right| - 5\left| \mathbf{A}_{n - 2} \right| \right)
\end{matrix}$$

当 $n = 2$ 时， $\left| A_{2} \right| - 2\left| A_{1} \right| = 5^{2}$ ， $\left| A_{2} \right| - 5\left| A_{1} \right| = 2^{2}.$

由归纳法可得

$$\left| \mathbf{A}_{n} \right| - 2\left| \mathbf{A}_{n - 1} \right| = 5^{n},\quad\left| \mathbf{A}_{n} \right| - 5\left| \mathbf{A}_{n - 1} \right| = 2^{n}.$$

上面两式联立求解，可得 $|A_{n}| = \frac{5^{n + 1} - 2^{n + 1}}{3}$ .

## 二、解

$$\begin{aligned}
x_{2} & = \int_{0}^{1}\min\{ x,x_{1}\} dx = \int_{0}^{1}xdx = \frac{1}{2} \in (0,1) \\
x_{3} & = \int_{0}^{1}\min\{ x,x_{2}\} dx = \int_{0}^{\frac{1}{2}}\min\left\{ x,\frac{1}{2} \right\} dx + \int_{\frac{1}{2}}^{1}\min\left\{ x,\frac{1}{2} \right\} dx \\
 & = \int_{0}^{\frac{1}{2}}xdx + \int_{\frac{1}{2}}^{1}\frac{1}{2}dx = \frac{3}{8} \in (0,1)
\end{aligned}$$

设 $x_{n - 1} \in (0,1)$ ，则

$$\begin{matrix}
x_{n} = \int_{0}^{1}\min\left\{ x,x_{n - 1} \right\} dx = \int_{0}^{x_{n - 1}}\min\left\{ x,x_{n - 1} \right\} dt + \int_{x_{n - 1}}^{1}\min\left\{ x,x_{n - 1} \right\} dx \\
 = \int_{0}^{x_{n - 1}}xdx + \int_{x_{n - 1}}^{1}x_{n - 1}dx = \frac{x_{n - 1}^{2}}{2} + x_{n - 1}(1 - x_{n - 1}) = x_{n - 1} - \frac{x_{n - 1}^{2}}{2} \in (0,1)
\end{matrix}$$

故 $x_{n} = x_{n - 1} - \frac{x_{n - 1}^{2}}{2} < x_{n - 1}$ ，又 $x_{n} > 0$ ，因此 $\{ x_{n}\}$ 单调递减有下界，故极限存在.

令 $\lim_{n \rightarrow \infty}x_{n} = A$ ，则有 $A = A - \frac{A^{2}}{2}$ ，故 $A = 0$ ，即 $\lim_{n \rightarrow \infty}x_{n} = 0$

## 三、解 微分方程的通解为 $x(t) = e^{- t}\left( C_{1}\cos\sqrt{\frac{1}{5}}t + C_{2}\sin\sqrt{\frac{1}{5}}t \right).$

又，对任意的 $t \in \mathbf{R}$ ，恒有 $f(t) \leq \frac{1}{2}$ .

（1）若 $x(t) \equiv 0$ ，则 $f(t) \equiv 0$ ，于是 $\max f(t) = 0$ ；

(2) 若 $x(t) \neq 0$ ，则 $\max f(t) \leq \frac{1}{2}$ 。下证必存在 $t_{0}$ ，使 $x(t_{0}) = 1$ 。