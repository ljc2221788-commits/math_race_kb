chars=6531 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=14/14
$$v = \sqrt{\frac{mg}{k}}\tan\left( \arctan\sqrt{\frac{kg}{m}}v_{0} - \sqrt{\frac{kg}{m}}t \right)$$

到达最高点时，有 $v(t) = 0$ ，可解得 $t_{0} = \sqrt{\frac{m}{kg}}\arctan\sqrt{\frac{kg}{m}}v_{0}$ .

从而可得此爆竹最高能到达的高度为

$$\begin{matrix}
h = \int_{0}^{t_{0}}v(t)dt = \int_{0}^{t_{0}}\sqrt{\frac{mg}{k}}\tan\left( \arctan\sqrt{\frac{k}{mg}}v_{0} - \sqrt{\frac{kg}{m}}t \right)dt \\
 = \frac{m}{k}\left\lbrack \ln\cos\left( \arctan\sqrt{\frac{k}{mg}}v_{0} - \sqrt{\frac{kg}{m}}t \right) \right\rbrack_{0}^{t_{0}} = \frac{m}{2k}\ln\left( 1 + \frac{k}{mg}v_{0}^{2} \right)
\end{matrix}$$

以具体数据代入得 $h = \frac{1}{2 \times 0.025}\ln\left( 1 + \frac{0.025}{1 \times 9.81} \times 21^{2} \right) = 20\ln 2.124 \approx 15.1(\ m)$

15. 解 采用极坐标，选取力心为极点，质点圆轨道的一条直径为极轴。则轨道方程为

$$r = A\cos\theta(A\text{为圆的直径})$$

如附图 2.15 所示，在点 $(\theta,r)$ 处，沿以 r 为半径圆的径向，由牛顿第二定律，有

①

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId206.jpg){width="3.1805555555555554in" height="2.9027777777777777in"}

\$\$ \\frac {\\mathrm{d} \^ {2} r}{\\mathrm{d} t \^ {2}} - r \\left(\\frac {\\mathrm{d} \\theta}{\\mathrm{d} t}\\right) = - \\frac {1}{m} f\\tag{②} \$\$

附图 2.15

切向动量矩守恒，有

\$\$ r \^ {2} \\frac {\\mathrm{d} \\theta}{\\mathrm{d} t} = h\\tag{③} \$\$

式中，m 是质点质量，f 是中心力量值. 因为 f 带有负号，故正的 f 表示一吸引力，h 为常数.

对①式进行两次微分，并运用③式，便得

$$\frac{dr}{dt} = - A\sin\theta\frac{d\theta}{dt} = - \frac{Ah\sin\theta}{r^{2}}$$

$$\frac{d^{2}r}{dt^{2}} = - \frac{Ah\cos\theta}{r^{2}} \cdot \frac{d\theta}{dt} + \frac{2Ah\sin\theta}{r^{3}} \cdot \frac{dr}{dt} = - \frac{h^{2}}{r^{3}} - \frac{2A^{2}h^{2}\sin^{2}\theta}{r^{5}}$$

然后代入②式，又得

$$- \frac{f}{m} = - \frac{h^{2}}{r^{3}} - \frac{2A^{2}h^{2}\sin^{2}\theta}{r^{5}} - r\left( \frac{h}{r^{2}} \right)^{2} = - \frac{2h^{2}}{r^{5}}\left( r^{2} + A^{2}\sin^{2}\theta \right) = - \frac{2A^{2}h^{2}}{r^{5}}$$

所以有 $f = 2mA^{2}h^{2}r^{- 5}$ 及 k = 5.

16. 解 设在时刻 $t$ ，雨滴的质量为 $m = m_{0} - at$ ，根据牛顿第二定律，有

$$(m_{0} - at)\frac{dv}{dt} = (m_{0} - at)g - kv,\quad\text{即}\frac{dv}{dt} + \frac{k}{m_{0} - at}v = g$$

这是一个一阶线性方程，其通解为

$$v = e^{- \int\frac{k}{m_{0} - at}dt}\left( C + \int ge^{\int\frac{k}{m_{0} - at}dt}dt \right) = (m_{0} - at)^{\frac{k}{a}}\left\lbrack C + g\int\frac{dt}{(m_{0} - at)^{k/a}} \right\rbrack$$

当 $a \neq k$ 时， $v = C(m_{0} - at)^{\frac{k}{a}} - \frac{g}{a - k}(m_{0} - at)$ 。根据 $v(0) = 0$ ，可得 $C = \frac{g}{a - k}m_{0}^{1 - \frac{k}{a}}$ ，所以

$$v = \frac{g}{a - k}m_{0}^{1 - \frac{k}{a}}(m_{0} - at)^{\frac{k}{a}} - \frac{g}{a - k}(m_{0} - at)$$

当 $a = k$ 时， $v = (m_{0} - at)\left\lbrack C - \frac{g}{a}\ln(m_{0} - at) \right\rbrack$ . 根据 $v(0) = 0$ ，可得 $C = \frac{g}{a}\ln m_{0}$ ，所以

$$v = \frac{g}{a}(m_{0} - at)\ln\frac{m_{0}}{m_{0} - at}$$

## 综合题8

1.  解 因为 $\int_{0}^{\frac{\pi}{2}}t\left| \frac{\sin nt}{\sin t} \right|^{3}dt = \int_{0}^{\frac{\pi}{n}}t\left| \frac{\sin nt}{\sin t} \right|^{3}dt + \int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t\left| \frac{\sin nt}{\sin t} \right|^{3}dt = I_{1} + I_{2}$

用数学归纳法，容易证明 $|\sin nx| \leq n|\sin x|$ 。所以

$$I_{1} = \int_{0}^{\frac{\pi}{n}}t\left| \frac{\sin nt}{\sin t} \right|^{3}dt < n^{3}\int_{0}^{\frac{\pi}{n}}tdt = \frac{\pi^{2}n}{2}$$

又，当 $0 < x < \frac{\pi}{2}$ 时，容易证明 $\sin x > \frac{2}{\pi}x$ ，所以

$$I_{2} = \int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t\left| \frac{\sin nt}{\sin t} \right|^{3}dt \leq \int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t\left| \frac{1}{\sin t} \right|^{3}dt < \int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t \cdot \left( \frac{\pi}{2t} \right)^{3}dt = \frac{\pi^{3}}{8}\left( \frac{n}{\pi} - \frac{2}{\pi} \right) < \frac{\pi^{2}n}{8}$$

则有 $\frac{1}{a_{n}} > \frac{1}{\pi^{2}n}$ ，所以级数 $\sum_{n = 1}^{\infty}\frac{1}{a_{n}}$ 发散.

2.  解 对于 $n \geq 1$ ，有 $\arctan\frac{1}{n} - \arctan\frac{1}{n + 2} = \arctan\frac{\frac{1}{n} - \frac{1}{n + 2}}{1 + \frac{1}{n(n + 2)}} = \arctan\frac{2}{(n + 1)^{2}}$

所以当 $n \geq 2$ 时，有

$$\begin{aligned}
\sum_{k = 2}^{n}\arctan\frac{2}{k^{2}} & = \sum_{k = 1}^{n - 1}\arctan\frac{2}{(k + 1)^{2}} = \sum_{k = 1}^{n - 1}\left( \arctan\frac{1}{k} - \arctan\frac{2}{k + 1} \right) \\
 & = \arctan 1 + \arctan\frac{1}{2} - \arctan\frac{1}{n} - \arctan\frac{1}{n + 1}
\end{aligned}$$

令 $n \rightarrow \infty$ 便得

$$\sum_{n = 2}^{\infty}\arctan\frac{2}{n^{2}} = \arctan 1 + \arctan\frac{1}{2} = \frac{\pi}{4} + \arctan\frac{1}{2}$$

所以

$$S = \frac{\pi}{4} + \arctan 2 + \arctan\frac{1}{2} = \frac{3}{4}\pi$$

$$\begin{matrix}
\frac{1}{(\sqrt{n + 1} + \sqrt{n})^{p}} = (\sqrt{n + 1} - \sqrt{n})^{p} = n^{\frac{p}{2}}\left( \sqrt{1 + \frac{1}{n}} - 1 \right)^{p} = n^{\frac{p}{2}}\left( \frac{1}{2n} + o\left( \frac{1}{n} \right) \right)^{p} \\
 = \frac{1}{2^{p}n^{p/2}}(1 + o(1))^{p}\left( \because\sqrt{1 + \frac{1}{n}} = 1 + \frac{1}{2n} + o\left( \frac{1}{n} \right) \right)
\end{matrix}$$

而

$$\ln\frac{n + 1}{n - 1} = \ln\left( 1 + \frac{2}{n - 1} \right) = \frac{2}{n - 1} + o\left( \frac{1}{n} \right)$$

所以

$$u_{n} = \frac{1}{2^{p}n^{p/2}}(1 + o(1))^{p}\left\lbrack \frac{2}{n - 1} + o\left( \frac{1}{n} \right) \right\rbrack = \left\lbrack \frac{1}{2^{p - 1}n^{p/2}(n - 1)} + o\left( \frac{1}{n^{1 + p/2}} \right) \right\rbrack(1 + o(1))^{p}$$

由此可知 $u_{n} \sim \frac{1}{2^{p - 1}n^{1 + p/2}}$ ，所以级数 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

4.  解 当 n 充分大时， $1 - \frac{x\ln n}{n} > 0$ ，故级数为正项级数.

由于

$$\lim_{n \rightarrow \infty}\frac{u_{n}}{1/n^{p + x}} = \lim_{n \rightarrow \infty}\left\lbrack n\left( 1 - \frac{x\ln n}{n} \right)^{\frac{n}{x}} \right\rbrack^{x} \triangleq \lim_{n \rightarrow \infty}(y_{n})^{x}$$

利用麦克劳林公式有

$$\begin{aligned}
\lim_{n \rightarrow \infty}\ln y_{n} & = \lim_{n \rightarrow \infty}\left\lbrack \ln n + \frac{n}{x}\ln\left( 1 - \frac{x\ln n}{n} \right) \right\rbrack = \lim_{n \rightarrow \infty}\left\lbrack \ln n + \frac{n}{x}\left( - \frac{x\ln n}{n} - \frac{1}{2}\left( - \frac{x\ln n}{n} \right)^{2} + o\left( \left( \frac{x\ln n}{n} \right)^{2} \right) \right) \right\rbrack \\
 & = \lim_{n \rightarrow \infty}\left\lbrack - \frac{x\ln n}{2n} + o\left( \frac{x^{2}\ln^{2}n}{n} \right) \right\rbrack = 0
\end{aligned}$$

故 $\lim_{n \rightarrow \infty}y_{n} = 1$ ，所以，当 $p + x > 1$ 时，级数 $\sum_{n = 1}^{\infty}u_{n}$ 收敛，当 $p + x \leq 1$ 时，级数 $\sum_{n = 1}^{\infty}u_{n}$ 发散

5.  证明 记 $k = e^{- \lambda}$ ，则 $\lambda = \ln k$ ，若 $k < \frac{1}{e}$ ，即 $\lambda > 1$ ，于是存在 $p$ ， $\lambda > p > 1$ ，引入级数 $\sum_{n = 1}^{\infty}b_{n} = \sum_{n = 1}^{\infty}\frac{1}{n^{p}}$ ，该级数收敛，又

$$\lim_{n \rightarrow \infty}\left( \frac{b_{n}}{b_{n - 1}} \right)^{n} = \lim_{n \rightarrow \infty}\left( 1 - \frac{1}{n} \right)^{np} = e^{- p} > e^{- \lambda} = k$$

则 $\exists N > 0$ ，当 $n > M$ 时，有