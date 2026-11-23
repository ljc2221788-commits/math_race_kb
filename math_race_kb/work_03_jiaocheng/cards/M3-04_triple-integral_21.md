---
id: M3-04
tags: [M3-04, M3-03]
source: 大学生数学竞赛教程
chapter: 第5章 §5.2 三重积分
examples: [例1-5]
difficulty: 中等
quality: ★★★
---

# 三重积分计算：先一后二/先二后一/球坐标

## 核心内容

三重积分计算的核心是选择积分顺序和坐标系。三种基本方法：先一后二（投影法）、先二后一（平行截面法）、球坐标射线穿区域。

## 公式速查表

| 公式 | 内容 |
|------|------|
| 球坐标 | $x=r\sin\theta\cos\phi,\; y=r\sin\theta\sin\phi,\; z=r\cos\theta$，$J = r^2\sin\theta$ |
| 柱坐标 | $x=r\cos\phi,\; y=r\sin\phi,\; z=z$，$J = r$ |
| 先一后二 | $\iiint_D f\,dV = \iint_{D_{xy}}\left(\int_{z_1}^{z_2} f\,dz\right)dxdy$ |
| 先二后一 | $\iiint_D f\,dV = \int_{z_1}^{z_2}\left(\iint_{D_z} f\,dxdy\right)dz$ |
| 球坐标射线穿 | $\iiint f\,dV = \int_0^{2\pi}d\phi\int_0^{\pi}\sin\theta\,d\theta\int_{r_1}^{r_2} f\cdot r^2\,dr$ |
| 轮换对称 | $D$ 关于 $x,y,z$ 轮换对称：$\iiint x^2\,dV = \iiint y^2\,dV = \iiint z^2\,dV$ |
| 体积公式 | $\iiint_D 1\,dV = V_D$（先一后二：$\iint_{D_{xy}}(z_2 - z_1)\,dxdy$） |

## 方法要点

### 1. 先一后二法（投影法）

**步骤**：
1. 将区域 $D$ 投影到 $xy$ 平面得 $D_{xy}$
2. 先对 $z$ 积分（$z$ 从 $z_1(x,y)$ 到 $z_2(x,y)$）
3. 再在 $D_{xy}$ 上二重积分

$$\iiint_D f dV = \iint_{D_{xy}} \left(\int_{z_1(x,y)}^{z_2(x,y)} f(x,y,z) dz\right) dxdy$$

**例1**（三棱锥台）：$D: 0 \le z \le 1, 0 \le x \le z, 0 \le y \le z$。
投影到 $xy$：$0 \le x \le 1, 0 \le y \le 1$。
先 $z$：$z$ 从 $\max(x,y)$ 到 $1$。
$$\int_0^1 dx \int_0^1 dy \int_{\max(x,y)}^1 f(x,y,z) dz$$
需分 $x \ge y$ 和 $y \ge x$ 两段。

### 2. 先二后一法（平行截面法）

**步骤**：
1. 先对 $z$ 的截面 $D_z$ 做二重积分
2. 再对 $z$ 积分

$$\iiint_D f dV = \int_{z_1}^{z_2} \left(\iint_{D_z} f(x,y,z) dxdy\right) dz$$

**适用**：截面 $D_z$ 是简单图形（圆/椭圆/多边形）。

**例2**（球面 + 锥面）：$D: x^2+y^2+z^2 \le R^2, z \ge \sqrt{x^2+y^2}$（锥面上方的球体）。
截面：$z$ 从 $0$ 到 $R$，$D_z: x^2+y^2 \le z^2$（圆，半径 $z$）。
$$\int_0^R \pi z^2 dz = \frac{\pi R^4}{4}$$

### 3. 球坐标

$$x = r\sin\theta\cos\phi, y = r\sin\theta\sin\phi, z = r\cos\theta, J = r^2\sin\theta$$

**射线穿区域**：从原点发射线，先穿入点 $r_1(\theta,\phi)$，再穿出点 $r_2(\theta,\phi)$。
$$\iiint_D f dV = \int_0^{2\pi} d\phi \int_0^{\pi} \sin\theta d\theta \int_{r_1}^{r_2} f \cdot r^2 dr$$

**例3**（球形区域球坐标 + 对称性）：$D: x^2+y^2+z^2 \le R^2, z \ge 0$（上半球）。
对称性：$\iiint z^2 dV = \frac{1}{3}\iiint (x^2+y^2+z^2) dV = \frac{1}{3} \cdot \frac{4\pi R^5}{5} \cdot \frac{1}{2} = \frac{2\pi R^5}{15}$。

### 4. 柱坐标

$$x = r\cos\phi, y = r\sin\phi, z = z, J = r$$
$$\iiint_D f dV = \int d\phi \int r dr \int dz$$

**例2 对比**（球面 + 锥面用柱坐标）：
$r$ 从 $0$ 到 $\sqrt{R^2 - z^2}$，$z$ 从 $r$ 到 $R$（锥面 $z = r$）。
$$\int_0^{2\pi} d\phi \int_0^R r dr \int_r^{\sqrt{R^2-r^2}} dz = 2\pi\int_0^{R/\sqrt{2}} r(\sqrt{R^2-r^2} - r)dr$$

### 5. 三种方法对比（例2）

| 方法 | 积分式 | 难度 | 适用场景 |
|------|--------|------|---------|
| 球坐标 | $\int_0^{2\pi}\int_0^{\pi/4}\int_0^R f \cdot r^2\sin\theta\,dr\,d\theta\,d\phi$ | 最简 | 球域 + 锥面（锥角 $\theta \in [0, \alpha]$） |
| 柱坐标 | $\int_0^{2\pi}\int_0^{R/\sqrt{2}}\int_r^{\sqrt{R^2-r^2}} f \cdot r\,dz\,dr\,d\phi$ | 中等 | 柱面 + 平面/球面 |
| 直角坐标 | $\iiint f\,dV$（需分多段） | 最繁 | 方域/多段区域 |

**决策树**：
```
区域形状
├─ 球/锥/旋转体 → 球坐标 (J=r²sinθ)
├─ 柱面/圆柱体 → 柱坐标 (J=r)
├─ 方体/多面体 → 直角坐标（先一后二）
├─ 截面为圆/椭圆 → 先二后一（平行截面法）
└─ 混合形状 → 分割 + 多种坐标组合
```

### 6. 对称性与轮换对称性

**例3**（球形区域轮换）：
$D$ 关于 $x,y,z$ 轮换对称 → $\iiint x^2 dV = \iiint y^2 dV = \iiint z^2 dV$。
→ $\iiint (x^2+y^2+z^2) dV = 3\iiint x^2 dV$。

**例4**（柱面 + 平面）：$D: x^2+y^2 \le a^2, 0 \le z \le h - \frac{h}{a}\sqrt{x^2+y^2}$。
柱坐标：$z$ 从 $0$ 到 $h(1-\frac{r}{a})$。
$$\int_0^{2\pi} d\phi \int_0^a r dr \int_0^{h(1-r/a)} dz = 2\pi \int_0^a r \cdot h(1-r/a) dr = 2\pi h \left[\frac{a^2}{2} - \frac{a^2}{3}\right] = \frac{\pi h a^2}{3}$$

### 7. 三重积分交换次序

**关键**：交换积分顺序需重新确定积分限，画区域草图。
与二重积分交换次序类似，但多一维。

## 典型例题

**例1**（三棱锥台）：$D: 0\le x\le z, 0\le y\le z, 0\le z\le 1$。
先 $z$：$z$ 从 $\max(x,y)$ 到 $1$。
分 $x\ge y$ 和 $y\ge x$：
$$\int_0^1 dx \int_0^x dy \int_x^1 dz + \int_0^1 dx \int_x^1 dy \int_y^1 dz = \frac{1}{6} + \frac{1}{6} = \frac{1}{3}$$
（$\iiint dV$，体积 $= \frac{1}{3}$）

**例5**（柱面 + 平面 + 换元）：$x^2 + y^2 \le 2x$（圆 $(x-1)^2+y^2 \le 1$），$0 \le z \le 1$。
柱坐标：$r$ 从 $0$ 到 $2\cos\phi$（$|\phi| \le \pi/2$）。
$$\int_{-\pi/2}^{\pi/2} d\phi \int_0^{2\cos\phi} r dr \int_0^1 dz = \int_{-\pi/2}^{\pi/2} 2\cos^2\phi d\phi = \pi$$

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 球坐标积分限 $\theta$ 写成 $0$ 到 $2\pi$ | 球坐标中 $\theta \in [0,\pi]$（极角），$\phi \in [0,2\pi]$（方位角）；不要混淆 |
| 2 | 柱坐标忘记乘 $J = r$ | $dV = r\,dz\,dr\,d\phi$，$r$ 不能省 |
| 3 | 先一后二法中 $z$ 积分限写错（未考虑上下面） | 先画区域草图，确定 $z_1(x,y)$（下面）和 $z_2(x,y)$（上面），不可假设 $z_1 = 0$ |
| 4 | 平行截面法中截面区域 $D_z$ 的半径写错 | 截面圆半径随 $z$ 变化，需从约束方程解出 $r(z)$，不能直接取 $R$ |
| 5 | 对称性化简时未验证区域是否轮换对称 | 仅当 $D$ 关于 $x,y,z$ 轮换对称时才有 $\iiint x^2 = \iiint y^2 = \iiint z^2$；半空间不满足 |
| 6 | 交换积分次序后未重新确定积分限 | 三重积分交换次序必须重新画区域，确定新变量的上下限，不可直接交换符号 |

## 竞赛关联

- 三重积分计算是竞赛计算题基础
- 球坐标 + 对称性是球形区域的标准解法
- 与二重积分（M3-03）方法一致
- 与 Gauss 公式（M6-02）交叉：三重积分 ↔ 曲面积分
- 几何应用（质心/转动惯量）是应用题高频考点
