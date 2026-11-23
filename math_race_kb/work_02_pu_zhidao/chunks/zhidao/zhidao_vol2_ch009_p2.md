chars=8656 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 数学类模拟试题2 | part=2/2
$$\frac{\alpha}{a}:\frac{\beta}{b}:\frac{\gamma}{c} = \mu.$$

将此结果代入

$$\mid ax^{2} + bx + c \mid \leq \mid \alpha x^{2} + \beta x + \gamma \mid$$

中便知

$$\mid \mu \mid \geq 1,$$

此时当然有

$$\mid b^{2} - 4ac \mid \leq \mid \alpha^{2} - 4\beta\gamma \mid .$$

若那两个二次多项式因子皆没有相异实根,那么只能有

$$(b - \beta)^{2} - 4(a - \alpha)(c - \gamma) \leq 0$$

且

$$(b + \beta)^{2} - 4(a + \alpha)(c + \gamma) \leq 0.$$

这两式相加可得

$$b^{2} + \beta^{2} \leq 4ac + 4\alpha\gamma.$$

这两式相乘可得

$$(b^{2} - \beta^{2})^{2} \leq 16(a^{2} - \alpha^{2})(c^{2} - \gamma^{2}) \leq 16(ac - \alpha\gamma)^{2}.$$

不失一般性可设

$$\alpha > 1,\quad 0 < a < 1,$$

因而可得

$$\mid b^{2} - \beta^{2} \mid \leq 4(\alpha\gamma - ac),$$

故

$$(b^{2} - 4ac)^{2} - (\beta^{2} - 4\alpha\gamma)^{2} = (b^{2} - \beta^{2} + 4\alpha\gamma - 4ac)(b^{2} + \beta^{2} - 4ac - 4\alpha\gamma) \leq 0.$$

四、(10 分) 解 注意到

$$\frac{\arctan x}{x} = \int_{0}^{1}\frac{1}{1 + x^{2}y^{2}}dy,$$

那么

$$\int_{0}^{1}\frac{\arctan x}{x\sqrt{1 - x^{2}}}dx = \int_{0}^{1}\frac{1}{\sqrt{1 - x^{2}}}dx\int_{0}^{1}\frac{1}{1 + x^{2}y^{2}}dy$$

$$\begin{matrix}
 = \int_{0}^{1}dy\int_{0}^{1}\frac{1}{(1 + x^{2}y^{2})\sqrt{1 - x^{2}}}dx \\
 = \int_{0}^{1}dy\int_{0}^{1}\frac{1}{(1 + y^{2}\sin^{2}t)\sqrt{1 - \sin^{2}t}}d\sin t \\
 = \int_{0}^{1}dy\int_{0}^{\frac{\pi}{2}}\frac{d\tan u}{1 + (1 + y^{2})\tan^{2}u} = \frac{\pi}{2}\int_{0}^{1}\frac{1}{\sqrt{1 + y^{2}}}dy \\
 = \frac{\pi}{2}\ln(1 + \sqrt{2}).
\end{matrix}$$

五、(10分)证设

$$f(x) = a_{1}x^{2} + a_{2}x^{4} + a_{3}x^{6} + \ldots + a_{n}x^{2n} + \ldots,$$

那么

$$\begin{aligned}
f(x)\frac{\sin x}{x} & = \sum_{n = 1}^{\infty}\left\lbrack \sum_{k = 1}^{n}\frac{( - 1)^{n - k}}{(2n - 2k + 1)!}a_{k} \right\rbrack x^{2n} \\
 & = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{n}{(2n + 1)!}x^{2n}.
\end{aligned}$$

记

$$g(x) = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{n}{(2n + 1)!}x^{n - 1},$$

于是

$$\int_{0}^{x^{2}}g(t)dt = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{1}{(2n + 1)!}x^{2n} = 1 - \frac{\sin x}{x}.$$

上式两边求导可得

$$g(x^{2}) = \frac{\sin x - x\cos x}{2x^{3}},$$

因而

$$f(x)\frac{\sin x}{x} = x^{2}g(x^{2}) = \frac{\sin x - x\cos x}{2x},$$

整理后得

$$f(x) = \frac{1}{2}\left( 1 - \frac{x}{\tan x} \right).$$

另一方面，若记

$$h(x) = \sum_{n = 2}^{\infty}\left( n + \frac{1}{2} \right)a_{n}x^{2n},$$

那么

$$\int_{0}^{x}h(t)dt = \sum_{n = 2}^{\ldots}\frac{1}{2}a_{n}x^{2n + 1} = \frac{1}{2}x\left( f(x) - \frac{1}{6}x^{2} \right),$$

因而

$$h(x) = \frac{1}{4}\left( x - \frac{1}{3!}x^{3} - \frac{x^{2}}{\tan x} \right)' = \frac{1}{4}\left( 1 - \frac{x}{\tan x} \right)^{2} = f(x)^{2}.$$

最后，注意到

$$f(x)^{2} = \sum_{n = 2}^{\infty}{\sum_{k = 1}^{n - 1}a_{k}}a_{n - k}x^{2n},$$

故

$$a_{1}a_{n - 1} + a_{2}a_{n - 2} + \ldots + a_{1}a_{n - 1} = \left( n + \frac{1}{2} \right)a_{n},\quad n = 2,3,\ldots.$$

六、(10分)证 记 $f(r) = \iint_{\Gamma_{r}}^{}u(x,y,z)dS.$ 由第一型曲面积分与第二型曲面积分的关系及第二型曲面积分关于球坐标

$$x = \cos\theta\sin\varphi,y = \sin\theta\sin\varphi,z = \cos\varphi,0 \leq \theta \leq 2\pi,0 \leq \varphi \leq \pi$$

的参数变换可知

$$\begin{matrix}
f(r) = \iint_{\Gamma_{r}}^{}u\left( \frac{x - x_{0}}{r}dydz + \frac{y - y_{0}}{r}dzdx + \frac{z - z_{0}}{r}dxdy \right) \\
 = \iint_{\Gamma_{r}}^{}u\left( \frac{x - x_{0}}{r}\frac{\partial(y,z)}{\partial(\varphi,\theta)} + \frac{y - y_{0}}{r}\frac{\partial(z,x)}{\partial(\varphi,\theta)} + \frac{z - z_{0}}{r}\frac{\partial(x,y)}{\partial(\varphi,\theta)} \right)d\varphi d\theta \\
 = \iint_{\Gamma_{r}}^{}ur^{2}\left( \frac{x - x_{0}}{r}\cos\theta\sin^{2}\varphi + \frac{y - y_{0}}{r}\sin\theta\sin^{2}\varphi + \frac{z - z_{0}}{r}\sin\varphi\cos\varphi \right)d\varphi d\theta \\
 = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}ur^{2}\sin\varphi d\varphi,
\end{matrix}$$

其中，第一个等式中的 $\Gamma_{r}$ 的正方向为球面的外法线方向，那么

注意到

$$\begin{aligned}
f'(r) & = \int_{0}^{\pi}d\varphi\int_{0}^{2\pi}2ru\sin\varphi d\theta \\
 & + \int_{0}^{\pi}d\varphi\int_{0}^{2\pi}r^{2}\sin\varphi\left( \frac{\partial u}{\partial x}\cos\theta\sin\varphi + \frac{\partial u}{\partial y}\sin\theta\sin\varphi + \frac{\partial u}{\partial z}\cos\varphi \right)d\theta. \\
 & \int_{0}^{\pi}d\varphi\int_{0}^{2\pi}r^{2}\sin\varphi\left( \frac{\partial u}{\partial x}\cos\theta\sin\varphi + \frac{\partial u}{\partial y}\sin\theta\sin\varphi + \frac{\partial u}{\partial z}\cos\varphi \right). \\
 & = \int_{0}^{\pi}d\varphi\int_{0}^{2\pi}\left( \frac{\partial u}{\partial x}\frac{\partial(y,z)}{\partial(\varphi,\theta)} + \frac{\partial u}{\partial y}\frac{\partial(z,x)}{\partial(\varphi,\theta)} + \frac{\partial u}{\partial z}\frac{\partial(x,y)}{\partial(\varphi,\theta)} \right)d\theta \\
 & = \iint_{\Gamma_{r}}^{}\frac{\partial u}{\partial x}dydz + \frac{\partial u}{\partial y}dzdx + \frac{\partial u}{\partial z}dxdy \\
 & = \iiint_{x^{2} + y^{2} + z^{2} \leq r^{2}}^{}\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} + \frac{\partial^{2}u}{\partial z^{2}} \right)dxdydz = 0.
\end{aligned}$$

其中，第二个等式中的 $\Gamma_{r}$ 的正方向为球面的外法线方向，第三个等式成立是由于高斯公式的缘故，于是

$$f'(r) = \frac{2}{r}f(r).$$

解之得

$$f(r) = cr^{2},$$

因而

$$c = \frac{f(r)}{r^{2}} = \frac{1}{r^{2}}\iint_{\Gamma_{r}}^{}u(x,y,z)dS = \frac{1}{r^{2}}\int_{0}^{2\pi}d\theta\int_{0}^{\pi}ur^{2}\sin\varphi d\varphi = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}u\sin\varphi d\varphi,$$

令 $r \rightarrow 0^{+}$ 立即可得

$$c = 4\pi u(x_{0},y_{0},z_{0}).$$

所以， $u(x_{0},y_{0},z_{0}) = \frac{1}{4\pi r^{2}}\iint_{\Gamma_{r}}^{}u(x,y,z)dS.$

七、(10分) 解 记左边的有理函数为 $f(x)$ , 则方程为 $f(x) = f(a)$ , $x = a$ 为其一个根. 有理函数 $f(x)$ 可作下列变换中的任意一个而不变形式

$$x = \xi,\quad x = \frac{1}{\xi},\quad x = 1 - \xi,\quad x = \frac{1}{1 - \xi},\quad x = \frac{\xi - 1}{\xi},\quad x = \frac{\xi}{\xi - 1},$$

因此方程的六个根为

$$a,\quad\frac{1}{a},\quad 1 - a,\quad\frac{1}{1 - a},\quad\frac{a - 1}{a},\quad\frac{a}{a - 1}.$$

八、(10 分) 证

$$\begin{aligned}
\mathbf{B}^{T} \cdot \mathbf{B} & = \lbrack(\mathbf{E} - \mathbf{A}) \cdot (\mathbf{E} + \mathbf{A})^{- 1}\rbrack^{T} \cdot \lbrack(\mathbf{E} - \mathbf{A}) \cdot (\mathbf{E} + \mathbf{A})^{- 1}\rbrack \\
 & = \lbrack(\mathbf{E} + \mathbf{A})^{- 1}\rbrack^{T} \cdot (\mathbf{E} - \mathbf{A})^{T} \cdot (\mathbf{E} - \mathbf{A}) \cdot (\mathbf{E} + \mathbf{A})^{- 1} \\
 & = \lbrack(\mathbf{E} + \mathbf{A})^{T}\rbrack^{- 1} \cdot (\mathbf{E} - \mathbf{A}^{T}) \cdot (\mathbf{E} - \mathbf{A}) \cdot (\mathbf{E} + \mathbf{A})^{- 1} \\
 & = (\mathbf{E} - \mathbf{A})^{- 1} \cdot (\mathbf{E} + \mathbf{A}) \cdot (\mathbf{E} - \mathbf{A}) \cdot (\mathbf{E} + \mathbf{A})^{- 1} \\
 & = (\mathbf{E} - \mathbf{A})^{- 1} \cdot (\mathbf{E} - \mathbf{A}) \cdot (\mathbf{E} + \mathbf{A}) \cdot (\mathbf{E} + \mathbf{A})^{- 1} \\
 & = \mathbf{E}.
\end{aligned}$$

故 B 为正交矩阵.

九、(10 分) 解 设 $\lambda$ 为 A 的特征值，则 $\lambda^{4} = \lambda,A$ 为实对称矩阵，其特征值为实数，所以 $\lambda = 0,1$ 。存在正交矩阵 P，使得 $P^{T}AP = \text{diag}(\underset{r}{\underbrace{1,1,\cdots,1}},0,\cdots,0) = \Lambda$ ，进而

$$\mathbf{P}^{T}\mathbf{A}^{k}\mathbf{P} = (\mathbf{P}^{T}\mathbf{AP})^{k} = \mathbf{\Lambda}^{k} = diag(\underset{r}{\underbrace{1,1,\cdots,1}},0,\ldots,0) = \mathbf{\Lambda},$$

$$\begin{aligned}
 \mid \mathbf{E} + \mathbf{A} + \mathbf{A}^{2} + \ldots + \mathbf{A}^{s} \mid & = \mid \mathbf{P}^{T}(\mathbf{E} + \mathbf{A} + \mathbf{A}^{2} + \ldots + \mathbf{A}^{s})\mathbf{P} \mid \\
 & = \mid \mathbf{E} + \mathbf{\Lambda} + \mathbf{\Lambda}^{2} + \ldots + \mathbf{\Lambda}^{s} \mid = (s + 1)^{r}.
\end{aligned}$$

$$\text{ 十、(10分)证充分性 }(T + S)^{2} = T^{2} + ST + TS + S^{2} = T + S.$$

必要性 由 $(T + S)^{2} = T^{2} + ST + TS + S^{2} = T + S + ST + TS = T + S$ 得， $ST + TS = 0$ 。另外，分别在 $ST + TS = 0$ 两边左乘和右乘 $S$ 得 $ST + STS = 0$ ， $STS + TS = 0$ ，由所得两式可以得 $ST = TS$ ，再结合 $ST + TS = 0$ ，得到 $ST = TS = 0$ 。

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId83.jpg){width="6.0in" height="6.026200787401574in"}

## 参考文献

\[1\] 徐利治. 数学分析的方法及例题选讲------分析学的思想、方法与技巧. 大连：大连理工大学出版社，2008

\[2\] 同济大学数学系. 高等数学(第五版). 北京：高等教育出版社，2002

\[3\] 朱建民, 李建平. 高等数学. 北京: 高等教育出版社, 2007

\[4\] 朱建民, 李建平等. 高等数学典型例题与解法. 长沙: 国防科技大学出版社, 2003

\[5\] 李心灿等. 大学生数学竞赛试题研究生入学考试难题解析选编. 北京：机械工业出版社，2005

\[6\] 孙洪祥, 王晓红. 高等数学难题解题方法选讲. 北京: 机械工业出版社, 2004

\[7\] 陈仲. 高等数学竞赛解析. 南京：东南大学出版社，2008

\[8\] 吉米多维奇. 数学分析习题集. 北京：人民教育出版社，1979

\[9\] 陈湘能等译. 国际最佳数学征解问题分析. 长沙: 湖南科学技术出版社, 1983

\[10\] 杨子胥. 高等代数习题解答(上、下册). 济南：山东科学技术出版社，2001

\[11\] 北京大学数学系. 高等代数(第3版). 北京：高等教育出版社，2003

\[12\] 胡适耕, 刘先忠. 高等代数定理问题方法. 北京: 科学出版社, 2007

\[13\] 冯良贵, 戴清平, 李超, 谢端强. 线性代数与解析几何. 北京: 科学出版社, 2008

\[14\] 金治明, 李永乐. 概率论与数理统计. 北京: 科学出版社, 2008

\[15\] B. A. 萨多夫尼奇等编, 王英新, 李世华译. 奥林匹克数学竞赛试题解答集. 长沙: 湖南科学技术出版社, 1981

\[16\] Feller. W. An Introduction to Probability Theory and Its Applications. vol. 1 3rd ed. New York: John Wiley & Sons, Inc. 1968

\[17\] 华东师范大学数学系. 概率论与数理统计习题集. 北京：人民教育出版社，1982