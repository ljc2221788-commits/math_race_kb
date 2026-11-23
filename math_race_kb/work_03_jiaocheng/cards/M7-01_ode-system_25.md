---
id: M7-01
tags: [M7-01, M7-02]
source: 大学生数学竞赛教程
chapter: 第7章 §7.1 常微分方程
examples: [例1-36]
difficulty: 中等
---

# 常微分方程求解体系

## 核心内容

ODE 竞赛题的核心是识别方程类型并选择恰当解法。基本类型：可分离、一阶线性、齐次、全微分、Bernoulli、可降阶高阶、常系数线性、Euler 方程。

## 方法要点

### 1. 一阶方程基本类型

**可分离**：$f(y)dy = g(x)dx$ → 两边积分。

**一阶线性**：$y' + p(x)y = q(x)$ → 积分因子 $e^{\int p dx}$：
$$y = e^{-\int p dx}\left(\int q(x)e^{\int p dx}dx + C\right)$$

**齐次**：$y' = \varphi\left(\frac{y}{x}\right)$ → 令 $u = \frac{y}{x}$ → $y = ux$ → $y' = u + xu'$。

**例3-4**（不易看出类型 → 先代换再判定）：
$y' = \frac{x+y+1}{x-y+1}$ → 平移 $x = X+1, y = Y+1$ → 齐次。

### 2. 全微分方程

$P(x,y)dx + Q(x,y)dy = 0$ 为全微分 $\iff \frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$。

**例5**（三种方法）：
- **凑微分**：$d(u) = Pdx + Qdy$
- **曲线积分**：$u(x,y) = \int_{(x_0,y_0)}^{(x,y)} Pdx + Qdy$
- **偏积分**：$u = \int P dx + \varphi(y)$，代入 $\frac{\partial u}{\partial y} = Q$ 确定 $\varphi$

**特殊型**：$(ay+bx)dx + (by+ax)dy = 0$（$a \ne b$）：
凑微分：$\frac{a+b}{2}(x^2+y^2) + \frac{a-b}{2}(x^2-y^2) = C$。

**例11**（全微分方程三法对比）：同例5。

### 3. 由导数定义/偏导建立 ODE

**例1-2**：$f(x) = \int_0^x f(t)dt$ → 两边求导 → $f' = f$ → $f = Ce^x$。

**例6-7**：由偏导关系 $\frac{\partial^2 z}{\partial x \partial y} = z$ → 固定 $y$ → ODE $z_{xx} = z$ 或 $z_{yy} = z$。

**例14**（函数商导数关系）：$\frac{f'}{g'} = \frac{f}{g} + h$ → 变形为 $f'$ 的 ODE。

**例15**（微分不等式 → ODE 比较）：$f' \le \lambda f$ → $(ef/\lambda)' \le 0$ → $f$ 指数衰减。

### 4. 积分方程 → ODE

**例8**：$\int_0^x f(t)dt = f(x)^2$ → 两边求导 → $f = 2f^2 f'$ → 可分离。

**例12-13**（曲面积分 → ODE）：$\iint_S \mathbf{F}\cdot\mathbf{n} dS$ 与曲面无关 → Gauss → $\nabla\cdot\mathbf{F} = 0$ → ODE。

### 5. 可降阶高阶方程

| 类型 | 代换 | 说明 |
|------|------|------|
| $y'' = f(x, y')$（不显含 $y$） | $p = y'$ | $p' = f(x,p)$ |
| $y'' = f(y, y')$（不显含 $x$） | $p = \frac{dy}{dx}$ | $y'' = p\frac{dp}{dy}$ |
| $y'' = f(xy')$（齐次） | $y = ux$ | 齐次 ODE |
| $y'' = f(x, y, y')$（不显含 $x$） | $p = y'$ | $y'' = p\frac{dp}{dy}$ |

**例16-20**：
- 不显含 $y$：$y'' = xe^{y'}$ → $p' = xe^p$ → 可分离
- 不显含 $x$：$y'' = 1 + y'^2$ → $p\frac{dp}{dy} = 1+p^2$ → 可分离
- 齐次：$y'' = (xy')^2$ → $y = ux$ → $y' = u+xu'$, $y'' = 2u'+xu''$

**⚠️ 关键区别**：不显含 $x$ 时 $y'' = p\frac{dp}{dy}$；不显含 $y$ 时 $p' = f(x,p)$。

### 6. 高阶线性方程

**特征根法**（常系数齐次 $ay''+by'+c=0$）：
- 特征方程 $ar^2+br+c=0$
- 两不同实根 $r_1 \ne r_2$：$y = C_1 e^{r_1 x} + C_2 e^{r_2 x}$
- 重根 $r_1 = r_2 = r$：$y = (C_1 + C_2 x)e^{rx}$
- 共轭复根 $r = \alpha \pm i\beta$：$y = e^{\alpha x}(C_1\cos\beta x + C_2\sin\beta x)$

**待定系数法**（非齐次 $ay''+by'+c = f(x)$）：

| $f(x)$ 类型 | 特解形式 |
|------------|---------|
| $P_n(x)e^{\lambda x}$ | $x^s Q_n(x)e^{\lambda x}$（$s$ 为 $\lambda$ 是特征根的重数） |
| $[P_n(x)\cos\omega x + Q_n(x)\sin\omega x]e^{\lambda x}$ | $x^s e^{\lambda x}[R_n(x)\cos\omega x + S_n(x)\sin\omega x]$ |

**例22-36**：
- 常系数非齐次（含字母参数讨论）
- 叠加原理：$y = y_h + y_{p1} + y_{p2}$
- 分段函数自由项：分区间求解 + 衔接条件
- 由解定方程：已知两个解 → 构造特征方程
- 常数变易法：$y_h$ 已知，令 $C_1 = u_1(x), C_2 = u_2(x)$

### 7. Euler 方程

$x^2 y'' + axy' + by = 0$ → 令 $x = e^t$ → 常系数线性方程。
特征方程：$\beta(\beta-1) + a\beta + b = 0$。

### 8. PDE 降为 ODE

**例34**：$u_{xy} = 0$ → $u_x = \varphi(y)$ → $u = \int\varphi(y)dy + \psi(x) = F(x) + G(y)$。

### 9. 微分方程组消元

**例35**：$\begin{cases} x' = ax + by \\ y' = cx + dy \end{cases}$ → $x'' = (a+d)x' + (bc-ad)x$ → 二阶 ODE。

## 典型例题

**例9**（无穷区间唯一有界解）：$y' + y = e^x, x \in (-\infty, +\infty)$。
$y = Ce^{-x} + \frac{e^x}{2}$。$x \to -\infty$ 时有界 → $C = 0$ → $y = \frac{e^x}{2}$（唯一）。

**例10**（周期解）：$y'' + y = 0$ → $y = C_1\cos x + C_2\sin x$（周期 $2\pi$）。

**例17**（不显含 $x$）：$y'' = 2y'^2$。
$p\frac{dp}{dy} = 2p^2$ → $\frac{dp}{p^2} = 2\frac{dy}{p}$... 
正确：$y'' = p\frac{dp}{dy} = 2p^2$ → $\frac{dp}{dy} = 2p$ → $p = Ce^{2y}$ → $y' = Ce^{2y}$ → $\frac{dy}{e^{2y}} = Cdx$ → $-\frac{1}{2}e^{-2y} = Cx + D$。

**例25**（字母参数讨论）：$y'' - 2ay' + a^2 y = e^{ax}$。
特征方程 $(r-a)^2 = 0$ → $r = a$（重根）。
$y_h = (C_1 + C_2 x)e^{ax}$。
$f = e^{ax}$，$\lambda = a$ 是二重特征根 → $y_p = \frac{x^2}{2}e^{ax}$。
$y = (C_1 + C_2x + \frac{x^2}{2})e^{ax}$。

## 竞赛关联

- ODE 是竞赛计算题和综合题的核心工具
- 可降阶方程的代换选择是基础必考内容
- 常系数线性方程的特征根法/待定系数法是标准工具
- 由 ODE 确定函数表达式与极值/不等式证明（M2-03）交叉
- 微分不等式 → ODE 比较是不等式证明的高级方法
- 应用题建模（M7-02）是综合题高频考点
