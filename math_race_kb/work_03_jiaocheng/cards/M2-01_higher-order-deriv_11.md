---
id: M2-01_higher-order-deriv_11
tags: [M2, M2-01]
source: 蒲和平《大学生数学竞赛教程》(电子工业出版社, 2014)
chapter: 第2章 §2.1 导数的计算 — 高阶导数（莱布尼茨、欧拉、Taylor 系数、部分分式）
examples: [例16, 例17, 例18, 例19]
difficulty: ★★★
quality: ★★★
---

# 高阶导数的四种计算方法

## 核心内容

### 方法1：逐阶求导 + 归纳
适用于能发现规律的简单函数（三角、指数）。先求前几阶，找规律，用数学归纳法证明。

**例16**：$f(x) = a\cos x + b\sin x$

逐阶求导：
- $f'(x) = -a\sin x + b\cos x$
- $f''(x) = -a\cos x - b\sin x = -f(x)$
- $f'''(x) = a\sin x - b\cos x = -f'(x)$

规律：$f^{(4)} = f$，周期 4。

**通项公式**：
$$f^{(n)}(x) = \left(a\cos\frac{n\pi}{2} + b\sin\frac{n\pi}{2}\right)\cos x + \left(a\sin\frac{n\pi}{2} - b\cos\frac{n\pi}{2}\right)\sin x$$

**欧拉公式验证**：$f(x) = \text{Re}[(a+ib)e^{ix}]$，$f^{(n)}(x) = \text{Re}[i^n(a+ib)e^{ix}]$

### 方法2：莱布尼茨公式
$$(uv)^{(n)} = \sum_{k=0}^n \binom{n}{k}u^{(k)}v^{(n-k)}$$

**适用场景**：$u$ 或 $v$ 是**低次多项式**（$k > \deg$ 时 $u^{(k)} = 0$，求和截断）

**例17**：$f(x) = \frac{x^n}{(x+1)(x+2)\cdots(x+n)}$，求 $f^{(n)}(0)$

**解**：
1. 部分分式：$\frac{1}{(x+1)(x+2)\cdots(x+n)} = \sum_{k=1}^n \frac{A_k}{x+k}$
2. $A_k = \frac{1}{\prod_{j\ne k}(j-k)} = \frac{(-1)^{n-k}(n-k)! \cdot (k-1)!}{n!}$
3. $f(x) = x^n \sum_{k=1}^n \frac{A_k}{x+k}$
4. $f^{(n)}(0) = \sum_{k=1}^n A_k \cdot \left[\frac{d^n}{dx^n}\left(\frac{x^n}{x+k}\right)\right]_{x=0}$

$\frac{x^n}{x+k} = x^n \cdot \frac{1}{k}\left(1 + \frac{x}{k}\right)^{-1} = \frac{x^n}{k} - \frac{x^{n+1}}{k^2} + \cdots$

$n$ 阶导数在 $x=0$：$\frac{n!}{k}$（仅 $\frac{x^n}{k}$ 项贡献）

$$f^{(n)}(0) = \sum_{k=1}^n A_k \cdot \frac{n!}{k} = n! \sum_{k=1}^n \frac{A_k}{k}$$

代入 $A_k$：
$$= n! \sum_{k=1}^n \frac{(-1)^{n-k}(n-k)!(k-1)!}{n!\cdot k} = \sum_{k=1}^n \frac{(-1)^{n-k}(n-k)!(k-1)!}{k}$$

### 方法3：Taylor 展开比较系数
**$f^{(n)}(x_0) = n! \cdot$ [Taylor 展开中 $x^n$ 的系数]**（$x_0 = 0$ 时为 $[x^n]$ 系数）

**例18**：$f(x) = \sin x \cos x$，求 $f^{(n)}(0)$

**解**：
1. $\sin x \cos x = \frac{1}{2}\sin 2x$
2. $\sin 2x = \sum_{k=0}^{\infty}(-1)^k \frac{(2x)^{2k+1}}{(2k+1)!} = 2x - \frac{4x^3}{3!} + \frac{32x^5}{5!} - \cdots$
3. $f(x) = \frac{1}{2}\sin 2x = x - \frac{2x^3}{3!} + \frac{16x^5}{5!} - \cdots$
4. $[x^n]f = \begin{cases} 0 & n \text{ 偶数} \\ (-1)^{(n-1)/2} \cdot 2^{n-1} \cdot n!/(n!) = (-1)^{(n-1)/2} \cdot 2^{n-1}/n! \cdot n! & n \text{ 奇数} \end{cases}$

更精确：$\frac{1}{2}\sin 2x = \sum_{k=0}^{\infty}(-1)^k \frac{2^{2k} \cdot x^{2k+1}}{(2k+1)!}$

$[x^n] = \begin{cases} (-1)^k \frac{2^{2k}}{(2k+1)!} & n = 2k+1 \\ 0 & n \text{ 偶数} \end{cases}$

$$f^{(n)}(0) = n! \cdot [x^n] = \begin{cases} (-1)^k \frac{2^{2k} \cdot n!}{(2k+1)!} & n = 2k+1 \\ 0 & n \text{ 偶数} \end{cases}$$

### 方法4：有理函数的部分分式
**例19**（竞赛经典）：$\frac{P(x)}{Q(x)}$（$\deg P < \deg Q$）的 $n$ 阶导数

**步骤**：
1. 部分分式分解：$\frac{P(x)}{Q(x)} = \sum_k \sum_{j=1}^{m_k} \frac{A_{kj}}{(x-x_k)^j}$
2. 逐项求导：$\frac{d^n}{dx^n}\left[\frac{1}{(x-a)^m}\right] = \frac{(n+m-1)!}{(m-1)!}(-1)^n(x-a)^{-(n+m)}$
3. 代入 $x = x_0$

**公式推导**：
$\frac{1}{(x-a)^m} = (x-a)^{-m}$

$\frac{d}{dx}(x-a)^{-m} = -m(x-a)^{-m-1}$

$\frac{d^2}{dx^2}(x-a)^{-m} = m(m+1)(x-a)^{-m-2}$

一般地：$\frac{d^n}{dx^n}(x-a)^{-m} = (-1)^n \frac{(n+m-1)!}{(m-1)!}(x-a)^{-(n+m)}$

**适用条件**：$Q(x)$ 的根已知或可分解。若 $Q$ 有重根，需处理高阶极点。

## 公式速查表

```
四种方法对比:

| 方法 | 适用类型 | 关键操作 | 限制 |
|------|---------|---------|------|
| 逐阶+归纳 | 三角/指数 | 找周期规律 | 规律不明显时失效 |
| 莱布尼茨 | 乘积 (多项式×其他) | 求和截断 | 两因子都复杂时计算量大 |
| Taylor系数 | 指定点 f⁽ⁿ⁾(x₀) | 展开找 [xⁿ] | 需已知 Taylor 展开 |
| 部分分式 | 有理函数 P/Q | 拆项+公式 | Q 的根需已知 |

核心公式:
  dⁿ/dxⁿ [1/(x-a)ᵐ] = (-1)ⁿ (n+m-1)!/(m-1)! · (x-a)^(-(n+m))
  dⁿ/dxⁿ [e^{ax}] = aⁿ e^{ax}
  dⁿ/dxⁿ [sin(ax)] = aⁿ sin(ax + nπ/2)
  dⁿ/dxⁿ [cos(ax)] = aⁿ cos(ax + nπ/2)
```

## 方法决策树

```
求 f⁽ⁿ⁾(x) 或 f⁽ⁿ⁾(x₀):
│
├─ f 是否为三角/指数?
│  ├─ 是 → 方法1: 逐阶 + 归纳 (或欧拉)
│  └─ 否 → 继续
│
├─ f 是否为乘积 P(x)·g(x), P 为多项式?
│  └─ 是 → 方法2: 莱布尼茨 (P 的导数截断)
│
├─ 是否只需 f⁽ⁿ⁾(0) 或 f⁽ⁿ⁾(x₀)?
│  └─ 是 → 方法3: Taylor 展开找系数
│
├─ f 是否为有理函数 P/Q?
│  └─ 是 → 方法4: 部分分式
│
└─ 复合情况?
   └─ 混合: 先化简 → 选合适方法
```

## 典型例题

### 例1：$f(x) = e^x \sin x$，求 $f^{(n)}(0)$

**解**（方法1 + 欧拉）：
$e^x \sin x = \text{Im}[e^{(1+i)x}]$

$f^{(n)}(x) = \text{Im}[(1+i)^n e^{(1+i)x}]$

$(1+i)^n = (2^{1/2})^n e^{in\pi/4} = 2^{n/2} e^{in\pi/4}$

$f^{(n)}(0) = \text{Im}[2^{n/2} e^{in\pi/4}] = 2^{n/2}\sin\frac{n\pi}{4}$

### 例2：$f(x) = \frac{x}{(x-1)(x-2)}$，求 $f^{(n)}(0)$

**解**（方法4：部分分式）：
$\frac{x}{(x-1)(x-2)} = \frac{A}{x-1} + \frac{B}{x-2}$

$A(x-2) + B(x-1) = x$。令 $x=1$：$A = -1$。令 $x=2$：$B = 2$。

$f(x) = \frac{-1}{x-1} + \frac{2}{x-2} = \frac{1}{1-x} + \frac{2}{2-x}$

$f^{(n)}(x) = \frac{n!}{(1-x)^{n+1}} + 2\cdot\frac{n!}{(2-x)^{n+1}}$（注意 $\frac{1}{2-x} = \frac{1}{2}\cdot\frac{1}{1-x/2}$）

$f^{(n)}(0) = n! + 2\cdot\frac{n!}{2^{n+1}} = n!\left(1 + \frac{1}{2^n}\right)$

### 例3：$f(x) = x^3 e^x$，求 $f^{(n)}(0)$

**解**（方法2：莱布尼茨）：
$u = x^3$，$v = e^x$。$u^{(k)} = 0$（$k > 3$），故求和截断：

$(uv)^{(n)} = \sum_{k=0}^{3}\binom{n}{k}(x^3)^{(k)}(e^x)^{(n-k)}$

$= \binom{n}{0}x^3 e^x + \binom{n}{1}3x^2 e^x + \binom{n}{2}6x e^x + \binom{n}{3}6 e^x$

在 $x=0$：$f^{(n)}(0) = 6\binom{n}{3} = n(n-1)(n-2)$（$n \ge 3$）

$n = 0,1,2$ 时 $f^{(n)}(0) = 0$（$x^3$ 的 Taylor 系数为 0）

## 方法要点

- 莱布尼茨公式适用于**乘积**，且其中一个因子是低次多项式
- 欧拉公式将三角函数化为指数函数，求导更简洁
- Taylor 系数法适用于**指定点的**高阶导数
- 有理函数高阶导数：先做部分分式分解，再逐项求导
- **部分分式法最系统**：对任何有理函数 $P/Q$（$Q$ 的根已知），可精确计算

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 莱布尼茨公式不截断（多项式因子） | 多项式 $k > \deg$ 时导数为 0，求和截断 |
| 2 | 部分分式忽略重根 | 重根需展开 $\sum_{j=1}^{m}\frac{A_j}{(x-a)^j}$ |
| 3 | Taylor 系数法在 $x_0 \ne 0$ 时忘记平移 | 需展开 $\frac{x^n}{n!}(x-x_0)^n$ 而非 $x^n$ |
| 4 | 欧拉公式忘记取实/虚部 | $\sin = \text{Im}[e^{ix}]$，$\cos = \text{Re}[e^{ix}]$ |
| 5 | 部分分式后代入 $x_0$ 在极点处 | 需先化简或取极限 |

## 竞赛关联

- 与 M8-02（Taylor 级数）交叉：$f^{(n)}(0)/n!$ 就是 Taylor 系数
- 与 M3（积分）交叉：有理函数积分也需部分分式
- 全国赛 2011 预赛：$\frac{x^n}{(x+1)\cdots(x+n)}$ 的 $n$ 阶导数（部分分式 + 莱布尼茨）
- 高频组合：**部分分式 + 逐项求导公式**
