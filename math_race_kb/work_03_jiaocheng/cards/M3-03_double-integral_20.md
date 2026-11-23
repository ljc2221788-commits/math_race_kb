---
id: M3-03
tags: [M3-03, M3-04]
source: 大学生数学竞赛教程
chapter: 第5章 §5.1 二重积分
examples: [例1-14]
difficulty: 中等
quality: ★★★
---

# 二重积分计算与对称性技巧

## 核心内容

二重积分计算的核心是坐标系选择（直角/极/柱）+ 积分顺序 + 对称性化简。竞赛中常考交换积分次序、利用对称性、以及几何应用。

## 公式速查表

| 公式 | 内容 |
|------|------|
| 极坐标 Jacobian | $J = r$，$x = r\cos\theta, y = r\sin\theta$ |
| 轮换对称 | $D$ 关于 $y=x$ 对称：$\iint_D f(x,y)d\sigma = \iint_D f(y,x)d\sigma$ |
| 奇偶性 | $f$ 关于 $x$ 奇 + $D$ 关于 $y$ 轴对称：$\iint_D f\,d\sigma = 0$ |
| 可分离 | $\iint_D G(x)H(y)\,dxdy = \int G\,dx \cdot \int H\,dy$ |
| 积分和极限 | $\lim_{n\to\infty}\sum_{i=1}^n\sum_{j=1}^n \frac{1}{n^2}f(\frac{i}{n},\frac{j}{n}) = \iint_{[0,1]^2} f\,dxdy$ |
| 积分估值 | $\iint_D f\,d\sigma = f(\xi)\cdot S_D$（$f$ 连续） |
| 二重 Cauchy | $(\iint fg)^2 \le \iint f^2 \cdot \iint g^2$ |
| 二重分部积分 | $\iint \frac{\partial u}{\partial x}v = \oint_{\partial D}uv\,dy - \iint u\frac{\partial v}{\partial x}$ |

## 方法要点

### 1. 坐标系选择原则（决策树）

```
区域形状
├─ 圆/椭圆/圆弧 → 极坐标 (J=r)
├─ 方形/矩形 → 直角坐标
├─ 抛物线/双曲线 → 直角坐标 + 换元
├─ 对称区域 → 极坐标 + 对称性化简
└─ 分块区域 → 割补法（方形-圆形）
```

**Jacobian 行列式**：极坐标 $J = r$；一般换元 $J = \det\frac{\partial(x,y)}{\partial(u,v)}$。

| 区域特征 | 推荐坐标系 |
|---------|-----------|
| 圆/椭圆/圆弧围成 | 极坐标 $x = r\cos\theta, y = r\sin\theta$ |
| 方形/矩形 | 直角坐标 |
| 抛物线/双曲线 | 直角坐标 + 换元 |
| 对称区域 | 极坐标 + 对称性化简 |

**Jacobian 行列式**：极坐标 $J = r$；一般换元 $J = \det\frac{\partial(x,y)}{\partial(u,v)}$。

### 2. 积分顺序与交换次序

**例2**（交换积分次序）：
$$\int_0^1 dx \int_{x^2}^1 f(x,y) dy = \int_0^1 dy \int_0^{\sqrt{y}} f(x,y) dx$$
**步骤**：画区域 → 确定 $x$ 的范围（$0$ 到 $\sqrt{y}$）→ 写新积分限。

**关键**：交换次序后积分限由区域边界确定，需画草图。

### 3. 对称性化简（竞赛核心技巧）

**关于 $x = y$ 轮换对称**：
$$\iint_D f(x,y) d\sigma = \iint_D f(y,x) d\sigma$$
（$D$ 关于 $y = x$ 对称时）

**推论**：若 $D$ 关于 $y = x$ 对称，则
$$\iint_D (f(x,y) - f(y,x)) d\sigma = 0$$

**关于坐标轴奇偶性**：
- $f$ 关于 $x$ 奇 + $D$ 关于 $y$ 轴对称 → $\iint_D f d\sigma = 0$
- $f$ 关于 $y$ 奇 + $D$ 关于 $x$ 轴对称 → $\iint_D f d\sigma = 0$

**例8**（圆分区域）：$D: x^2 + y^2 \le R^2$，
$$\iint_D \frac{x^2}{x^2+y^2} d\sigma + \iint_D \frac{y^2}{x^2+y^2} d\sigma = \iint_D 1 d\sigma = \pi R^2$$
由轮换对称性，两积分相等 → 各为 $\frac{\pi R^2}{2}$。

### 4. 区域割补法

**例5**（方形减圆形）：$D = [0,a]^2 \setminus B((0,0),a)$（正方形去掉四分之一圆）。
$$\iint_D f d\sigma = \iint_{[0,a]^2} f d\sigma - \iint_{B_a} f d\sigma$$
方形用直角坐标，圆用极坐标。

**例7**（四圆弧围成区域）：$D$ 由 $x^2+y^2 = a^2, (x-a)^2+y^2 = a^2$ 等围成。
极坐标 + 对称性：区域关于 $x = y$ 对称 → 化简。

### 5. 抽象函数二重积分

**例6**：$\iint_D f(x)f(y) dxdy$（$D$ 为正方形 $[a,b]^2$）。
$$= \left(\int_a^b f(x)dx\right)^2$$
**原理**：被积函数可分离 → 二重积分 = 两个一重积分之积。

**例6 推广**：$\iint_D F(x,y) dxdy$，若 $F(x,y) = G(x)H(y)$ → $\int G \int H$。

### 6. 积分和极限 → 二重积分定义

**例3**：$\lim_{n\to\infty} \sum_{i=1}^{n} \sum_{j=1}^{n} \frac{1}{n^2} f\left(\frac{i}{n}, \frac{j}{n}\right) = \iint_{[0,1]^2} f(x,y) dxdy$。
取整函数分块：$\lfloor nx \rfloor$ 在 $[k/n, (k+1)/n)$ 上 $= k$。

### 7. 几何应用

**例10**（弧长函数）：曲线 $y = f(x)$ 的弧长 $L = \int_a^b \sqrt{1+f'^2} dx$。

**例12**（曲顶柱体）：$V = \iint_D f(x,y) d\sigma$（$f \ge 0$）。

**例13**（转动惯量）：$I_z = \iint_D (x^2+y^2) \rho d\sigma$（$\rho$ 面密度）。

**例14**（液体侧压力）：$P = \int_0^h \rho g x \cdot w(x) dx$（$w(x)$ 为 $x$ 处宽度）。

### 8. 相关证明技巧

**积分估值定理**：$\iint_D f d\sigma = f(\xi) \cdot S_D$（$f$ 连续时）。

**柯西不等式（二重积分形式）**：
$$\left(\iint_D fg d\sigma\right)^2 \le \iint_D f^2 d\sigma \cdot \iint_D g^2 d\sigma$$

**分部积分（二重）**：
$$\iint_D \frac{\partial u}{\partial x} v d\sigma = \oint_{\partial D} uv dy - \iint_D u \frac{\partial v}{\partial x} d\sigma$$

## 典型例题

**例4**（分段函数 + 参数区域）：
$D: x^2 + y^2 \le 1, x \ge 0$，$f(x,y) = \begin{cases} x, & y \ge x \\ y, & y < x \end{cases}$
分割：$D$ 被 $y = x$ 分成两部分，分别积分。

**例9**（Jacobian 换元）：$x = u+v, y = u-v$。
$J = \det\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} = -2$。
$$\iint_D f(x,y) dxdy = \iint_{D'} |J| f(u+v, u-v) du dv = 2\iint_{D'} f(u+v,u-v) du dv$$

**例11**（切平面最值）：$z = f(x,y) = x^2 + y^2$ 在 $D: x^2+y^2 \le 1$ 上的曲顶柱体体积。
$V = \iint_D (x^2+y^2) d\sigma$，极坐标：$\int_0^{2\pi}\int_0^1 r^2 \cdot r dr d\theta = 2\pi \cdot \frac{1}{4} = \frac{\pi}{2}$。

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 交换积分次序时不画区域草图，直接"猜测"新积分限 | 先画 $D$ 的草图，标注各条边界曲线，再确定新变量的范围 |
| 2 | 极坐标换元忘记乘 $J = r$ | 二重积分换元公式：$d\sigma = |J|du\,dv$，极坐标 $J = r$ 不能省 |
| 3 | 利用对称性时忽略 $D$ 本身是否对称 | 轮换对称要求 $D$ 关于 $y=x$ 对称；奇偶性要求 $D$ 关于对应坐标轴对称 |
| 4 | 可分离被积函数 $\iint G(x)H(y)$ 未验证积分区域是否为矩形 | 仅当 $D = [a,b]\times[c,d]$ 时可拆为 $\int G \cdot \int H$；非矩形区域需先分割 |
| 5 | 积分和极限中把 $\frac{1}{n^2}$ 写成 $\frac{1}{n}$ | 二重积分黎曼和的步长是 $\Delta x \Delta y = \frac{1}{n}\cdot\frac{1}{n} = \frac{1}{n^2}$ |
| 6 | 分部积分（二重）时边界项符号错误 | $\iint \frac{\partial u}{\partial x}v = \oint_{\partial D}uv\,dy - \iint u\frac{\partial v}{\partial x}$，注意是 $dy$ 而非 $dx$（与 Green 公式一致） |

## 竞赛关联

- 二重积分对称性化简是竞赛计算题的核心技巧
- 交换积分次序是基础必考内容
- 与三重积分（M3-04）方法一致，但少一维
- 几何应用（转动惯量/液体压力）是应用题高频考点
- 与 Green 公式（M6-01）的联系：二重积分 ↔ 曲线积分
