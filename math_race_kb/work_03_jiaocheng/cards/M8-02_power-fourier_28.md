---
id: M8-02
tags: [M8-02, M8-01, M1-02]
source: 大学生数学竞赛教程
chapter: 第8章 §8.2-§8.4 幂级数/Fourier 级数
examples: [例1-30]
difficulty: 中等
quality: ★★
---

# 幂级数与 Fourier 级数核心方法

## 核心内容

幂级数 $\sum a_n x^n$ 的核心是收敛半径/收敛域/和函数。Fourier 级数将周期函数展开为正弦余弦系列。竞赛中常考求和函数、展开技巧、以及级数性质的应用。

## 公式速查表

| 公式 | 表达式 | 说明 |
|------|--------|------|
| 收敛半径（比值法） | $R = \lim \|a_n/a_{n+1}\|$ | 通项为 $a_n x^n$ |
| 收敛半径（根值法） | $R = 1/\limsup\|a_n\|^{1/n}$ | 通项为 $a_n x^n$ |
| 逐项求导 | $(\sum a_n x^n)' = \sum n a_n x^{n-1}$ | 收敛区间内 |
| 逐项积分 | $\int_0^x \sum a_n t^n dt = \sum \frac{a_n x^{n+1}}{n+1}$ | 收敛区间内 |
| Fourier 系数 | $a_n = \frac{1}{L}\int_{-L}^{L} f\cos\frac{nx}{L}dx$，$b_n = \frac{1}{L}\int_{-L}^{L} f\sin\frac{nx}{L}dx$ | 周期 $2L$ |
| Parseval 公式 | $\sum_{n=0}^{\infty} \|a_n\|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi} \|f\|^2 dx$ | 能量恒等式 |
| Abel 定理 | $\lim_{x\to 1^-} \sum a_n x^n = \sum a_n$（级数收敛时） | 端点值 |
| 级数 ↔ 积分 | $\int_0^1 \frac{\ln x}{1-x} dx = -\sum \frac{1}{n^2} = -\frac{\pi^2}{6}$ | 经典互化 |

**常用和函数**：
- $\sum_{n=0}^{\infty} x^n = \frac{1}{1-x}$（$|x| < 1$）
- $\sum_{n=1}^{\infty} n x^{n-1} = \frac{1}{(1-x)^2}$
- $\sum_{n=1}^{\infty} \frac{x^n}{n} = -\ln(1-x)$
- $\sum_{n=0}^{\infty} \frac{x^n}{n!} = e^x$

## 方法决策树

```
求幂级数 ∑a_n x^n 的和函数
│
├─ 通项含 n!
│   └─ 比值法 → R = ∞ → 和函数 = e^x 型
│
├─ 通项含 n^n 或 (2n+1) 型
│   ├─ 逐项求导/积分
│   │   └─ 将 ∑x^n/n(2n+1) 拆分为 ∑x^n/n - ∑x^n/(2n+1)
│   └─ 已知公式变形
│       └─ ∑x^n/n = -ln(1-x)，∑x^n/(2n+1) = (1/√x)arctan√x
│
├─ 通项含递推关系
│   └─ 建立 ODE → 解 ODE → 定解条件
│
└─ 收敛半径判定
    ├─ 比值法/根值法 → R
    ├─ 端点 x = ±R 单独判定
    └─ 缺项 → 不能直接用比值公式，用根值法或比较法
```

## 方法要点

### 1. 幂级数收敛半径

**比值法**：$R = \lim_{n\to\infty} \left|\frac{a_n}{a_{n+1}}\right|$（若存在）。
**根值法**：$R = \frac{1}{\limsup |a_n|^{1/n}}$。

**端点**：需单独判定 $x = \pm R$ 处敛散性。

**例1**：$\sum \frac{x^n}{n!}$ → 比值法 $R = \infty$（全收敛）。
$\sum n! x^n$ → 根值法 $R = 0$（仅 $x=0$ 收敛）。

### 2. 和函数求法

**方法一：逐项求导/积分**
设 $S(x) = \sum a_n x^n$，则 $S'(x) = \sum na_n x^{n-1}$（收敛区间内）。

**例2**：$\sum_{n=1}^{\infty} nx^{n-1} = \frac{1}{(1-x)^2}$（$|x|<1$）。
（由 $\sum x^n = \frac{x}{1-x}$ 逐项求导得 $\sum nx^{n-1} = \frac{1}{(1-x)^2}$。）

**例3**：$\sum_{n=1}^{\infty} \frac{x^n}{n} = -\ln(1-x)$（$|x| \le 1, x \ne 1$）。
（由 $\sum x^n = \frac{x}{1-x}$ 逐项积分得。）

**方法二：已知公式 + 变形**
$\sum \frac{x^n}{n^2}$（$|x| \le 1$）→ 与 $\ln$ 相关的级数。

**方法三：ODE 法**
和函数 $S(x)$ 满足微分方程 → 解 ODE → 定解条件确定常数。

### 3. Fourier 级数

**展开式**：$f(x) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty}(a_n\cos\frac{nx}{L} + b_n\sin\frac{nx}{L})$。

**系数**：
$$a_n = \frac{1}{L}\int_{-L}^{L} f(x)\cos\frac{nx}{L}dx, \quad b_n = \frac{1}{L}\int_{-L}^{L} f(x)\sin\frac{nx}{L}dx$$

**奇偶性**：
- $f$ 偶 → $b_n = 0$（只有余弦项）
- $f$ 奇 → $a_n = 0$（只有正弦项）

**例4**（方波展开）：$f(x) = 1$（$0<x<\pi$），$f(x) = -1$（$-\pi<x<0$）→ 奇函数 → $b_n = \frac{4}{n\pi}\sin\frac{n\pi}{2}$。

### 4. 级数性质应用

** Abel 定理**：$\sum a_n = S$ 且 $\lim_{x\to 1^-} \sum a_n x^n = S$。

**Cauchy 积**：$\left(\sum a_n\right)\left(\sum b_n\right) = \sum c_n$，$c_n = \sum_{k=0}^n a_k b_{n-k}$。

**Parseval 公式**：$\sum_{n=0}^{\infty} |a_n|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi} |f(x)|^2 dx$（Fourier 系数）。

### 5. 级数与积分交叉

**例5**（级数证明积分收敛）：$\int_0^1 \frac{\ln x}{1-x} dx = -\sum_{n=1}^{\infty} \frac{1}{n^2} = -\frac{\pi^2}{6}$。
（$\frac{1}{1-x} = \sum x^n$ → 逐项积分 → $\int_0^1 x^n \ln x dx = -\frac{1}{(n+1)^2}$。）

**例6**（级数和无函数）：$\sum_{n=1}^{\infty} \frac{x^n}{n} = -\ln(1-x)$（$|x| < 1$）。

### 6. 竞赛高频题型

| 题型 | 方法 |
|------|------|
| 求和函数 | 逐项求导/积分 + 已知公式 |
| 收敛半径/域 | 比值/根值 + 端点判定 |
| Fourier 展开 | 奇偶性 + 系数积分 |
| 级数敛散性 | 比较/比值/根值/莱布尼茨 |
| 级数与积分互化 | 逐项积分/求导 |
| 级数不等式 | 放大/比较 + 已知公式 |

## 典型例题

**例2**（和函数）：$\sum_{n=1}^{\infty} \frac{x^n}{n(2n+1)}$。
部分分式：$\frac{1}{n(2n+1)} = \frac{2}{2n} - \frac{1}{2n+1} = \frac{1}{n} - \frac{1}{2n+1}$。
$= \sum \frac{x^n}{n} - \sum \frac{x^n}{2n+1} = -\ln(1-x) - \frac{1}{\sqrt{x}}\arctan\sqrt{x}$（$x>0$）。

**例4**（Fourier）：$f(x) = |x|$（$-\pi \le x \le \pi$）→ 偶函数 → $b_n = 0$。
$a_0 = \frac{1}{\pi}\int_{-\pi}^{\pi} |x| dx = \frac{2}{\pi}\int_0^{\pi} x dx = \pi$。
$a_n = \frac{2}{\pi}\int_0^{\pi} x\cos nx dx = \frac{2}{\pi}\left[\frac{x\sin nx}{n}\bigg|_0^{\pi} + \frac{\cos nx}{n^2}\bigg|_0^{\pi}\right] = \frac{2}{\pi n^2}(\cos n\pi - 1) = \frac{2(1-(-1)^n)}{\pi n^2}$。
→ $a_n = 0$（$n$ 偶），$a_n = \frac{4}{\pi n^2}$（$n$ 奇）。
$|x| = \frac{\pi}{2} - \frac{4}{\pi}\sum_{n=1,3,5,\ldots}^{\infty} \frac{\cos nx}{n^2}$。

**例5**（级数 ↔ 积分）：$\int_0^1 \frac{\ln x}{1-x} dx$。
$\frac{1}{1-x} = \sum_{n=0}^{\infty} x^n$（$|x| < 1$）。
$\int_0^1 \sum x^n \ln x dx = \sum \int_0^1 x^n \ln x dx = \sum \frac{-1}{(n+1)^2} = -\frac{\pi^2}{6}$。

## 竞赛关联

- 幂级数和函数是竞赛计算题高频考点
- 逐项求导/积分是核心技巧
- Fourier 级数 + Parseval 公式是不等式证明的工具
- 级数 ↔ 积分互化是跨模块（M1-02, M3-02）的综合应用
- 收敛半径/端点判定是基础必考

## 常见错误清单

| 错误 | 正确做法 |
|------|----------|
| 缺项幂级数直接用比值公式 $\|a_n/a_{n+1}\|$ | 缺项时 $a_{n+1}$ 可能为 0，需用根值法 $\limsup\|a_n\|^{1/n}$ 或比较法 |
| 逐项求导/积分时未验证一致收敛性 | 需在收敛区间内验证一致收敛（幂级数内闭一致收敛） |
| Fourier 系数计算时未利用奇偶性 | 先判断 $f$ 奇偶性：偶 → $b_n = 0$，奇 → $a_n = 0$，可省一半计算 |
| Parseval 公式中忘记 $a_0/2$ 项 | $\frac{a_0^2}{4} + \sum_{n=1}^{\infty}(a_n^2 + b_n^2) = \frac{1}{2\pi}\int_{-\pi}^{\pi} f^2 dx$ |
| 级数求和时混淆 $x^n$ 和 $\frac{x^n}{n}$ | $\sum x^n = \frac{x}{1-x}$，$\sum \frac{x^n}{n} = -\ln(1-x)$（积分/求导关系） |
| Fourier 展开时未检查间断点 | 间断点处级数收敛到左右极限平均值 $\frac{f(x^+) + f(x^-)}{2}$ |
