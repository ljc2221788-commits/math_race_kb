# 卡片: puheping_vol1_ch004_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p7
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\int_{0}^{\sqrt{2\pi}}\sin x^{2}dx = \frac{1}{2}\int_{0}^{2\pi}\frac{\sin t}{\sqrt{t}}dt = \frac{1}{2}\left\lbrack \int_{0}^{\pi}\frac{\sin t}{\sqrt{t}}dt + \int_{\pi}^{2\pi}\frac{\sin t}{\sqrt{t}}dt \right\rbrack$
- $\int_{\pi}^{2\pi}\frac{\sin t}{\sqrt{t}}dt = \int_{0}^{\pi}\frac{\sin(u + \pi)}{\sqrt{u + \pi}}du = - \int_{0}^{\pi}\frac{\sin u}{\sqrt{u + \pi}}du$
- $\int_{0}^{\sqrt{2\pi}}\sin x^{2}dx = \frac{1}{2}\int_{0}^{\pi}\left( \frac{\sin t}{\sqrt{t}} - \frac{\sin t}{\sqrt{t + \pi}} \right)dt > 0.$
- $\frac{1}{2}\int_{0}^{1}t^{n}dt < \int_{0}^{1}\frac{t^{n}}{1 + t^{2}}dt < \frac{1}{2}\int_{0}^{1}t^{n - 1}dt$
- $\frac{1}{2(n + 1)} < I_{n} < \frac{1}{2n} < \frac{1}{2(n - 1)}.$
- $\int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{1}{f(x)}dx \geq \left( \int_{0}^{1}\sqrt{f(x)}\sqrt{\frac{1}{f(x)}}dx \right)^{2} = 1.$
- $f(x) + \frac{3}{f(x)} \leq 4,\text{从而}\int_{0}^{1}\left( f(x) + \frac{3}{f(x)} \right)dx \leq 4.$
- $$
\begin{matrix}
\int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{3}{f(x)}dx \leq \frac{\left( \int_{0}^{1}f(x)dx + \int_{0}^{1}\frac{3}{f(x)}dx \right)^{2}}{4} \leq 4. \\
1 \leq \int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{1}{f(x)}dx \leq \frac{4}{3}.
\end{matrix}
$$
- $1 \leq \left( \int_{0}^{1}\frac{dx}{f(x)} \right)\left( \int_{0}^{1}f(x)dx \right) \leq \frac{(m + M)^{2}}{4mM}.$
- $\left( \int_{a}^{b}f(x)g(x)dx \right)^{2} \leq \int_{a}^{b}f^{2}(x)dx \cdot \int_{a}^{b}g^{2}(x)dx$
- $$
\begin{aligned}
 & 1 = \int_{0}^{1}f(x)dx = \int_{0}^{1}f(x)\frac{\sqrt{1 + x^{2}}}{\sqrt{1 + x^{2}}}dx \\
 & \leq \left( \int_{0}^{1}(1 + x^{2})f^{2}(x)dx \right)^{1/2}\left( \int_{0}^{1}\frac{1}{1 + x^{2}}dx \right)^{1/2}(\text{柯西不等式}) \\
 & = \left( \int_{0}^{1}(1 + x^{2})f^{2}(x)dx \right)^{1/2}\left( \frac{\pi}{4} \right)^{1/2}
\end{aligned}
$$
- $\int_{0}^{1}\left( 1 + x^{2} \right)f^{2}(x)dx \geq \frac{4}{\pi}.$
- $\left| \int_{0}^{2\pi}f(x)\sin nxdx \right| \leq \frac{2\lbrack f(2\pi) - f(0)\rbrack}{n}.$
- $\left| \int_{0}^{2\pi}f(x)\sin nxdx \right| \leq \frac{f(2\pi) - f(0)}{n} + \frac{1}{n}\int_{0}^{2\pi}\left| f'(x)\cos x \right|dx$
- $\leq \frac{f(2\pi) - f(0)}{n} + \frac{1}{n}\int_{0}^{2\pi}f'(x)dx = \frac{2}{n}\lbrack f(2\pi) - f(0)\rbrack.$
- $\int_{0}^{1}|f(x)|dx \leq \max\left\{ \int_{0}^{1}|f'(x)|dx\left| \int_{0}^{1}f(x)dx \right| \right\}.$
- $\int_{0}^{1}|f(x)|dx = \left| \int_{0}^{1}f(x)dx \right|,$
- $\int_{0}^{1}|f(x)|dx = \int_{0}^{1}\left| \int_{c}^{x}f'(t)dt \right|dx \leq \int_{0}^{1}\left( \int_{c}^{x}|f'(t)|dt \right)dx \leq \int_{0}^{1}\left( \int_{0}^{1}|f'(t)|dt \right)dx = \int_{0}^{1}|f'(t)|dt,$
- $F(x) = \int_{a}^{x}tf(t)dt - \frac{a + x}{2}\int_{a}^{x}f(t)dt,\quad x \in \lbrack a,b\rbrack.$
- $$
\begin{aligned}
F'(x) & = xf(x) - \frac{1}{2}\int_{a}^{x}f(t)dt - \frac{a + x}{2}f(x) \\
 & = \frac{x - a}{2}f(x) - \frac{1}{2}\int_{a}^{x}f(t)dt = \frac{1}{2}\int_{a}^{x}\lbrack f(x) - f(t)\rbrack dt \geq 0
\end{aligned}
$$

## 二级结论与解题套路
- 评注 若积分不等式的一端为常数，可考虑用定积分的不等式性质（有限区间上被积函数大的积分值也大）作证明.
- 评注 （1）一般，若f( )x 在\[0,1\]上连续，且 $0 < m \leq f(x) \leq M$ ，则
- 评注 这不是通常意义下函数的最小（大）值问题，不能用求函数极值的方法来解决. 满足题设条件的函数有很多，只要能使 $\int_{0}^{1}(1 + x^{2})f^{2}(x)dx = \frac{4}{\pi}$ 的函数均可.
- 分析 移项，将参数b或a 作为自变量引入辅助函数，利用函数的单调性就可证明不等式；该题还可有很多不同的证明方法.
- 证明 方法1 作辅助函数，令
- 方法2 利用积分的不等式性质证明.
- 方法3 用积分中值定理证明.
- 由积分第一中值定理， $\exists\xi_{1} \in \left\lbrack 0,\frac{a + b}{2} \right\rbrack,\ \xi_{2} \in \left\lbrack \frac{a + b}{2},b \right\rbrack.$ , 使
- 方法4 作两次积分再化简.
- 评注 （1）若不等式的两边含有同一参数（或常数），将该参数（或常数）作为自变量引入辅助函数，再用微分学的方法寻求不等式的证明，会使问题更容易处理.
- （2）积分中值定理将函数与定积分联系起来，为我们用积分形式研究函数或用函数研究定积分提供了理论依据；积分中值定理常用来消除定积分号，使问题得到简化，方法3中将积分区间对分的目的是为了使函数 $x - \frac{a + b}{2}$ 在对应的积分区间内保持符号，使之满足积分第一中值定理的条件.
- 证明 方法1 设
- 方法2 作分部积分化简右端的积分式.
- 分析 将积分上限 1 换为参数引入辅助函数，将不等式转化为函数不等式，再用微分学的方法证明；还可以将积分转化为重积分来解决.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 40 设 $I_{n} = \int_{0}^{\frac{\pi}{4}}\tan^{n}xdx$ ，n为大于1的正整数， — 明： $\frac{1}{2(n + 1)} < I_{n} < \frac{1}{2(n - 1)}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 41 设 f( )x 在\[0, 1\]上连续，且 $1 \leq f(x) \leq 3$ ， — 明： $1 \leq \int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{1}{f(x)}dx \leq \frac{4}{3}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 42 设f( )x 是\[0,1\]上的连续函数，且满足 $\int_{0}^{1}f(x)dx = 1$ ，求一个这样的函数f( )x 使得积分$I = \int_{0}^{1}(1 + x^{2})f^{2}(x)dx$ 取得最小值 — $$\begin{aligned} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 43 若 $f'(x)$ 在\[0, 2π\]上连续，且 $f'(x) \geq 0,\forall n$ （正整数）有 — 明 $\int_{0}^{2\pi}{f(x)\sin nxdx} = - \frac{1}{n}\int_{0}^{2\pi}{f(x)d\cos nx} = - \frac{1}{n}(f(2\pi) - f(0)) + \frac{1}{n}\int_{0}^{2\pi}{f'(x)\cos [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 44 设f( )x 在\[0,1\]上有连续导数，则 — 明当f( )x 在\[0,1\]内变号时，有 $\int_{0}^{1}|f(x)|dx \leq \int_{0}^{1}|f'(x)|dx$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 45 设 f( )x 在 $\lbrack a,b\rbrack$ 上连续且单调增加， — 明： $\int_{a}^{b}xf(x)dx \geq \frac{a + b}{2}\int_{a}^{b}f(x)dx$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 46 设f(x)，g(x)在\[0, 1\]上的导数连续，且 $f(0) = 0,f'(x) \geq 0,g'(x) \geq 0$ — 明：对任何 $a \in \lbrack 0,1\rbrack$ ，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 47 在 \[0,1\] 上，设 $f(x)$ 有满足 $0 < f'(x) \leq 1$ 的连续导数，而且假定 $f(0) = 0$ — 明：$\left( \int_{0}^{1}f(x)dx \right)^{2} \geq \int_{0}^{1}\left\lbrack f(x) \right\rbrack^{3}dx$ . 并给出一个出现等式的例子. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11669 | 切片: puheping_vol1_ch004_p7*