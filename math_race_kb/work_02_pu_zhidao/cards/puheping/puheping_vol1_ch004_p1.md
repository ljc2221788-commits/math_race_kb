# 卡片: puheping_vol1_ch004_p1
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p1
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId59.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
\frac{1}{x^{2}}dx = - d\left( \frac{1}{x} \right); & \frac{1}{\sqrt{x}}dx = 2d\sqrt{x}; & \frac{1}{1 + x^{2}}dx = d\arctan x; \\
\frac{1}{\sqrt{1 - x^{2}}}dx = d\arcsin x; & \frac{1}{ax + b}dx = \frac{1}{a}d(\ln(ax + b)); & \frac{e^{x}}{1 + e^{x}}dx = d\ln(1 + e^{x})
\end{matrix}
$$
- $$
\begin{aligned}
\int x^{3}\sqrt{4 - x^{2}}dx & = \int(2\sin t)^{3}\sqrt{4 - 4\sin^{2}t} \cdot 2\cos tdt \\
 & = 32\int\sin^{3}t\cos^{2}tdt = 32\int\sin t(1 - \cos^{2}t)\cos^{2}tdt \\
 & = - 32\int(\cos^{2}t - \cos^{4}t)d\cos t = - 32\left( \frac{1}{3}\cos^{3}t - \frac{1}{5}\cos^{5}t \right) + C \\
 & = - \frac{4}{3}\left( \sqrt{4 - x^{2}} \right)^{3} + \frac{1}{5}\left( \sqrt{4 - x^{2}} \right)^{5} + C.
\end{aligned}
$$
- $\int x^{3}\sqrt{4 - x^{2}}dx = - \int(4 - t^{2})t^{2}dt = \frac{1}{5}t^{5} - \frac{4}{3}t^{3} + C = \frac{1}{5}(\sqrt{4 - x^{2}})^{5} - \frac{4}{3}(\sqrt{4 - x^{2}})^{3} + C.$
- $\int\sin^{2k + 1}x \cdot \cos^{n}xdx = - \int(1 - \cos^{2}x)^{k} \cdot \cos^{n}xd\cos x$
- $\sin^{2}x = \frac{1 - \cos 2x}{2},\quad\cos^{2}x = \frac{1 + \cos 2x}{2},\quad\sin x \cdot \cos x = \frac{1}{2}\sin 2x$
- $\sin^{2m}x \cdot \cos^{n}x = A_{0}\cos(2m + n)x + A_{1}\cos(2m + n - 2)x + \ldots$
- $\sin^{2m + 1}x \cdot \cos^{n}x = A_{0}\sin(2m + n + 1)x + A_{1}\sin(2m + n - 1)x + \ldots$
- $$
\begin{aligned}
\int\frac{dx}{(x + 1)^{2}\sqrt{x^{2} + 2x + 2}} & = \int\frac{d(x + 1)}{(x + 1)^{2}\sqrt{(x + 1)^{2} + 1}}\quad\underline{\underline{x + 1 = \tan t}}\quad\int\frac{1}{\tan^{2}t\sec t} \cdot \frac{dt}{\cos^{2}t} \\
 & = \int\frac{\cos tdt}{\sin^{2}t} = - \frac{1}{\sin t} + C = - \frac{\sqrt{x^{2} + 2x + 2}}{x + 1} + C
\end{aligned}
$$
- $\text{原式} = \int\frac{dx}{\sqrt[3]{\left( \frac{x - 1}{x + 1} \right)^{4}} \cdot (x + 1)^{2}} = \frac{1}{2}\int t^{- \frac{4}{3}}dt = - \frac{3}{2}t^{- \frac{1}{3}} + C = - \frac{3}{2}\sqrt[3]{\frac{x + 1}{x - 1}} + C.$
- $$
\begin{aligned}
\int\frac{xdx}{(1 + x^{2} + \sqrt{x^{2} + 1})\ln(1 + \sqrt{x^{2} + 1})} & = \frac{1}{2}\int\frac{d(1 + x^{2})}{\sqrt{x^{2} + 1}(1 + \sqrt{x^{2} + 1})\ln(1 + \sqrt{x^{2} + 1})} \\
 & = \int\frac{d\sqrt{x^{2} + 1}}{(1 + \sqrt{x^{2} + 1})\ln(1 + \sqrt{x^{2} + 1})} = \int\frac{d\ln(1 + \sqrt{x^{2} + 1})}{\ln(1 + \sqrt{x^{2} + 1})} = \ln|\ln(1 + \sqrt{x^{2} + 1})| + C
\end{aligned}
$$
- $\int\cos(\ln x)dx = \int e^{t}\cos tdt = e^{t}\sin t - \int e^{t}\sin tdt = e^{t}\sin t + e^{t}\cos t - \int e^{t}\cos tdt$
- $\int e^{t}\cos tdt = \frac{e^{t}}{2}(\sin t + \cos t) + C,$
- $\int\cos(\ln x)dx = \frac{x}{2}\lbrack\sin(\ln x) + \cos(\ln x)\rbrack + C$
- $$
\begin{aligned}
\int xf'(2x)dx & = \frac{1}{2}xf(2x) - \frac{1}{2}\int f(2x)dx = \frac{1}{2}x \cdot \frac{2x\cos 2x - \sin 2x}{(2x)^{2}} - \frac{1}{4}\int f(2x)d2x \\
 & = \frac{1}{2}x \cdot \frac{2x\cos 2x - \sin 2x}{(2x)^{2}} - \frac{\sin 2x}{8x} + C = \frac{\cos 2x}{4} - \frac{\sin 2x}{4x} + C
\end{aligned}
$$
- $$
\begin{matrix}
\int\frac{x\ln x}{(1 + x^{2})^{2}}dx = - \frac{1}{2}\int\ln xd\frac{1}{1 + x^{2}} = - \frac{1}{2}\left\lbrack \frac{\ln x}{1 + x^{2}} - \int\frac{1}{x(1 + x^{2})}dx \right\rbrack \\
 = - \frac{\ln x}{2(1 + x^{2})} + \frac{1}{2}\int\left( \frac{1}{x} - \frac{x}{1 + x^{2}} \right)dx = - \frac{\ln x}{2(1 + x^{2})} + \frac{1}{2}\ln x - \frac{1}{4}\ln(1 + x^{2}) + C
\end{matrix}
$$
- $$
\begin{matrix}
\int\frac{x\ln(x + \sqrt{1 + x^{2}})}{(1 - x^{2})^{2}}dx = \frac{1}{2}\int\ln(x + \sqrt{1 + x^{2}})d\frac{1}{1 - x^{2}} \\
 = \frac{1}{2}\ln(x + \sqrt{1 + x^{2}})\frac{1}{1 - x^{2}} - \frac{1}{2}\int\frac{1}{1 - x^{2}} \cdot \frac{1}{\sqrt{1 + x^{2}}}dx \\
\underline{\underline{x = \tan t}}\quad\frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{2}\int\frac{1}{1 - \tan^{2}t} \cdot \frac{1}{\sec t} \cdot \sec^{2}tdt \\
 = \frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{2}\int\frac{\cos t}{1 - 2\sin^{2}t}dt = \frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{2\sqrt{2}}\int\frac{d\sqrt{2}\sin t}{1 - 2\sin^{2}t} \\
 = \frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{4\sqrt{2}}\ln\frac{1 + \sqrt{2}\sin t}{1 - \sqrt{2}\sin t} + C = \frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{4\sqrt{2}}\ln\frac{\sqrt{1 + x^{2}} + \sqrt{2}x}{\sqrt{1 + x^{2}} - \sqrt{2}x} + C.
\end{matrix}
$$
- $$
\begin{aligned}
\text{原式} & = \int\frac{\tan t \cdot t}{\sec^{2}t} \cdot 2\sec^{2}t\tan tdt = 2\int t\tan^{2}tdt = 2\int(t\sec^{2}t - t)dt \\
 & = - t^{2} + 2\int td\tan t \\
 & = - t^{2} + 2t\tan t + 2\ln|\cos t| + C \\
 & = - (\arctan\sqrt{x - 1})^{2} + 2\sqrt{x - 1}\arctan\sqrt{x - 1} - \ln x + C
\end{aligned}
$$

## 二级结论与解题套路
- 换元积分法是微分学中"复合函数求导法则"的逆运算，作积分变量代换的目的是引入中间变量，使被积函数的结构更为清晰、简单，从而找到原函数. 对同一个积分，其变量代换（中间变量的选取）可能有多种方式，代换不同积分的难易程度也会不同，有的甚至不能有效算出积分.因此要熟悉一些常见形式的变量代换或凑微分方法，以便尽快找到解决问题的有效途径.
- 解 方法 1 令 $x = 2\sin t$ ，则 $dx = 2\cos tdt$
- 方法 2 令 $\sqrt{4 - x^{2}} = t$ ，则 $x^{2} = 4 - t^{2}$ $xdx = - tdt$
- 评注 （1）对积分 $\int x^{m}\sqrt{a^{2} \pm x^{2}}dx$ ，仅当m为奇数，作代换 $\sqrt{a^{2} \pm x^{2}} = t$ 才能消去根式，否则需作三角代换.
- （2）在方法1中涉及积分 $\int\sin^{3}t\cos^{2}tdt$ ，一般对 $\int\sin^{m}x \cdot \cos^{n}xdx$ 型积分（m，n为自然数），可分两种情况求积分：
- 其系数 $A_{0},A_{1},\cdots$ 可由"赋值法"确定. 注意①式的两端是偶函数，②式的两端是奇函数，这有助于我们的记忆.
- 方法2 原式 $: = \int\frac{d(x + 1)}{(x + 1)^{2}\sqrt{(x + 1)^{2} + 1}}\frac{x + 1 - \frac{1}{t}}{d} - \int\frac{tdt}{\sqrt{1 + t^{2}}} = - \sqrt{1 + t^{2}} + C = - \frac{\sqrt{x^{2} + 2x + 2}}{x + 1} + C$ 例3 计算积分 $\int\frac{
- 评注 由于 $\sqrt[3]{(x + 1)^{2}(x - 1)^{4}} = \sqrt[3]{\left( \frac{x + 1}{x - 1} \right)^{2}} \cdot (x - 1)^{2}$ 所以也可作变量代换 $t = \frac{x + 1}{x - 1}$
- 评注 若积分式中含有根式，但通过凑微分就能完成积分的，就没必要作变量代换消去根式. 一般说来用第一类型换元法（凑微分法）比用第二类型换元法更简便，所以应该注意观察被积函数的特点，尽可能用第一类型换元法.
- 解 方法 1 4 4dsin cosxx x =∫ 4 4 16d 8 csc 2 d2sin 2x x xx = ∫28 (cot 2 1)dcot2= - + = -x x∫ 3 8 cot 2 8cot 2- +x x C 3
- \$\$ \\begin{array}{r l} \\text {方法2} & \\int \\frac {\\mathrm{d} x}{\\sin\^ {4} x \\cos\^ {4} x} = \\int \\frac {\\sec\^ {8} x \\mathrm{d} x}{\\tan\^ {4} x} = \\int \\frac {(1 + \\tan\^ {2} x)}{\\tan\^ {4} x} \\mathrm{d
- 评注 当被积函数为三角函数有理式R(sinx，cosx)，作以下代换，积分会更为简便：
- 分部积分法是微分学中"两个函数乘积求导法则"的逆运算，该方法与换元积分法的针对性是不同的，要根据被积函数的特点选取合理的方法. 一般来说，以下任意两类函数乘积的积分宜用分部积分：
- 评注 该题也可以不作变量代换，直接用分部积分计算. 但要留意多次使用分部积分后出现的循环.

## 典型例题一句话思路索引 (书名 | 章节)
- 例1 计算积分 $\int x^{3}\sqrt{4 - x^{2}}dx — 方法 1 令 $x = 2\sin t$ ，则 $dx = 2\cos tdt$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例2 计算积分 $\int\frac{dx}{(x + 1)^{2}\sqrt{x^{2} + 2x + 2}}$ — $\sqrt[3]{(x + 1)^{2}(x - 1)^{4}} = \sqrt[3]{\left( \frac{x - 1}{x + 1} \right)^{4}} \cdot (x + 1)^{2}$ $t = \frac{x - 1}{x + 1}.$ , 则有 $dt = \frac{2} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例3 计算积分 $\int\frac{dx}{\sqrt[3]{(x + 1)^{2}(x - 1)^{4}}}$ — $\sqrt[3]{(x + 1)^{2}(x - 1)^{4}} = \sqrt[3]{\left( \frac{x - 1}{x + 1} \right)^{4}} \cdot (x + 1)^{2}$ $t = \frac{x - 1}{x + 1}.$ , 则有 $dt = \frac{2} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例4 计算积分 $\int\frac{xdx}{(1 + x^{2} + \sqrt{x^{2} + 1})\ln(1 + \sqrt{x^{2} + 1})}$ — 方法 1 4 4dsin cosxx x =∫ 4 4 16d 8 csc 2 d2sin 2x x xx = ∫28 (cot 2 1)dcot2= - + = -x x∫ 3 8 cot 2 8cot 2- +x x C 3 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例5 计算积分 $\int\frac{dx}{\sin^{4}x\cos^{4}x}$ — 方法 1 4 4dsin cosxx x =∫ 4 4 16d 8 csc 2 d2sin 2x x xx = ∫28 (cot 2 1)dcot2= - + = -x x∫ 3 8 cot 2 8cot 2- +x x C 3 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例6 计算积分 $\int\frac{dx}{\sin x\sqrt{1 + \cos x}}$ — \$\$ \\begin{array}{l} \\int \\frac {\\mathrm{d} x}{\\sin x \\sqrt {1 + \\cos x}} = \\int \\frac {\\sin x \\mathrm{d} x}{\\sin\^ {2} x \\sqrt {1 + \\c [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例7 计算积分 $\int\cos(\ln x)dx$ — 令 ln $x = t$ ，则 $\mathbf{x} = e^{t}$ $dx = e^{t}dt$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例8 设函数f x( )的一个原函数是 $\frac{\sin x}{x}$ ，计算积分 $\int xf'(2x)dx$ — 因为 $f(x) = \left( \frac{\sin x}{x} \right)' = \frac{x\cos x - \sin x}{x^{2}}$ ，作分部积分 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例9 计算积分 $\int\frac{x\ln x}{\left( 1 + x^{2} \right)^{2}}$ dx — $$\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例10 计算积分 $\int\frac{x\ln(x + \sqrt{1 + x^{2}})}{(1 - x^{2})^{2}}dx$ — $$\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 11 设 $f(\sin^{2}x) = \frac{x}{\sin x}$ , 求 $\int\frac{\sqrt{x}}{\sqrt{1 - x}}f(x)dx — 令 $u = \sin^{2}x,$ 则 , $\sin x = \sqrt{u}$ $x = \arcsin\sqrt{u},\  \Rightarrow f(x) = \frac{\arcsin\sqrt{x}}{\sqrt{x}}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例12 计算积分 $\int\frac{\sqrt{x - 1}\arctan\sqrt{x - 1}}{x}dx — 法. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11599 | 切片: puheping_vol1_ch004_p1*