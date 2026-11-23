# 卡片: puheping_vol3_ch002_p8
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 D 全国大学生数学竞赛试题（非数学类）
卷/分册: vol3 | 片段: _p8
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\int_{0}^{1}f(x,y)d(1 - x) = - \int_{0}^{1}(1 - x)\frac{\partial f(x,y)}{\partial x}dx$
- $\int_{0}^{1}\frac{\partial f(x,y)}{\partial x}dy = - \int_{0}^{1}\frac{\partial f(x,y)}{\partial y}d(1 - y) = \int_{0}^{1}(1 - y)\frac{\partial^{2}f}{\partial x\partial y}dy$
- $I = \int_{0}^{1}(1 - x)dx\int_{0}^{1}(1 - y)\frac{\partial^{2}f}{\partial x\partial y}dy = \iint_{D}^{}(1 - x)(1 - y)\frac{\partial^{2}f}{\partial x\partial y}dxdy$
- $0 \leq \frac{\sum_{k = 0}^{n}k \mid a_{k} \mid}{n} < \frac{\varepsilon}{3},n \mid a_{n} \mid < \frac{\varepsilon}{3}$
- $\left| \sum_{n = 0}^{\infty}a_{n}\left( 1 - \frac{1}{n} \right)^{n} - A \right| < \frac{\varepsilon}{3}$
- $$
\begin{aligned}
\left| \sum_{k = 0}^{n}a_{n} - A \right| & = \left| \sum_{k = 0}^{n}a_{k} - \sum_{k = 0}^{n}a_{k}x^{k} - \sum_{k = n + 1}^{\infty}a_{k}x^{k} + \sum_{k = 0}^{\infty}a_{k}x^{k} - A \right| \\
 & \leq \left| \sum_{k = 0}^{n}a_{k}(1 - x^{k}) \right| + \left| \sum_{k = n + 1}^{\infty}a_{k}x^{k} \right| + \left| \sum_{k = 0}^{\infty}a_{k}x^{k} - A \right|
\end{aligned}
$$
- $$
\begin{aligned}
\left| \sum_{k = 0}^{n}a_{k}(1 - x^{k}) \right| & = \left| \sum_{k = 0}^{n}a_{k}(1 - x)(1 + x + x^{2} + \ldots + x^{k - 1}) \right| \leq \sum_{k = 0}^{n}|a_{k}|(1 - x)k = \frac{\sum_{k = 0}^{n}k|a_{k}|}{n} < \frac{\varepsilon}{3} \\
 & \left| \sum_{k = n + 1}^{\infty}a_{k}x^{k} \right| \leq \frac{1}{n}\sum_{k = n + 1}^{\infty}k|a_{k}|x^{k} < \frac{\varepsilon}{3n}\sum_{k = n + 1}^{\infty}x^{k} \leq \frac{\varepsilon}{3n}\frac{1}{1 - x} = \frac{\varepsilon}{3n \cdot \frac{1}{n}} = \frac{\varepsilon}{3}
\end{aligned}
$$

## 二级结论与解题套路
- 当 $\theta = \frac{1}{3}$ 时，有 $\frac{2}{3}f^{(4)}(\eta) = f^{(4)}(\xi)$ ，令 $h \rightarrow 0$ ，注意到 $\xi \rightarrow x,\eta \rightarrow x$ ，有 $f^{(4)}(x) = 0$ ，从而 $f$ 是不超过三次的多项式.

## 典型例题一句话思路索引 (书名 | 章节)
- 例21 ） — 明 $I = \int_{0}^{1}dy\int_{0}^{1}f(x,y)dx = - \int_{0}^{1}dy\int_{0}^{1}f(x,y)d(1 - x)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]
- 例6 ） — 明 必要性：设 AB 为两个 n 阶正定矩阵，从而为对称矩阵，即 $(AB)^{T} = AB$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]

---
*字符数: 3878 | 切片: puheping_vol3_ch002_p8*