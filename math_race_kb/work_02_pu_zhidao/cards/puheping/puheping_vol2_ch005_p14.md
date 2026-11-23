# 卡片: puheping_vol2_ch005_p14
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p14
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId206.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $v = \sqrt{\frac{mg}{k}}\tan\left( \arctan\sqrt{\frac{kg}{m}}v_{0} - \sqrt{\frac{kg}{m}}t \right)$
- $$
\begin{matrix}
h = \int_{0}^{t_{0}}v(t)dt = \int_{0}^{t_{0}}\sqrt{\frac{mg}{k}}\tan\left( \arctan\sqrt{\frac{k}{mg}}v_{0} - \sqrt{\frac{kg}{m}}t \right)dt \\
 = \frac{m}{k}\left\lbrack \ln\cos\left( \arctan\sqrt{\frac{k}{mg}}v_{0} - \sqrt{\frac{kg}{m}}t \right) \right\rbrack_{0}^{t_{0}} = \frac{m}{2k}\ln\left( 1 + \frac{k}{mg}v_{0}^{2} \right)
\end{matrix}
$$
- $r = A\cos\theta(A\text{为圆的直径})$
- $\frac{dr}{dt} = - A\sin\theta\frac{d\theta}{dt} = - \frac{Ah\sin\theta}{r^{2}}$
- $\frac{d^{2}r}{dt^{2}} = - \frac{Ah\cos\theta}{r^{2}} \cdot \frac{d\theta}{dt} + \frac{2Ah\sin\theta}{r^{3}} \cdot \frac{dr}{dt} = - \frac{h^{2}}{r^{3}} - \frac{2A^{2}h^{2}\sin^{2}\theta}{r^{5}}$
- $- \frac{f}{m} = - \frac{h^{2}}{r^{3}} - \frac{2A^{2}h^{2}\sin^{2}\theta}{r^{5}} - r\left( \frac{h}{r^{2}} \right)^{2} = - \frac{2h^{2}}{r^{5}}\left( r^{2} + A^{2}\sin^{2}\theta \right) = - \frac{2A^{2}h^{2}}{r^{5}}$
- $(m_{0} - at)\frac{dv}{dt} = (m_{0} - at)g - kv,\quad\text{即}\frac{dv}{dt} + \frac{k}{m_{0} - at}v = g$
- $v = e^{- \int\frac{k}{m_{0} - at}dt}\left( C + \int ge^{\int\frac{k}{m_{0} - at}dt}dt \right) = (m_{0} - at)^{\frac{k}{a}}\left\lbrack C + g\int\frac{dt}{(m_{0} - at)^{k/a}} \right\rbrack$
- $v = \frac{g}{a - k}m_{0}^{1 - \frac{k}{a}}(m_{0} - at)^{\frac{k}{a}} - \frac{g}{a - k}(m_{0} - at)$
- $v = \frac{g}{a}(m_{0} - at)\ln\frac{m_{0}}{m_{0} - at}$
- $I_{1} = \int_{0}^{\frac{\pi}{n}}t\left| \frac{\sin nt}{\sin t} \right|^{3}dt < n^{3}\int_{0}^{\frac{\pi}{n}}tdt = \frac{\pi^{2}n}{2}$
- $I_{2} = \int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t\left| \frac{\sin nt}{\sin t} \right|^{3}dt \leq \int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t\left| \frac{1}{\sin t} \right|^{3}dt < \int_{\frac{\pi}{n}}^{\frac{\pi}{2}}t \cdot \left( \frac{\pi}{2t} \right)^{3}dt = \frac{\pi^{3}}{8}\left( \frac{n}{\pi} - \frac{2}{\pi} \right) < \frac{\pi^{2}n}{8}$
- $$
\begin{aligned}
\sum_{k = 2}^{n}\arctan\frac{2}{k^{2}} & = \sum_{k = 1}^{n - 1}\arctan\frac{2}{(k + 1)^{2}} = \sum_{k = 1}^{n - 1}\left( \arctan\frac{1}{k} - \arctan\frac{2}{k + 1} \right) \\
 & = \arctan 1 + \arctan\frac{1}{2} - \arctan\frac{1}{n} - \arctan\frac{1}{n + 1}
\end{aligned}
$$
- $\sum_{n = 2}^{\infty}\arctan\frac{2}{n^{2}} = \arctan 1 + \arctan\frac{1}{2} = \frac{\pi}{4} + \arctan\frac{1}{2}$
- $S = \frac{\pi}{4} + \arctan 2 + \arctan\frac{1}{2} = \frac{3}{4}\pi$
- $$
\begin{matrix}
\frac{1}{(\sqrt{n + 1} + \sqrt{n})^{p}} = (\sqrt{n + 1} - \sqrt{n})^{p} = n^{\frac{p}{2}}\left( \sqrt{1 + \frac{1}{n}} - 1 \right)^{p} = n^{\frac{p}{2}}\left( \frac{1}{2n} + o\left( \frac{1}{n} \right) \right)^{p} \\
 = \frac{1}{2^{p}n^{p/2}}(1 + o(1))^{p}\left( \because\sqrt{1 + \frac{1}{n}} = 1 + \frac{1}{2n} + o\left( \frac{1}{n} \right) \right)
\end{matrix}
$$
- $\ln\frac{n + 1}{n - 1} = \ln\left( 1 + \frac{2}{n - 1} \right) = \frac{2}{n - 1} + o\left( \frac{1}{n} \right)$
- $u_{n} = \frac{1}{2^{p}n^{p/2}}(1 + o(1))^{p}\left\lbrack \frac{2}{n - 1} + o\left( \frac{1}{n} \right) \right\rbrack = \left\lbrack \frac{1}{2^{p - 1}n^{p/2}(n - 1)} + o\left( \frac{1}{n^{1 + p/2}} \right) \right\rbrack(1 + o(1))^{p}$
- $\lim_{n \rightarrow \infty}\frac{u_{n}}{1/n^{p + x}} = \lim_{n \rightarrow \infty}\left\lbrack n\left( 1 - \frac{x\ln n}{n} \right)^{\frac{n}{x}} \right\rbrack^{x} \triangleq \lim_{n \rightarrow \infty}(y_{n})^{x}$
- $$
\begin{aligned}
\lim_{n \rightarrow \infty}\ln y_{n} & = \lim_{n \rightarrow \infty}\left\lbrack \ln n + \frac{n}{x}\ln\left( 1 - \frac{x\ln n}{n} \right) \right\rbrack = \lim_{n \rightarrow \infty}\left\lbrack \ln n + \frac{n}{x}\left( - \frac{x\ln n}{n} - \frac{1}{2}\left( - \frac{x\ln n}{n} \right)^{2} + o\left( \left( \frac{x\ln n}{n} \right)^{2} \right) \right) \right\rbrack \\
 & = \lim_{n \rightarrow \infty}\left\lbrack - \frac{x\ln n}{2n} + o\left( \frac{x^{2}\ln^{2}n}{n} \right) \right\rbrack = 0
\end{aligned}
$$

## 二级结论与解题套路
(待提炼: 本切片未检测到显式二级结论/解题套路)

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 6623 | 切片: puheping_vol2_ch005_p14*