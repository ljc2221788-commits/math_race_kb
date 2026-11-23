chars=11570 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 概率论与数理统计 | part=1/5
<!-- src_book=《大学数学竞赛指导》 | volume=vol2 | chapter=# 概率论与数理统计 -->
# 概率论与数理统计

第5部分

大学数学竞赛指导

第 17 讲 随机事件的概率

第18讲 随机变量与数字特征

第19讲 数理统计

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId28.jpg){width="6.0in" height="6.06847331583552in"}

## 随机事件的概率

第 17 讲

大学数学竞赛指导

例17.1 $n$ 个人站成一列，其中有甲、乙两人，问夹在甲和乙之间，恰有 $r$ 个人的概率是多少？如果他们不是站成一列而是站成一圆圈，试证这个概率与 $r$ 无关.

解 $n$ 个人站成一列，其排法共有 $n!$ 种，甲、乙两人的站法有 $2C_{n - r - 1}^{1}$ 种，甲、乙固定后，其余 $n - 2$ 个人有 $(n - 2)!$ 种排法，故所求概率为

$$\frac{2C_{n - r - 1}^{1}(n - 2)!}{n!} = \frac{2(n - r - 1)}{n(n - 1)}.$$

若站成一圆圈, 则考虑到对称性, 可固定任一人, 例如, 甲的位置, 这时总排法有 $(n - 1)$ ! 种. 设 $r < \frac{n - 2}{2}$ , 则乙有两个位置, 其余 $n - 2$ 人有 $(n - 2)$ ! 种排法, 故所求概率为

$$\frac{2(n - 2)!}{(n - 1)!} = \frac{2}{n - 1}.$$

若限制由甲到乙沿逆(或顺)时针方向有 r 个人, 则概率为

$$\frac{(n - 2)!}{(n - 1)!} = \frac{1}{n - 1}.$$

例17.2 把 $n$ 根同样长的棒都分成长度为1与2之比的两根小棒，然后把 $2n$ 根小棒任意分成 $n$ 对，每对又接成一根"新棒".求：

(1) 全部新棒都是原来分开的两根小棒相接的概率；

(2) 全部新棒的长度与原来的长度一样的概率.

解 （1）2n 根分成 n 对时，共有 $\frac{(2n)!}{2!\cdots 2!} = \frac{(2n)!}{2^{n}}$ 种分法，有利场合数为 n！, 故所求概率为

$$\frac{n!}{(2n)!/2^{n}} = \frac{1}{(2n - 1)(2n - 3)\cdots 3 \cdot 1} = \frac{1}{(2n - 1)!!}.$$

## (2) 有利场合数

第一对：长的有 n 种拿法，短的也有 n 种拿法.

第二对：长短各有 n-1 种拿法，...，故有利场合数为 $n!$ n！，所求概率为

$$\frac{n!n!}{(2n)!/2^{n}} = \frac{n!}{(2n - 1)!!}.$$

例17.3 一个人把6根草紧握在手中，仅露出它们的头和尾，然后请另一个人把6个头两两相接，6个尾也两两相接.求放开手后6根草恰巧连成一个环的概率.把结果推广到 $2n$ 根草的情形.

解 只考虑 6 个头(或 6 个尾)就行了. 6 个头两两相接共有 $5 \times 3 \times 1$ 种接法, 有利场合数: $4 \times 2$ 种, 所求概率为 8/15.

2n 根草的情形时,所求概率为

$$\frac{(2n - 2)(2n - 4)\cdots 2}{(2n - 1)(2n - 3)\cdots 3 \cdot 1} = \frac{(2n - 2)!!}{(2n - 1)!!}.$$

例17.4 某家有四个女孩,她们去洗碗.在打破的四个碗中有三个是最小的女孩打破的,因此大家都说她最笨拙.她是否有理由申辩这完全是碰巧?

解 设 $A = \{$ 某一个女孩打破三个或四个 $\}$ , $B = \{$ 指定一个女孩打破三个或四个 $\}$ . 显然, 若随机性成立 (碰巧), 则有

$$P(A) = 4P(B),$$

而

$$P(B) = \frac{C_{4}^{3}C_{3}^{1} + C_{4}^{4}}{4^{4}} = \frac{12 + 1}{256} = \frac{13}{256} = 0.05078,$$

$$P(A) = \frac{13}{64} = 0.2032.$$

因此，在已知打破四个碗的情况下，即使假定纯属随机，其中某一个打破三个或三个以上的概率仍高达 $20\%$ 。从这一点看，没有理由否定随机性，因而没有理由认为小女孩笨。但从另一方面看，在纯随机性的假定下，最小女孩打破三个或三个以上的概率只略高于0.05，因此，似乎有理由认为小女孩笨些。

例17.5 有三名围棋选手甲，乙，丙按下列规则参加循环赛：先是甲与乙比赛，取胜者与丙比赛，新的得胜者再与前次比赛的失败者比赛，如此下去。如果某选手连胜两次，则比赛告终。

(1) 如果三名选手棋艺相当,问每人得冠军的概率各是多少?

(2) 如果第一轮甲胜, 则甲, 乙, 丙分获冠军的概率是多少?

解（1）用 $A$ 表示在一局比赛中甲胜， $B$ 表示乙胜， $C$ 表示丙胜，则甲最后胜出的情况是

$$AA \cup ACBAA \cup ACBACBAA \cup ACBACBACBAA \cup \ldots$$

或

BCAA ∪ BCABCAA ∪ BCABCABCAA ∪ ...

故甲最后胜出的概率为

$$\begin{aligned}
P_{A} & = P(AA \cup ACBAA \cup ACBACBAA \cup \ldots) \\
 & + P(BCAA \cup BCABCAA \cup \ldots) \\
 & = \left( \frac{1}{2^{2}} + \frac{1}{2^{5}} + \frac{1}{2^{8}} + \ldots \right) + \left( \frac{1}{2^{4}} + \frac{1}{2^{7}} + \frac{1}{2^{10}} + \ldots \right) \\
 & = \frac{\frac{1}{2^{2}}}{1 - \frac{1}{2^{3}}} + \frac{\frac{1}{2^{4}}}{1 - \frac{1}{2^{3}}} = \frac{2}{7} + \frac{1}{14} = \frac{5}{14}.
\end{aligned}$$

同理，

$$P_{B} = \frac{5}{14},\quad P_{C} = 1 - \frac{5}{14} - \frac{5}{14} = \frac{2}{7}.$$

(2) 若第一轮甲胜, 则

$$P_{A} = \frac{2/7}{1/2} = \frac{4}{7},\quad P_{C} = \frac{2}{7},\quad P_{B} = \frac{1}{7}.$$

例 17.6 盒子中有 n 个球, 其编号分别为 $1,2,\cdots,n$ . 先从盒子中任取一个球出来, 如果是 1 号球则放回盒子中去, 否则就不放回盒子中; 然后, 再任取一个球出来, 若第二次取到的是 $k(1 \leq k \leq n)$ 号球, 求第一次取到 1 号球的概率.

解 设 $A = \{$ 第一次取到1号球 $\}$ , $B = \{$ 第二次取到 $k$ 号球 $\}$ , $C = \{$ 第一次取到 $k$ 号球 $\}$ , 则有 $P(A) = \frac{1}{n}$ .

(1) 当 k=1 时, 因为

$$\begin{aligned}
P(B) & = P(B \mid A)P(A) + P(B \mid \overline{A})P(\overline{A}) \\
 & = \frac{1}{n} \cdot \frac{1}{n} + \frac{1}{n - 1} \cdot \frac{n - 1}{n} = \frac{n + 1}{n^{2}},
\end{aligned}$$

所以

$$P(A \mid B) = \frac{P(B \mid A)P(A)}{P(B)} = \frac{1}{n} \cdot \frac{1}{n}/\frac{n + 1}{n^{2}} = \frac{1}{n + 1}.$$

(2) 当 $k \neq 1$ 时, 因为

$$\begin{aligned}
P(B) & = P(B \mid A)P(A) + P(B \mid \overline{A}C)P(\overline{A}C) + P(B \mid \overline{A}\overline{C})P(\overline{A}\overline{C}) \\
 & = \frac{1}{n} \cdot \frac{1}{n} + 0 \cdot \frac{1}{n - 1} + \frac{1}{n - 1} \cdot \frac{n - 2}{n} = \frac{n^{2} - n - 1}{n^{2}(n - 1)},
\end{aligned}$$

所以

$$P(A \mid B) = \frac{P(B \mid A)P(A)}{P(B)} = \frac{1}{n} \cdot \frac{1}{n}/\frac{n^{2} - n - 1}{n^{2}(n - 1)} = \frac{n - 1}{n^{2} - n - 1}.$$

例17.7 甲、乙两坦克的首发命中率均为0.8，经修正后的第二发命中率均为0.95，敌目标被一发炮弹击中而被击毁的概率为0.2，被两发炮弹击中而击毁的概率为0.5，被三发炮弹击中必定被击毁。在战斗中，甲、乙两坦克分别向敌同一目标发射了两发炮弹，求敌目标被击毁的概率。

解 设 $A = \{$ 敌目标被击毁 $\},B_{i} = \{$ 敌目标恰被 $i$ 发炮弹击中 $\},i = 0,1,2,3,4,$ 则

$$P(B_{0}) = 0.2 \times 0.05 \times 0.2 \times 0.05 = 0.0001,$$

$$\begin{aligned}
P(B_{1}) & = (0.8 \times 0.05 \times 0.2 \times 0.05 + 0.2 \times 0.95 \times 0.2 \times 0.05) \times 2 \\
 & = 0.0046,
\end{aligned}$$

$$\begin{aligned}
P(B_{2}) & = (0.8 \times 0.95 \times 0.2 \times 0.05 + 0.8 \times 0.95 \times 0.05 \times 0.2) \\
 & \quad \times 2 + 0.8 \times 0.8 \times 0.05 \times 0.05 + 0.2 \times 0.2 \times 0.95 \times 0.95 \\
 & = 0.0681,
\end{aligned}$$

$$\begin{aligned}
P(B_{3}) & = 0.8 \times 0.95 \times 0.8 \times 0.05 \times 2 + 0.8 \times 0.95 \times 0.2 \times 0.95 \times 2 \\
 & = 0.349,
\end{aligned}$$

$$P(B_{4}) = 0.8 \times 0.95 \times 0.8 \times 0.95 = 0.5776,$$

由全概率公式有

$$\begin{aligned}
P(A) & = \sum_{i = 0}^{4}P(A \mid B_{i})P(B_{i}) = 0 + 0.2 \times 0.0046 + 0.5 \times 0.0681 \\
 & + 1 \times 0.3496 + 1 \times 0.5776 = 0.96217.
\end{aligned}$$

例 17.8（传球问题） r 个人相互传球，球从甲手中传出，每次传球时，传球者等可能地把球传给其余 r-1 个人中的任何一个。求：

(1) 传了 n 次球, 球仍没有回到甲手里的概率;

(2) 传了 n 次球 $(n < r - 1)$ ，没有一个人接到过两次球的概率；

(3) 第 n 次传球时仍由甲手中传出的概率.

解 (1) $p_{1}(n) = \frac{(r - 2)^{n - 2}}{(r - 1)^{n - 1}}.$

$$p_{2}(n) = \frac{(r - 2)(r - 3)\cdots(r - n)}{(r - 1)^{n - 1}}.$$

(3) 记 $A_{n} = \{\text{第 }n\text{ 次传球时仍由甲手中传出}\}$ , 要求 $P(A_{n})$ , 为此记 $p_{n} = P(A_{n})$ . 若 $A_{n}$ 发生, $A_{n + 1}$ 就不可能发生, 即 $P(A_{n + 1} \mid A_{n}) = 0$ , 而 $P(A_{n + 1} \mid {\overline{A}}_{n}) = \frac{1}{r - 1}$ . 由全概率公式

$$\begin{aligned}
P(A_{n + 1}) & = P(A_{n + 1} \mid A_{n})P(A_{n}) + P(A_{n + 1} \mid {\overline{A}}_{n})P({\overline{A}}_{n}) \\
 & = 0 + \frac{1}{r - 1}(1 - p_{n}),
\end{aligned}$$

即

$$p_{n + 1} = \frac{1}{r - 1}(1 - p_{n}),\quad n = 1,2,\ldots.$$

由 $p_{1} = 1$ ，可得

$$p_{2} = \frac{1}{r - 1}(1 - p_{1}) = 0,$$

$$p_{3} = \frac{1}{r - 1}(1 - p_{2}) = \frac{1}{r - 1},$$

$$p_{4} = \frac{1}{r - 1}(1 - p_{3}) = \frac{1}{r - 1} - \frac{1}{(r - 1)^{2}},$$

$$p_{n} = \frac{1}{r - 1} - \frac{1}{(r - 1)^{2}} + \frac{1}{(r - 1)^{3}} - \frac{1}{(r - 1)^{4}} + \ldots + ( - 1)^{n - 1}\frac{1}{(r - 1)^{n - 2}},$$

所以 $p_{n} = \frac{1}{r}\left\lbrack 1 - \left( \frac{1}{r - 1} \right)^{n - 2} \right\rbrack.$

例17.9 甲、乙两人比赛射击，每个回合射击中取胜者得1分，假设每个回合射击中，甲胜的概率为 $\alpha$ ，乙胜的概率为 $\beta(\alpha + \beta = 1)$ ，比赛进行到一人比另一人多2分为止，多2分者最终获胜.求甲、乙最终获胜的概率.比赛是否有可能无限地一直进行下去？

解 设 $A = \{\text{甲最终获胜}\},B = \{\text{乙最终获胜}\}$ . 由于决定胜负的关键是多得2分, 因此分析前两次的比赛结果十分重要. 在前两次比赛中, 若"甲连胜两个回合", 记为 $C_{1}$ , 则 $P(A|C_{1}) = 1$ ; 若"乙连胜两个回合", 记为 $C_{2}$ , 则 $P(A|C_{2}) = 0$ ; 若"甲、乙各胜一个回合", 记为 $C_{3}$ , 则前两个回合打平, 从第三回合起, 比赛好像从头开始一样, 所以 $P(A|C_{3}) = P(A)$ . 显然

$$P(C_{1}) = \alpha^{2},\quad P(C_{2}) = \beta^{2},\quad P(C_{3}) = 2\alpha\beta.$$

由全概率公式

$$\begin{aligned}
P(A) & = P(A \mid C_{1})P(C_{1}) + P(A \mid C_{2})P(C_{2}) + P(A \mid C_{3})P(C_{3}) \\
 & = \alpha^{2} + 0 + 2\alpha\beta P(A),
\end{aligned}$$

得 $P(A) = \frac{\alpha^{2}}{1 - 2\alpha\beta}$ . 同理有

$$\begin{aligned}
P(B) & = P(B \mid C_{1})P(C_{1}) + P(B \mid C_{2})P(C_{2}) + P(B \mid C_{3})P(C_{3}) \\
 & = 0 + \beta^{2} + 2\alpha\beta P(B),
\end{aligned}$$

可得 $P(B) = \frac{\beta^{2}}{1 - 2\alpha\beta}$ . 因

$$P(A) + P(B) = \frac{\alpha^{2} + \beta^{2}}{1 - 2\alpha\beta} = \frac{(\alpha + \beta)^{2} - 2\alpha\beta}{1 - 2\alpha\beta} = 1,$$

所以以概率为1地相信：比赛不会无限地一直进行下去，或甲最终获胜，或乙最终获胜.

## 随机变量与数字特征 第18讲

例18.1 某厂有一批产品，共10000件，须经检验后方可出厂，按规定标准，次品率 $p$ 不得超过 $1\%$ ，今在其中随机抽取100件进行检查，结果发现有2件次品，问这批产品能否出厂？

解 提出假设

H:该批产品的次品率 $p = 1\%$ ,

则在 $H$ 之下，10000件产品中有次品100件.设 $X$ 为所抽取的100件产品中的次品数，则在 $H$ 之下，有

$$P\{ X = k\} = \frac{C_{100}^{k}C_{9900}^{100 - k}}{C_{10000}^{100}} \approx C_{100}^{k}\left( \frac{1}{100} \right)^{k}\left( \frac{99}{100} \right)^{100 - k} \approx \frac{e^{- 1}}{k!},$$

$k = 0,1,2,\cdots,100,$

而次品数不低于2件的概率为

$$\begin{aligned}
P\{ X \geq 2\} & = 1 - P\{ X = 0\} - P\{ X = 1\} \\
 & \approx 1 - e^{- 1} - e^{- 1} = 0.264.
\end{aligned}$$

概率为 0.264 的事件不能算是小概率事件, 因而抽样结果没有提供不利于 H 成立的显著证据, 故不能拒绝 H. 但要接受 H 也有点说不过去, 我们可以根据该厂以往产品的质量情况来作出推断, 即该厂以往的产品质量一直比较好, 这批产品可以出厂; 如果以往产品质量较差, 则还要作进一步的抽样检查.

例18.2 在伯努利(Bernoulli)试验中成功的概率为 $p$ ，在 $m$ 次成功的试验中达到满意结果的条件概率为

$$G(m) = 1 - \left( 1 - \frac{1}{\omega} \right)^{m}$$

而试验不成功时不可能有满意结果. 求：为了获得满意结果而必须进行的试验次数 $X$ 的分布律.

解 设 $P_{n}(A)$ 为在 $n$ 次试验后达到满意结果的概率, $Y$ 为在 $n$ 次试验中的成功次数, 则有

$$\begin{aligned}
P_{n}(A) & = \sum_{m = 0}^{n}P_{n}(A \mid Y = m)P(Y = m) = \sum_{m = 0}^{n}G(m)C_{n}^{m}p^{m}(1 - p)^{n - m} \\
 & = \sum_{m = 0}^{n}\left\lbrack 1 - \left( 1 - \frac{1}{\omega} \right)^{m} \right\rbrack C_{n}^{m}p^{m}(1 - p)^{n - m} \\
 & = 1 - \sum_{m = 0}^{n}C_{n}^{m}\left\lbrack \left( 1 - \frac{1}{\omega} \right)p \right\rbrack^{m}(1 - p)^{n - m} \\
 & = 1 - \left\lbrack \left( 1 - \frac{1}{\omega} \right)p + 1 - p \right\rbrack^{n} = 1 - \left( 1 - \frac{p}{\omega} \right)^{n}.
\end{aligned}$$

所以

$$P\{ X = n\} = P_{n}(A) - P_{n - 1}(A) = \left( 1 - \frac{p}{\omega} \right)^{n - 1}\frac{p}{\omega},\quad n = 1,2,\ldots,$$

即 X 服从参数为 $p/\omega$ 的几何分布.

例18.3 某设备在 $t = 0$ 时开始工作，在工作中可能会受到外界的各种随机冲击，假定在 $(0,t)$ 时间内设备受到外界冲击的次数 $N_{t}$ 服从泊松（Possion）分布，即

$$P\{ N_{t} = k\} = \frac{(\lambda t)^{k}}{k!}e^{- \lambda t},\quad k = 0,1,2,\ldots,$$

如果该设备能经受住外界的若干次冲击, 当第 r 次冲击发生时设备才会失效. 以 X 表示该设备的使用寿命, 求 X 的概率密度以及该设备的平均使用寿命.

解 $X$ 就是第 $\mathbf{r}$ 次冲击发生的时间，它的可靠度函数为

$$\begin{aligned}
 & R(t) = P\{ X > t\} = P\{\text{在}(0,t)\text{内出现的冲击次数不超过}r - 1\} \\
 & \quad\quad = \sum_{i = 0}^{r - 1}P\{ N_{t} = i\} = e^{- \lambda t}\sum_{i = 0}^{r - 1}\frac{(\lambda t)^{i}}{i!}.
\end{aligned}$$

$X$ 的密度为

$$\begin{aligned}
f(t) & = - R'(t) = - \left\lbrack - \lambda e^{- \lambda t}\sum_{i = 0}^{r - 1}\frac{(\lambda t)^{i}}{i!} + e^{- \lambda t}\sum_{i = 0}^{r - 1}\frac{i\lambda(\lambda t)^{i - 1}}{i!} \right\rbrack \\
 & = \lambda e^{- \lambda t}\left\lbrack \sum_{i = 0}^{r - 1}\frac{(\lambda t)^{i}}{i!} - \sum_{i = 1}^{r - 1}\frac{(\lambda t)^{i - 1}}{(i - 1)!} \right\rbrack = \lambda e^{- \lambda t}\frac{(\lambda t)^{r - 1}}{(r - 1)!},
\end{aligned}$$

所以

$$f(t) = \left\{ \begin{matrix}
\frac{\lambda^{r}}{\Gamma(r)}t^{r - 1}e^{- \lambda t}, & t > 0, \\
0, & t \leq 0.
\end{matrix} \right.\ $$

其中， $\Gamma(r) = (r - 1)!$ ，因此X服从参数为 $(r,\lambda)$ 的 $\Gamma$ 分布，记为 $X \sim \Gamma(r,\lambda)$ .

$X$ 的平均使用寿命为

$$EX = \int_{0}^{\infty}t\frac{\lambda^{r}}{\Gamma(r)}t^{r - 1}e^{- \lambda t}dt = \frac{\lambda^{r}\Gamma(r + 1)}{\lambda^{r + 1}\Gamma(r)}\int_{0}^{\infty}\frac{\lambda^{r + 1}}{\Gamma(r + 1)}t^{(r + 1) - 1}e^{- \lambda t}dt = \frac{r}{\lambda}.$$

注 当 r=1 时为指数分布, 可记为 $X \sim \Gamma(1,\lambda)$ .

例18.4 通过点 $(0,l)$ 任意作一直线. 求由坐标原点到该直线的距离 $X$ 的概率密度.

解 角度 $\varphi$ 是在区间 $(0,\pi)$ 内服从均匀分布的随机变量，从坐标原点到直线的距离 $X = l\cos\varphi$ （如图18.1所示）. 由公式

$$f_{X}(x) = f_{\varphi}\lbrack\psi(x)\rbrack|\psi'(x)|,$$

其中，

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId33.jpg){width="6.0in" height="5.25in"}

$$\psi(x) = \arccos\frac{x}{l},\quad|\psi'(x)| = \frac{1}{l\sqrt{1 - \left( \frac{x}{l} \right)^{2}}},$$

$$f_{\varphi}(\varphi) = \left\{ \begin{matrix}
\frac{1}{\pi}, & 0 \leq \varphi \leq \pi, \\
0, & \text{其他}.
\end{matrix} \right.\ $$

图18.1

最后有

$$f_{X}(x) = \left\{ \begin{matrix}
\frac{1}{\pi\sqrt{l^{2} - x^{2}}}, & |x| < l, \\
0, & |x| \geq l.
\end{matrix} \right.\ $$

例 18.5 在圆周上任取三点 A, B, C, 求 $\bigtriangleup ABC$ 为锐角三角形的概率.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId36.jpg){width="6.0in" height="5.568861548556431in"}