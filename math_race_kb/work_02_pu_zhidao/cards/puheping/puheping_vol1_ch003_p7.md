# 卡片: puheping_vol1_ch003_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 2 章 一元函数微分学
卷/分册: vol1 | 片段: _p7
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
g'(x) & = - \sqrt{2}\sin\sqrt{2}x \cdot \left( x^{2} + \sqrt{1 + x^{4}} \right) + \cos\sqrt{2}x \cdot \left( 2x + \frac{2x^{3}}{\sqrt{1 + x^{4}}} \right) \\
 & = ( - \sqrt{2}\sin\sqrt{2}x \cdot \sqrt{1 + x^{4}} + 2x\cos\sqrt{2}x) \cdot \frac{x^{2} + \sqrt{1 + x^{4}}}{\sqrt{1 + x^{4}}}
\end{aligned}
$$
- $\varphi'(x) = - 2\cos\sqrt{2}x \cdot (\sqrt{1 + x^{4}} - 1) - \sqrt{2}\sin\sqrt{2}x \cdot \frac{2x^{3}}{\sqrt{1 + x^{4}}} - 2\sqrt{2}x\sin\sqrt{2}x < 0.$
- $$
\begin{aligned}
\cos\sqrt{2}x & < - x^{2} + \sqrt{1 + x^{4}} \Leftrightarrow (\cos\sqrt{2}x + x^{2})^{2} < 1 + x^{4} \\
 & \Leftrightarrow \cos^{2}\sqrt{2}x + 2x^{2}\cos\sqrt{2}x < 1 \\
 & \Leftrightarrow 2x^{2}\cos\sqrt{2}x < \sin^{2}\sqrt{2}x \Leftrightarrow 2x^{2} < \tan\sqrt{2}x \cdot \sin\sqrt{2}x.
\end{aligned}
$$
- $h'(x) = \sec^{2}x\sin x + \tan x \cdot \cos x - 2x = \tan x\left( \frac{1}{\cos x} + \cos x \right) - 2x \geq 2(\tan x - x) > 0,$
- $\tan\sqrt{2}x \cdot \sin\sqrt{2}x > 2x^{2},x \in \left( 0,\frac{\sqrt{2}\pi}{4} \right)$
- $F^{(k)}(x) = f^{(k)}(x) - g^{(k)}(x),(k = 0,1,2,\ldots,n)$
- $F(x) = \frac{F^{(n)}(\xi)}{n!}(x - a)^{n}\quad(a < \xi < x)$
- $f^{(4)}(x) = \left\lbrack 24(\cos x)^{- 5} - 8(\cos x)^{- 3} - 16\cos x \right\rbrack\sin x,\quad g^{(4)}(x) = 0$
- $g(x)e^{- 3x} \geq g(0) = - 2 \Rightarrow f'(x) - 2f(x) \geq - 2e^{3x}.$
- $\lbrack f(x)e^{- 2x}\rbrack' \geq - 2e^{x},\text{即}\lbrack f(x)e^{- 2x} + 2e^{x}\rbrack' \geq 0,$
- $f(x)e^{- 2x} + 2e^{x} \geq f(0) + 2 = 3,\text{即}f(x) \geq 3e^{2x} - 2e^{3x}.$
- $f'(x) = ae^{x} - 1 - x = a\left( 1 + x + \frac{e^{\xi}}{2}x^{2} \right) - 1 - x(\xi\text{介于}0\text{与}x\text{之间})$
- $f'(x) = \frac{e^{x}(1 + x) - \left( 1 + x + \frac{x^{2}}{2} \right)e^{x}}{e^{2x}} = \frac{x^{2}}{2e^{x}} > 0.$
- $\lim_{x \rightarrow - \infty}f(x) = - \infty,\quad\lim_{x \rightarrow + \infty}f(x) = + \infty,$
- $f\left( x_{0} \right) = a^{\log_{a}\frac{b}{\ln a}} - b\log_{a}\frac{b}{\ln a} = \frac{b}{\ln a} - b\frac{\ln b - \ln\ln a}{\ln a} = \frac{b}{\ln a}\ln\frac{e\ln a}{b}$
- $\sin\frac{1}{x} = \frac{1}{x} - \frac{\sin\left( \frac{\theta}{x} \right)}{2x^{2}},$
- $x - \frac{1}{2}\sin\left( \frac{\theta}{x} \right) = 2x - 501,\text{即}x = 501 - \frac{1}{2}\sin\left( \frac{\theta}{x} \right)$
- $|x - 501| = \frac{1}{2}\left| \sin\left( \frac{\theta}{x} \right) \right| \leq \frac{1}{2}\frac{\theta}{x} < \frac{1}{1000} = 0.001$
- $\varphi'(x) = \ln^{2}(1 + x) + 2\ln(1 + x) - 2x,\quad\varphi^{''}(x) = \frac{2}{1 + x}\lbrack\ln(1 + x) - x\rbrack$
- $f'(x) = \frac{f^{(n)}(x_{0})}{(n - 1)!}(x - x_{0})^{n - 1} + o((x - x_{0})^{n - 1})$

## 二级结论与解题套路
- 方法3 将所证不等式变形
- 评注 用单调性用来证明不等式是很常用的方法，其步骤为：
- 涉及更高阶导数的情况有下面例题的结论：
- 分析 只需证 $\sin^{3}x \cdot (\cos x)^{- 1} \geq x^{3}\left( 0 < x < \frac{\pi}{2} \right)$ . 容易看出，该题要用函数的单调性来证明是比较困难的，可考虑借用上例的结论.
- 由上例结论知 $f(x) > g(x)\left( 0 < x < \frac{\pi}{2} \right)$ ，即有 $\left( \frac{\sin x}{x} \right)^{3} \geq \cos x$
- 评注 事实上，函数 $g(x) = 3e^{2x} - 2e^{3x}$ 是二阶线性齐次微分方程 $y^{''} - 5y' + 6y = 0$ 满足初值条件$y(0) = 1,y'(0) = 0$ 的解. 读者可由此得到更一般的结论.
- 分析 利用连续函数的介值定理证明方程有根，由单调性或反证法证明根唯一.
- 解 方法1 设 $f(x) = ae^{x} - 1 - x - \frac{x^{2}}{2}$ ，显然 $f(x) \in C( - \infty, + \infty)$
- 方法2 设 $f(x) = \frac{1 + x + \frac{x^{2}}{2}}{e^{x}} - a$ （好处：避开a对 $e^{x}$ 的影响！）
- 评注 当方程中有字母参数不便讨论时，最好作恒等变形将字母参数分离出来.
- 分析 即求函数 $f(x) = a^{x} - bx$ 的零点个数. 用连续函数的介值定理，需对 f x( ) 的极值及$\lim_{x \rightarrow - \infty}f(x),\lim_{x \rightarrow + \infty}f(x)$ 的符号作讨论.
- 由介值定理知，方程f x( ) 0= 在 $( - \infty, + \infty)$ 内有且仅有一个根.
- 评注 确定连续函数的零点（方程的根）的个数方法如下：
- （2）计算各单调区间端点的函数值（极值），若为开区间，则需计算端点的极限值，并由连续 $z = 3$ 数的介值定理判断在各单调区间内函数是否有零点.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 26 设 f( )x 与 $g(x)$ 在 $\lbrack a, + \infty)$ 上 n 阶可导，且 $f^{(k)}(a) = g^{(k)}(a)(k = 0,1,2,\cdots,n - 1)$ $f^{(n)}(x) > g^{(n)}(x)(x > a)$ — $x > a$ 时， $F(x) > 0$ . 题设条件涉及函数的高阶导数，考虑用泰勒公式. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例27  — 明不等式： $\left( \frac{\sin x}{x} \right)^{3} \geq \cos x,\ \left( 0 < |x| < \frac{\pi}{2} \right)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 28 设f( )x 是二次可微的函数，满足 $f(0) = 1,f'(0) = 0$ ，且任意的 $x \geq 0$ 有 $f^{''}(x) - 5f'(x) +$ $6f(x) \geq 0$ — 明：对每个 $x \geq 0$ ，都有 $f(x) \geq 3e^{2x} - 2e^{3x}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例29 若a是一个正常数， — 明方程 $a\mathbf{e}^{x} = 1 + x + \frac{x^{2}}{2}$ 恰有一个实根. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例30 讨论方程 $a^{x} = bx(a > 1)$ 实根的个数 — 令 $f(x) = a^{x} - bx$ ，则 $f'(x) = a^{x}\ln a - b$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例31 求方程 $x^{2}\sin\frac{1}{x} = 2x - 501$ 的近似 — ，精确到0.001. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例32 设函数f( )x 满足方程 $\frac{1}{x}f'(x) + 3x\lbrack f'(x)\rbrack^{2} = \left( 1 + \frac{1}{x} \right)\ln^{2}(1 + x) - x$ ，若 $x_{0} > 0$ 是f( )x 的一个驻点，能否确定 $x_{0}$ 是f( )x 的极值点？若是，说明是极大值点还是极小值点 — 由所给方程和 $f'(x_{0}) = 0$ 知 $f^{''}(x_{0}) = (1 + x_{0})\ln^{2}(1 + x_{0}) - x_{0}^{2}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例33 求函数 $f(x) = |x|e^{- |x - 1|}$ 的极值 — $f(x) = |x|e^{- |x - 1|} = \left\{ \begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 34 设 $y = f(x)$ 在点 $x_{0}$ 处 $n(n \geq 3)$ 阶可导，且 $f^{(k)}(x_{0}) = 0,(k = 1,2,\cdots,n - 1)$ — 明：若 $f^{(n)}$ $(x_{0}) \neq 0$ ，当 n 为奇数时， $x_{0}$ 不是函数 $f(x)$ 的极值点， $(x_{0},f(x_{0}))$ 是曲线 $y = f(x)$ 的拐点 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 35 设 f 是二次可微的实值函数，且满足 $f(x) + f^{''}(x) = - xg(x)f'(x)$ ，其中对所有实数$x,g(x) \geq 0$ — 明： $\left| f(x) \right|$ 有界. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例36 求所有实数α的集合，使得对于任意正数 $x,y$ ，有不等式 $x \leq \frac{\alpha - 1}{\alpha}y + \frac{1}{\alpha}\frac{x^{\alpha}}{y^{\alpha - 1}}$ 成立 — 记 $f(y) = \frac{\alpha - 1}{\alpha}y + \frac{1}{\alpha}.\frac{x^{\alpha}}{y^{\alpha - 1}},(y > 0)$ ，则 $f'(y) = \frac{\alpha - 1}{\alpha}\left\lbrack 1 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]

---
*字符数: 11761 | 切片: puheping_vol1_ch003_p7*