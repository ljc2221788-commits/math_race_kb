# 卡片: puheping_vol2_ch002_p11
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p11
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
f(x) = \frac{1}{2i} \cdot \frac{e^{ix} - e^{- ix}}{1 - a(e^{ix} + e^{- ix}) + a^{2}} = \frac{1}{2i}\left\lbrack \frac{e^{ix}}{1 - ae^{ix}} - \frac{e^{- ix}}{1 - ae^{- ix}} \right\rbrack \\
 = \frac{1}{2i}\sum_{n = 0}^{\infty}a^{n}\left\lbrack e^{i(n + 1)x} - e^{- i(n + 1)x} \right\rbrack = \sum_{n = 1}^{\infty}a^{n - 1}\sin nx
\end{matrix}
$$
- $I_{n} = \frac{\pi}{2}b_{n} = \frac{\pi}{2}a^{n - 1}$
- $f(x) = \frac{a_{0}}{2} + \sum_{n = 1}^{\infty}\left( a_{n}\cos nx + b_{n}\sin nx \right)$
- $f'(x) = \sum_{n = 1}^{\infty}( - na_{n}\sin nx + nb_{n}\cos nx)$
- $\int_{0}^{2\pi}(f(x))^{2}dx = \pi\sum_{n = 1}^{\infty}\left( a_{n}^{2} + b_{n}^{2} \right),\quad\int_{0}^{2\pi}\left( f'(x) \right)^{2}dx = \pi\sum_{n = 1}^{\infty}\left( n^{2}a_{n}^{2} + n^{2}b_{n}^{2} \right)$
- $\int_{0}^{2\pi}(f(x))^{2}dx \leq \int_{0}^{2\pi}(f'(x))^{2}dx$
- $\frac{1}{\pi}\int_{0}^{2\pi}(f(x))^{2}dx = \frac{a_{0}^{2}}{2} + \sum_{n = 1}^{\infty}\left( a_{n}^{2} + b_{n}^{2} \right)$
- $\frac{1}{\pi}\int_{- \pi}^{\pi}f^{2}(x)dx \geq \frac{a_{0}^{2}}{2} + \sum_{n = 1}^{\infty}\left( a_{n}^{2} + b_{n}^{2} \right)$
- $\sigma_{n}(x) = \frac{1}{2n\pi}\int_{- \pi}^{\pi}f(x + t)\left\lbrack \frac{\sin(nt/2)}{\sin(t/2)} \right\rbrack^{2}dt.$

## 二级结论与解题套路
- 评注 对形如 $\int_{0}^{\pi}f(x)\sin nxdx$ 或 $\int_{0}^{\pi}f(x)\cos nxdx$ 的积分，若 $f(x)$ 可间接展开为正弦或余弦级数（通常利用欧拉公式），则积分就可通过展开式的系数而求得.
- 评注（1）傅里叶级数的逐项可积、逐项可微性：
- 定理 若 $f(x)$ 在区间 $\lbrack - \pi,\pi\rbrack$ 上分段连续，则 $f(x)$ 的傅里叶级数在该区间上可以数逐项积分；若 $f(x)$ 在区间 $\lbrack - \pi,\pi\rbrack$ 上分段光滑，且 $f( - \pi) = f(\pi)$ ，则 $f'(x)$ 的傅里叶级数可以由 $f(x)$ 的傅里叶级数逐项求导而得到.

## 典型例题一句话思路索引 (书名 | 章节)
- 例37 求 $I_{n} = \int_{0}^{\pi}\frac{\sin x\sin nx}{1 - 2a\cos x + a^{2}}dx,(|a| < 1)$ — 令 $f(x) = \frac{\sin x}{1 - 2a\cos x + a^{2}}$ ，将 $f(x)$ 展开为正弦级数 $f(x) = \sum_{n = 1}^{\infty}b_{n}\sin nx$ ，则 $b_{n} = \frac{2}{\pi}I_{n}$ ，另一方面 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例38 设 $f(x)$ 在 $\lbrack 0,2\pi\rbrack$ 上连续且分段光滑，且有 $\int_{0}^{2\pi}f(x)dx = 0$ ， — 明（Wirtinger不等式）： $\int_{0}^{2\pi}(f(x))^{2}dx \leq \int_{0}^{2\pi}(f'(x))^{2}dx$ ，当且仅当 $f(x) = a\cos x + b\sin x$ 时等式成立. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 10350 | 切片: puheping_vol2_ch002_p11*