---
id: M1-02_definite-integral-def_05
tags: [M1, M1-02, M3]
source: 蒲和平《大学生数学竞赛教程》(电子工业出版社, 2014)
chapter: 第1章 §1.2 极限 — 用定积分定义求数列极限
examples: [例39, 例40, 例41]
difficulty: ★★★
quality: ★★★
---

# 用定积分定义求数列极限

## 核心内容

**定积分的 Riemann 和定义**：
$$\int_a^b f(x)\,dx = \lim_{n\to\infty}\sum_{k=1}^{n}f\left(a+\frac{k(b-a)}{n}\right)\cdot\frac{b-a}{n}$$

**识别积分和式的特征**：
- 通项形如 $\frac{b-a}{n} \cdot g\left(a+\frac{k(b-a)}{n}\right)$
- 或可化为上述形式（取对数、换底、放缩、等价替换等）

**$n^n$ 型处理流程**：
$$\left(\prod_{k=1}^n f_k\right)^{1/n} \xrightarrow{\ln} \frac{1}{n}\sum_{k=1}^n \ln f_k \xrightarrow{\text{识别}} \int_a^b \ln f(x)\,dx$$

## 公式速查表

```
积分和式识别清单:

类型A: (1/n)Σ f(k/n)         → ∫₀¹ f(x)dx
类型B: (1/n)Σ f(k/n + a)     → ∫₀¹ f(x+a)dx (换元)
类型C: (1/n)Σ f(k²/n²)       → ∫₀¹ f(x²)·2x dx (换元 t=x²)
类型D: (1/n²)Σ g(k/n)        → (1/n)·(1/n)Σ → 0 (若 g 有界)
类型E: (1/n)Σ 1/(k/n + c)   → ∫₀¹ dx/(x+c)

n^n 型:
  (∏f_k)^{1/n} → ln → (1/n)Σln f_k → ∫ ln f dx

经典积分值:
  ∫₀¹ arctan x dx = (π/4)ln2 + ln(1+√2)/2... (需查表)
  ∫₀¹ -ln x dx = 1
  ∫₀¹ ln x dx = -1
  ∫₀¹ x^a dx = 1/(a+1)
  ∫₀¹ 1/(1+x) dx = ln2
```

## 方法决策树

```
面对 lim (1/n)Σ g(n,k) 或 (∏f_k)^{1/n}:
│
├─ 是否为乘积型 (∏f_k)^{1/n}?
│  └─ 是 → 取对数 → (1/n)Σ ln f_k → 识别积分和式
│
├─ 通项是否含 1/n 因子?
│  ├─ 是 → 直接识别 f(x)
│  └─ 否 → 放缩/变形 → 提取 1/n 因子
│
├─ f 是否可积 (连续或有界)?
│  ├─ 是 → 计算 ∫₀¹ f(x)dx
│  └─ 否 → 检查是否有奇点需处理
│
└─ 是否含 k²/n² 型?
   └─ 换元 t = k/n 或 t = (k/n)²
```

## 典型例题

### 例1（例39）：$\arctan$ 积分和
$$\lim_{n\to\infty}\sum_{k=1}^n\frac{1}{n}\arctan\frac{k}{n}$$

**解**：直接识别为 $\frac{1}{n}\sum f(k/n)$，$f(x) = \arctan x$

$$= \int_0^1 \arctan x\,dx = [x\arctan x - \frac{1}{2}\ln(1+x^2)]_0^1 = \frac{\pi}{4} - \frac{1}{2}\ln 2$$

### 例2（例40）：$n!$ 型（$n^n$ 处理）
$$\lim_{n\to\infty}\left(\frac{n}{1}\cdot\frac{n}{2}\cdots\frac{n}{n}\right)^{1/n} = \lim_{n\to\infty}\left(\frac{n^n}{n!}\right)^{1/n}$$

**解**：
1. 取对数：$\ln L = \lim_{n\to\infty}\frac{1}{n}\left(n\ln n - \ln n!\right) = \ln n + \lim\frac{-\ln n!}{n}$
2. 对 $\frac{\ln n!}{n}$ 用 Stolz 或积分和式：
   $\frac{\ln n!}{n} = \frac{1}{n}\sum_{k=1}^n \ln k = \frac{1}{n}\sum_{k=1}^n \ln\frac{k}{n} + \ln n$
   
   其中 $\frac{1}{n}\sum_{k=1}^n \ln\frac{k}{n} \to \int_0^1 \ln x\,dx = -1$
3. 故 $\ln L = \ln n + (-\ln n + (-1)) = -1$（这里需要更仔细）

**更精确做法**：
$$\left(\frac{n^n}{n!}\right)^{1/n} = \frac{n}{(n!)^{1/n}}$$

由 Stirling 公式：$n! \sim \sqrt{2\pi n}\left(\frac{n}{e}\right)^n$

$$(n!)^{1/n} \sim \frac{n}{e} \cdot (2\pi n)^{1/(2n)} \to \frac{n}{e}$$

$$L = \frac{n}{n/e} = e$$

**不用 Stirling 的做法**（积分和式）：
$$\ln L = \lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n \ln\frac{n}{k} = \lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^n \ln\frac{n}{k}$$

$\ln\frac{n}{k} = \ln\frac{1}{k/n}$，故：
$$\ln L = \int_0^1 \ln\frac{1}{x}\,dx = -\int_0^1 \ln x\,dx = -(-1) = 1$$

$$L = e^1 = e \quad \checkmark$$

### 例3：$n^n$ 型 — 含参数
$$\lim_{n\to\infty}\left(\frac{(2n)^n}{n!}\right)^{1/n}\cdot\frac{1}{n}$$

**解**：
$$= \frac{1}{n}\left(\frac{2^n\cdot n^n}{n!}\right)^{1/n} = \frac{1}{n}\cdot 2\cdot\left(\frac{n^n}{n!}\right)^{1/n} = \frac{2}{n}\cdot e \to 0$$

### 例4：换元型
$$\lim_{n\to\infty}\sum_{k=1}^n\frac{1}{n}\cdot\frac{1}{\sqrt{1+k^2/n^2}}$$

**解**：$= \int_0^1 \frac{dx}{\sqrt{1+x^2}} = \ln(x+\sqrt{1+x^2})\big|_0^1 = \ln(1+\sqrt{2})$

## 方法要点

- **先取对数**将乘积型和式化为求和型
- 识别积分和式后，确认 $f$ 在积分区间上可积（连续或有界）
- 若通项分母含 $n$ 的高次幂，考虑换元 $k=nt$ 化为 $\frac{1}{n}f(\frac{k}{n})$ 形式
- **$1/n^2$ 型**：$\frac{1}{n^2}\sum g(k/n) = \frac{1}{n}\cdot\frac{1}{n}\sum g(k/n) \to 0$（$g$ 有界时）
- **$k^2/n^2$ 型**：换元 $t = (k/n)^2$，$dt = 2(k/n)\cdot\frac{1}{n}$

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 未取对数直接处理乘积型 | $(∏f_k)^{1/n}$ 必须先取对数 |
| 2 | 积分区间搞错（$\frac{k}{n}$ 从 0 到 1） | $\frac{1}{n}\sum_{k=1}^n f(k/n) \to \int_0^1$，注意 $k=1$ 时 $k/n = 1/n \to 0$ |
| 3 | $\ln x$ 在 $x=0$ 有奇点 | $\int_0^1 \ln x\,dx$ 是反常积分，收敛（$=-1$） |
| 4 | $1/n^2$ 型误认为发散 | $\frac{1}{n^2}\sum g = \frac{1}{n}\cdot\frac{1}{n}\sum g \to 0$ |
| 5 | 换元后忘记乘 $dt$ | $t = k/n \Rightarrow dt = 1/n$，已含在和式中 |

## 竞赛关联

- 与 M3（定积分计算）交叉：需要计算 $\int_0^1 f(x)\,dx$
- 与 M8（级数）交叉：$\frac{1}{n}\sum$ 型也是级数部分和的归一化形式
- 全国赛 2009 预赛：$\left(\frac{n^n}{n!}\right)^{1/n}$ 型（取对数 + 积分和式）
- 高频组合：**取对数 + 定积分定义 + 反常积分计算**
