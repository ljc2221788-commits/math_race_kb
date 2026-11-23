chars=11505 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=1/12
<!-- src_book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | volume=vol1 | chapter=# 第 3 章 一元函数积分学 -->
# 第 3 章 一元函数积分学

知识结构

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId59.jpg){width="6.0in" height="4.24590113735783in"}

3.1 不定积分

## 1.换元积分法

换元积分法是微分学中"复合函数求导法则"的逆运算，作积分变量代换的目的是引入中间变量，使被积函数的结构更为清晰、简单，从而找到原函数. 对同一个积分，其变量代换（中间变量的选取）可能有多种方式，代换不同积分的难易程度也会不同，有的甚至不能有效算出积分.因此要熟悉一些常见形式的变量代换或凑微分方法，以便尽快找到解决问题的有效途径.

常见的凑微分形式：

$$\begin{matrix}
\frac{1}{x^{2}}dx = - d\left( \frac{1}{x} \right); & \frac{1}{\sqrt{x}}dx = 2d\sqrt{x}; & \frac{1}{1 + x^{2}}dx = d\arctan x; \\
\frac{1}{\sqrt{1 - x^{2}}}dx = d\arcsin x; & \frac{1}{ax + b}dx = \frac{1}{a}d(\ln(ax + b)); & \frac{e^{x}}{1 + e^{x}}dx = d\ln(1 + e^{x})
\end{matrix}$$

常见的变量代换形式：

-------------------------------------- --------------------------------
  被积式中含有的因式                     变量代换形式

\\sqrt{a\^2 - x\^2}                    x=a sin t

\\sqrt{a\^2 + x\^2}                    x=a tan t

\\sqrt{x\^2 - a\^2}                    x=a sec t

\\sqrt\[n\]{ax + b}                    t=\\sqrt\[n\]{ax + b}

\\sqrt{ae\^{bx} + c}                   t=\\sqrt{ae\^{bx} + c}

有理(或无理)分式分母次数-分子次数\>1   t=1/x

三角函数有理式                         tan \\frac{x}{2}=t
  -------------------------------------- --------------------------------

例1 计算积分 $\int x^{3}\sqrt{4 - x^{2}}dx.$

分析 为消去根号，可令 $x = 2\sin t$ ，也可令 $\sqrt{4 - x^{2}} = t$

解 方法 1 令 $x = 2\sin t$ ，则 $dx = 2\cos tdt$

$$\begin{aligned}
\int x^{3}\sqrt{4 - x^{2}}dx & = \int(2\sin t)^{3}\sqrt{4 - 4\sin^{2}t} \cdot 2\cos tdt \\
 & = 32\int\sin^{3}t\cos^{2}tdt = 32\int\sin t(1 - \cos^{2}t)\cos^{2}tdt \\
 & = - 32\int(\cos^{2}t - \cos^{4}t)d\cos t = - 32\left( \frac{1}{3}\cos^{3}t - \frac{1}{5}\cos^{5}t \right) + C \\
 & = - \frac{4}{3}\left( \sqrt{4 - x^{2}} \right)^{3} + \frac{1}{5}\left( \sqrt{4 - x^{2}} \right)^{5} + C.
\end{aligned}$$

方法 2 令 $\sqrt{4 - x^{2}} = t$ ，则 $x^{2} = 4 - t^{2}$ $xdx = - tdt$

$$\int x^{3}\sqrt{4 - x^{2}}dx = - \int(4 - t^{2})t^{2}dt = \frac{1}{5}t^{5} - \frac{4}{3}t^{3} + C = \frac{1}{5}(\sqrt{4 - x^{2}})^{5} - \frac{4}{3}(\sqrt{4 - x^{2}})^{3} + C.$$

评注 （1）对积分 $\int x^{m}\sqrt{a^{2} \pm x^{2}}dx$ ，仅当m为奇数，作代换 $\sqrt{a^{2} \pm x^{2}} = t$ 才能消去根式，否则需作三角代换.

（2）在方法1中涉及积分 $\int\sin^{3}t\cos^{2}tdt$ ，一般对 $\int\sin^{m}x \cdot \cos^{n}xdx$ 型积分（m，n为自然数），可分两种情况求积分：

$1^{0}$ 当m和n中至少有一个为奇数时，如 $m = 2k + 1(k = 0,1,2,\cdots)$ , 则

$$\int\sin^{2k + 1}x \cdot \cos^{n}xdx = - \int(1 - \cos^{2}x)^{k} \cdot \cos^{n}xd\cos x$$

这是关于cosx 的多项式的积分，容易求得结果.

$2^{0}$ 当m和n都是偶数（不太大）或其中之一为零时，用倍角公式

$$\sin^{2}x = \frac{1 - \cos 2x}{2},\quad\cos^{2}x = \frac{1 + \cos 2x}{2},\quad\sin x \cdot \cos x = \frac{1}{2}\sin 2x$$

降次（降到1次为止）或用下面（3）中的分解式求积分.

（3）三角函数的"倍角公式"与"和差化积"都可称为"三角多项式的分解"，其效果是降次. 更一般的有以下分解式：

$$\sin^{2m}x \cdot \cos^{n}x = A_{0}\cos(2m + n)x + A_{1}\cos(2m + n - 2)x + \ldots$$

$$\sin^{2m + 1}x \cdot \cos^{n}x = A_{0}\sin(2m + n + 1)x + A_{1}\sin(2m + n - 1)x + \ldots$$

其系数 $A_{0},A_{1},\cdots$ 可由"赋值法"确定. 注意①式的两端是偶函数，②式的两端是奇函数，这有助于我们的记忆.

这些分解式在对应函数求导（高阶导数）、积分、幂级数展开等方面都会带来很大的方便

例2 计算积分 $\int\frac{dx}{(x + 1)^{2}\sqrt{x^{2} + 2x + 2}}$

分析 将根式中的二次三项式配方，再作三角代换；由于分母次数较高，也可用倒代换

$$\begin{aligned}
\int\frac{dx}{(x + 1)^{2}\sqrt{x^{2} + 2x + 2}} & = \int\frac{d(x + 1)}{(x + 1)^{2}\sqrt{(x + 1)^{2} + 1}}\quad\underline{\underline{x + 1 = \tan t}}\quad\int\frac{1}{\tan^{2}t\sec t} \cdot \frac{dt}{\cos^{2}t} \\
 & = \int\frac{\cos tdt}{\sin^{2}t} = - \frac{1}{\sin t} + C = - \frac{\sqrt{x^{2} + 2x + 2}}{x + 1} + C
\end{aligned}$$

方法2 原式 $: = \int\frac{d(x + 1)}{(x + 1)^{2}\sqrt{(x + 1)^{2} + 1}}\frac{x + 1 - \frac{1}{t}}{d} - \int\frac{tdt}{\sqrt{1 + t^{2}}} = - \sqrt{1 + t^{2}} + C = - \frac{\sqrt{x^{2} + 2x + 2}}{x + 1} + C$ 例3 计算积分 $\int\frac{dx}{\sqrt[3]{(x + 1)^{2}(x - 1)^{4}}}$

分析 将被积函数变形后再作变量代换.

解 $\sqrt[3]{(x + 1)^{2}(x - 1)^{4}} = \sqrt[3]{\left( \frac{x - 1}{x + 1} \right)^{4}} \cdot (x + 1)^{2}$ $t = \frac{x - 1}{x + 1}.$ , 则有 $dt = \frac{2}{(x + 1)^{2}}dx,$

$$\text{原式} = \int\frac{dx}{\sqrt[3]{\left( \frac{x - 1}{x + 1} \right)^{4}} \cdot (x + 1)^{2}} = \frac{1}{2}\int t^{- \frac{4}{3}}dt = - \frac{3}{2}t^{- \frac{1}{3}} + C = - \frac{3}{2}\sqrt[3]{\frac{x + 1}{x - 1}} + C.$$

评注 由于 $\sqrt[3]{(x + 1)^{2}(x - 1)^{4}} = \sqrt[3]{\left( \frac{x + 1}{x - 1} \right)^{2}} \cdot (x - 1)^{2}$ 所以也可作变量代换 $t = \frac{x + 1}{x - 1}$

例4 计算积分 $\int\frac{xdx}{(1 + x^{2} + \sqrt{x^{2} + 1})\ln(1 + \sqrt{x^{2} + 1})}$

分析 被积函数的分子为 x 的一次式，分母中的变量可统一为 $\sqrt{x^{2} + 1}$ 的形式，所以可凑微分使$\sqrt{x^{2} + 1}$ 为积分变量，积分式就简单了.

$$\begin{aligned}
\int\frac{xdx}{(1 + x^{2} + \sqrt{x^{2} + 1})\ln(1 + \sqrt{x^{2} + 1})} & = \frac{1}{2}\int\frac{d(1 + x^{2})}{\sqrt{x^{2} + 1}(1 + \sqrt{x^{2} + 1})\ln(1 + \sqrt{x^{2} + 1})} \\
 & = \int\frac{d\sqrt{x^{2} + 1}}{(1 + \sqrt{x^{2} + 1})\ln(1 + \sqrt{x^{2} + 1})} = \int\frac{d\ln(1 + \sqrt{x^{2} + 1})}{\ln(1 + \sqrt{x^{2} + 1})} = \ln|\ln(1 + \sqrt{x^{2} + 1})| + C
\end{aligned}$$

评注 若积分式中含有根式，但通过凑微分就能完成积分的，就没必要作变量代换消去根式. 一般说来用第一类型换元法（凑微分法）比用第二类型换元法更简便，所以应该注意观察被积函数的特点，尽可能用第一类型换元法.

例5 计算积分 $\int\frac{dx}{\sin^{4}x\cos^{4}x}$

分析 三角函数有理式的积分，要利用三角函数的恒等式把它化简后再积分.尽量用凑微分法，必要时可做万能代换.

解 方法 1 4 4dsin cosxx x =∫ 4 4 16d 8 csc 2 d2sin 2x x xx = ∫28 (cot 2 1)dcot2= - + = -x x∫ 3 8 cot 2 8cot 2- +x x C 3

\$\$ \\begin{array}{r l} \\text {方法2} & \\int \\frac {\\mathrm{d} x}{\\sin\^ {4} x \\cos\^ {4} x} = \\int \\frac {\\sec\^ {8} x \\mathrm{d} x}{\\tan\^ {4} x} = \\int \\frac {(1 + \\tan\^ {2} x)}{\\tan\^ {4} x} \\mathrm{d} (\\tan x) \\xlongequal {\\tan x = t} \\int (t \^ {- 4} + 3 t \^ {- 2} + 3 + t \^ {2}) \\mathrm{d} t \\\\ & = - \\frac {1}{3} \\tan\^ {- 3} x - 3 \\tan\^ {- 1} x + 3 \\tan x + \\frac {1}{3} \\tan\^ {3} x + C \\end{array} \$\$

评注 当被积函数为三角函数有理式R(sinx，cosx)，作以下代换，积分会更为简便：

若R $( - sinx,cosx) = - R(sinx,cosx)$ ，令 $cosx = t;$

若 R $(\sin x, - \cos x) = - R(\sin x,\cos x)$ ，令 $sinx = t;$

若 R $\left( - \sin x, - \cos x \right) = R\left( \sin x,\cos x \right)$ ，令 $tanx = t$

例6 计算积分 $\int\frac{dx}{\sin x\sqrt{1 + \cos x}}$

分析 被积函数分子、分母同乘以sinx，凑微分后再换元.

解

\$\$ \\begin{array}{l} \\int \\frac {\\mathrm{d} x}{\\sin x \\sqrt {1 + \\cos x}} = \\int \\frac {\\sin x \\mathrm{d} x}{\\sin\^ {2} x \\sqrt {1 + \\cos x}} = - \\int \\frac {\\mathrm{d} (1 + \\cos x)}{\\sin\^ {2} x \\sqrt {1 + \\cos x}} \\\\ = - 2 \\int \\frac {\\mathrm{d} \\sqrt {1 + \\cos x}}{1 - \\cos\^ {2} x} \\xlongequal {\\sqrt {1 + \\cos x} = u} - 2 \\int \\frac {\\mathrm{d} u}{1 - (u \^ {2} - 1) \^ {2}} = - 2 \\int \\frac {\\mathrm{d} u}{u \^ {2} (2 - u \^ {2})} \\\\ = \\int \\left(\\frac {1}{u \^ {2}} + \\frac {1}{2 - u \^ {2}}\\right) \\mathrm{d} u = \\frac {1}{u} + \\frac {1}{2 \\sqrt {2}} \\ln \\left\| \\frac {\\sqrt {2} + u}{\\sqrt {2} - u} \\right\| + C \\\\ = \\frac {1}{\\sqrt {1 + \\cos x}} + \\frac {1}{2 \\sqrt {2}} \\ln \\left\| \\frac {\\sqrt {2} + \\sqrt {1 + \\cos x}}{\\sqrt {2} - \\sqrt {1 + \\cos x}} \\right\| + C \\end{array} \$\$

## 2.分部积分法

分部积分法是微分学中"两个函数乘积求导法则"的逆运算，该方法与换元积分法的针对性是不同的，要根据被积函数的特点选取合理的方法. 一般来说，以下任意两类函数乘积的积分宜用分部积分：

（1）幂函数（多项式，某些分式）类；

（2）指数函数（对数函数）类；

（3）三角函数（反三角函数）类；

（4）含有 $f'(x),f^{''}(x)$ 的函数类.

例7 计算积分 $\int\cos(\ln x)dx$

分析 作变量代换 $\ln x = t$ ，被积函数变为 $\cos t \cdot e^{t}$ ，故用分部积分计算.

解 令 ln $x = t$ ，则 $\mathbf{x} = e^{t}$ $dx = e^{t}dt$

$$\int\cos(\ln x)dx = \int e^{t}\cos tdt = e^{t}\sin t - \int e^{t}\sin tdt = e^{t}\sin t + e^{t}\cos t - \int e^{t}\cos tdt$$

所以

$$\int e^{t}\cos tdt = \frac{e^{t}}{2}(\sin t + \cos t) + C,$$

即

$$\int\cos(\ln x)dx = \frac{x}{2}\lbrack\sin(\ln x) + \cos(\ln x)\rbrack + C$$

评注 该题也可以不作变量代换，直接用分部积分计算. 但要留意多次使用分部积分后出现的循环.

例8 设函数f x( )的一个原函数是 $\frac{\sin x}{x}$ ，计算积分 $\int xf'(2x)dx$

分析 被积函数中含有抽象函数的导数，一般要考虑用分部积分.

解 因为 $f(x) = \left( \frac{\sin x}{x} \right)' = \frac{x\cos x - \sin x}{x^{2}}$ ，作分部积分

$$\begin{aligned}
\int xf'(2x)dx & = \frac{1}{2}xf(2x) - \frac{1}{2}\int f(2x)dx = \frac{1}{2}x \cdot \frac{2x\cos 2x - \sin 2x}{(2x)^{2}} - \frac{1}{4}\int f(2x)d2x \\
 & = \frac{1}{2}x \cdot \frac{2x\cos 2x - \sin 2x}{(2x)^{2}} - \frac{\sin 2x}{8x} + C = \frac{\cos 2x}{4} - \frac{\sin 2x}{4x} + C
\end{aligned}$$

例9 计算积分 $\int\frac{x\ln x}{\left( 1 + x^{2} \right)^{2}}$ dx .

分析 凑微分后，再作分部积分.

解

$$\begin{matrix}
\int\frac{x\ln x}{(1 + x^{2})^{2}}dx = - \frac{1}{2}\int\ln xd\frac{1}{1 + x^{2}} = - \frac{1}{2}\left\lbrack \frac{\ln x}{1 + x^{2}} - \int\frac{1}{x(1 + x^{2})}dx \right\rbrack \\
 = - \frac{\ln x}{2(1 + x^{2})} + \frac{1}{2}\int\left( \frac{1}{x} - \frac{x}{1 + x^{2}} \right)dx = - \frac{\ln x}{2(1 + x^{2})} + \frac{1}{2}\ln x - \frac{1}{4}\ln(1 + x^{2}) + C
\end{matrix}$$

评注 积分式中含有对数函数的几种情况：

● 当f (x)能凑微分，则 $\int f(x)\ln g(x)dx = \int\ln g(x)dF(x)$ 再分部积分；

$\int\frac{f(\ln x)}{x}dx = \int f(\ln x)d\ln x$ ，凑微分（或换元）后再积分；

$\int f(\ln x)dx$ ，令 $t = \ln x$ ，换元后再积分.

例10 计算积分 $\int\frac{x\ln(x + \sqrt{1 + x^{2}})}{(1 - x^{2})^{2}}dx$

分析 将 $f(x) = \frac{x}{(1 - x^{2})^{2}}$ 凑到微分符号后作分部积分.

解

$$\begin{matrix}
\int\frac{x\ln(x + \sqrt{1 + x^{2}})}{(1 - x^{2})^{2}}dx = \frac{1}{2}\int\ln(x + \sqrt{1 + x^{2}})d\frac{1}{1 - x^{2}} \\
 = \frac{1}{2}\ln(x + \sqrt{1 + x^{2}})\frac{1}{1 - x^{2}} - \frac{1}{2}\int\frac{1}{1 - x^{2}} \cdot \frac{1}{\sqrt{1 + x^{2}}}dx \\
\underline{\underline{x = \tan t}}\quad\frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{2}\int\frac{1}{1 - \tan^{2}t} \cdot \frac{1}{\sec t} \cdot \sec^{2}tdt \\
 = \frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{2}\int\frac{\cos t}{1 - 2\sin^{2}t}dt = \frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{2\sqrt{2}}\int\frac{d\sqrt{2}\sin t}{1 - 2\sin^{2}t} \\
 = \frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{4\sqrt{2}}\ln\frac{1 + \sqrt{2}\sin t}{1 - \sqrt{2}\sin t} + C = \frac{\ln(x + \sqrt{1 + x^{2}})}{2(1 - x^{2})} - \frac{1}{4\sqrt{2}}\ln\frac{\sqrt{1 + x^{2}} + \sqrt{2}x}{\sqrt{1 + x^{2}} - \sqrt{2}x} + C.
\end{matrix}$$

例 11 设 $f(\sin^{2}x) = \frac{x}{\sin x}$ , 求 $\int\frac{\sqrt{x}}{\sqrt{1 - x}}f(x)dx.$

分析 先求函数表达式，代入被积函数中再计算积分.

解 令 $u = \sin^{2}x,$ 则 , $\sin x = \sqrt{u}$ $x = \arcsin\sqrt{u},\  \Rightarrow f(x) = \frac{\arcsin\sqrt{x}}{\sqrt{x}}$

所以 \$\\int \\begin{array} { c } { { \\displaystyle { \\int } { \\frac { { \\sqrt { x } } } { \\sqrt { 1 - x } } } f ( x ) \\mathrm { d } x = \\displaystyle { \\int } { \\frac { \\arcsin { \\sqrt { x } } } { \\sqrt { 1 - x } } } \\mathrm { d } x = - 2 \\displaystyle { \\int } \\arcsin { \\sqrt { x } } \\mathrm { d } { \\sqrt { 1 - x } } } \\\\ { = - 2 { \\sqrt { 1 - x } } \\arcsin { \\sqrt { x } } + 2 { \\displaystyle { \\int } { \\sqrt { 1 - x } } } \\cdot { \\frac { 1 } { \\sqrt { 1 - x } } } \\mathrm { d } { \\sqrt { x } } } \\\\ { = - 2 { \\sqrt { 1 - x } } \\arcsin { \\sqrt { x } } + 2 { \\sqrt { x } } + C } \\end{array} }\$

评注 积分式中含有反三角 $EF_{1}$ 数 arcsinx、 arctanx 的几种情况：

（1）当f (x)能凑微分，则 $\int f(x)\arctan g(x)dx = \int\arctan g(x)dF(x)$ 再分部积分；

（2）当f (x)不能凑微分，则令 $\mathbf{\nabla} \cdot t = \arctan g(x)$ ，换元后，化简被积函数再积分.

例12 计算积分 $\int\frac{\sqrt{x - 1}\arctan\sqrt{x - 1}}{x}dx.$

分析 按上例提供的方法，可得到几种不同的解法.

解 方法 1 令 $\cdot t = \arctan\sqrt{x - 1}$ , 则 $\sqrt{x - 1} = \tan t,\ x = \sec^{2}t,dx = 2\sec^{2}t\tan tdt$

$$\begin{aligned}
\text{原式} & = \int\frac{\tan t \cdot t}{\sec^{2}t} \cdot 2\sec^{2}t\tan tdt = 2\int t\tan^{2}tdt = 2\int(t\sec^{2}t - t)dt \\
 & = - t^{2} + 2\int td\tan t \\
 & = - t^{2} + 2t\tan t + 2\ln|\cos t| + C \\
 & = - (\arctan\sqrt{x - 1})^{2} + 2\sqrt{x - 1}\arctan\sqrt{x - 1} - \ln x + C
\end{aligned}$$

方法 2 因 $\int\frac{\sqrt{x - 1}}{x}dx\overset{\sqrt{x - 1} = t}{=}\int\frac{2t^{2}}{t^{2} + 1}dt = \int\left( 2 - \frac{2}{t^{2} + 1} \right)dt = 2t - 2\arctan t + C$