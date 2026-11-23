# 卡片: puheping_vol2_ch002_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId129.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
S = \sum_{n = 1}^{\infty}\frac{B(n)}{n(n + 1)} = \sum_{m = 0}^{\infty}\frac{B(2m + 1)}{(2m + 1)(2m + 2)} + \sum_{m = 1}^{\infty}\frac{B(2m)}{2m(2m + 1)} \\
 = \sum_{m = 0}^{\infty}\frac{1 + B(m)}{(2m + 1)(2m + 2)} + \sum_{m = 1}^{\infty}\frac{B(m)}{2m(2m + 1)} \\
 = \sum_{m = 0}^{\infty}\frac{1}{(2m + 1)(2m + 2)} + \sum_{m = 1}^{\infty}B(m)\left( \frac{1}{2m(2m + 1)} + \frac{1}{(2m + 1)(2m + 2)} \right) \\
 = \ln 2 + \frac{1}{2}\sum_{m = 1}^{\infty}\frac{B(m)}{m(m + 1)} = \ln 2 + \frac{1}{2}S
\end{matrix}
$$
- $\sum_{k = 1}^{n_{0}}\frac{1}{k} \leq \frac{A}{B} < \sum_{k = 1}^{n_{0} + 1}\frac{1}{k}.$
- $\frac{1}{n_{1} + 1} \leq \frac{C}{D} < \frac{1}{n_{1}}$
- $\frac{1}{n_{1} + 1} < \frac{C}{D} < \frac{1}{n_{1}}$
- $\frac{E}{F} = \frac{C(n_{1} + 1) - D}{D(n_{1} + 1)} < \frac{C}{D(n_{1} + 1)} < \frac{1}{n_{1}(n_{1} + 1)},$
- $\frac{1}{n_{2} + 1} \leq \frac{E}{F} < \frac{1}{n_{2}}$
- $\frac{A}{B} = \frac{1}{n_{2} + 1} + \frac{1}{n_{1} + 1} + \sum_{k = 1}^{n_{0}}\frac{1}{k}$
- $\frac{C}{D} > \frac{E}{F} > \ldots,\text{且}C > E > \ldots$
- $$
\begin{aligned}
2a\cos\theta S_{n} & = \sum_{k = 1}^{n}2a^{k + 1}\cos\theta\cos k\theta = \sum_{k = 1}^{n}a^{k + 1}\lbrack\cos(k + 1)\theta + \cos(k - 1)\theta\rbrack \\
 & = \lbrack a^{n + 1}\cos(n + 1)\theta + S_{n} - a\cos\theta\rbrack + \lbrack a^{2} + a^{2}S_{n} - a^{n + 2}\cos n\theta\rbrack \\
S_{n} & = \frac{a^{n + 2}\cos n\theta - a^{n + 1}\cos(n + 1)\theta + a\cos\theta - a^{2}}{1 - 2a\cos\theta + a^{2}} \rightarrow \frac{a\cos\theta - a^{2}}{1 - 2a\cos\theta + a^{2}}(n \rightarrow \infty)
\end{aligned}
$$
- $S + iT = \sum_{n = 1}^{\infty}a^{n}e^{in\theta} = \frac{ae^{i\theta}}{1 - ae^{i\theta}} = \frac{ae^{i\theta} - a^{2}}{1 - 2a\cos\theta + a^{2}}(i = \sqrt{- 1}).$
- $S = \frac{a\cos\theta - a^{2}}{1 - 2a\cos\theta + a^{2}}(|a| < 1)$
- $\lim_{n \rightarrow \infty}\frac{\left| u_{n + 1} \right|}{\left| u_{n} \right|} = \lim_{n \rightarrow \infty}\frac{(n + 1)^{n + 2}}{(n + 2)!} \cdot \frac{(n + 1)!}{n^{n + 1}} = \lim_{n \rightarrow \infty}\left( 1 + \frac{1}{n} \right)^{n}\frac{(n + 1)^{2}}{n(n + 2)} = e > 1$
- $$
\begin{aligned}
nb_{n} - nb_{n + 1} & = nb_{n} - (n + 1)b_{n + 1} + b_{n + 1} \\
 & = \left( a_{1} + \ldots + a_{n} \right) - \left( a_{1} + \ldots + a_{n} + a_{n + 1} \right) + b_{n + 1} = b_{n + 1} - a_{n + 1} \\
 & b_{n} - b_{n + 1} = \frac{b_{n + 1} - a_{n + 1}}{n} \geq 0
\end{aligned}
$$
- $$
\begin{aligned}
\text{解} & u_{n} = \sin(\pi\sqrt{n^{2} + 1}) = \sin\lbrack n\pi + \pi(\sqrt{n^{2} + 1} - n)\rbrack \\
 & \quad\quad = ( - 1)^{n}\sin\lbrack\pi(\sqrt{n^{2} + 1} - n)\rbrack = ( - 1)^{n}\sin\frac{\pi}{\sqrt{n^{2} + 1} + n}
\end{aligned}
$$
- $\sin\frac{\pi}{\sqrt{n + 1} + n} > \sin\frac{\pi}{\sqrt{n + 1 + 1} + (n + 1)},\lim_{n \rightarrow \infty}\sin\frac{\pi}{\sqrt{n + 1} + n} = 0$
- $0 < b_{n + 1} = \frac{2}{\pi(1 + \xi_{n + 1}^{p})} < \frac{2}{\pi(1 + \xi_{n}^{p})} = b_{n}$
- $\lim_{k \rightarrow \infty}S_{n_{k} + i} = \lim_{k \rightarrow \infty}\left( T_{k} + a_{n_{k} + 1} + \ldots + a_{n_{k} + i} \right) = S$
- $\left( \frac{1}{3^{p}} - \frac{1}{2^{p}} \right) + \left( \frac{1}{5^{p}} - \frac{1}{4^{p}} \right) + \ldots + \left( \frac{1}{(2n + 1)^{p}} - \frac{1}{(2n)^{p}} \right) + \ldots$
- $- b_{n} = \frac{1}{(2n)^{p}} - \frac{1}{(2n + 1)^{p}} = \frac{1}{(2n + 1)^{p}}\left\lbrack \left( 1 + \frac{1}{2n} \right)^{p} - 1 \right\rbrack \sim \frac{1}{(2n + 1)^{p}} \cdot \frac{p}{2n} \sim \frac{p}{(2n)^{p + 1}}$
- $$
\begin{aligned}
S_{n} & = \left( \frac{1}{2^{p}} - \frac{1}{3^{p}} \right) + \left( \frac{1}{4^{p}} - \frac{1}{5^{p}} \right) + \ldots + \left( \frac{1}{(2n)^{p}} - \frac{1}{(2n + 1)^{p}} \right) \\
 & = \frac{1}{2^{p}} - \left( \frac{1}{3^{p}} - \frac{1}{4^{p}} \right) - \left( \frac{1}{5^{p}} - \frac{1}{6^{p}} \right) - \ldots - \left( \frac{1}{(2n - 1)^{p}} - \frac{1}{(2n)^{p}} \right) - \frac{1}{(2n + 1)^{p}} < \frac{1}{2^{p}}
\end{aligned}
$$

## 二级结论与解题套路
- 方法2 由于 $B(2m) = B(m)$ ， $B(2m + 1) = 1 + B(2m) = 1 + B(m)$ ，于是
- 评注 方法2中的计算必须要有级数收敛为前提，所以先证明级数收敛是必要的.
- 否则按以上方法继续进行，如此下去有
- 分析 这是任意项级数，其敛散性可按上面提供的方法判别。本级数求和有两种方法：一是化简部分和求极限；二是用欧拉公式将三角函数转化为指数函数，利用等比级数求和公式。
- 方法1 当 $|a| < 1$ 时，记部分和为 $S_{n} = \sum_{k = 1}^{n}a^{k}\cos k\theta$ ，则
- 方法2 设 $S = \sum_{n = 1}^{\infty}a^{n}\cos n\theta$ ， $T = \sum_{n = 1}^{\infty}a^{n}\sin n\theta$ ， $(|a| < 1)$ .
- 由 $\lim_{n \rightarrow \infty}\frac{|u_{n + 1}|}{|u_{n}|} > 1$ 知，当 n 充分大时有 $|u_{n + 1}| > |u_{n}| > 0$ ，故 $\lim_{n \rightarrow \infty}|u_{n}| \neq 0$ ，即 $\lim_{n \rightarrow \infty}u_{n} \neq 0$ 。所以原级数发散。 评注 一般来说，若 $\sum
- 分析 （1） $a_{n}$ 的积分式难以算出，要判定级数的绝对收敛性可利用定积分的不等式性质对 $\left| a_{n} \right|$ 作估计。（2）先说明 $\sum_{n = 1}^{\infty}a_{n}$ 是交错级数，再利用莱布尼茨准则确定其收敛性.
- (2) 当 $0 < p \leq 1$ 时, 由积分第一中值定理知
- 分析 两个都是交错级数，易看出都不绝对收敛. 又因为其通项都不单调，所以也不适用莱布尼茨准则. 因此考虑用级数的性质来判断.
- 评注（1）关于两级数和的敛散性有以下结论：
- (2) 级数添加与去掉括号的敛散性有以下结论:
- 方法 1 将原级数按如下方式添加括号
- 而 $p + 1 > 1$ ，所以 $\sum_{n = 2}^{\infty}( - b_{n})$ 收敛，由上例评注中去括号的讨论知，原级数收敛.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 23  — 明：任意正有理数必为调和级数中有限项之和. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例24 讨论级数的 $\sum_{n = 1}^{\infty}a^{n}\cos n\theta$ 的敛散性，并求级数的和 — 当 $|a| \geq 1$ 时，级数的通项不趋于0，级数发散. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例25 判断级数 $\sum_{n = 1}^{\infty}( - 1)^{n}\frac{n^{n + 1}}{(n + 1)!}$ 的敛散性 — 考察 $\sum_{n = 1}^{\infty}|u_{n}| = \sum_{n = 1}^{\infty}\frac{n^{n + 1}}{(n + 1)!}$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 26 设数列 $\{ a_{n}\}$ 单调减少，且 $\lim_{n \rightarrow \infty}a_{n} = 0$ ，试证 $\sum_{n = 1}^{\infty}( - 1)^{n}\frac{a_{1} + a_{2} + \cdots + a_{n}}{n}$ 收敛 — $\sum_{n = 1}^{\infty}( - 1)^{n}\frac{a_{1} + a_{2} + \cdots + a_{n}}{n}$ 收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例27 判定级数 $\sum_{n = 1}^{\infty}\sin(\pi\sqrt{n^{2} + 1})$ 的敛散性 — } & u_{n} = \sin(\pi\sqrt{n^{2} + 1}) = \sin\lbrack n\pi + \pi(\sqrt{n^{2} + 1} - n)\rbrack \\ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 28 设 $a_{n} = \int_{n}^{n + 1}\frac{\sin\pi x}{1 + x^{p}}dx\quad(n = 1,2,\cdots)$ ，p\>0， — 明： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例29 判断下列级数的敛散性 — （1） $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}}{\sqrt{n} + ( - 1)^{n}} = \sum_{n = 2}^{\infty}( - 1)^{n}\frac{\sqrt{n} - ( - 1)^{n}}{n - 1} = \sum_{n = 2} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例30 讨论级数 $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}}{\lbrack n + ( - 1)^{n}\rbrack^{p}}(p > 0)$ 的敛散性 — 明 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11729 | 切片: puheping_vol2_ch002_p4*