---
id: M2-03
tags: [M2-03, M2-02, M3-01]
source: 大学生数学竞赛教程
chapter: 第2章 §2.2-§2.3 不等式证明与中值定理应用
examples: [例25-45]
difficulty: 困难
quality: ★★★
---

# 不等式证明六方法与凸函数 Jensen 不等式

## 核心内容

不等式证明是竞赛压轴题的核心考点，需要灵活运用微分学、中值定理、Taylor 展开、极值、凸凹性等多种工具。Jensen 不等式（凸函数）是统一框架。

## 公式速查表

| 公式 | 适用条件 | 用途 |
|------|---------|------|
| $\ln x \le x - 1$ | $x > 0$ | 基本不等式（等号 $x=1$） |
| $e^x \ge 1+x$ | $x \ge -1$ | 基本不等式（等号 $x=0$） |
| $\sin x < x$ | $x > 0$ | 三角不等式 |
| $\frac{a_1+\cdots+a_n}{n} \ge \sqrt[n]{a_1\cdots a_n}$ | $a_i > 0$ | AM-GM（凸性推论） |
| $\sum a_i^2 \ge (\sum a_i)^2/n$ | $a_i \in \mathbb{R}$ | Cauchy-Schwarz / 方差非负 |
| $\int fg \le \left(\int f^p\right)^{1/p}\left(\int g^q\right)^{1/q}$ | $\frac1p+\frac1q=1$ | 赫尔德不等式 |
| $\varphi\left(\frac1n\sum x_i\right) \le \frac1n\sum\varphi(x_i)$ | $\varphi$ 凸 | Jensen 不等式 |
| $\left|\int_0^1 f - \frac{f(0)+f(1)}{2}\right| \le \frac{M}{12}$ | $|f''| \le M$ | Taylor 积分估计 |

## 方法决策树

```
不等式证明问题
│
├─ 不等式两端是同一函数 f(x) ≥ g(x)？
│  ├─ 是 → 构造 h(x) = f(x) - g(x)，证 h ≥ 0
│  │  ├─ h' 符号明确 → 单调性法（求导判号）
│  │  ├─ h 有驻点 → 极值法（求最小值）
│  │  └─ h 在 x₀ 处取值已知 → Taylor 展开估计
│  └─ 否 → 继续
│
├─ 不等式含积分 ∫f ≥ ∫g？
│  ├─ f - g 符号明确 → 直接比较（放大缩小）
│  ├─ 符号不明 → 中值定理法（取中值点）
│  └─ 局部估计 → Taylor 展开 + 积分余项控制
│
├─ 不等式对称（f(x)+f(y) ≥ 2f((x+y)/2)）？
│  └─ Jensen 不等式（需先证凸/凹性）
│
├─ 不等式含乘积 fg？
│  └─ 取对数 → 和形式 → 上述方法
│
└─ 不等式涉及均值？
   └─ AM-GM / Cauchy-Schwarz / 赫尔德
```

## 方法要点

### 1. 六方法总结（评注）

| 方法 | 适用场景 | 核心思想 |
|------|---------|---------|
| 导数定义 | 线性/仿射不等式 | $f(b) \le f(a) + f'(a)(b-a)$（凸） |
| 中值定理 | 含 $f(b)-f(a)$ 型 | $\frac{f(b)-f(a)}{b-a} = f'(\xi)$ |
| 单调性 | 单变量函数比较 | 求导判号 |
| Taylor 展开 | 高阶精度 | 余项控制 |
| 极值 | 最值型不等式 | 驻点 + Hesse |
| 凸凹性 | 积分/均值不等式 | Jensen |

### 2. 凸函数 Jensen 不等式

**定理**：若 $\varphi$ 凸（$\varphi'' \ge 0$），则：
$$\varphi\left(\frac{x_1+\cdots+x_n}{n}\right) \le \frac{\varphi(x_1)+\cdots+\varphi(x_n)}{n}$$

**积分形式**：$\frac{1}{b-a}\int_a^b \varphi(f(x))dx \ge \varphi\left(\frac{1}{b-a}\int_a^b f(x)dx\right)$（$\varphi$ 凸）。

**例44**（赫尔德不等式）：$p, q > 1$, $\frac{1}{p}+\frac{1}{q}=1$：
$$\int fg \le \left(\int f^p\right)^{1/p}\left(\int g^q\right)^{1/q}$$
**证明**（Jensen）：$\ln t$ 凹 → $\ln(ab) \le \frac{a^p}{p} + \frac{b^q}{q}$（Young 不等式）→ 积分。

**例45**（比较函数大小）：$f(x) = \frac{x-1}{\ln x}$（$x > 0, x \ne 1$）。
几何平均 $\le$ 算术平均：$\sqrt{x \cdot 1} \le \frac{x+1}{2}$ → $\sqrt{x} \le \frac{x-1}{\ln x} \le \frac{x+1}{2}$。
**证明**（凸性）：$\ln x$ 凹 → 弦在曲线下方 → $\ln x \le \frac{x-1}{1} - \frac{x-1}{x}\ln x$... 
更直接：$f(x)$ 在 $x=1$ 处 $=1$（洛必达），$f'(x) = \frac{\ln x - 1 + 1/x}{(\ln x)^2}$。
$x > 1$：$f'(x) > 0$（$f$ 递增）；$0 < x < 1$：$f'(x) < 0$。
→ $1 \le f(x) \le \frac{x+1}{2}$（$x > 1$ 时）。

### 3. 单调性法证不等式

**例25**：$f(x) = x\ln x$（$x > 0$）。$f'(x) = \ln x + 1$。
$x < \frac{1}{e}$：$f' < 0$；$x > \frac{1}{e}$：$f' > 0$。
→ $f_{\min} = f(\frac{1}{e}) = -\frac{1}{e}$。
→ $x\ln x \ge -\frac{1}{e}$。

### 4. Taylor 展开法

**例26**：$e^x \ge 1 + x + \frac{x^2}{2}$（$x \ge 0$）。
Taylor：$e^x = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}e^{\xi}$（$\xi \in (0,x)$）→ 余项 $\ge 0$。

**例49**（积分估计）：$f$ 二阶可导，$|f''| \le M$：
$$\left|\int_0^1 f dx - \frac{f(0)+f(1)}{2}\right| \le \frac{M}{12}$$
Taylor 中点展开 + 积分估计。

### 5. 中值定理法

**例31**（Taylor 近似解）：$f(x) = x^3 - x - 1$，求正根近似。
$f(1) = -1, f(2) = 1$ → 根 $\xi \in (1,2)$。
$f'(x) = 3x^2 - 1$，$f''(x) = 6x$。
Taylor：$f(\xi) \approx f(1) + f'(1)(\xi-1) + \frac{f''(1)}{2}(\xi-1)^2 = 0$。
$-1 + 2(\xi-1) + 3(\xi-1)^2 = 0$ → $3t^2+2t-1=0$（$t = \xi-1$）→ $t = \frac{1}{3}$ → $\xi \approx \frac{4}{3}$。

### 6. 极值法

**例32-33**（驻点极值判定）：
$f_x = f_y = 0$ → Hesse 矩阵 → 正定/负定/不定。
不可导点：分段讨论 + 单变量极值判定。

**例34**（$n$ 阶导数判定极值/拐点）：
$f^{(k)}(x_0) = 0$（$k$ 为奇数）→ $f^{(k)}$ 在 $x_0$ 处变号 → 拐点。
$f^{(k)}(x_0) \ne 0$（$k$ 为偶数）→ 极值（$f^{(k)} > 0$ 极小，$< 0$ 极大）。
$f^{(k)}(x_0) = 0$（$k$ 为偶数）→ 需更高阶。

### 7. 有界性证明

**例35**：$f(x) = \frac{x}{1+x^2}$（$x > 0$）。
$f'(x) = \frac{1-x^2}{(1+x^2)^2}$ → $x = 1$ 处极大 → $f_{\max} = \frac{1}{2}$。
→ $0 < f(x) \le \frac{1}{2}$。

### 8. 不等式集合（例36-38）

- $\ln x \le x - 1$（$x > 0$）：$f(x) = \ln x - x + 1$，$f'(x) = \frac{1}{x}-1$，$x=1$ 处极大 $f(1)=0$。
- $e^x \ge 1+x$（$x \ge -1$）：$f(x) = e^x - 1 - x$，$f'(x) = e^x - 1$，$x=0$ 处极小 $f(0)=0$。
- $\sin x < x$（$x > 0$）：$f(x) = x - \sin x$，$f'(x) = 1-\cos x \ge 0$，$f(0)=0$。

## 典型例题

**例40**（二阶导数估计下三角形面积不等式）：
$f$ 二阶可导，$f(0)=0, f(1)=1, f''(x) \le M$。
证明：$\int_0^1 f(x) dx \ge \frac{1}{2} - \frac{M}{12}$。
Taylor：$f(x) = x + \frac{f''(\xi)}{2}x(1-x) \ge x - \frac{M}{2}x(1-x)$（$f'' \le M$）。
积分：$\int_0^1 x dx - \frac{M}{2}\int_0^1 x(1-x)dx = \frac{1}{2} - \frac{M}{2}\cdot\frac{1}{6} = \frac{1}{2} - \frac{M}{12}$。

**例44**（Jensen → 赫尔德）：
$\frac{1}{p}+\frac{1}{q}=1$ → Young：$ab \le \frac{a^p}{p} + \frac{b^q}{q}$。
取 $a = \frac{|f|}{\|f\|_p}, b = \frac{|g|}{\|g\|_q}$ → 积分 → 赫尔德不等式。

**例45**（比较 $f$ 与 $\sqrt{x}$）：
$\frac{x-1}{\ln x} \ge \sqrt{x}$（$x > 1$）。
等价于 $2(x-1) \ge \sqrt{x}\ln x$（$x > 1$）。
令 $t = \sqrt{x}$：$2(t^2-1) \ge t\ln t^2 = 2t\ln t$ → $t^2-1 \ge t\ln t$。
$f(t) = t^2-1-t\ln t$，$f'(t) = 2t - \ln t - 1$，$f'(1)=1>0$，$f(1)=0$ → $f \ge 0$。✓

## 常见错误清单

| 错误 | 正确做法 |
|------|---------|
| 证 $f(x) \ge g(x)$ 时直接代入个别值 | 需证对所有 $x$ 成立，应构造差值函数并证其最小值 $\ge 0$ |
| Taylor 展开时忽略余项 | 必须写余项 $R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}x^{n+1}$ 并估计其符号 |
| Jensen 不等式直接套用未验证凸性 | 先证 $\varphi''(x) \ge 0$（或 $\le 0$），再使用 Jensen |
| 赫尔德不等式中 $p, q$ 关系记错 | 必须满足 $\frac1p + \frac1q = 1$，即 $q = \frac{p}{p-1}$ |
| 凸函数用"二阶导 $\ge 0$"但未检查定义域 | $f''$ 在定义域内必须存在且 $\ge 0$，分段函数需逐段验证 |
| 极值法忽略边界点 | 闭区间最值需比较驻点与边界值；无界域需比较无穷远极限 |

## 竞赛关联

- 不等式证明是竞赛压轴题核心考点
- Jensen 不等式是统一框架（凸函数 → 均值/积分不等式）
- 与中值定理（M2-02）、Taylor 展开（M1-02）、极值（M4-03）交叉
- 凸函数判定（$f'' \ge 0$）是基础
- 不等式证明的六方法需灵活组合使用
