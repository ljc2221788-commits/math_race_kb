# 卡片: puheping_vol1_ch004_p8
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p8
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId69.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId72.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & \int_{0}^{1}(f(x))^{3}dx \leq \int_{0}^{1}f(x)dx\int_{0}^{x}2f(y)dy = \int_{0}^{1}f(x)dx\int_{0}^{1}f(y)dy(\text{二重积分的对称性}) \\
 & \quad\quad = \left( \int_{0}^{1}f(x)dx \right)^{2}.
\end{aligned}
$$
- $f'(\alpha) = \frac{f(x_{0})}{x_{0}},\quad f'(\beta) = - \frac{f(x_{0})}{1 - x_{0}},(0 < \alpha < x_{0} < \beta < 1)$
- $\int_{0}^{1}\left| f^{''}(x) \right|dx \geq \int_{\alpha}^{\beta}\left| f^{''}(x) \right|dx \geq \left| \int_{\alpha}^{\beta}\left| f^{''}(x) \right|dx \right| = \left| f'(\beta) - f'(\alpha) \right| = \frac{f\left( x_{0} \right)}{x_{0}\left( 1 - x_{0} \right)} \geq 4f\left( x_{0} \right)$
- $\left| \int_{a}^{b}f(x)dx \right| \leq \frac{(b - a)^{3}}{12}\max_{a \leq x \leq b}|f^{''}(x)|.$
- $f(t) = f(x) + f'(x)(t - x) + \frac{f^{''}(\xi)}{2!}(t - x)^{2},\quad(t,x \in \lbrack a,b\rbrack)$
- $0 = f(a) = f(x) + f'(x)(a - x) + \frac{f^{''}(\xi)}{2!}(a - x)^{2}$
- $f(x) = f'(x)(x - a) - \frac{f^{''}(\xi)}{2!}(a - x)^{2}$
- $$
\begin{aligned}
\int_{a}^{b}f(x)dx & = \int_{a}^{b}f'(x)(x - a)dx - \int_{a}^{b}\frac{f^{''}(\xi)}{2!}(x - a)^{2}dx \\
 & = f(x)(x - a)|_{a}^{b} - \int_{a}^{b}f(x)dx - \frac{1}{2}\int_{a}^{b}f^{''}(\xi)(x - a)^{2}dx \\
 & \int_{a}^{b}f(x)dx = - \frac{1}{4}\int_{a}^{b}f^{''}(\xi)(x - a)^{2}dx
\end{aligned}
$$
- $$
\begin{matrix}
\frac{1}{2}\int_{a}^{b}f^{''}(x)(x - a)(x - b)dx = \frac{1}{2}\int_{a}^{b}(x - a)(x - b)df'(x) \\
 = \frac{1}{2}(x - a)(x - b)f'(x)|_{a}^{b} - \frac{1}{2}\int_{a}^{b}f'(x)(2x - a - b)dx \\
 = - \frac{1}{2}\int_{a}^{b}(2x - a - b)df(x) = - \frac{1}{2}f(x)(2x - a - b)|_{a}^{b} + \frac{1}{2}\int_{a}^{b}f(x)2dx \\
 = \int_{a}^{b}f(x)dx
\end{matrix}
$$
- $\left| \int_{a}^{b}f(x)dx \right| = \left| \frac{1}{2}\int_{a}^{b}f^{''}(x)(x - a)(x - b)dx \right| \leq \frac{1}{2}\int_{a}^{b}\left| f^{''}(x)(x - a)(x - b) \right|dx$
- $\leq \frac{1}{2}\max_{a \leq x \leq b}|f^{''}(x)|\int_{a}^{b}(x - a)(b - x)dx = \frac{(b - a)^{3}}{12}\max_{a \leq x \leq b}|f^{''}(x)|$
- $\int_{a}^{b}\lbrack\ln f(x) - \ln T\rbrack dx \leq \int_{a}^{b}\left\lbrack \frac{f(x)}{T} - 1 \right\rbrack dx = \frac{1}{T}\int_{a}^{b}f(x)dx - (b - a) = 0.$
- $\ln\left\lbrack \frac{1}{n}\sum_{k = 1}^{n}f_{k} \right\rbrack \geq \frac{1}{n}\sum_{k = 1}^{n}\ln(f_{k}),$
- $\lim_{n \rightarrow \infty}\ln\left\lbrack \frac{1}{n}\sum_{k = 1}^{n}f_{k} \right\rbrack \geq \lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}\ln\left( f_{k} \right)$
- $\ln\left( \frac{1}{b - a}\int_{a}^{b}f(x)dx \right) \geq \frac{1}{b - a}\int_{a}^{b}\ln f(x)dx.$
- $g\left( \frac{1}{b - a}\int_{a}^{b}f(x)dx \right) \geq \frac{1}{b - a}\int_{a}^{b}g(f(x))dx.$
- $ab = \int_{0}^{a}f(x)dx + \int_{0}^{a}\lbrack b - f(x)\rbrack dx,$
- $\int_{0}^{a}\lbrack b - f(x)\rbrack dx = \lim_{n \rightarrow \infty}\frac{a}{n}\sum_{k = 1}^{n - 1}\left( b - f\left( \frac{(k + 1)a}{n} \right) \right).$
- $\int_{0}^{a}\lbrack b - f(x)\rbrack dx = \lim_{n \rightarrow \infty}\sum_{k = 0}^{n - 1}\left( b - f\left( \frac{(k + 1)a}{n} \right) \right) \cdot \left( g \circ f\left( \frac{(k + 1)a}{n} \right) - g \circ f\left( \frac{ka}{n} \right) \right).$
- $\int_{0}^{a}\lbrack b - f(x)\rbrack dx = \lim_{n \rightarrow \infty}\sum_{k = 0}^{n - 1}g \circ f\left( \frac{ka}{n} \right)\left( f\left( \frac{(k + 1)a}{n} \right) - f\left( \frac{ka}{n} \right) \right) + ab - af(a).$

## 二级结论与解题套路
- 评注 二重积分的对称性见5.1节例4评注（2）.
- 在区 $\mathsf{\Gamma}\lbrack\exists\rbrack(0,x_{0}){\mathit{Ξ}}(x_{0},1)$ 上分别用拉格朗日定理，有
- 评注 由拉格朗日中值定理的几何意义（如图3.1所示）可知，证明中之所以选取函数的最大值点 $x_{0}$ ，是为了使 $\left| f'(\beta) - f'(\alpha) \right|$ 的值相对较大.
- 证明 方法 1
- 方法2 为了将 $f^{''}(x)$ 引入积分式中, 可考虑用分部积分
- 评注 当被积函数为抽象形式，且知道其（一、二阶）导数单侧或双侧有界时，可用微分中值定理或泰勒公式将函数展开，再对余项作估计得到不等式
- 证明 方法1 因为 $\ln f(x) - \ln T = \ln\left\lceil 1 + \left( \frac{f(x)}{T} - 1 \right) \right\rceil \leq \frac{f(x)}{T} - 1$
- 方法 2 令 $g(x) = \ln t$ ，因为 $g^{''}(x) = - \frac{1}{t^{2}} < 0$ ，所以 $g(x)$ 是上凸函数.
- 评注 （1）类似可证明：若 $g(x) \in C\lbrack a,b\rbrack$ ，且为上凸函数，f(x)在 $\lbrack a,b\rbrack.$ 上可积分，则有
- 评注 从几何上看， $\int_{0}^{a}f(x)dx + \int_{0}^{b}g(y)$ dy 是图中（如图 3.2所示）两曲边梯形的面积之和（阴影部分），该面积显然大于或等于边长分别为 $^{a,b}$ 的矩形的面积.
- 例53 设函数 $f(x)$ 在闭区间\[ , \]a b 上是非负的连续函数，且严格单调增加，由积分中值定理知，对任意的正整数 n，存在唯一的 $x_{n} \in (a,b)$ ，使 $\lbrack f(x_{n})\rbrack^{n} = \frac{1}{b - a}\int_{a}^{b}\lbrack f(x)\rbrack^{n}dx$ . 试求极限 $\lim_{x \rightarrow \infty}x_{n}$
- 分析 若设 $f(x) = x,\lbrack a,b\rbrack = \lbrack 0,1\rbrack$ ，不难计算出 $x_{n} = \frac{1}{\sqrt[n]{n + 1}}1(n\infty)$ ，因此可启发我们得出结论 $\lim_{n \rightarrow \infty}x_{n} = b$ . 这种以特殊例子猜测一般结论再进行严格证明的方法在不少讨论性题目中是有效的.
- 评注 （1）证明中对断言的论证是必要的. 因为 $\frac{f(x_{n})}{f\left( \frac{x_{n} + b}{2} \right)}$ 虽然小于1，但由于与n有关，所以当
- （2）参考本节例30读者可找到本例更简便的方法.

## 典型例题一句话思路索引 (书名 | 章节)
- 例4 评注（2） — $\int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx > 4$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 48 设 f(x)在\[0,1\]上具有二阶连续导数，且 $f(0) = f(1) = 0$ ，在 (0,1) 内 $f(x) \neq 0$ — $\int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx > 4$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 49 设 $f^{''}(x) \in C\lbrack a,b\rbrack$ ，且 $f(a) = f(b) = 0$ ，求证 — ![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId69.jpg){width="4.138888888888889in" height="2.5277777777777777in"} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 50 设 f( )x 在 $\lbrack a,b\rbrack$ 上连续，且 $f(x) > 0$ ，试证： $\ln\left\lbrack \frac{1}{b - a}\int_{a}^{b}f(x)dx \right\rbrack \geq \frac{1}{b - a}\int_{a}^{b}\ln f(x)dx$ — $\ln\left\lbrack \frac{1}{b - a}\int_{a}^{b}f(x)dx \right\rbrack \geq \frac{1}{b - a}\int_{a}^{b}\ln f(x)dx$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 51 设 f 是从 $\lbrack 0, + \infty)$ 到 $\lbrack 0, + \infty)$ 上的严格递增函数，且 $g = f^{- 1}$ ，试证： $\int_{0}^{a}f(x)dx +$ $\int_{0}^{b}g(x)dx \geq ab$ 对于所有正数a和b成 $\begin{matrix} — $\int_{0}^{a}f(x)dx +$ $\int_{0}^{b}g(x)dx \geq ab$ 对于所有正数a和b成 $\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例52 设C是在区间 $0 \leq x \leq 1$ 上的所有实值连续可微函数的集合，且 $f(0) = 0$ 和 $f(1) = 1$ — 我们证明 $u = 1/e$ . 因为 $f'(x) - f(x) = \lbrack f(x)e^{- x}$ \]′ $e^{x}$ ，对于 $x \geq 0$ 有 $e^{x} \geq 1$ ，所以 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例53 设函数 $f(x)$ 在闭区间\[ , \]a b 上是非负的连续函数，且严格单调增加，由积分中值定理知，对任意的正整数 n，存在唯一的 $x_{n} \in (a,b)$ ，使 $\lbrack f(x_{n})\rbrack^{n} = \frac{1}{b - a}\int_{a}^{b}\lbrack f(x)\rbrack^{n}dx$ — 明你的结论. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例30 读者可找到本例更简便的方法 — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例54 计算积分 $\int_{0}^{+ \infty}\frac{xe^{- x}}{(1 + e^{- x})^{2}}dx$ — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11702 | 切片: puheping_vol1_ch004_p8*