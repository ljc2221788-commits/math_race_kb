---
id: M2-01_param-implicit-deriv_12
tags: [M2, M2-01]
source: 蒲和平《大学生数学竞赛教程》(电子工业出版社, 2014)
chapter: 第2章 §2.1 导数的计算 — 参数方程、隐函数、反函数求导
examples: [例11, 例13, 例14, 例15]
difficulty: ★★★
quality: ★★★
---

# 参数方程、隐函数、反函数求导技巧

## 核心内容

### 参数方程求导
若 $x=\varphi(t), y=\psi(t)$（$t$ 为参数），则：

**一阶导数**：
$$\frac{dy}{dx} = \frac{\psi'(t)}{\varphi'(t)} \quad (\varphi'(t) \ne 0)$$

**二阶导数**（关键：需再除以 $\varphi'(t)$）：
$$\frac{d^2y}{dx^2} = \frac{d}{dx}\left(\frac{\psi'}{\varphi'}\right) = \frac{\frac{d}{dt}\left(\frac{\psi'}{\varphi'}\right)}{\varphi'} = \frac{\psi''\varphi' - \psi'\varphi''}{(\varphi')^3}$$

**三阶及更高阶**：逐次应用 $\frac{d}{dx} = \frac{1}{\varphi'}\frac{d}{dt}$

**例11**：参数方程中含隐函数
$x = t + \sin t$，$y = t - \cos t$

$\frac{dy}{dx} = \frac{1+\sin t}{1+\cos t}$

$\frac{d^2y}{dx^2} = \frac{(1+\cos t)(\cos t) - (1+\sin t)(-\sin t)}{(1+\cos t)^3} = \frac{\cos t + \cos^2 t + \sin t + \sin^2 t}{(1+\cos t)^3} = \frac{1+\cos t + \sin t}{(1+\cos t)^3}$

### 隐函数求导
$F(x,y) = 0$ 确定 $y = y(x)$（$F_y \ne 0$），则：

**一阶**：
$$\frac{dy}{dx} = -\frac{F_x}{F_y}$$

**二阶**（对 $y' = -F_x/F_y$ 再求导）：
$$\frac{d^2y}{dx^2} = -\frac{F_{xx} - 2F_{xy}y' + F_{yy}(y')^2}{F_y^2}$$

代入 $y' = -F_x/F_y$：
$$\frac{d^2y}{dx^2} = \frac{F_{xx}F_y^2 - 2F_{xy}F_xF_y + F_{yy}F_x^2}{F_y^3}$$

**高阶导数递推公式**：

对 $F(x, y(x)) = 0$，逐次求导：
- 1 阶：$F_x + F_y y' = 0$
- 2 阶：$F_{xx} + 2F_{xy}y' + F_{yy}(y')^2 + F_y y'' = 0$
- 3 阶：$F_{xxx} + 3F_{xxy}y' + 3F_{xyy}(y')^2 + F_{yyy}(y')^3 + 3F_{xy}y'' + 3F_{yy}y'y'' + F_y y''' = 0$

**规律**：$n$ 阶导数方程含 $F$ 的 $n$ 阶偏导 + 低阶导数的乘积项。

**例13**：$y=y(x)$ 由 $x\ln y = \ln(x+y)$ 确定，求 $y^{(n)}$

**解**：
1. 两边对 $x$ 求导（$y$ 是 $x$ 的函数）：
   $\ln y + \frac{x}{y}y' = \frac{1 + y'}{x+y}$
2. 整理：$(x+y)\ln y \cdot y + x(x+y) = y'(x+y) \cdot (x+y) - y \cdot y \cdot y'$... 

更系统：$F(x,y) = x\ln y - \ln(x+y) = 0$

$F_x = \ln y - \frac{1}{x+y}$，$F_y = \frac{x}{y} - \frac{1}{x+y}$

$y' = -\frac{F_x}{F_y} = -\frac{\ln y - \frac{1}{x+y}}{\frac{x}{y} - \frac{1}{x+y}}$

### 反函数求导
$y = f(x)$ 的反函数 $x = \varphi(y)$，则：

**一阶**：$\varphi'(y) = \frac{1}{f'(x)}$

**二阶**：$\varphi''(y) = -\frac{f''(x)}{[f'(x)]^3}$

**推导**：$\varphi'(y) = \frac{1}{f'(x)}$，对 $y$ 求导：
$$\varphi''(y) = \frac{d}{dy}\left[\frac{1}{f'(x)}\right] = \frac{d}{dx}\left[\frac{1}{f'(x)}\right]\cdot\frac{dx}{dy} = -\frac{f''(x)}{[f'(x)]^2}\cdot\frac{1}{f'(x)} = -\frac{f''(x)}{[f'(x)]^3}$$

**例14**：$f^{-1}$ 及 $(f^{-1})'$ 存在，$f'(x_0)=2, f''(x_0)=4$，求 $(f^{-1})''(f(x_0))$

**解**：$y_0 = f(x_0)$，$\varphi''(y_0) = -\frac{f''(x_0)}{[f'(x_0)]^3} = -\frac{4}{2^3} = -\frac{4}{8} = -\frac{1}{2}$

### 周期函数可导性
**例15**：$f(x) = \min(x, 2-x)$（$0 \le x \le 2$ 延拓为周期 2 函数）

- $x \in (0,1)$：$f(x) = x$，$f'(x) = 1$
- $x \in (1,2)$：$f(x) = 2-x$，$f'(x) = -1$
- $x = 1$：左导数 $= 1$，右导数 $= -1$，**不可导**（尖点）
- $x = 0$（周期延拓）：左导数（来自 $x=2^-$）$= -1$，右导数 $= 1$，**不可导**

**评注**：
- 周期函数的导数也是周期函数且周期不变（若 $f$ 周期 $T$，$f'$ 周期也 $T$）
- **逆命题不成立**：$f'$ 周期为 $T$ 时，$f$ 的周期可能为 $T$ 或 $T$ 的分数（如 $f(x) = \sin x + x$，$f' = \cos x + 1$ 周期 $2\pi$，但 $f$ 非周期）

## 公式速查表

```
参数方程:
  dy/dx = ψ'/φ'
  d²y/dx² = (ψ''φ' - ψ'φ'')/(φ')³
  dⁿ/dxⁿ = (1/φ') d/dt [d⁽ⁿ⁻¹⁾/dx⁽ⁿ⁻¹⁾]

隐函数 F(x,y) = 0:
  y' = -Fx/Fy
  y'' = (Fxx·Fy² - 2Fxy·Fx·Fy + Fyy·Fx²)/Fy³
  y⁽ⁿ⁾: 递推 (逐次求导)

反函数:
  φ'(y) = 1/f'(x)
  φ''(y) = -f''(x)/[f'(x)]³
  φ'''(y) = [3f''(x)² - f'(x)f'''(x)]/[f'(x)]⁵
```

## 方法决策树

```
求导类型判断:
│
├─ 是否为参数方程 x=φ(t), y=ψ(t)?
│  └─ 是 → dy/dx = ψ'/φ',  d²y/dx² = (ψ''φ'-ψ'φ'')/(φ')³
│
├─ 是否为隐函数 F(x,y) = 0?
│  └─ 是 → y' = -Fx/Fy,  y'' = 公式 (或逐次求导)
│
├─ 是否为反函数?
│  └─ 是 → φ'(y) = 1/f'(x),  φ''(y) = -f''/[f']³
│
└─ 是否为分段/周期函数?
   └─ 分段点: 左右导数比较
      周期: 检查周期边界处的连续性
```

## 典型例题

### 例1：参数方程二阶导（圆）
$x = a\cos t$，$y = a\sin t$

**解**：
$\frac{dy}{dx} = \frac{a\cos t}{-a\sin t} = -\cot t$

$\frac{d^2y}{dx^2} = \frac{d}{dx}(-\cot t) = \frac{d}{dt}(-\cot t)\cdot\frac{dt}{dx} = \csc^2 t \cdot \frac{1}{-a\sin t} = -\frac{1}{a\sin^3 t}$

验证：$\frac{x^2}{a^2} + \frac{y^2}{a^2} = 1$，$2x\frac{dx}{ds} + 2y\frac{dy}{ds} = 0$（弧长形式），一致 ✓

### 例2：隐函数二阶导（例13 简化版）
$y^3 + xy - 1 = 0$，求 $y''$

**解**：
$F = y^3 + xy - 1$，$F_x = y$，$F_y = 3y^2 + x$

$y' = -\frac{y}{3y^2+x}$

对 $y'$ 再求导：
$$y'' = -\frac{(3y^2+x)\cdot y' - y\cdot(6y\cdot y' + 1)}{(3y^2+x)^2}$$

代入 $y' = -\frac{y}{3y^2+x}$：
$$y'' = -\frac{(3y^2+x)\left(-\frac{y}{3y^2+x}\right) - y\left(\frac{-6y^2}{3y^2+x} + 1\right)}{(3y^2+x)^2} = \frac{\frac{y^2}{3y^2+x} - \frac{6y^3}{(3y^2+x)^2} + \frac{y}{3y^2+x}}{(3y^2+x)^2}$$

化简：
$$y'' = \frac{y(3y^2+x) - 6y^3}{(3y^2+x)^3} = \frac{3y^3 + xy - 6y^3}{(3y^2+x)^3} = \frac{xy - 3y^3}{(3y^2+x)^3} = \frac{y(x-3y^2)}{(3y^2+x)^3}$$

### 例3：反函数三阶导
$y = e^x$，求 $(e^x)^{-1}$ 的三阶导数在 $y=1$ 处

**解**：$x = \ln y$

$\varphi'(y) = \frac{1}{y}$，$\varphi''(y) = -\frac{1}{y^2}$，$\varphi'''(y) = \frac{2}{y^3}$

在 $y=1$：$\varphi'''(1) = 2$

**公式验证**：$f = e^x$，$f'(x) = e^x$，$f''(x) = e^x$，$f'''(x) = e^x$

$y_0 = e^{x_0} = 1 \Rightarrow x_0 = 0$

$\varphi'''(1) = \frac{3f''^2 - f'f'''}{f'^5}\bigg|_{x=0} = \frac{3\cdot 1 - 1\cdot 1}{1} = 2$ ✓

## 方法要点

- 参数方程二阶导数**不要**直接对 $t$ 求二阶导，需除以 $\varphi'(t)$
- 隐函数二阶导数公式中的 $y'$ 要代入 $-F_x/F_y$
- 反函数求导：先求 $f'(x_0)$，再用 $\varphi'(y_0) = 1/f'(x_0)$
- 分段点可导性：必须用定义（左右导数相等）
- 周期函数边界点需单独检查

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 参数方程二阶导直接用 $\psi''/\varphi'$ | 需 $\frac{d}{dt}(\psi'/\varphi')/\varphi' = \frac{\psi''\varphi'-\psi'\varphi''}{(\varphi')^3}$ |
| 2 | 隐函数二阶导忘记代入 $y'$ | 公式中 $y'$ 需替换为 $-F_x/F_y$ |
| 3 | 反函数二阶导符号错 | $\varphi'' = -f''/[f']^3$（负号！） |
| 4 | 分段点直接求导 | 需分别求左右导数，比较是否相等 |
| 5 | 周期函数忽略边界 | $x=0$ 和 $x=T$ 需分别检查（周期延拓后是同一个点） |

## 竞赛关联

- 与 M4-02（多元偏导）交叉：隐函数定理是多变量版本
- 与 M7（微分方程）交叉：参数方程常出现在 ODE 的解中
- 全国赛 2010 预赛：参数方程二阶导（圆/椭圆）
- 全国赛 2011 预赛：隐函数 $y^{(n)}$ 递推
- 高频题型：**隐函数二阶导公式 + 参数方程二阶导**
