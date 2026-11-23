# 卡片: puheping_vol1_ch002_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第1章 函数、极限、连续
卷/分册: vol1 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & \mid x_{n + 1} - a \mid = \mid \cos x_{n} - \cos a \mid = \left| \sin\xi_{n} \cdot (x_{n} - a) \right|(\xi_{n}\text{介于}a\text{与}x_{n}\text{之间}) \\
 & \quad \leq \sin 1 \cdot \left| x_{n} - a \right|(\text{因为}\left| \xi_{n} \right| \leq 1) \\
 & \quad \leq (\sin 1)^{2} \mid x_{n - 1} - a \mid \leq \ldots \leq (\sin 1)^{n} \mid x_{1} - a \mid \rightarrow 0(n \rightarrow \infty).
\end{aligned}
$$
- $= \lim_{n \rightarrow \infty}e^{n\ln\frac{f(a + \frac{1}{n})}{f(a)}}, = e^{\lim_{n \rightarrow \infty}\lbrack\ln f(a + \frac{1}{n}) - \ln f(a)\rbrack/\frac{1}{n}} = e^{\lbrack\ln f(x)\rbrack'|_{x = a}} = e^{\frac{f'(a)}{f(a)}}.$
- $\lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x \cdot \sqrt{\cos 2x}} = \lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x} \cdot \frac{1 - \cos x}{1 - \cos x \cdot \sqrt{\cos 2x}}$
- $\lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x}\overset{\text{令}h = 1 - \cos x}{=}\lim_{h \rightarrow 0}\frac{f(h) - f(0)}{h} = f'(0).$
- $\lim_{x \rightarrow 0}\frac{1 - \cos x}{1 - \cos x \cdot \sqrt{\cos 2x}} = \lim_{x \rightarrow 0}\frac{\sin x}{\sin x \cdot \sqrt{\cos 2x} + \cos x \cdot \sin 2x/\sqrt{\cos 2x}} = \frac{1}{3}$
- $f\left( \frac{1}{n^{2}} \right) + f\left( \frac{2}{n^{2}} \right) + \ldots + f\left( \frac{n}{n^{2}} \right) = \frac{1}{n^{2}} + \frac{2}{n^{2}} + \ldots + \frac{n}{n^{2}} + n \cdot o\left( \frac{1}{n} \right) = \frac{n(n + 1)}{2n^{2}} + o(1) \rightarrow \frac{1}{2}$
- $\arctan\frac{a}{n} - \arctan\frac{a}{n + 1} = \frac{a}{1 + a^{2}\xi^{2}}\left( \frac{1}{n} - \frac{1}{n + 1} \right) = \frac{a}{1 + a^{2}\xi^{2}} \cdot \frac{1}{n(n + 1)}\quad\left( \frac{1}{n + 1} < \xi < \frac{1}{n} \right).$
- $\text{原式} = \lim_{\xi \rightarrow 0}\frac{a}{1 + a^{2}\xi^{2}} \cdot \lim_{n \rightarrow \infty}\frac{n^{2}}{n(n + 1)} = a$
- $f(x) - f(x - 1) = f'(\xi)$
- $\lim_{n \rightarrow \infty}\int_{n}^{n + 1}x^{2}e^{- x^{2}}dx = \lim_{n \rightarrow \infty}\xi^{2}e^{- \xi^{2}} = \lim_{\xi \rightarrow \infty}\xi^{2}e^{- \xi^{2}} = 0\quad(n \leq \xi \leq n + 1)$
- $\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = \int_{0}^{\frac{\pi}{2} - \varepsilon}\sin^{n}xdx + \int_{\frac{\pi}{2} - \varepsilon}^{\frac{\pi}{2}}\sin^{n}xdx$
- $\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2} - \varepsilon}\sin^{n}xdx = \lim_{n \rightarrow \infty}\left( \frac{\pi}{2} - \varepsilon \right)\sin^{n}\xi = 0$
- $\left| \int_{\frac{\pi}{2} - \varepsilon}^{\frac{\pi}{2}}\sin^{n}xdx \right| < \int_{\frac{\pi}{2} - \varepsilon}^{\frac{\pi}{2}}1dx = \varepsilon,$
- $\left| \int_{0}^{\frac{\pi}{2}}\sin^{n}xdx \right| < 2\varepsilon$
- $\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = 0.$
- $$
\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = \left\{ \begin{matrix}
\frac{(n - 1)!!}{n!!}, & n\text{为奇数} \\
\frac{(n - 1)!!}{n!!}\frac{\pi}{2}, & n\text{为偶数}
\end{matrix} \right.\
$$
- $\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = \frac{\pi}{2}\lim_{n \rightarrow \infty}\sin^{n}\xi = 0,\left( 0 < \xi < \frac{\pi}{2} \right).$
- $$
\begin{matrix}
\lim_{x \rightarrow 0}\left( \frac{1}{x^{2}} - \cot^{2}x \right) = \lim_{x \rightarrow 0}\left( \frac{1}{x^{2}} - \frac{\cos^{2}x}{\sin^{2}x} \right) = \lim_{x \rightarrow 0}\left( \frac{\sin^{2}x - x^{2}\cos^{2}x}{x^{2}\sin^{2}x} \right) \\
 = \lim_{x \rightarrow 0}\left( \frac{1 - (x^{2} + 1)\cos^{2}x}{x^{4}} \right) = \lim_{x \rightarrow 0}\left( \frac{- 2x\cos^{2}x + 2(x^{2} + 1)\cos x\sin x}{4x^{3}} \right) \\
 = \lim_{x \rightarrow 0}\frac{( - x\cos x + \sin x)\cos x}{2x^{3}} + \lim_{x \rightarrow 0}\frac{2x^{2}\cos x\sin x}{4x^{3}} \\
 = \lim_{x \rightarrow 0}\frac{- x\cos x + \sin x}{2x^{3}} + \lim_{x \rightarrow 0}\frac{2x^{2}\sin x}{4x^{3}}(\cos x \rightarrow 1) \\
 = \lim_{x \rightarrow 0}\frac{x\sin x}{6x^{2}} + \frac{1}{2} = \frac{1}{6} + \frac{1}{2} = \frac{2}{3}.
\end{matrix}
$$
- $\lim_{x \rightarrow \infty}(\ln y) = \lim_{t \rightarrow 0}\frac{\ln(\sin 2t^{2} + \cos t)}{\sin^{2}t} = \lim_{t \rightarrow 0}\frac{\ln(\sin 2t^{2} + \cos t)}{t^{2}} = \lim_{t \rightarrow 0}\frac{4t\cos 2t^{2} - \sin t}{2t(\sin 2t^{2} + \cos t)}$
- $$
\begin{aligned}
 & = \lim_{t \rightarrow 0}\frac{4t\cos 2t^{2} - \sin t}{2t}(\text{因为}\sin 2t^{2} + \cos t \rightarrow 1) \\
 & = \lim_{t \rightarrow 0}\left( 2\cos 2t^{2} - \frac{\sin t}{2t} \right) = \frac{3}{2}
\end{aligned}
$$

## 二级结论与解题套路
- 评注 在用夹逼原理证明由递推公式给出的数列的极限时，拉格朗日中值公式常常是有效的工具.
- 评注 当极限式可变形为某函数在其可微点的增量与自变量的增量的比值时，则极限可用函数的导数来计算.
- 评注 利用导数的定义易知：若f( )x 在 $x = a$ 可导，且 $f(a) = 0$ ，则对任意 $\alpha(t)a(tt_{0})$ 都有 $\lim_{t \rightarrow t_{0}}\frac{f(\alpha(t))}{\alpha(t)} = f'(a)$ ；特别，若 $a = 0,$ , 且有 $\alpha(t) \sim \beta(t)(tt_{0})$ ，则等价无穷小替换 $f(\alpha(t))
- 评注 上面计算中用到了无穷小运算 $o\left( \frac{1}{n^{2}} \right) + o\left( \frac{2}{n^{2}} \right) + \cdots + o\left( \frac{n}{n^{2}} \right) = n \cdot o\left( \frac{1}{n} \right)$ ，其原因是$o\left( \frac{i}{n^{2}} \right)(i = 1,\cdots,n)$
- （1）拉格朗日中值定理
- （2）积分中值定理
- 分析 极限中的因式 $\left( \arcsin\frac{a}{n} - \arcsin\frac{a}{n + 1} \right)$ 是函数 arctan ax在区间 $\left\lbrack \frac{1}{n + 1},\frac{1}{n} \right\rbrack$ 上的增量，可考虑用拉格朗日中值定理.
- 评注 当极限式中含有某一函数的增量时，可考虑用微分中值定理.
- 分析 右边极限式中是f( )x 在区间 $\lbrack x - 1,x\rbrack$ 上的增量，且函数可导，可考虑用拉格朗日定理.
- 又 在f x( ) $( - \infty, + \infty)$ 内可导，由拉格朗日中值定理， $\exists\xi \in (x - 1,x)$ , 使得
- 分析 因积分不易求出，所以用积分中值定理去掉积分符号再求极限
- 解 由积分中值定理得
- 评注 若数列由定积分形式给出，而定积分又难以计算时，常用两种方法处理：一是利用积分中值定理去掉积分符号，再求极限；另一种是适当地放大与缩小被积函数，使得放大与缩小后的积分容易计算，再用夹逼原理求极限.
- 分析 因为在积分区间中有 $0 \leq \sin x \leq 1$ ，所以直接用积分中值定理无法确定极限值. 可将积分区间分成两个子区间 $\left\lbrack 0,\frac{\pi}{2} - \varepsilon \right\rbrack,\left\lbrack \frac{\pi}{2} - \varepsilon,\frac{\pi}{2} \right\rbrack$ ，在前一个区间里被积函数的极限是0，而后一

## 典型例题一句话思路索引 (书名 | 章节)
- 例 26 设函数f (x)在 $x = a$ 处可导， $f(a) \neq 0 — 因为 f ( ) x 在 $x = a$ 处可导 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 27 若 $f(0) = 0;$ , 且 $f'(0)$ 存在, 求极限： $\lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x \cdot \sqrt{\cos 2x}}$ — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 28 已知 $f(0) = 0,f'(0) = 1;$ ，求 $\lim_{n \rightarrow \infty}\left\lbrack f\left( \frac{1}{n^{2}} \right) + f\left( \frac{2}{n^{2}} \right) + \cdots + f\left( \frac{n}{n^{2}} \right) \right\rbrack$ — 由于 $f'(0) = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x}$ ，则 $f(x) = f(0) + f'(0)x + o(x)$ ，从而 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 29 求 $\lim_{n\infty}n^{2}(\arctan\frac{a}{n} - \arctan\frac{a}{n + 1})(a \neq 0)$ — 对 $f(x) = \arctan ax\mathcal{\ Z}\left\lbrack \frac{1}{n + 1},\frac{1}{n} \right\rbrack$ 上用拉格朗日公式，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 30 ( )f x已知 在 $( - \infty, + \infty)$ 内可导，且 $\lim_{x \rightarr — 由条件易知 $\downarrow c \neq 0$ ，而 $\lim_{x \rightarrow \infty}\left( \frac{x + c}{x - c} \right)^{x} = \lim_{x \rightarrow \infty}\frac{\left( 1 + \frac{ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 31 计算 $\lim_{n \rightarrow \infty}\int_{n}^{n + 1}x^{2}e^{- x^{2}}dx$ — 由积分中值定理得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 32 求 $\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx$ — 方法1 对 $\forall\varepsilon > 0$ ，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例46 ），所以 $\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = 0$ — 决 $\frac{0}{0}$ 与 $\frac{\infty}{\infty}$ 型的极限问题，即有$lim\frac{f(x)}{g(x)} = lim\frac{f'(x)}{g'(x)}$ . 其他类型的不定式则是通过初等运算转化为这两种形式来解决的，即有$0 \cdot \infty,\i [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 33 求 $\lim_{x \rightarrow 0}\left( \frac{1}{x^{2}} - \cot^{2}x \right)$ — $$\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 34 计算 $\lim_{x \rightarrow \infty}\left( \sin\frac{2}{x^{2}} + \cos\frac{1}{x} \right)^{\frac{1}{\sin^{2}\left( \frac{1}{x} \right)}}$ — 记 $y = \left( \sin\frac{2}{x^{2}} + \cos\frac{1}{x} \right)^{\frac{1}{\sin^{2}\left( \frac{1}{x} \right)}},\ t = \frac{1}{x}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例 35 计算 $\lim_{n \rightarrow \infty}\left\lbrack \left( n^{3} - n^{2} + \frac{n}{2} \right)\mathbf{e}^{\frac{1}{n}} - \sqrt{1 + n^{6}} \right\rbrack — 考虑函数极限 $\lim_{x + \infty}\lbrack\left( x^{3} - x^{2} + \frac{x}{2} \right)e^{\frac{1}{x}} - \sqrt{1 + x^{6}}\rbrack.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]
- 例40 评注） — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第1章 函数、极限、连续]

---
*字符数: 11769 | 切片: puheping_vol1_ch002_p4*