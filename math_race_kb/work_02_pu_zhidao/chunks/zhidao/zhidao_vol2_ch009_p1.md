chars=11648 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 数学类模拟试题2 | part=1/2
<!-- src_book=《大学数学竞赛指导》 | volume=vol2 | chapter=# 数学类模拟试题2 -->
# 数学类模拟试题2

一、(10 分) 比较 ${\sqrt{2009}}^{\sqrt{2010}}$ 与 ${\sqrt{2010}}^{\sqrt{2009}}$ 的大小.

二、(10 分) 若二次多项式 $f(x)$ 满足 $|f(x)| \leq 1(|x| \leq 1)$ , 那么 $|f'(x)| \leq 4(|x| \leq 1)$ .

## 三、（10分）研究级数

$$1 + \frac{1}{\sqrt{3}} - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{5}} + \frac{1}{\sqrt{7}} - \frac{1}{\sqrt{6}} + \frac{1}{\sqrt{9}} + \frac{1}{\sqrt{11}} - \frac{1}{\sqrt{10}} + \ldots$$

的敛散性.

四、(10 分) 证明：当 $x \geq 0,y \geq 0$ 时，

$$1 + x + y + xy \leq (x + 1)\ln(x + 1) + e^{y}.$$

五、(10 分) 应用交换积分次序的方法计算积分

$$\int_{0}^{1}\sin\left( \ln\frac{1}{x} \right)\frac{x^{a} - x^{b}}{\ln x}dx,\quad a,b > 0.$$

六、(10分) 设 $f(x)$ 在 $\lbrack 0,\pi\rbrack$ 上可积，证明： $\lim_{n \rightarrow \infty}\int_{0}^{\pi}f(x)|\sin nx|\, dx = \frac{2}{\pi}\int_{0}^{\pi}f(x)\, dx.$

七、(10 分) 设实多项式 $f(x)$ 无重因式. 证明: 如果存在实数 $x_{0}$ 使得 $\lbrack f'(x_{0})\rbrack^{2} < f(x_{0})f''(x_{0})$ , 则 $f(x)$ 的根不全为实数.

八、(10 分) 证明左上角为帕斯卡(Pascal)三角形

$$\begin{matrix}
1 & 1 & 1 & 1 & \bullet & \bullet \\
1 & 2 & 3 & \bullet & \bullet \\
1 & 3 & \bullet & \bullet \\
1 & \bullet & \bullet \\
 \bullet & \bullet 
\end{matrix}$$

的 $n$ 阶行列式的值等于1.

九、(10 分) 设 A 为已知的 n 阶方阵, 且 n 阶方阵 B 满足 $AB + BA = E$ , 计算

$$\mathbf{A}^{2k + 1}\mathbf{B} + {\mathbf{B}\mathbf{A}}^{2k + 1},\quad k \geq 1.$$

十、(10 分) 设 $\alpha_{1},\alpha_{2},\cdots,\alpha_{m}$ 与 $\beta_{1},\beta_{2},\cdots,\beta_{m}$ 是欧氏空间 V 的两组向量. 证明：如果

$$\langle\mathbf{\alpha}_{i},\mathbf{\alpha}_{j}\rangle = \langle\mathbf{\beta}_{i},\mathbf{\beta}_{j}\rangle,\quad i,j = 1,2,\ldots,m,$$

那么子空间 $V_{1} = L(\alpha_{1},\alpha_{2},\cdots,\alpha_{m})$ 与 $V_{2} = L(\beta_{1},\beta_{2},\cdots,\beta_{m})$ 同构.

## 数学类模拟试题 2 参考解答

一、(10 分) 解 比较题设中两数的大小等价于比较 $\frac{\ln\sqrt{2009}}{\sqrt{2009}}$ 与 $\frac{\ln\sqrt{2010}}{\sqrt{2010}}$ 的大小. 由

$$\left( \frac{\ln x}{x} \right)' = \frac{1 - \ln x}{x^{2}}$$

知， $\frac{\ln x}{x}$ 在 $(e, + \infty)$ 中严格递减. 而 $\sqrt{2009} > e$ ，故

$${\sqrt{2009}}^{\sqrt{2010}} > {\sqrt{2010}}^{\sqrt{2009}}.$$

二、(10 分) 证 设 $f(x) = ax^{2} + bx + c$ . 由于 $f'(x) = 2ax + b$ 为一线性函数, 因而

$$\max\{|f'(x)|:|x| \leq 1\} = \max\{|2a + b|,|2a - b|\}.$$

又由

$$a + b + c = f(1),\quad a - b + c = f( - 1),\quad c = f(0),$$

可解得

$$a = \frac{1}{2}(f(1) + f( - 1) - 2f(0)),\quad b = \frac{1}{2}(f(1) - f( - 1)),$$

于是

$$\mid 2a + b \mid = \left| \frac{3}{2}f(1) + \frac{1}{2}f( - 1) - 2f(0) \right| \leq \frac{3}{2} + \frac{1}{2} + 2 = 4,$$

$$\mid 2a - b \mid = \left| \frac{1}{2}f(1) + \frac{3}{2}f( - 1) - 2f(0) \right| \leq \frac{1}{2} + \frac{3}{2} + 2 = 4.$$

三、(10 分) 解 记此级数的部分和为 $S_{n}$ ，那么

$$S_{3n} = \sum_{k = 1}^{n}\left( \frac{1}{\sqrt{4k - 3}} + \frac{1}{\sqrt{4k - 1}} - \frac{1}{\sqrt{4k - 2}} \right).$$

由

$$\begin{aligned}
 & (\sqrt{4k - 2} + \sqrt{4k - 3})^{2} - (\sqrt{4k - 1})^{2} \\
 & = 4k - 4 + 2\sqrt{4k - 2}\sqrt{4k - 3} > 0,
\end{aligned}$$

知

$$\begin{matrix}
\frac{1}{\sqrt{4k - 1}} + \frac{1}{\sqrt{4k - 3}} - \frac{1}{\sqrt{4k - 2}} \\
 = \frac{1}{\sqrt{4k - 1}} - \frac{1}{(\sqrt{4k - 2} + \sqrt{4k - 3})\sqrt{4k - 2}\sqrt{4k - 3}} \\
 > \frac{1}{\sqrt{4k - 1}} - \frac{1}{\sqrt{4k - 1}\sqrt{4k - 2}\sqrt{4k - 3}},
\end{matrix}$$

因而

$$\lim_{n \rightarrow \infty}S_{3n} = + \infty,$$

故原级数发散.

四、(10 分) 证 对于固定的 $y$ ，考虑函数

$$f(x) = (x + 1)\ln(x + 1) - xy - x.$$

由 $f'(x) = \ln(1 + x) - y$ ，知 $f(x)$ 在 $\lbrack 0,e^{y} - 1)$ 中递减，在 $\lbrack e^{y} - 1, + \infty)$ 中递增，因而，

$$f(x) \geq f(e^{y} - 1) = 1 + y - e^{y}.$$

整理后即得原不等式.

五、(10 分) 解 原积分值为

$$\lim_{\substack{A \rightarrow 1 \\ \delta \rightarrow + 0}}\int_{\delta}^{A}\sin\left( \ln\frac{1}{x} \right)\frac{x^{a} - x^{b}}{\ln x}dx,$$

而

$$\begin{aligned}
\int_{\varepsilon}^{1 - \delta}\sin\left( \ln\frac{1}{x} \right)\frac{x^{a} - x^{b}}{\ln x}dx & = \int_{\varepsilon}^{1 - \delta}\sin\left( \ln\frac{1}{x} \right)dx\int_{a}^{b}x^{y}dy \\
 & = \int_{a}^{b}dy\int_{\varepsilon}^{1 - \delta}x^{y}\sin\left( \ln\frac{1}{x} \right)dx \\
 & = \int_{a}^{b}dy\int_{- \ln(1 - \delta)}^{- \ln\varepsilon}e^{- (1 + y)t}\sin tdt,
\end{aligned}$$

故

$$\begin{aligned}
\int_{0}^{1}\sin\left( \ln\frac{1}{x} \right) & \frac{x^{a} - x^{b}}{\ln x}dx = \int_{a}^{b}\frac{1}{1 + (1 + y)^{2}}dy \\
 & = \arctan(1 + b) - \arctan(1 + a).
\end{aligned}$$

六、(10 分) 证 对任何自然数 $n$ 有

$$\int_{0}^{\pi}f(x) \mid \sin nx \mid dx = \frac{1}{n}\sum_{k = 1}^{n}{\int_{(k - 1)\pi}^{k\pi}f}\left( \frac{x}{n} \right) \mid \sin x \mid dx,$$

因而

$$\frac{1}{n}\sum_{k = 1}^{n}2m_{k} \leq \int_{0}^{\pi}f(x)|\sin nx|dx \leq \frac{1}{n}\sum_{k = 1}^{n}2M_{k},$$

其中， $m_{k},M_{k}$ 分别为 $f(x)$ 在 $\left\lbrack \frac{k - 1}{n}\pi,\frac{k}{n}\pi \right\rbrack$ 的上下确界.再由 $f(x)$ 在 $\lbrack 0,\pi\rbrack$ 上可积知

$$\lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}2m_{k} = \lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}2M_{k} = \frac{2}{\pi}\int_{0}^{\pi}f(x)dx,$$

故

$$\lim_{n \rightarrow \infty}\int_{0}^{\pi}f(x)|\sin nx|dx = \frac{2}{\pi}\int_{0}^{\pi}f(x)dx.$$

七、(10 分) 证 假设 $f(x)$ 以 $x_{1},x_{2},\cdots,x_{n}$ 为全部不同实根，由于 $\lbrack f'(x_{0})\rbrack^{2} < f(x_{0})f''(x_{0})$ ，可知 $x_{0}$ 不是 $f(x)$ 的根。对 $f(x) = a(x - x_{1})(x - x_{2})\cdots(x - x_{n})$ 求导得 $\frac{f'(x)}{f(x)} = \sum_{i = 1}^{n}\frac{1}{x - x_{i}}$ ，再次求导得

$$\frac{\left\lbrack f'(x) \right\rbrack^{2} - f(x)f^{''}(x)}{f^{2}(x)} = \sum_{i = 1}^{n}\frac{1}{(x - x_{i})^{2}},$$

把 $x_{0}$ 代入上面等式，左边小于0，右边大于0.矛盾.问题得证

八、(10 分) 证 记该 $n$ 阶行列式为 $D_{n}$ , 其元素有如下关系

$$a_{1j} = 1,\quad a_{i1} = 1,\quad a_{ij} = a_{i,j - 1} + a_{i - 1,j}.$$

$D_{n}$ 中的第 $i(2 \leq i \leq n)$ 行依次减去上面一行，元素 $a_{ij}$ 变为了 $a_{i,j - 1}$ ，并且第一列中除 $a_{11} = 1$ 外，其余元素都为0.再把所得到的新行列式的第 $j(2 \leq j \leq n)$ 列依次减去前面一列，此时 $a_{i,j - 1}$ 变为了 $a_{i - 1,j - 1}$ ，并且第一行第一列中只有 $a_{11} = 1$ ，其余都为0，因此， $D_{n} = D_{n - 1}$ .从而，

$$D_{n} = D_{n - 1} = \ldots = D_{2} = D_{1} = 1.$$

九、(10分) 解 归纳证明 $A^{2k}B = BA^{2k},A^{2k + 1}B + BA^{2k + 1} = A^{2k}$ .

$$\mathbf{A}^{2}\mathbf{B} + \mathbf{ABA} = \mathbf{A},\mathbf{A}^{2}\mathbf{B} = \mathbf{A} - \mathbf{ABA} = (\mathbf{E} - \mathbf{AB})\mathbf{A} = {\mathbf{B}\mathbf{A}}^{2}.$$

$$\mathbf{A}^{3}\mathbf{B} = \mathbf{A}^{2} \cdot \mathbf{AB} = \mathbf{A}^{2} \cdot (\mathbf{E} - \mathbf{BA}) = \mathbf{A}^{2} - \mathbf{A}^{2}\mathbf{BA} = \mathbf{A}^{2} - {\mathbf{B}\mathbf{A}}^{3},$$

所以， $A^{3}B + BA^{3} = A^{2}$

一般地，

$$\mathbf{A}^{2(k + 1)}\mathbf{B} = \mathbf{A}^{2k}\mathbf{A}^{2}\mathbf{B} = \mathbf{A}^{2k}\mathbf{B}\mathbf{A}^{2} = \dot{\mathbf{B}}\mathbf{A}^{2k}\mathbf{A}^{2} = \mathbf{B}\mathbf{A}^{2(k + 1)},$$

$$\begin{aligned}
\mathbf{A}^{2k + 3}\mathbf{B} + {\mathbf{B}\mathbf{A}}^{2k + 3} & = \mathbf{A}^{2k + 1}\mathbf{A}^{2}\mathbf{B} + {\mathbf{B}\mathbf{A}}^{2k + 1}\mathbf{A}^{2} = \mathbf{A}^{2k + 1}\mathbf{A}^{2}\mathbf{B} + (\mathbf{A}^{2k} - \mathbf{A}^{2k + 1}\mathbf{B})\mathbf{A}^{2} \\
 & = \mathbf{A}^{2(k + 1)} + \mathbf{A}^{2k + 1}(\mathbf{A}^{2}\mathbf{B} - {\mathbf{B}\mathbf{A}}^{2}) = \mathbf{A}^{2(k + 1)}.
\end{aligned}$$

十、(10 分) 证 对任意实数 $k_{1},k_{2},\cdots,k_{m}$ ，有

$$\begin{matrix}
\langle k_{1}\alpha_{1} + k_{2}\alpha_{2} + \ldots + k_{m}\alpha_{m},k_{1}\alpha_{1} + k_{2}\alpha_{2} + \ldots + k_{m}\alpha_{m}\rangle \\
 = \sum_{i = 1}^{m}{\sum_{j = 1}^{m}k_{i}}k_{j}\langle\alpha_{i},\alpha_{j}\rangle = \sum_{i = 1}^{m}{\sum_{j = 1}^{m}k_{i}}k_{j}\langle\beta_{i},\beta_{j}\rangle \\
 = \langle k_{1}\beta_{1} + k_{2}\beta_{2} + \ldots + k_{m}\beta_{m},k_{1}\beta_{1} + k_{2}\beta_{2} + \ldots + k_{m}\beta_{m}\rangle,
\end{matrix}$$

因此， $k_{1}\alpha_{1} + k_{2}\alpha_{2} + \cdots + k_{m}\alpha_{m} = 0$ 当且仅当 $k_{1}\beta_{1} + k_{2}\beta_{2} + \cdots + k_{m}\beta_{m} = 0$ ，从而 $\alpha_{1},\alpha_{2},\cdots,\alpha_{m}$ 与 $\beta_{1},\beta_{2},\cdots,\beta_{m}$ 有完全相同的线性关系，两个向量组有相同的秩，于是子空间 $V_{1}$ 与 $V_{2}$ 有相同的维数，故 $V_{1}$ 与 $V_{2}$ 同构.

## 数学类模拟试题3

一、(10分) 设 $f(x)$ 定义在有限区间 $\lbrack a,b\rbrack$ 上，且 $f(x)$ 在区间 $\lbrack a,b\rbrack$ 的每一点处都有极限，证明：对任意的 $\varepsilon > 0$ ，区间 $\lbrack a,b\rbrack$ 中使得函数值与极限值的绝对值之差大于 $\varepsilon$ 的点只有有限多个。

二、(10 分) 求 $\sum_{k = 1}^{n}( - 1)^{k - 1}\frac{1}{C_{n}^{k}}$ 的值.

三、(10 分) 若

$$\mid ax^{2} + bx + c \mid \leq \mid \alpha x^{2} + \beta x + \gamma \mid$$

恒成立，其中 $a,\alpha$ 皆非零. 证明：

$$\mid b^{2} - 4ac \mid \leq \mid \beta^{2} - 4\alpha\gamma \mid .$$

四、(10 分) 求积分 $\int_{0}^{1}\frac{\arctan x}{x\sqrt{1 - x^{2}}}dx.$

五、（10分）设数列 $\{ a_{n}\}$ 由递推关系

$$a_{n} - \frac{a_{n - 1}}{3!} + \frac{a_{n - 2}}{5!} - \ldots + ( - 1)^{n - 1}\frac{a_{1}}{(2n - 1)!}$$

$$+ ( - 1)^{n}\frac{n}{(2n + 1)!} = 0,\quad n = 1,2,\ldots$$

所确定，证明：数列 $\{ a_{n}\}$ 亦满足递推关系

$$a_{1} = \frac{1}{6},\quad a_{1}a_{n - 1} + a_{2}a_{n - 2} + \ldots + a_{n - 1}a_{1} = \left( n + \frac{1}{2} \right)a_{n},\quad n = 2,3,\ldots.$$

六、(10 分) 设函数 $u(x,y,z)$ 在闭区域 $x^{2} + y^{2} + z^{2} \leq 1$ 上连续，在开区域 $x^{2} + y^{2} + z^{2} < 1$ 中可微，且满足拉普拉斯方程

$$\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} + \frac{\partial^{2}u}{\partial z^{2}} = 0,\quad x^{2} + y^{2} + z^{2} < 1.$$

若 $(x_{0},y_{0},z_{0})$ 为开区域 $x^{2} + y^{2} + z^{2} < 1$ 中的一点，则

$$u(x_{0},y_{0},z_{0}) = \frac{1}{4\pi r^{2}}\iint_{\Gamma_{r}}^{}u(x,y,z)dS,$$

其中， $\Gamma_{r}$ 为开区域 $x^{2} + y^{2} + z^{2} < 1$ 中以 $(x_{0},y_{0},z_{0})$ 为中心、 $r$ 为半径的球面.

七、(10 分) 求方程 $\frac{(x^{2} - x + 1)^{3}}{x^{2}(x - 1)^{2}} = \frac{(a^{2} - a + 1)^{3}}{a^{2}(a - 1)^{2}}$ 的全部根.

八、(10分) 设 A 为 n 阶反对称矩阵, 证明: $\mathbf{B} = (\mathbf{E} - \mathbf{A}) \cdot (\mathbf{E} + \mathbf{A})$ 为

正交矩阵.

九、(10分)设 $\mathbf{A}$ 为 $n$ 阶实对称矩阵， $\mathbf{r}(\mathbf{A}) = r,\mathbf{A}^{4} = \mathbf{A}$ . 求 $|\mathbf{E} + \mathbf{A} + \mathbf{A}^{2} + \ldots + \mathbf{A}^{s}|$ .

十、(10 分) 设 $T,S$ 是线性空间 $V$ 的两个线性变换，且 $T^{2} = T,S^{2} = S$ . 证明：当且仅当 $TS = ST = 0$ 时， $(T + S)^{2} = T + S$ .

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId79.jpg){width="6.0in" height="5.991341863517061in"}

## 数学类模拟试题 3 参考解答

一、(10 分) 证 用反证法, 若不然, 则 $\exists\varepsilon_{0} > 0$ 及点列 $x_{n} \in \lbrack a,b\rbrack$ , 使得

$$\left| \lim_{x \rightarrow x_{n}}f(x) - f(x_{n}) \right| \geq \varepsilon_{0}$$

成立. 由于 $\{ x_{n}\}$ 为有界数列, 故 $\{ x_{n}\}$ 有收敛子列, 设为 $x_{n_{k}} \rightarrow x_{0}$ . 对每个 $x_{n_{k}}$ , 取 $x_{n_{k}}' \in \lbrack a,b\rbrack$ , 使得

$$\mid x_{n_{k}}' - x_{n_{k}} \mid < \frac{1}{k}, \mid f(x_{n_{k}}') - \lim_{x \rightarrow x_{n_{k}}}f(x) \mid < \frac{\varepsilon_{0}}{2},$$

注意到 $f(x)$ 在每个 $x_{n_{k}}$ 的极限存在，所以这样的 $x_{n_{k}}'$ 一定存在，并且有 $x_{n_{k}}' \rightarrow x_{0},(k \rightarrow \infty)$ ，于是有

$$\lim_{k \rightarrow \infty}f(x_{n_{k}}) = \lim_{k \rightarrow \infty}f(x_{n_{k}}') = \lim_{x \rightarrow x_{0}}f(x).$$

但另一方面，有

$$\mid f(x_{n_{k}}) - f(x_{n_{k}}') \mid \geq \mid \lim_{x \rightarrow x_{n_{k}}}f(x) - f(x_{n_{k}}) \mid - \mid f(x_{n_{k}}') - \lim_{x \rightarrow x_{n_{k}}}f(x) \mid > \frac{\varepsilon_{0}}{2},$$

矛盾. 问题得证.

二、(10 分) 解 由

$$(k + 1)!(n - k)! + (k)!(n - k + 1)! = k!(n - k)!(n + 2)$$

知

$$\frac{1}{C_{n + 1}^{k + 1}} + \frac{1}{C_{n + 1}^{k}} = \frac{1}{C_{n}^{k}} \cdot \frac{n + 2}{n + 1},$$

因而

$$\begin{aligned}
\frac{n + 2}{n + 1}\sum_{k = 1}^{n}( - 1)^{k - 1}\frac{1}{C_{n}^{k}} & = \sum_{k = 2}^{n + 1}( - 1)^{k}\frac{1}{C_{n + 1}^{k}} - \sum_{k = 1}^{n}( - 1)^{k}\frac{1}{C_{n + 1}^{k}} \\
 & = \frac{1}{n + 1} + ( - 1)^{n - 1},
\end{aligned}$$

故

$$\sum_{k = 1}^{n}( - 1)^{k - 1}\frac{1}{C_{n}^{k}} = \frac{(n + 1)( - 1)^{n - 1} + 1}{n + 2}.$$

三、（10分）证 由于

$$\mid ax^{2} + bx + c \mid \leq \mid \alpha x^{2} + \beta x + \gamma \mid$$

等价于

$$(ax^{2} + bx + c - \alpha x^{2} - \beta x - \gamma)(ax^{2} + bx + c + \alpha x^{2} + \beta x + \gamma) \leq 0,$$

因为一个多项式若有单根(或者奇次重根)的话, 这个多项式之值不可能恒正或恒负. 因而, 若上式左边的两个二次多项式因子中有某一个有相异实根, 那么只能有

$$\frac{a - \alpha}{a + \alpha}:\frac{b - \beta}{b + \beta}:\frac{c - \gamma}{c + \gamma} = \lambda,$$

因而