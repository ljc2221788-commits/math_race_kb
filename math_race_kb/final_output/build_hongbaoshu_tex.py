# -*- coding: utf-8 -*-
"""
生成《全国大学生数学竞赛（非数学类）竞赛通关红宝书》完整 LaTeX 讲义
输出路径：D:\math_race_kb\final_output\竞赛通关红宝书.tex
"""

import sys

def build_latex():
    tex_parts = []
    
    # 1. 导言区与宏包配置
    tex_parts.append(r"""% !TEX program = xelatex
% ==============================================================================
% 全国大学生数学竞赛（非数学类）竞赛通关红宝书
% 全景知识图谱 · 秒杀套路 · 考场避坑清单 · 7天冲刺速记
% 
% 编译命令：
%   xelatex -interaction=nonstopmode 竞赛通关红宝书.tex
%   xelatex -interaction=nonstopmode 竞赛通关红宝书.tex
% ==============================================================================
\documentclass[b5paper,11pt,openany]{ctexbook}

%%% ============ 页面尺寸与几何布局 ============
\usepackage[top=2.2cm,bottom=2.2cm,left=2cm,right=2cm,headheight=14pt]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{esint}
\usepackage{bm,upgreek}

%%% ============ 颜色与高质感彩色容器 ============
\usepackage[dvipsnames,svgnames,x11names]{xcolor}
\usepackage[most]{tcolorbox}
\tcbuselibrary{skins,breakable}

% ---- 核心定理 (经典群青/皇家蓝) ----
\newtcolorbox{theorem}[1][]{%
  enhanced,breakable,
  colback=blue!3,colframe=RoyalBlue!85!black,
  fonttitle=\bfseries\large,
  title={\raisebox{-1pt}{\textcolor{white}{$\bigstar$}}\ 核心定理与严格准则},
  coltitle=white,
  attach boxed title to top left={yshift=-2.5mm,xshift=4mm},
  boxed title style={colback=RoyalBlue!85!black,sharp corners},
  sharp corners=south,
  top=6mm,bottom=3mm,left=3.5mm,right=3.5mm,
  boxrule=0.9pt,
  #1
}

% ---- 秒杀套路 (琥珀橙/烈焰金) ----
\newtcolorbox{trick}[1][]{%
  enhanced,breakable,
  colback=orange!4,colframe=DarkOrange!90!black,
  fonttitle=\bfseries\large,
  title={\raisebox{-1pt}{\textcolor{white}{$\lightning$}}\ 五书独家二级结论与秒杀套路},
  coltitle=white,
  attach boxed title to top left={yshift=-2.5mm,xshift=4mm},
  boxed title style={colback=DarkOrange!90!black,sharp corners},
  sharp corners=south,
  top=6mm,bottom=3mm,left=3.5mm,right=3.5mm,
  boxrule=0.9pt,
  #1
}

% ---- 避坑警示 (绯红/警戒红) ----
\newtcolorbox{pitfall}[1][]{%
  enhanced,breakable,
  colback=red!3,colframe=Crimson!85!black,
  fonttitle=\bfseries\large,
  title={\raisebox{-1pt}{\textcolor{white}{$\triangle$}}\ 考场避坑清单与典型易错点},
  coltitle=white,
  attach boxed title to top left={yshift=-2.5mm,xshift=4mm},
  boxed title style={colback=Crimson!85!black,sharp corners},
  sharp corners=south,
  top=6mm,bottom=3mm,left=3.5mm,right=3.5mm,
  boxrule=0.9pt,
  #1
}

% ---- 跨模块解题暗线 (紫罗兰/深紫) ----
\newtcolorbox{crosslink}[1][]{%
  enhanced,breakable,
  colback=violet!3,colframe=DarkViolet!75!black,
  fonttitle=\bfseries\large,
  title={\raisebox{-1pt}{\textcolor{white}{$\circlearrowleft$}}\ 跨模块解题暗线（知识大一统）},
  coltitle=white,
  attach boxed title to top left={yshift=-2.5mm,xshift=4mm},
  boxed title style={colback=DarkViolet!75!black,sharp corners},
  sharp corners=south,
  top=6mm,bottom=3mm,left=3.5mm,right=3.5mm,
  boxrule=0.9pt,
  #1
}

% ---- 真题切片与深度解析 (石板灰蓝) ----
\newtcolorbox{casestudy}[1][]{%
  enhanced,breakable,
  colback=SlateGray!4,colframe=SlateGray!70!black,
  fonttitle=\bfseries,
  title={代表性真题切片与破题精髓},
  coltitle=white,
  attach boxed title to top left={yshift=-2mm,xshift=4mm},
  boxed title style={colback=SlateGray!70!black,sharp corners},
  sharp corners=south,
  top=5mm,bottom=3mm,left=3.5mm,right=3.5mm,
  boxrule=0.8pt,
  #1
}

% ---- 考前速记 Cheatsheet 卡片 (翡翠绿) ----
\newtcolorbox{cheatcard}[1][]{%
  enhanced,breakable,
  colback=ForestGreen!3,colframe=ForestGreen!85!black,
  fonttitle=\bfseries\large,
  title={\raisebox{-1pt}{\textcolor{white}{$\checkmark$}}\ 冲刺速查金卡},
  coltitle=white,
  attach boxed title to top left={yshift=-2.5mm,xshift=4mm},
  boxed title style={colback=ForestGreen!85!black,sharp corners},
  sharp corners=south,
  top=6mm,bottom=3mm,left=3.5mm,right=3.5mm,
  boxrule=0.9pt,
  #1
}

%%% ============ 超链接、书签与目录层级 ============
\usepackage{hyperref}
\hypersetup{
  colorlinks=true,
  linkcolor=RoyalBlue!80!black,
  urlcolor=Teal!80!black,
  citecolor=ForestGreen!80!black,
  bookmarksnumbered=true,
  bookmarksopen=true,
  bookmarksopenlevel=2,
  pdfstartview=FitH,
  pdftitle={全国大学生数学竞赛（非数学类）竞赛通关红宝书},
  pdfauthor={数学竞赛知识图谱团队},
}
\usepackage{bookmark}

%%% ============ 列表、表格与页眉页脚 ============
\usepackage{enumitem}
\setlist{nosep,leftmargin=1.5em,topsep=2pt}
\usepackage{booktabs,longtable,array,multirow,tabularx}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[LE]{\small\leftmark}
\fancyhead[RO]{\small\rightmark}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.4pt}

% 考频星级徽章宏定义
\newcommand{\Stars}[1]{%
  \ensuremath{%
  \ifcase#1 \star\star\star\star\star%
  \or \bigstar\star\star\star\star%
  \or \bigstar\bigstar\star\star\star%
  \or \bigstar\bigstar\bigstar\star\star%
  \or \bigstar\bigstar\bigstar\bigstar\star%
  \or \bigstar\bigstar\bigstar\bigstar\bigstar%
  \fi}%
}
\newcommand{\StarBadge}[2]{%
  \tcbox[on line,colback=ForestGreen!12,colframe=ForestGreen!70!black,
    size=small,arc=2pt,boxrule=0.6pt]{%
    \small\bfseries\color{ForestGreen!80!black}考频 \Stars{#1}\ $\vert$\ #2 题%
  }%
}

%%% ============ 标题与封面信息 ============
\title{%
  \vspace{-1.5cm}
  {\Huge\bfseries\color{RoyalBlue!90!black}全国大学生数学竞赛（非数学类）}\\[12pt]
  {\Huge\bfseries\color{DarkOrange!95!black}竞 赛 通 关 红 宝 书}\\[16pt]
  {\Large\bfseries 全景知识图谱 $\cdot$ 秒杀套路 $\cdot$ 避坑清单 $\cdot$ 7天冲刺速记}\\[10pt]
  {\small\color{gray}深度融合第 01～17 届全部 184 道真题与五大经典名著精粹}
}
\author{%
  \bfseries 竞赛研究组 编著\\[4pt]
  \small 《大学生数学竞赛习题精讲》（陈兆斗） $\vert$ 《大学生数学竞赛教程》（吴洁）\\
  \small 《大学生数学竞赛教程》（蒲和平） $\vert$ 《大学数学竞赛指导》（国防科大）
}
\date{2026 年终极定稿版}
""")

    # 2. 正文前言与 22 节点全景索引表
    tex_parts.append(r"""
\begin{document}
\frontmatter
\maketitle

\chapter*{前言与考情全景总览}
\addcontentsline{toc}{chapter}{前言与考情全景总览}

本讲义深度整合全国大学生数学竞赛第 01～17 届初赛与第 16 届决赛全套 184 道真题，融合五本官方与经典竞赛教材之精髓：
\begin{enumerate}
  \item 《大学生数学竞赛习题精讲》（陈兆斗、郑连存、王辉、李为东，清华大学出版社）
  \item 《大学生数学竞赛教程》（吴洁，清华大学出版社）
  \item 《大学生数学竞赛教程》（蒲和平，电子工业出版社 2014 \& 三卷本核心专题精析）
  \item 《大学数学竞赛指导》（国防科技大学/清华大学出版社）
  \item 《全国大学生数学竞赛参赛指南》（全国大学生数学竞赛命题组）
\end{enumerate}

全文严格遵循 22 个二级知识点节点编码（M1-01 ～ M8-02），提供【跨模块解题暗线】、【核心定理与严格准则】、【五书独家二级结论与秒杀套路】、【考场避坑清单】与【真题切片】，助广大考生直通全国一等奖与决赛舞台！

\section*{总体考情全景与 22 节点核心指标索引表}
\begin{center}
\small
\begin{longtable}{ccp{4.2cm}cccp{3.5cm}}
\toprule
\textbf{模块} & \textbf{编码} & \textbf{知识节点名称} & \textbf{星级} & \textbf{题数} & \textbf{占比} & \textbf{历年真题分布} \\
\midrule
\endfirsthead
\toprule
\textbf{模块} & \textbf{编码} & \textbf{知识节点名称} & \textbf{星级} & \textbf{题数} & \textbf{占比} & \textbf{历年真题分布} \\
\midrule
\endhead
\bottomrule
\endfoot
M1 & \textbf{M1-01} & 函数性质与构造 & $\bigstar\star\star\star\star$ & 0 & 0.0\% & 渗透于各模块证明 \\
M1 & \textbf{M1-02} & 极限求解（综合） & $\bigstar\bigstar\bigstar\bigstar\bigstar$ & 34 & 18.5\% & 01--17全覆盖 \\
M1 & \textbf{M1-03} & 连续性与间断点 & $\bigstar\star\star\star\star$ & 2 & 1.1\% & 14, 16-决赛 \\
\midrule
M2 & \textbf{M2-01} & 导数与高阶导数计算 & $\bigstar\bigstar\bigstar\bigstar\star$ & 10 & 5.4\% & 01,02,04,07,08,10,12,15,16决 \\
M2 & \textbf{M2-02} & 中值定理与不等式证明 & $\bigstar\bigstar\bigstar\star\star$ & 8 & 4.3\% & 02,03,06,11,12,13,14,16决 \\
M2 & \textbf{M2-03} & 极值、凹凸性与曲率 & $\bigstar\star\star\star\star$ & 2 & 1.1\% & 05, 16 \\
\midrule
M3 & \textbf{M3-01} & 不定积分技巧 & $\bigstar\bigstar\star\star\star$ & 4 & 2.2\% & 09, 10, 11, 16 \\
M3 & \textbf{M3-02} & 定积分与区间再现 & $\bigstar\bigstar\star\star\star$ & 5 & 2.7\% & 05, 06, 11, 12, 15 \\
M3 & \textbf{M3-03} & 变限积分与反常积分 & $\bigstar\bigstar\bigstar\bigstar\star$ & 12 & 6.5\% & 01,02,04,05,06,07,08,09,13,17 \\
M3 & \textbf{M3-04} & 积分不等式与几何应用 & $\bigstar\bigstar\bigstar\bigstar\bigstar$ & 14 & 7.6\% & 01,03,04,05,07,08,09,10,14,15,16,17 \\
\midrule
M4 & \textbf{M4-01} & 空间解析几何与向量 & $\bigstar\bigstar\bigstar\bigstar\star$ & 10 & 5.4\% & 01,02,04,06,07,08,13,14,16,17 \\
M4 & \textbf{M4-02} & 多元偏导与全微分 & $\bigstar\bigstar\bigstar\star\star$ & 9 & 4.9\% & 02,04,09,10,12,15,16,16决 \\
M4 & \textbf{M4-03} & 隐函数与条件极值 & $\bigstar\bigstar\star\star\star$ & 5 & 2.7\% & 03, 07, 11, 13, 17 \\
\midrule
M5 & \textbf{M5-01} & 二重积分（换序/极坐标） & $\bigstar\bigstar\bigstar\star\star$ & 8 & 4.3\% & 01, 03, 07, 12, 13, 14 \\
M5 & \textbf{M5-02} & 三重积分（柱面/球面） & $\bigstar\bigstar\bigstar\star\star$ & 9 & 4.9\% & 02,04,06,08,09,10,11,15,17 \\
M5 & \textbf{M5-03} & 第一型曲线与曲面积分 & $\bigstar\bigstar\star\star\star$ & 5 & 2.7\% & 03, 11, 15, 16决, 17 \\
\midrule
M6 & \textbf{M6-01} & 第二型曲线积分与格林 & $\bigstar\bigstar\bigstar\star\star$ & 9 & 4.9\% & 01,02,04,05,09,10,11,12,16 \\
M6 & \textbf{M6-02} & 第二型曲面与高斯散度 & $\bigstar\bigstar\star\star\star$ & 5 & 2.7\% & 05, 06, 13, 16, 16决 \\
\midrule
M7 & \textbf{M7-01} & 一阶与可降阶微分方程 & $\bigstar\bigstar\star\star\star$ & 6 & 3.3\% & 08, 11, 14, 15, 16, 17 \\
M7 & \textbf{M7-02} & 高阶常系数与欧拉方程 & $\bigstar\bigstar\star\star\star$ & 4 & 2.2\% & 01, 06, 13, 16决 \\
\midrule
M8 & \textbf{M8-01} & 常数项级数敛散性 & $\bigstar\bigstar\bigstar\bigstar\bigstar$ & 14 & 7.6\% & 01,02,04,05,06,10,12,13,14,15,16,16决,17 \\
M8 & \textbf{M8-02} & 幂级数与傅里叶级数 & $\bigstar\bigstar\bigstar\star\star$ & 8 & 4.3\% & 01, 03, 07, 08, 11, 14, 15 \\
\bottomrule
\end{longtable}
\end{center}

\tableofcontents
\mainmatter
""")

    # 3. 第一章：函数、极限与连续
    tex_parts.append(r"""
% ==============================================================================
% 第一章  函数、极限与连续
% ==============================================================================
\chapter{函数、极限与连续}
\label{ch:M1}

\begin{crosslink}
\begin{enumerate}
  \item \textbf{泰勒展开 $\to$ 极限 + 中值定理证明 + 级数求和}：泰勒展开是全卷暗线之王。极限题（M1-02）中用于定阶求首项非零系数；中值定理证明（M2-02）中在中点展开消一阶导；级数求和（M8-02）中由展开式反求高阶导数 $f^{(n)}(0)$；积分不等式（M3-04）中用于估计余项上界。
  \item \textbf{构造辅助函数 $\to$ 中值定理 + 积分不等式 + 微分方程}：M1-01 的 8 大辅助函数构造型贯穿 M2-02（罗尔定理）、M3-04（变限积分单调性证明）、M7-01（积分因子法解微分方程），是所有大题证明题的统一底层工具。
  \item \textbf{等价无穷小 $\to$ 极限 + 级数通项估计}：M1-02 的等价无穷小表直接用于 M8-01 常数项级数通项的渐近阶估计与 $p$-级数比对判敛。
\end{enumerate}
\end{crosslink}

\section{函数性质与构造}
\StarBadge{1}{0}

\begin{theorem}[title={函数基本对称性与分析性质}]
\begin{itemize}
  \item \textbf{奇偶性定义}：若 $f(-x) = -f(x)$，则为奇函数（若在 $0$ 处有定义则必有 $f(0)=0$）；若 $f(-x) = f(x)$，则为偶函数。
  \item \textbf{广义对称轴与对称中心}：
    \begin{align*}
      f(2a-x) = f(x) &\iff x=a \text{ 为图象对称轴} \\
      f(2a-x) = -f(x) &\iff (a,0) \text{ 为图象对称中心} \\
      f(a+x) + f(a-x) = 2b &\iff (a,b) \text{ 为图象对称中心}
    \end{align*}
  \item \textbf{常见周期性递推关系}：
    \begin{align*}
      f(x+a) = -f(x) &\implies T=2a, &\quad f(x+a) = \frac{1}{f(x)} &\implies T=2a \\
      f(x+a) = -\frac{1}{f(x)} &\implies T=2a, &\quad f(x+a) = \frac{1-f(x)}{1+f(x)} &\implies T=4a
    \end{align*}
  \item \textbf{周期函数积分不变性}：若 $f(x)$ 连续且以 $T$ 为周期，则对任意实数 $a$ 有 $\displaystyle\int_a^{a+T} f(x)\,dx = \int_0^T f(x)\,dx$。
  \item \textbf{反函数单调性与凹凸性}：若 $f(x)$ 严格单调增加且上凸（$f''<0$），则其反函数 $f^{-1}(y)$ 严格单调增加且下凹（$(f^{-1})''>0$）。
\end{itemize}
\end{theorem}

\begin{trick}[title={辅助函数构造 8 大基本型与不动点技巧}]
\begin{enumerate}
  \item \textbf{和差型}：$F(x) = f(x) - g(x)$（用于证明 $f(x)=g(x)$）。
  \item \textbf{指数衰减乘积型}：$F(x) = e^{-\lambda x} f(x)$（解决 $f'(x) - \lambda f(x) = 0$）。
  \item \textbf{幂函数乘积型}：$F(x) = x^n f(x)$（解决 $x f'(x) + n f(x) = 0$）。
  \item \textbf{商型}：$F(x) = \dfrac{f(x)}{g(x)}$（解决 $f'(x)g(x) - f(x)g'(x) = 0$）。
  \item \textbf{积分型}：$F(x) = \displaystyle\int_a^x f(t)\,dt$（将导数问题提升为原函数问题）。
  \item \textbf{割线几何型}：$F(x) = f(x) - f(a) - \dfrac{f(b)-f(a)}{b-a}(x-a)$。
  \item \textbf{双曲/三角型}：$F(x) = f(x)\cos x - f'(x)\sin x$。
  \item \textbf{积分因子型}：$F(x) = e^{\int P(x)\,dx} f(x)$。
  \item \textbf{柯西函数方程求导法}（陈兆斗首推）：若 $f(x+y)=f(x)+f(y)$ 且单点 $x=0$ 可微，取差商极限化为微分方程 $f'(x)=f'(0)$，解得 $f(x)=cx$。
\end{enumerate}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：误在非连通区间使用单调性：由 $f'(x)>0$ 推断单调增必须在连通区间上，如 $f(x)=1/x$ 在 $(-\infty,0)\cup(0,+\infty)$ 上不是单调减函数。
  \item \textbf{【高频陷阱】}：周期函数积分平移误用：只有积分区间长度等于周期 $T$ 时才有滑动不变性，非周期区间需分段拆开。
\end{itemize}
\end{pitfall}

\section{极限求解（综合）}
\StarBadge{5}{34}

\begin{theorem}[title={极限核心工具体系与 Stolz 定理}]
\textbf{1. 常用等价无穷小（$x\to 0$）}：
\[
\sin x \sim x,\quad \tan x \sim x,\quad \arcsin x \sim x,\quad \arctan x \sim x
\]
\[
e^x-1 \sim x,\quad \ln(1+x) \sim x,\quad 1-\cos x \sim \frac{1}{2}x^2,\quad (1+x)^\alpha-1 \sim \alpha x
\]

\textbf{2. 常用麦克劳林展开式（$x\to 0$）}：
\begin{align*}
\sin x &= x - \frac{x^3}{6} + \frac{x^5}{120} + o(x^5), &\quad \cos x &= 1 - \frac{x^2}{2} + \frac{x^4}{24} + o(x^4) \\
\tan x &= x + \frac{x^3}{3} + \frac{2x^5}{15} + o(x^5), &\quad \arcsin x &= x + \frac{x^3}{6} + \frac{3x^5}{40} + o(x^5) \\
\arctan x &= x - \frac{x^3}{3} + \frac{x^5}{5} + o(x^5), &\quad \ln(1+x) &= x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + o(x^4) \\
e^x &= 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + o(x^4), &\quad (1+x)^\alpha &= 1 + \alpha x + \frac{\alpha(\alpha-1)}{2}x^2 + o(x^2)
\end{align*}

\textbf{3. 幂指函数 $1^\infty$ 型标准公式}：当 $u(x)\to 1,\, v(x)\to\infty$ 时，
\[
\lim u(x)^{v(x)} = \exp\left(\lim v(x)[u(x)-1]\right)
\]

\textbf{4. Stolz--Ces\`{a}ro 定理}：
\begin{itemize}
  \item $\dfrac{*}{\infty}$ 型：设数列 $\{y_n\}$ 严格单调增加趋于 $+\infty$，若 $\displaystyle\lim_{n\to\infty}\frac{x_n - x_{n-1}}{y_n - y_{n-1}} = L$（有限或 $\pm\infty$），则 $\displaystyle\lim_{n\to\infty}\frac{x_n}{y_n} = L$。
  \item $\dfrac{0}{0}$ 型：设 $x_n\to 0, y_n\to 0$ 且 $\{y_n\}$ 严格单调减，若差商极限为 $L$，则 $\displaystyle\lim_{n\to\infty}\frac{x_n}{y_n}=L$。
\end{itemize}

\textbf{5. 定积分定义求和式极限}：
\[
\lim_{n\to\infty} \frac{1}{n}\sum_{i=1}^n f\left(\frac{i}{n}\right) = \int_0^1 f(x)\,dx,\qquad \lim_{n\to\infty} \sum_{i=1}^n \frac{1}{n+i} = \ln 2
\]
\end{theorem}

\begin{trick}[title={三角差主部速查表与递推数列渐近阶}]
\begin{itemize}
  \item \textbf{吴洁三角差主部速查表（$x\to 0$）}：
    \begin{align*}
      x - \sin x &\sim \frac{1}{6}x^3, &\quad \tan x - x &\sim \frac{1}{3}x^3, &\quad \tan x - \sin x &\sim \frac{1}{2}x^3 \\
      \arcsin x - x &\sim \frac{1}{6}x^3, &\quad x - \arctan x &\sim \frac{1}{3}x^3, &\quad \sin x - x\cos x &\sim \frac{1}{3}x^3 \\
      x - \sin x\cos x &\sim \frac{2}{3}x^3, &\quad e^x - 1 - x &\sim \frac{1}{2}x^2, &\quad x - \ln(1+x) &\sim \frac{1}{2}x^2
    \end{align*}
  \item \textbf{递推数列渐近阶分析法}：设 $x_{n+1} = f(x_n)$ 且 $x_n\to 0$。若麦克劳林展开 $f(x)=x-cx^{p+1}+o(x^{p+1})$，则利用倒数幂差 $\dfrac{1}{x_{n+1}^p} - \dfrac{1}{x_n^p} \to cp$，由 Stolz 定理秒出 $x_n \sim (cpn)^{-1/p}$。
  \item \textbf{分母定阶与非零因式提取}：分母连乘积先定最低阶 $x^k$，分子非零因式 $\lim B(x)\ne 0$ 必须先提出来，分子展开严格截断到 $x^k$ 阶。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：加减运算中对局部项滥用等价无穷小（如把 $\tan x-\sin x$ 错换为 $x-x=0$ 导致全题覆灭）。
  \item \textbf{【高频陷阱】}：遇到导数振荡无极限（如 $x^2\sin\frac{1}{x}$）时强行套洛必达法则。
  \item \textbf{【高频陷阱】}：$1^\infty$ 题型未化为标准指数形式，草率对底数取极限直接写 1。
\end{itemize}
\end{pitfall}

\begin{casestudy}[title={第 08 届初赛 8(1) 与第 12 届初赛 12(1)}]
\textbf{【08届8(1)】}：求 $\displaystyle\lim_{x\to 0}\frac{\tan(\sin x)-\sin(\tan x)}{x^7}$。\\
\textbf{破题}：展开 $\tan(\sin x) = x + \frac{x^3}{6} - \frac{x^5}{40} - \frac{55}{1008}x^7 + \cdots$ 与 $\sin(\tan x) = x + \frac{x^3}{6} - \frac{x^5}{40} - \frac{113}{1008}x^7 + \cdots$，作差得首项系数 $\dfrac{1}{30}$。

\textbf{【12届12(1)】}：求 $\displaystyle\lim_{x\to 0}\frac{e^x-1-x-\frac{x^2}{2}}{x^3}$。首个未抵消项为 $\dfrac{x^3}{6}$，答案 $\dfrac{1}{6}$。
\end{casestudy}

\section{连续性与间断点}
\StarBadge{1}{2}

\begin{theorem}[title={间断点分类与闭区间连续函数四大定理}]
\textbf{1. 连续性定义}：$f(x)$ 在 $x_0$ 连续 $\iff \lim_{x\to x_0^-}f(x) = \lim_{x\to x_0^+}f(x) = f(x_0)$。

\textbf{2. 间断点分类标准}：
\begin{itemize}
  \item \textbf{第一类间断点}（左右极限均存在）：
    \begin{itemize}
      \item 可去间断点：$\lim_{x\to x_0} f(x)$ 存在但不等于 $f(x_0)$（或在 $x_0$ 未定义）；
      \item 跳跃间断点：$f(x_0^+) \ne f(x_0^-)$。
    \end{itemize}
  \item \textbf{第二类间断点}（左右极限至少有一侧不存在）：
    \begin{itemize}
      \item 无穷间断点：至少一侧极限为 $\pm\infty$；
      \item 振荡间断点：极限在某区间内无限次振荡（如 $\sin\frac{1}{x}$ 在 $x=0$）。
    \end{itemize}
\end{itemize}

\textbf{3. 闭区间连续函数四大定理}：
\begin{enumerate}
  \item \textbf{有界性定理}：$f\in C[a,b] \implies f$ 在 $[a,b]$ 上有界；
  \item \textbf{最值定理}：$f\in C[a,b] \implies$ 必能取到最大值 $M$ 与最小值 $m$；
  \item \textbf{介值定理}：若 $m < \mu < M$，则 $\exists \xi\in[a,b]$ 使 $f(\xi) = \mu$；
  \item \textbf{零点存在定理}：若 $f(a)f(b)<0$，则 $\exists \xi\in(a,b)$ 使 $f(\xi)=0$。
\end{enumerate}

\textbf{4. 一致连续性（Cantor 定理）}：若 $f(x)$ 在闭区间 $[a,b]$ 上连续，则必在 $[a,b]$ 上一致连续。开区间 $(a,b)$ 上连续函数一致连续的充要条件是：两端点单侧极限 $\lim_{x\to a^+}f(x)$ 与 $\lim_{x\to b^-}f(x)$ 均存在且有限。
\end{theorem}

\begin{trick}[title={达布中值定理与离散均值连续化}]
\begin{itemize}
  \item \textbf{达布定理（导函数介值性）}：若 $f(x)$ 在 $[a,b]$ 上可导，则导函数 $f'(x)$ 在区间内具有介值性，且导函数绝不可能出现第一类间断点（可去与跳跃）。
  \item \textbf{离散加权均值化连续值}：对连续函数 $f(x)$ 与正权重 $\sum \lambda_i = 1$（$\lambda_i>0$），在区间内必存在一点 $\xi$ 使得 $\sum \lambda_i f(x_i) = f(\xi)$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：混淆“极限存在”与“连续”：极限存在但点未定义或不等于函数值仍属于可去间断点。
  \item \textbf{【高频陷阱】}：开区间连续直接滥用最值定理：最值定理仅对\textbf{闭区间}成立。
\end{itemize}
\end{pitfall}
""")

    # 4. 第二章：一元函数微分学
    tex_parts.append(r"""
% ==============================================================================
% 第二章  一元函数微分学
% ==============================================================================
\chapter{一元函数微分学}
\label{ch:M2}

\begin{crosslink}
\begin{enumerate}
  \item \textbf{中值定理 $\to$ 积分不等式 + 级数估计}：拉格朗日中值定理（M2-02）常用于积分不等式（M3-04）的放缩，也用于级数通项差分估计（M8-01）中 $f(n)-f(n-1)=f'(\xi)$ 的渐近分析。
  \item \textbf{导数零点定理 $\to$ 积分方程 + 常微分方程}：M2-02 的导数零点个数定理直接联系 M3-03 变限积分求导后的零点分析，以及 M7 微分方程解的振荡性讨论。
  \item \textbf{高阶导数 $\to$ 幂级数系数 + 傅里叶系数}：M2-01 的 $f^{(n)}(0) = n! \cdot a_n$（麦克劳林系数法）直接桥接 M8-02 幂级数求和的逆向操作。
\end{enumerate}
\end{crosslink}

\section{导数与高阶导数计算}
\StarBadge{4}{10}

\begin{theorem}[title={高阶导数、隐函数与参数方程求导体系}]
\textbf{1. 莱布尼茨公式 (Leibniz Formula)}：
\[
(uv)^{(n)} = \sum_{k=0}^n \binom{n}{k} u^{(n-k)} v^{(k)}
\]

\textbf{2. 参数方程求导公式}：设 $x=x(t), y=y(t)$，
\[
\frac{dy}{dx} = \frac{y'_t}{x'_t},\qquad \frac{d^2y}{dx^2} = \frac{\frac{d}{dt}\left(\frac{y'_t}{x'_t}\right)}{x'_t} = \frac{y''_{tt}x'_t - y'_tx''_{tt}}{(x'_t)^3}
\]

\textbf{3. 隐函数一阶与二阶求导公式}：设 $F(x,y)=0$ 且 $F_y \ne 0$：
\[
y' = -\frac{F_x}{F_y},\qquad y'' = -\frac{F_{xx}F_y^2 - 2F_{xy}F_xF_y + F_{yy}F_x^2}{F_y^3}
\]

\textbf{4. 反函数导数公式}：
\[
\frac{dx}{dy} = \frac{1}{y'},\qquad \frac{d^2x}{dy^2} = -\frac{y''}{(y')^3},\qquad \frac{d^3x}{dy^3} = \frac{3(y'')^2 - y' y'''}{(y')^5}
\]

\textbf{5. 常用函数 $n$ 阶导数通项}：
\begin{align*}
(e^{ax})^{(n)} &= a^n e^{ax}, &\quad (\sin ax)^{(n)} &= a^n \sin\left(ax + \frac{n\pi}{2}\right) \\
(\cos ax)^{(n)} &= a^n \cos\left(ax + \frac{n\pi}{2}\right), &\quad (\ln(1+x))^{(n)} &= \frac{(-1)^{n-1}(n-1)!}{(1+x)^n} \\
\left(\frac{1}{x-a}\right)^{(n)} &= \frac{(-1)^n n!}{(x-a)^{n+1}}, &\quad (x^m)^{(n)} &= \frac{m!}{(m-n)!}x^{m-n}\ (m\ge n)
\end{align*}
\end{theorem}

\begin{trick}[title={求 $f^{(n)}(0)$ 的三大独门绝技}]
\begin{enumerate}
  \item \textbf{麦克劳林系数反求法}（吴洁独家）：若 $f(x)$ 易展开为幂级数 $\sum a_n x^n$，则必有 $f^{(n)}(0) = n! \cdot a_n$。
  \item \textbf{微分方程法求高阶导}（陈兆斗独家）：对反三角函数（如 $y=\arcsin x$），求导消根号得 $(1-x^2)y'^2 = 1$ 或 $(1-x^2)y'' - xy' = 0$，对该式两边套用莱布尼茨公式求 $n-1$ 阶导，代入 $x=0$ 导出递推关系。
  \item \textbf{部分分式裂项法}（蒲和平首推）：对有理分式 $f(x) = \dfrac{P(x)}{Q(x)}$，先拆为部分分式，再套单项通项公式。
\end{enumerate}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：参数方程求二阶导分母忘记除以 $x'_t$（错写成 $y''_{tt}/x''_{tt}$ 导致全题零分）。
  \item \textbf{【高频陷阱】}：隐函数求导时，对含 $y$ 的项（如 $f(y)$）求导遗漏内层链式导数 $y'$。
\end{itemize}
\end{pitfall}

\section{微分中值定理与不等式证明}
\StarBadge{3}{8}

\begin{theorem}[title={四大微分中值定理严格表述与前提条件}]
\begin{itemize}
  \item \textbf{罗尔中值定理 (Rolle)}：若 $f \in C[a,b]$，$f \in D(a,b)$，且 $f(a) = f(b)$，则 $\exists \xi \in (a,b)$ 使得 $f'(\xi) = 0$。
  \item \textbf{拉格朗日中值定理 (Lagrange)}：若 $f \in C[a,b]$，$f \in D(a,b)$，则 $\exists \xi \in (a,b)$ 使得 $f(b) - f(a) = f'(\xi)(b-a)$。
  \item \textbf{柯西中值定理 (Cauchy)}：若 $f, g \in C[a,b]$，$f, g \in D(a,b)$，且 $\forall x\in(a,b),\, g'(x) \ne 0$（保证 $g(a)\ne g(b)$），则 $\exists \xi \in (a,b)$ 使得
  \[
  \frac{f(b)-f(a)}{g(b)-g(a)} = \frac{f'(\xi)}{g'(\xi)}
  \]
  \item \textbf{泰勒中值定理 (Taylor with Lagrange Remainder)}：若 $f$ 在含 $x, x_0$ 的闭区间上具有 $n+1$ 阶导数，则
  \[
  f(x) = \sum_{k=0}^n \frac{f^{(k)}(x_0)}{k!}(x-x_0)^k + \frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}\quad (\xi \text{ 严格介于 } x \text{ 与 } x_0 \text{ 之间})
  \]
\end{itemize}
\end{theorem}

\begin{trick}[title={中值定理辅助函数构造与中点泰勒展开}]
\begin{itemize}
  \item \textbf{四大经典积分因子型}：
    \begin{align*}
      f'(\xi) + \lambda f(\xi) = 0 &\implies F(x) = e^{\lambda x} f(x) \\
      x f'(\xi) + n f(\xi) = 0 &\implies F(x) = x^n f(x) \\
      f'(\xi) + g'(x)f(\xi) = 0 &\implies F(x) = e^{g(x)} f(x) \\
      f'(\xi)g(\xi) - f(\xi)g'(\xi) = 0 &\implies F(x) = \frac{f(x)}{g(x)}
    \end{align*}
  \item \textbf{中点泰勒展开消除一阶导数法}（蒲和平首推）：若已知 $|f''(x)|\le M$，分别在区间中点 $c=\frac{a+b}{2}$ 将 $f(a)$ 和 $f(b)$ 展开到二阶，相减直接消除 $f'(c)(b-c)$ 项，秒出导数界不等式。
  \item \textbf{双中值分段法}：结论含两个不同中值点（如 $f'(\xi)+f'(\eta)$），通常在分段点（如中点）使用两次拉格朗日，或一次拉格朗日一次柯西消去端点差。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：同一题两个子区间使用拉格朗日定理时，误设同一个中值符号 $\xi$（应分别设 $\xi_1, \xi_2$）。
  \item \textbf{【高频陷阱】}：中值点 $\xi$ 必须位于“开区间” $(a,b)$ 内部，不可取端点。
\end{itemize}
\end{pitfall}

\section{极值、凹凸性与曲率}
\StarBadge{1}{2}

\begin{theorem}[title={极值充分条件与曲率计算公式}]
\textbf{1. 极值充分条件}：
\begin{itemize}
  \item 第一充分条件：$f'(x)$ 在驻点左正右负为极大值，左负右正为极小值。
  \item 第二充分条件：$f'(x_0)=0$ 时，$f''(x_0)<0$ 为极大值，$f''(x_0)>0$ 为极小值。
  \item 第三充分条件：若 $f'(x_0)=\cdots=f^{(n-1)}(x_0)=0$ 且 $f^{(n)}(x_0)\ne 0$：$n$ 为偶数取极值；$n$ 为奇数不是极值而是拐点。
\end{itemize}

\textbf{2. 曲率与曲率半径公式}：
\begin{itemize}
  \item 直角坐标显式 $y=f(x)$：
  \[
  K = \frac{|y''|}{(1+y'^2)^{3/2}},\qquad \rho = \frac{1}{K} = \frac{(1+y'^2)^{3/2}}{|y''|}
  \]
  \item 参数方程 $x=x(t), y=y(t)$：
  \[
  K = \frac{|x'y'' - y'x''|}{(x'^2 + y'^2)^{3/2}}
  \]
  \item 极坐标曲线 $r=r(\theta)$：
  \[
  K = \frac{|r^2 + 2r'^2 - r r''|}{(r^2 + r'^2)^{3/2}}
  \]
\end{itemize}
\end{theorem}

\begin{trick}[title={切线隔离法与渐近线三步判定}]
\begin{itemize}
  \item \textbf{切线隔离法证明不等式}：若 $f(x)$ 严格下凸（$f''>0$），则曲线恒处于其切线上方：$f(x) \ge f(x_0) + f'(x_0)(x-x_0)$，在 $x_0=0$ 或 $1$ 处切线放缩可秒杀复杂代数不等式。
  \item \textbf{斜渐近线三步判定法}：
  \[
  k = \lim_{x\to\infty} \frac{f(x)}{x},\qquad b = \lim_{x\to\infty} [f(x) - kx] \implies y = kx + b
  \]
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：曲率公式分子漏加绝对值（几何曲率定义恒非负）。
  \item \textbf{【高频陷阱】}：拐点答案只写自变量 $x_0$，漏写成平面点坐标对 $(x_0, f(x_0))$。
\end{itemize}
\end{pitfall}
""")

    # 5. 第三章：一元函数积分学
    tex_parts.append(r"""
% ==============================================================================
% 第三章  一元函数积分学
% ==============================================================================
\chapter{一元函数积分学}
\label{ch:M3}

\begin{crosslink}
\begin{enumerate}
  \item \textbf{定积分定义 $\to$ 极限求和 + 级数求和}：M3 定积分的黎曼和定义直接为 M1-02 数列和式极限提供计算工具，也为 M8-01 正项级数的积分判别法提供理论依据。
  \item \textbf{分部积分 $\to$ 递推公式 + 级数求和 + 微分方程}：分部积分技巧串联 M3-02（华里士/点火公式递推）、M8-02（幂级数逐项积分）、M7-02（常数变易法特解公式）。
  \item \textbf{反常积分 $\to$ 级数敛散性}：M3-03 的 $p$-积分判敛准则与 M8-01 的 $p$-级数判敛准则互为连续/离散对偶；狄利克雷/阿贝尔积分判别法与级数判别法形式完全一致。
\end{enumerate}
\end{crosslink}

\section{不定积分技巧}
\StarBadge{2}{4}

\begin{theorem}[title={基本积分公式与换元/分部法严格法则}]
\textbf{1. 常见不定积分公式}：
\[
\int \frac{dx}{x^2+a^2} = \frac{1}{a}\arctan\frac{x}{a} + C,\qquad \int \frac{dx}{x^2-a^2} = \frac{1}{2a}\ln\left|\frac{x-a}{x+a}\right| + C
\]
\[
\int \frac{dx}{\sqrt{a^2-x^2}} = \arcsin\frac{x}{a} + C,\qquad \int \frac{dx}{\sqrt{x^2\pm a^2}} = \ln\left|x+\sqrt{x^2\pm a^2}\right| + C
\]
\[
\int \sec x\,dx = \ln|\sec x + \tan x| + C,\qquad \int \csc x\,dx = \ln|\csc x - \cot x| + C
\]

\textbf{2. 第二类换元法严格条件}：代换函数 $x = \varphi(t)$ 必须具有连续导数且在对应区间上\textbf{严格单调}（保证反函数存在且连续可导）。

\textbf{3. 欧拉代换三公式}：
\begin{enumerate}
  \item $a>0 \implies \sqrt{ax^2+bx+c} = \pm\sqrt{a}x + t$
  \item $c>0 \implies \sqrt{ax^2+bx+c} = xt \pm \sqrt{c}$
  \item 方程有两实根 $\alpha, \beta \implies \sqrt{a(x-\alpha)(x-\beta)} = t(x-\alpha)$
\end{enumerate}
\end{theorem}

\begin{trick}[title={倒代换、万能代换速算表与表格分部积分}]
\begin{itemize}
  \item \textbf{倒代换（$x=1/t$）速杀根式}：分母中根号外 $x$ 幂次高于根号内多项式最高次时，令 $x=1/t, dx=-dt/t^2$，瞬间化为整式。
  \item \textbf{万能代换速算化简表}：
    \begin{align*}
      R(-\sin x, \cos x) &= -R(\sin x, \cos x) \implies \text{令 } u = \cos x \\
      R(\sin x, -\cos x) &= -R(\sin x, \cos x) \implies \text{令 } u = \sin x \\
      R(-\sin x, -\cos x) &= R(\sin x, \cos x) \implies \text{令 } u = \tan x,\, dx = \frac{du}{1+u^2}
    \end{align*}
  \item \textbf{表格分部积分法 (Tabular Integration)}：对 $P_n(x)e^{ax}$ 或 $P_n(x)\sin bx$，左列连续求导至 0，右列连续积分，斜向交叉连线相乘并交替赋予正负号，10 秒写出答案。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：不定积分最终结果漏写任意常数 $+C$。
  \item \textbf{【高频陷阱】}：三角代换 $x=a\sin t$ 算完后反代时，未画辅助直角三角形导致符号或无理式还原错误。
\end{itemize}
\end{pitfall}

\section{定积分计算与对称性/区间再现}
\StarBadge{2}{5}

\begin{theorem}[title={区间再现、华里士点火公式与正交三角积分}]
\textbf{1. 区间再现公式 (King's Property)}：
\[
\int_a^b f(x)\,dx = \int_a^b f(a+b-x)\,dx = \frac{1}{2}\int_a^b [f(x) + f(a+b-x)]\,dx
\]

\textbf{2. 华里士公式（点火公式 Wallis Formula）}：
\[
I_n = \int_0^{\pi/2}\sin^n x\,dx = \int_0^{\pi/2}\cos^n x\,dx = \begin{cases} \dfrac{n-1}{n}\dfrac{n-3}{n-2}\cdots\dfrac{1}{2}\cdot\dfrac{\pi}{2} & (n \text{ 为正偶数}) \\[8pt] \dfrac{n-1}{n}\dfrac{n-3}{n-2}\cdots\dfrac{2}{3}\cdot 1 & (n \text{ 为大于1奇数}) \end{cases}
\]

\textbf{3. 三角函数正交性定积分}：
\[
\int_0^{2\pi}\sin(mx)\cos(nx)\,dx = 0,\qquad \int_0^{2\pi}\sin(mx)\sin(nx)\,dx = \pi\delta_{mn}
\]
\end{theorem}

\begin{trick}[title={区间再现消分母与偶函数乘指数消元}]
\begin{itemize}
  \item \textbf{区间再现秒杀分母}：若 $f(x)+f(a+b-x)=C$，则定积分恒等于 $\dfrac{C(b-a)}{2}$：
  \[
  \int_0^{\pi/2}\frac{\sin^k x}{\sin^k x + \cos^k x}\,dx = \frac{\pi}{4},\qquad \int_0^{\pi/2}\frac{1}{1+\tan^k x}\,dx = \frac{\pi}{4}
  \]
  \item \textbf{偶函数乘指数分母消元}（吴洁独家）：若 $f(x)$ 在 $[-a,a]$ 上为偶函数，则：
  \[
  \int_{-a}^a \frac{f(x)}{1+e^x}\,dx = \int_0^a f(x)\,dx
  \]
  \item \textbf{消除自变量 $x$ 因子}：$\displaystyle\int_0^\pi x f(\sin x)\,dx = \frac{\pi}{2}\int_0^\pi f(\sin x)\,dx$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：换元忘记换限，做 $x=-t$ 换元时上下限符号未随负号倒置导致整体正负号颠倒。
  \item \textbf{【高频陷阱】}：区间再现必须是原积分 $I$，变换后为 $I$，两式相加 $2I = \dots$，切勿直接写等于自身。
\end{itemize}
\end{pitfall}

\section{变限积分与反常积分敛散性}
\StarBadge{4}{12}

\begin{theorem}[title={变限积分莱布尼茨求导公式与反常积分判别法}]
\textbf{1. 变限积分莱布尼茨求导公式}：
\[
\frac{d}{dx}\int_{\alpha(x)}^{\beta(x)} f(x,t)\,dt = f(x,\beta(x))\beta'(x) - f(x,\alpha(x))\alpha'(x) + \int_{\alpha(x)}^{\beta(x)} \frac{\partial f}{\partial x}(x,t)\,dt
\]

\textbf{2. 反常积分 $p$-积分比较审敛量}：
\begin{itemize}
  \item 无穷限反常积分 $\displaystyle\int_a^{+\infty}\frac{dx}{x^p}$ ($a>0$)：$p>1$ 收敛；$p\le 1$ 发散。
  \item 瑕积分 $\displaystyle\int_a^b \frac{dx}{(x-a)^p}$：$p<1$ 收敛；$p\ge 1$ 发散。
\end{itemize}

\textbf{3. 狄利克雷与阿贝尔积分判别法}：
\begin{itemize}
  \item 狄利克雷法：若 $F(A) = \int_a^A f(x)\,dx$ 有界，且 $g(x)$ 在 $[a,+\infty)$ 上单调趋于 0，则 $\int_a^{+\infty}fg\,dx$ 收敛。
  \item 阿贝尔法：若 $\int_a^{+\infty}f(x)\,dx$ 收敛，且 $g(x)$ 单调有界，则 $\int_a^{+\infty}fg\,dx$ 收敛。
\end{itemize}
\end{theorem}

\begin{trick}[title={变限积分拆项与待定常数法解积分方程}]
\begin{itemize}
  \item \textbf{核内含 $x$ 必须拆项}：遇到 $\int_0^x (x-t)f(t)\,dt$，严禁直接对核内求导！必须拆为 $x\int_0^x f(t)\,dt - \int_0^x t f(t)\,dt$ 再按乘积求导。
  \item \textbf{待定常数法解积分方程}：若积分限为常数（如 $f(x) = x^2 + \int_0^1 f(t)\,dt$），设常数 $A = \int_0^1 f(t)\,dt$，化为代数式 $f(x)=x^2+A$，两边积分回代定常数 $A$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：被积函数含自变量 $x$ 时盲目套用牛顿-莱布尼茨公式，漏掉对参数求偏导的积分项。
  \item \textbf{【高频陷阱】}：反常积分比较审敛时，被积函数在区间内未保持恒正号导致审敛法失效。
\end{itemize}
\end{pitfall}

\section{积分不等式与几何应用}
\StarBadge{5}{14}

\begin{theorem}[title={积分中值定理与柯西-施瓦茨不等式严格条件}]
\textbf{1. 柯西-施瓦茨积分不等式 (Cauchy-Schwarz)}：
\[
\left(\int_a^b f(x)g(x)\,dx\right)^2 \le \left(\int_a^b f^2(x)\,dx\right)\left(\int_a^b g^2(x)\,dx\right)
\]
等号成立当且仅当 $f(x)$ 与 $g(x)$ 在 $[a,b]$ 上几乎处处线性相关（$f(x) = c g(x)$）。

\textbf{2. 积分第一中值定理严格条件}：若 $f \in C[a,b]$，$g(x)$ 在 $[a,b]$ 上\textbf{定号且可积}，则 $\exists \xi \in [a,b]$（若 $g$ 不恒为零，可取 $\xi \in (a,b)$）使得
\[
\int_a^b f(x)g(x)\,dx = f(\xi)\int_a^b g(x)\,dx
\]

\textbf{3. 积分第二中值定理 (Bonnet 型)}：若 $f(x)$ 可积，$g(x)$ 在 $[a,b]$ 上\textbf{单调递减且非负}，则 $\exists \xi \in [a,b]$ 使得
\[
\int_a^b f(x)g(x)\,dx = g(a)\int_a^\xi f(x)\,dx
\]

\textbf{4. 旋转体体积与弧长几何计算公式}：
\begin{itemize}
  \item 绕 $x$ 轴旋转体体积（圆盘法）：$V_x = \pi\displaystyle\int_a^b y^2\,dx$
  \item 绕 $y$ 轴旋转体体积（柱壳法）：$V_y = 2\pi\displaystyle\int_a^b x |y|\,dx$
  \item 平面曲线弧长：$s = \displaystyle\int_a^b \sqrt{1+y'^2}\,dx = \int_\alpha^\beta \sqrt{x'^2+y'^2}\,dt$
\end{itemize}
\end{theorem}

\begin{trick}[title={积分不等式四大秒杀套路}]
\begin{enumerate}
  \item \textbf{变上限辅助函数单调法}：欲证 $\int_a^b f \ge \int_a^b g$，构造 $F(t) = \int_a^t (f-g)\,dx$，由 $F'(t)\ge 0$ 得 $F(b)\ge F(a)=0$。
  \item \textbf{切比雪夫二重积分升维法}（陈兆斗首推）：证明单调同向函数满足 $\int f \int g \le (b-a)\int fg$，转化为正方形区域上的二重积分：
  \[
  \iint_{[a,b]^2} [f(x)-f(y)][g(x)-g(y)]\,dxdy \ge 0
  \]
  \item \textbf{端点为 0 的庞加莱型不等式}：若 $f(a)=0$，由微积分基本定理 $f(x) = \int_a^x f'(t)\,dt$，结合柯西不等式得 $f^2(x) \le (x-a)\int_a^x [f']^2\,dt$，再次积分秒解。
  \item \textbf{矩条件零点反证法}：若 $\int_a^b x^k f(x)\,dx = 0$（$k=0,1,\dots,m$），构造多项式 $P(x) = \prod (x-x_i)$ 使 $P(x)f(x)$ 恒定号，与积分为 0 产生矛盾。
\end{enumerate}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：第一积分中值定理中，权函数 $g(x)$ 未保证定号（变号则中值定理失效）。
  \item \textbf{【高频陷阱】}：柱壳法绕 $y$ 轴旋转体体积漏乘 $2\pi$。
\end{itemize}
\end{pitfall}
""")

    # 6. 第四章：多元函数微分学与空间几何
    tex_parts.append(r"""
% ==============================================================================
% 第四章  多元函数微分学与空间解析几何
% ==============================================================================
\chapter{多元函数微分学与空间解析几何}
\label{ch:M4}

\begin{crosslink}
\begin{enumerate}
  \item \textbf{梯度/法向量 $\to$ 曲线曲面积分方向判定}：M4-01 的法向量计算直接决定 M5-03 第一型曲面积分的面积微元 $dS$ 与 M6-02 第二型曲面积分的侧向选取。
  \item \textbf{多元链式法则 $\to$ 积分换元雅可比}：M4-02 的复合偏导链式法则的逆过程就是 M5-01/M5-02 重积分换元中的雅可比行列式 $|J|$，两者互为正逆运算。
  \item \textbf{拉格朗日乘数法 $\to$ 积分不等式最优常数}：M4-03 的条件极值方法为 M3-04 积分不等式最优常数的求解提供变分极值工具。
\end{enumerate}
\end{crosslink}

\section{空间解析几何与向量代数}
\StarBadge{4}{10}

\begin{theorem}[title={空间向量积、平面与直线方程及距离公式}]
\textbf{1. 向量点积、叉积与混合积}：
\[
\vec a \cdot \vec b = a_x b_x + a_y b_y + a_z b_z = |\vec a||\vec b|\cos\theta
\]
\[
\vec a \times \vec b = \begin{vmatrix} \vec i & \vec j & \vec k \\ a_x & a_y & a_z \\ b_x & b_y & b_z \end{vmatrix},\qquad [\vec a, \vec b, \vec c] = (\vec a \times \vec b) \cdot \vec c = \begin{vmatrix} a_x & a_y & a_z \\ b_x & b_y & b_z \\ c_x & c_y & c_z \end{vmatrix}
\]

\textbf{2. 点面距离与点线距离公式}：
\begin{itemize}
  \item 点 $(x_0,y_0,z_0)$ 到平面 $Ax+By+Cz+D=0$ 的距离：$d = \dfrac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}$
  \item 点 $M_0$ 到直线（过 $M_1$，方向向量 $\vec s$）距离：$d = \dfrac{|\vec{M_0M_1} \times \vec s|}{|\vec s|}$
  \item 异面直线公垂线距离：$d = \dfrac{|[\vec{M_1M_2}, \vec s_1, \vec s_2]|}{|\vec s_1 \times \vec s_2|}$
\end{itemize}
\end{theorem}

\begin{trick}[title={平面束方程秒杀交线与曲面法向标准统一}]
\begin{itemize}
  \item \textbf{平面束方程秒杀交线平行面}：过交线 $\begin{cases} A_1x+B_1y+C_1z+D_1=0 \\ A_2x+B_2y+C_2z+D_2=0 \end{cases}$ 的平面束设为 $(A_1x+B_1y+C_1z+D_1) + \lambda(A_2x+B_2y+C_2z+D_2)=0$，代入法向比例秒求 $\lambda$。
  \item \textbf{曲面法向量显隐式标准统一}：
    \begin{itemize}
      \item 显式曲面 $z=f(x,y)$ 法向量为 $(f_x, f_y, -1)$（向上侧取负号）；
      \item 隐式曲面 $F(x,y,z)=0$ 法向量为 $(F_x, F_y, F_z)$。
    \end{itemize}
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：显式曲面 $z=f(x,y)$ 法向符号写错（误写成 $(f_x,f_y,1)$ 导致切平面常数项全部反号）。
  \item \textbf{【高频陷阱】}：投影曲线只写出消元后的二元方程，遗漏所处坐标面（如在 $xOy$ 面上漏写 $z=0$）。
\end{itemize}
\end{pitfall}

\section{多元极限、偏导与全微分}
\StarBadge{3}{9}

\begin{theorem}[title={多元分析四大性质关系与全微分严格定义}]
\textbf{1. 连续、偏导、可微与偏导连续关系图谱}：
\[
\text{偏导数连续} \implies \text{全微分存在} \implies \begin{cases} \text{连续} \\ \text{偏导数存在} \end{cases}
\]
注意：连续推不出偏导存在，偏导存在推不出连续；二重极限存在推不出偏导存在。

\textbf{2. 原点全微分严格定义}：
\[
\Delta z = A\Delta x + B\Delta y + o(\rho),\qquad \rho = \sqrt{\Delta x^2 + \Delta y^2}
\]
可微充要条件是误差极限为 0：$\displaystyle\lim_{(\Delta x,\Delta y)\to(0,0)}\frac{f(x_0+\Delta x, y_0+\Delta y) - f(x_0,y_0) - f_x\Delta x - f_y\Delta y}{\sqrt{\Delta x^2+\Delta y^2}} = 0$。

\textbf{3. 克莱罗定理 (Clairaut)}：若二阶混合偏导数连续，则求导次序可交换：$f_{xy}'' = f_{yx}''$。
\end{theorem}

\begin{trick}[title={原点可微三步判定与极坐标拉普拉斯算子}]
\begin{itemize}
  \item \textbf{分段函数原点全微分三步判别法}：① 算偏导定义值 $f_x(0,0), f_y(0,0)$；② 组成线性增量 $Ax+By$；③ 算误差比距离极限，等于 0 则可微。
  \item \textbf{二阶拉普拉斯算子极坐标变换}（吴洁独家）：
  \[
  \Delta u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = \frac{\partial^2 u}{\partial r^2} + \frac{1}{r}\frac{\partial u}{\partial r} + \frac{1}{r^2}\frac{\partial^2 u}{\partial \theta^2}
  \]
  \item \textbf{齐次函数欧拉定理}：若 $f(tx,ty)=t^k f(x,y)$，则 $x\dfrac{\partial f}{\partial x} + y\dfrac{\partial f}{\partial y} = k f(x,y)$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：把累次极限存在且相等当作二重极限存在的充分条件（反例 $f(x,y)=\dfrac{xy}{x^2+y^2}$）。
  \item \textbf{【高频陷阱】}：复合函数链式法则二阶求导时漏掉对中间变量的二次偏导项。
\end{itemize}
\end{pitfall}

\section{隐函数求导与条件极值}
\StarBadge{2}{5}

\begin{theorem}[title={黑塞矩阵与拉格朗日乘数法严格准则}]
\textbf{1. 无条件极值充分条件 (黑塞矩阵 Hessian)}：
设驻点 $(x_0,y_0)$，记 $A = f_{xx}'', B = f_{xy}'', C = f_{yy}''$，判别式 $\Delta = AC - B^2$：
\begin{itemize}
  \item $\Delta > 0$ 且 $A < 0 \implies$ 极大值；$\Delta > 0$ 且 $A > 0 \implies$ 极小值；
  \item $\Delta < 0 \implies$ 不是极值（鞍点）；
  \item $\Delta = 0 \implies$ 判别法失效，需更高阶展开或按定义判别。
\end{itemize}

\textbf{2. 拉格朗日乘数法 (Lagrange Multipliers)}：
目标函数 $f(x,y,z)$ 在约束 $\varphi(x,y,z)=0$ 下，构造拉格朗日函数 $L = f + \lambda\varphi$，联立驻点方程组 $\nabla f + \lambda\nabla\varphi = 0$ 求解。
\end{theorem}

\begin{trick}[title={比例消元法解拉格朗日方程组}]
求导方程常写为梯度共线 $\nabla f = \lambda \nabla \varphi$。遇到对称性约束，直接写出分量比例：
\[
\frac{f_x}{\varphi_x} = \frac{f_y}{\varphi_y} = \frac{f_z}{\varphi_z} = -\lambda
\]
交叉相乘迅速消去乘子 $\lambda$，导出变量间比例关系，大幅提速方程组求解！
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：解拉格朗日方程组因式分解时，漏掉某个变量等于 0 的边界平凡解。
  \item \textbf{【高频陷阱】}：求有界闭域最值时，只算内部驻点，遗漏了边界线和边界拐角顶点上的最值。
\end{itemize}
\end{pitfall}
""")

    # 7. 第五章：多元数量值函数积分
    tex_parts.append(r"""
% ==============================================================================
% 第五章  多元数量值函数积分
% ==============================================================================
\chapter{多元数量值函数积分}
\label{ch:M5}

\begin{crosslink}
\begin{enumerate}
  \item \textbf{二重积分 $\to$ 格林公式左端}：M5-01 的二重积分计算技巧（极坐标、对称性）直接服务于 M6-01 格林公式右端的二重积分求值。
  \item \textbf{三重积分 $\to$ 高斯公式左端}：M5-02 的三重积分技巧（球/柱坐标、截面法）直接服务于 M6-02 高斯公式散度积分的求值。
  \item \textbf{重积分对称性 $\to$ 一元积分对称性推广}：M5 的奇零偶倍/轮换对称性是 M3-02 一元定积分对称性的高维推广，方法论完全一致。
\end{enumerate}
\end{crosslink}

\section{二重积分（换序/极坐标/对称性）}
\StarBadge{3}{8}

\begin{theorem}[title={二重积分累次化、极坐标变换与对称性原理}]
\textbf{1. 极坐标与一般变量替换（雅可比行列式）}：
\[
x = r\cos\theta,\, y = r\sin\theta \implies dxdy = r\,dr\,d\theta
\]
\[
\iint_D f(x,y)\,dxdy = \iint_{D_{uv}} f(x(u,v), y(u,v)) |J|\,dudv,\qquad J = \frac{\partial(x,y)}{\partial(u,v)}
\]

\textbf{2. 对称性原理体系}：
\begin{itemize}
  \item \textbf{奇偶对称性}：区域关于 $y$ 轴对称，关于 $x$ 奇函数积分为 0，偶函数积分为半域的 2 倍。
  \item \textbf{轮换对称性}：区域关于直线 $y=x$ 对称，则 $\iint_D f(x)\,dxdy = \iint_D f(y)\,dxdy = \frac{1}{2}\iint_D [f(x)+f(y)]\,dxdy$。
\end{itemize}
\end{theorem}

\begin{trick}[title={交换积分次序与转置换元}]
\begin{itemize}
  \item \textbf{换序积出原函数不可积}：看到 $\int_0^a dx \int_x^a \frac{\sin y}{y}dy$ 或 $\int_0^1 dy \int_y^1 e^{-x^2}dx$，画出闭域立即换序积出答案。
  \item \textbf{转置坐标换元（倾斜正方形）}：被积函数含 $x+y$ 与 $x-y$ 时，令 $u=x+y, v=x-y$，$|J|=1/2$，解耦为两个独立定积分。
  \item \textbf{偏移圆极坐标速查}：圆 $(x-R)^2+y^2 \le R^2 \implies r \le 2R\cos\theta,\, -\frac{\pi}{2} \le \theta \le \frac{\pi}{2}$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：极坐标变换漏乘雅可比因子 $r$（错写成 $dr d\theta$）。
  \item \textbf{【高频陷阱】}：区域未严格关于 $y=x$ 对称就滥用轮换对称性。
\end{itemize}
\end{pitfall}

\section{三重积分（柱面/球面坐标）}
\StarBadge{3}{9}

\begin{theorem}[title={三重积分投影法、截面法与球面坐标变换}]
\textbf{1. 柱面与球面坐标微元}：
\begin{itemize}
  \item 柱面坐标：$dV = r\,dr\,d\theta\,dz$
  \item 球面坐标：$x=r\sin\varphi\cos\theta, y=r\sin\varphi\sin\theta, z=r\cos\varphi \implies dV = r^2\sin\varphi\,dr\,d\varphi\,d\theta$（$\varphi \in [0,\pi]$ 为天顶角）
\end{itemize}

\textbf{2. 空间全轮换对称性}：若立体关于 $x=y=z$ 全轮换对称，则
\[
\iiint_\Omega x^2\,dV = \iiint_\Omega y^2\,dV = \iiint_\Omega z^2\,dV = \frac{1}{3}\iiint_\Omega (x^2+y^2+z^2)\,dV
\]
\end{theorem}

\begin{trick}[title={截面法秒杀旋转体与冰淇淋锥角定位}]
\begin{itemize}
  \item \textbf{截面法秒杀单变量旋转体}：被积函数只含 $z$ 时，作水平截面 $D_z$（面积为 $\pi R^2(z)$），化为一维定积分 $\pi\int f(z)R^2(z)\,dz$。
  \item \textbf{锥面天顶角标准定位}：锥面 $z=\sqrt{x^2+y^2}$ 对应天顶角 $\varphi=\pi/4$；半顶角 $\alpha$ 的锥面天顶角范围为 $[0, \alpha]$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：球面坐标微元漏乘 $\sin\varphi$。
  \item \textbf{【高频陷阱】}：球面坐标天顶角 $\varphi$ 上限误写成 $2\pi$（天顶角最大只到 $\pi$）。
\end{itemize}
\end{pitfall}

\section{第一型曲线与曲面积分}
\StarBadge{2}{5}

\begin{theorem}[title={第一型线面积分计算公式与几何应用}]
\textbf{1. 第一型曲线积分（对弧长）}：
\[
\int_L f(x,y)\,ds = \int_\alpha^\beta f(x(t),y(t))\sqrt{x'^2+y'^2}\,dt\quad (\text{必须 } \alpha < \beta)
\]

\textbf{2. 第一型曲面积分（对面积）}：
\[
\iint_\Sigma f(x,y,z)\,dS = \iint_{D_{xy}} f(x,y,z(x,y))\sqrt{1+z_x^2+z_y^2}\,dxdy
\]
隐式曲面 $F(x,y,z)=0 \implies dS = \dfrac{\sqrt{F_x^2+F_y^2+F_z^2}}{|F_z|}\,dxdy$。
\end{theorem}

\begin{trick}[title={空间曲线落面代入与阿基米德球带}]
\begin{itemize}
  \item \textbf{曲线曲面方程直接代入}：曲线在球面 $x^2+y^2+z^2=R^2$ 上时，被积函数中二次和直接换为 $R^2$ 提出来，瞬间化为求几何弧长。
  \item \textbf{阿基米德球带面积定理}：球面 $x^2+y^2+z^2=R^2$ 在高度 $z$ 到 $z+dz$ 间的球带微元恒等于 $dS = 2\pi R\,dz$。
  \item \textbf{帕普斯重心定理}：旋转曲面面积 $S = 2\pi \bar y L$；旋转体体积 $V = 2\pi \bar y A$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：第一型积分反向积分导致结果出错：第一型微元 $ds, dS \ge 0$，积分下限必须小于上限，与几何行走方向无关！
  \item \textbf{【高频陷阱】}：曲面积分投影漏乘放大根号系数 $\sqrt{1+z_x^2+z_y^2}$。
\end{itemize}
\end{pitfall}
""")

    # 8. 第六章：多元向量值函数积分与场论
    tex_parts.append(r"""
% ==============================================================================
% 第六章  多元向量值函数积分与场论
% ==============================================================================
\chapter{多元向量值函数积分与场论}
\label{ch:M6}

\begin{crosslink}
\begin{enumerate}
  \item \textbf{格林公式 $\leftrightarrow$ 全微分 $\leftrightarrow$ 微分方程}：M6-01 的路径无关条件 $Q_x = P_y$ 等价于全微分方程（M7-01），求原函数的折线积分法与解全微分方程的分组积分法本质相同。
  \item \textbf{高斯/斯托克斯 $\to$ 场论统一}：格林（二维）$\to$ 斯托克斯（三维曲面边界）$\to$ 高斯（三维体边界）是微积分基本定理在不同维度的统一推广，本质均为“内部微分算子的积分等于边界上的积分”。
  \item \textbf{挖洞法 $\to$ 复变函数留数}：M6-01 的挖洞法处理二维奇点与复变函数中的留数定理思想一脉相承，漩涡场环量 $2\pi$ 正是留数的实分析版本。
\end{enumerate}
\end{crosslink}

\section{第二型曲线积分与格林公式}
\StarBadge{3}{9}

\begin{theorem}[title={格林公式严格条件与路径无关四个等价条件}]
\textbf{1. 格林公式 (Green's Theorem)}：
设 $D$ 为平面上由分段光滑\textbf{简单闭曲线} $\partial D$ 围成的\textbf{单连通}有界闭区域（若为复连通域，外边界逆时针，内边界顺时针），$P, Q$ 在 $D$（含边界）上有一阶\textbf{连续}偏导数：
\[
\oint_{\partial D^+} P\,dx + Q\,dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dxdy
\]

\textbf{2. 曲线积分与路径无关的四个等价条件}：
\begin{enumerate}
  \item 沿单连通域内任意闭曲线积分恒为 0：$\oint_L P\,dx+Q\,dy = 0$；
  \item 积分仅取决于起点与终点，与路径无关；
  \item $P\,dx+Q\,dy$ 在域内是某函数 $u(x,y)$ 的全微分；
  \item 域内处处成立交叉偏导数相等：$\dfrac{\partial Q}{\partial x} = \dfrac{\partial P}{\partial y}$。
\end{enumerate}

\textbf{3. 格林公式求平面区域面积}：
\[
A = \iint_D dxdy = \oint_{\partial D^+} x\,dy = -\oint_{\partial D^+} y\,dx = \frac{1}{2}\oint_{\partial D^+} (x\,dy - y\,dx)
\]
\end{theorem}

\begin{trick}[title={抠洞法处理奇点场与补线封闭法}]
\begin{itemize}
  \item \textbf{抠洞法（挖洞法）处理孤立奇点场}：针对经典漩涡场 $P=-\dfrac{y}{x^2+y^2}, Q=\dfrac{x}{x^2+y^2}$，由于原点不连续不可直接全域套格林！必须在原点挖顺时针小圆 $L_\varepsilon$，转化为无奇点复连通域，外围任意闭路积分等价于小圆积分，结果恒为 $2\pi$。
  \item \textbf{补线法封闭非闭曲线}：开放曲线补坐标轴直线段（使 $dx=0$ 或 $dy=0$），套格林公式算出封闭二重积分后，减去补线上的单变量定积分。
  \item \textbf{折线积分法求全微分原函数}：
  \[
  u(x,y) = \int_{x_0}^x P(t,y_0)\,dt + \int_{y_0}^y Q(x,t)\,dt + C
  \]
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：忽略分母奇点直接套格林公式（原点旋度不连续盲目套公式算得 0 导致全题覆灭）。
  \item \textbf{【高频陷阱】}：闭曲线行走方向：题目给定顺时针时，格林公式前必须补加负号。
\end{itemize}
\end{pitfall}

\section{第二型曲面积分、高斯公式与斯托克斯公式}
\StarBadge{2}{5}

\begin{theorem}[title={高斯散度定理、斯托克斯旋度定理与场论算子}]
\textbf{1. 高斯公式（散度定理 Gauss-Ostrogradsky）}：
设空间闭区域 $\Omega$ 由分片光滑\textbf{封闭}曲面 $\Sigma$ 围成，$\Sigma$ 取\textbf{外侧}（法向量指向外部），$P, Q, R$ 在 $\Omega$（含边界）上有一阶连续偏导数：
\[
\oiint_{\Sigma^+} P\,dydz + Q\,dzdx + R\,dxdy = \iiint_\Omega \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}\right) dV
\]
若内部有奇点，需挖去包含奇点的小球 $B_\varepsilon$ 并在挖洞后的区域使用高斯公式。

\textbf{2. 斯托克斯公式（旋度定理 Stokes' Theorem）}：
光滑曲面 $\Sigma$ 与边界闭曲线 $\Gamma$ 的正向符合\textbf{右手螺旋法则}：
\begin{align*}
\oint_{\Gamma^+} P\,dx + Q\,dy + R\,dz &= \iint_\Sigma \left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right) dydz + \left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right) dzdx + \left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right) dxdy \\
&= \iint_\Sigma \left[\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\cos\alpha + \left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\cos\beta + \left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\cos\gamma\right]dS
\end{align*}

\textbf{3. 场论微分算子速查}：
\[
\text{grad}\,u = \nabla u = (u_x, u_y, u_z),\qquad \text{div}\,\vec F = \nabla \cdot \vec F = P_x + Q_y + R_z
\]
\[
\text{rot}\,\vec F = \nabla \times \vec F = \begin{vmatrix} \vec i & \vec j & \vec k \\ \partial_x & \partial_y & \partial_z \\ P & Q & R \end{vmatrix},\qquad \text{div}(\text{rot}\,\vec F) = 0,\quad \text{rot}(\text{grad}\,u) = \vec 0
\]
\end{theorem}

\begin{trick}[title={补面法算开放曲面与斯托克斯曲面变形}]
\begin{itemize}
  \item \textbf{补面法算开放曲面积分}：半球面或抛物面顶盖补朝外的底面平面圆盘 $\Sigma_1$，封闭后套高斯公式化三重积分，最终用“封闭总通量减去底面通量”秒杀！
  \item \textbf{斯托克斯曲面变形定理}：空间闭曲线 $\Gamma$ 的第二型曲线积分，等于以 $\Gamma$ 为边界的“任意”光滑曲面上的旋度曲面积分，优先变形为平面圆盘。
  \item \textbf{空间孤立奇点点电荷场}：$\vec F = \dfrac{(x,y,z)}{(x^2+y^2+z^2)^{3/2}}$ 外部散度处处为 0，挖小球面通量恒等于 $4\pi$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：曲面未封闭直接套高斯公式，遗漏补面通量的减回。
  \item \textbf{【高频陷阱】}：高斯公式曲面若取“内侧”，三重积分前未加负号导致全错。
\end{itemize}
\end{pitfall}
""")

    # 9. 第七章：常微分方程
    tex_parts.append(r"""
% ==============================================================================
% 第七章  常微分方程
% ==============================================================================
\chapter{常微分方程}
\label{ch:M7}

\begin{crosslink}
\begin{enumerate}
  \item \textbf{微分方程 $\to$ 变限积分方程 + 级数求和}：M3-03 的变限积分方程通过求导转化为微分方程，M8-02 的幂级数求和可通过生成函数法建立关于和函数的微分方程。
  \item \textbf{积分因子 $\leftrightarrow$ 辅助函数构造}：M7-01 的积分因子 $\mu(x) = e^{\int P\,dx}$ 与 M2-02 中值定理证明的辅助函数 $F(x) = e^{\lambda x}f(x)$ 完全同源——都是通过乘以适当因子使表达式变为全导数。
  \item \textbf{特征方程 $\to$ 递推数列通项}：M7-02 的常系数线性方程特征根法与 M1-02 递推数列 $x_{n+1} = ax_n + bx_{n-1}$ 的求解方法完全平行。
\end{enumerate}
\end{crosslink}

\section{一阶与可降阶微分方程}
\StarBadge{2}{6}

\begin{theorem}[title={一阶线性方程、伯努利与全微分方程通解定理}]
\textbf{1. 一阶线性非齐次微分方程通解公式}：
\[
y' + P(x)y = Q(x) \implies y(x) = e^{-\int P(x)\,dx}\left(\int Q(x)e^{\int P(x)\,dx}\,dx + C\right)
\]

\textbf{2. 伯努利方程 (Bernoulli Equation)}：
\[
y' + P(x)y = Q(x)y^n\quad (n \ne 0, 1) \implies \text{令 } z = y^{1-n} \implies \frac{1}{1-n}\frac{dz}{dx} + P(x)z = Q(x)
\]

\textbf{3. 全微分方程与积分因子}：$P\,dx + Q\,dy = 0$
\begin{itemize}
  \item 若 $\dfrac{P_y - Q_x}{Q} = g(x) \implies \mu(x) = e^{\int g(x)\,dx}$
  \item 若 $\dfrac{Q_x - P_y}{P} = h(y) \implies \mu(y) = e^{\int h(y)\,dy}$
\end{itemize}

\textbf{4. 可降阶二阶微分方程代换}：
\begin{itemize}
  \item 缺 $y$ 型：$y'' = f(x, y') \implies$ 令 $p = y',\, y'' = p' = \dfrac{dp}{dx}$
  \item 缺 $x$ 型：$y'' = f(y, y') \implies$ 令 $p = y',\, y'' = p\dfrac{dp}{dy}$
\end{itemize}
\end{theorem}

\begin{trick}[title={微分积木凑微法与自变量互换技巧}]
\begin{itemize}
  \item \textbf{核心微分积木组}（陈兆斗首推）：
    \begin{align*}
      ydx + xdy &= d(xy), &\quad ydx - xdy &= -x^2 d(y/x) = y^2 d(x/y) \\
      \frac{xdy - ydx}{x^2+y^2} &= d(\arctan(y/x)), &\quad xdx + ydy &= \frac{1}{2}d(x^2+y^2)
    \end{align*}
  \item \textbf{自变量与因变量互换技巧}：形如 $y' = \dfrac{y}{x+y^2}$，以 $y$ 为自变量倒过来求：
  \[
  \frac{dx}{dy} = \frac{x+y^2}{y} = \frac{1}{y}x + y
  \]
  瞬间化为关于 $x(y)$ 的一阶线性微分方程！
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：两边同除以 $y$ 或 $y^n$ 时，遗漏讨论平凡零解 $y(x) \equiv 0$。
  \item \textbf{【高频陷阱】}：一阶线性通解公式中，外部积分因子 $e^{-\int Pdx}$ 与内部 $e^{\int Pdx}$ 正负号混淆。
\end{itemize}
\end{pitfall}

\section{高阶常系数与欧拉方程}
\StarBadge{2}{4}

\begin{theorem}[title={高阶常系数线性方程与欧拉方程通解定理}]
\textbf{1. 二阶常系数齐次线性微分方程通解}：$y'' + py' + qy = 0$
特征方程：$r^2 + pr + q = 0$，判别式 $\Delta = p^2 - 4q$：
\begin{itemize}
  \item 两个互异实根 $r_1 \ne r_2 \implies y = C_1 e^{r_1 x} + C_2 e^{r_2 x}$；
  \item 重实根 $r_1 = r_2 = r \implies y = (C_1 + C_2 x)e^{rx}$；
  \item 共轭复根 $r = \alpha \pm i\beta \implies y = e^{\alpha x}(C_1 \cos\beta x + C_2 \sin\beta x)$。
\end{itemize}

\textbf{2. 非齐次方程特解形式待定准则}：$y'' + py' + qy = f(x)$
\begin{enumerate}
  \item $f(x) = e^{\lambda x}P_m(x) \implies y^* = x^k Q_m(x)e^{\lambda x}$（$k$ 为 $\lambda$ 在特征根中的重数）；
  \item $f(x) = e^{\alpha x}[P_m(x)\cos\beta x + Q_n(x)\sin\beta x] \implies y^* = x^k e^{\alpha x}[R_N(x)\cos\beta x + S_N(x)\sin\beta x]$（$N=\max(m,n)$；若 $\alpha\pm i\beta$ 为特征根 $k=1$，否则 $k=0$）。
\end{enumerate}

\textbf{3. 欧拉方程 (Euler Equation)}：
\[
x^2 y'' + p x y' + q y = f(x)\quad (x > 0) \implies \text{令 } x = e^t\, (t=\ln x) \implies xy' = \frac{dy}{dt},\, x^2 y'' = \frac{d^2y}{dt^2} - \frac{dy}{dt}
\]
\end{theorem}

\begin{trick}[title={微分算子法与朗斯基行列式}]
\begin{itemize}
  \item \textbf{微分算子法 ($D$-算子法)}：$F(D)y = e^{\lambda x} \implies y^* = \dfrac{e^{\lambda x}}{F(\lambda)}$（若 $F(\lambda)\ne 0$）。
  \item \textbf{朗斯基行列式 (Wronskian)}：$W(y_1, y_2) = \begin{vmatrix} y_1 & y_2 \\ y_1' & y_2' \end{vmatrix}$。若 $W(x)\ne 0$ 则解线性无关；阿贝尔恒等式：$W(x) = W(x_0)e^{-\int_{x_0}^x p(t)\,dt}$。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：非齐次特解设法漏乘 $x^k$（当自由项指数因子为特征根时必乘 $x$ 或 $x^2$）。
  \item \textbf{【高频陷阱】}：欧拉方程代换二阶导数错写为 $x^2 y'' = \frac{d^2y}{dt^2}$（漏减了一阶导数项 $-\frac{dy}{dt}$）。
\end{itemize}
\end{pitfall}
""")

    # 10. 第八章：无穷级数
    tex_parts.append(r"""
% ==============================================================================
% 第八章  无穷级数
% ==============================================================================
\chapter{无穷级数}
\label{ch:M8}

\begin{crosslink}
\begin{enumerate}
  \item \textbf{级数 $\leftrightarrow$ 积分的连续/离散对偶}：M8-01 的正项级数审敛法（比较、积分判别）与 M3-03 反常积分审敛法形成完美对偶；狄利克雷/阿贝尔判别法在两个模块中形式完全一致。
  \item \textbf{幂级数 $\to$ 高阶导数 + 微分方程 + 极限}：M8-02 的幂级数唯一性定理为 M2-01 求 $f^{(n)}(0)$ 提供捷径；幂级数和函数满足的微分方程联系 M7；收敛域端点的级数联系 M8-01。
  \item \textbf{傅里叶级数 $\to$ 数项级数求和}：M8-02 的傅里叶展开代入特殊值可秒杀 M8-01 中经典数项级数（如 $\sum 1/n^2 = \pi^2/6$），帕塞瓦尔等式提供求 $\sum 1/n^4$ 等高阶和的统一工具。
\end{enumerate}
\end{crosslink}

\section{常数项级数敛散性判别}
\StarBadge{5}{14}

\begin{theorem}[title={正项级数与交错级数审敛法全景准则}]
\textbf{1. 正项级数审敛法体系}：
\begin{itemize}
  \item \textbf{比较审敛法}：设 $u_n \le v_n$；若 $\sum v_n$ 收敛则 $\sum u_n$ 收敛；极限形式 $\lim \dfrac{u_n}{v_n} = l \in (0,+\infty)$ 同敛散。
  \item \textbf{比值审敛法 (d'Alembert)}：$\lim \dfrac{u_{n+1}}{u_n} = \rho$（$\rho<1$ 收敛，$\rho>1$ 发散，$\rho=1$ 失效）。
  \item \textbf{根值审敛法 (Cauchy)}：$\lim \sqrt[n]{u_n} = \rho$（$\rho<1$ 收敛，$\rho>1$ 发散，$\rho=1$ 失效）。
  \item \textbf{拉阿伯审敛法 (Raabe)}：$\displaystyle\lim_{n\to\infty} n\left(\frac{u_n}{u_{n+1}} - 1\right) = r$（$r>1$ 收敛，$r<1$ 发散）。
  \item \textbf{柯西积分判别法}：若 $f(x)$ 单调递减非负，则 $\sum f(n)$ 与反常积分 $\int_1^{+\infty} f(x)\,dx$ 同敛散。
\end{itemize}

\textbf{2. 变号级数与交错级数审敛法}：
\begin{itemize}
  \item \textbf{莱布尼茨判别法 (Leibniz)}：若交错级数 $\sum (-1)^{n-1}u_n$（$u_n > 0$）满足 $\{u_n\}$ 单调不增且 $\displaystyle\lim_{n\to\infty} u_n = 0$，则级数收敛，且余项 $|r_n| \le u_{n+1}$。
  \item \textbf{阿贝尔判别法}：若 $\sum a_n$ 收敛且 $\{b_n\}$ 单调有界，则 $\sum a_n b_n$ 收敛。
  \item \textbf{狄利克雷判别法}：若部分和 $\sum_{k=1}^n a_k$ 有界且 $\{b_n\}$ 单调趋于 0，则 $\sum a_n b_n$ 收敛。
\end{itemize}
\end{theorem}

\begin{trick}[title={通项泰勒展开拆项法与望远镜裂项}]
\begin{itemize}
  \item \textbf{通项泰勒展开拆项法}（陈兆斗独家）：交错级数通项单调性难证时，将 $u_n$ 展为 $\dfrac{a}{n} + \dfrac{b}{n^2} + O\left(\dfrac{1}{n^3}\right)$，拆为莱布尼茨收敛项与绝对收敛项，避开导数单调性验证。
  \item \textbf{阿贝尔分部求和公式}：$\displaystyle\sum_{k=1}^n a_k b_k = S_n b_{n+1} - \sum_{k=1}^n S_k (b_{k+1}-b_k)$。
  \item \textbf{高斯判别法 (Gauss)}：当 $\dfrac{u_n}{u_{n+1}} = 1 + \dfrac{\mu}{n} + \dfrac{\theta_n}{n^{1+\varepsilon}}$ 时，$\mu>1$ 收敛，$\mu\le 1$ 发散。
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：交错级数只验证了通项趋于 0，漏验数列单调递减，盲套莱布尼茨判别法。
  \item \textbf{【高频陷阱】}：比较法放缩方向搞反：证明收敛必须“小于大收敛”，证明发散必须“大于小发散”。
\end{itemize}
\end{pitfall}

\section{幂级数收敛域、求和与傅里叶级数}
\StarBadge{3}{8}

\begin{theorem}[title={收敛半径柯西-阿达马公式与端点判别规范}]
\textbf{1. 阿贝尔第一定理与收敛半径公式}：
\[
R = \frac{1}{\limsup_{n\to\infty}\sqrt[n]{|a_n|}}\qquad \text{或（极限存在时）}\qquad R = \lim_{n\to\infty}\left|\frac{a_n}{a_{n+1}}\right|
\]
\textbf{端点严格判定规范}：求出收敛半径 $R$ 后，$x = \pm R$ 处的敛散性\textbf{必须逐一代入原级数}，作为常数项级数单独判别——收敛域可能是开区间 $(-R,R)$、半开区间 $[-R,R)$ 或 $(-R,R]$、或闭区间 $[-R,R]$。

\textbf{2. 和函数分析性质}：在收敛区间 $(-R, R)$ 内，和函数可逐项求导与逐项积分，收敛半径保持不变：
\[
S'(x) = \sum_{n=1}^\infty n a_n x^{n-1},\qquad \int_0^x S(t)\,dt = \sum_{n=0}^\infty \frac{a_n}{n+1}x^{n+1}
\]

\textbf{3. 八大初等函数麦克劳林级数}：
\begin{align*}
\frac{1}{1-x} &= \sum_{n=0}^\infty x^n\ (|x|<1), &\quad \frac{1}{1+x} &= \sum_{n=0}^\infty (-1)^n x^n\ (|x|<1) \\
\ln(1+x) &= \sum_{n=1}^\infty \frac{(-1)^{n-1}}{n}x^n\ (-1<x\le 1), &\quad e^x &= \sum_{n=0}^\infty \frac{x^n}{n!}\ (x\in\mathbb{R}) \\
\sin x &= \sum_{n=0}^\infty \frac{(-1)^n}{(2n+1)!}x^{2n+1}\ (x\in\mathbb{R}), &\quad \cos x &= \sum_{n=0}^\infty \frac{(-1)^n}{(2n)!}x^{2n}\ (x\in\mathbb{R}) \\
\arctan x &= \sum_{n=0}^\infty \frac{(-1)^n}{2n+1}x^{2n+1}\ (|x|\le 1), &\quad (1+x)^\alpha &= 1 + \sum_{n=1}^\infty \binom{\alpha}{n}x^n\ (|x|<1)
\end{align*}

\textbf{4. 傅里叶级数与帕塞瓦尔等式}：狄利克雷收敛定理指出，在间断点级数收敛于 $\dfrac{f(x^+)+f(x^-)}{2}$；帕塞瓦尔等式：$\dfrac{a_0^2}{2} + \sum (a_n^2+b_n^2) = \dfrac{1}{\pi}\int_{-\pi}^\pi f^2(x)\,dx$。
\end{theorem}

\begin{trick}[title={幂级数求和两先两后与傅里叶巴塞尔常数}]
\begin{itemize}
  \item \textbf{分母有 $n$ 先导后积，分子有 $n$ 先提 $x$ 后导}：先导后积求出和后积分还原，务必补上初始值常数 $S(0)$！
  \item \textbf{傅里叶展开特值秒杀数项级数和}：将 $f(x)=x^2$ 在 $[-\pi,\pi]$ 展为傅里叶级数：
  \[
  \sum_{n=1}^\infty \frac{1}{n^2} = \frac{\pi^2}{6},\qquad \sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^2} = \frac{\pi^2}{12},\qquad \sum_{n=1}^\infty \frac{1}{(2n-1)^2} = \frac{\pi^2}{8}
  \]
\end{itemize}
\end{trick}

\begin{pitfall}
\begin{itemize}
  \item \textbf{【高频陷阱】}：求收敛域时忘记单独验证开区间两端点 $x=\pm R$ 处的敛散性。
  \item \textbf{【高频陷阱】}：先求导后积分求和函数时，最后一步不定积分还原遗漏由 $S(0)$ 确定积分常数 $C$。
\end{itemize}
\end{pitfall}
""")

    # 11. 附录 A：考前 7 天冲刺核心速记表 (Cheatsheet 7-Days)
    tex_parts.append(r"""
% ==============================================================================
% 附录 A  考前 7 天冲刺核心速记表 (Cheatsheet 7-Days)
% ==============================================================================
\chapter*{附录 A\texorpdfstring{\quad}{ }考前 7 天冲刺核心速记表 (Cheatsheet 7-Days)}
\addcontentsline{toc}{chapter}{附录 A 考前 7 天冲刺核心速记表 (Cheatsheet 7-Days)}
\markboth{附录 A 考前 7 天冲刺核心速记表}{附录 A\quad 考前 7 天冲刺核心速记表}

\begin{cheatcard}[title={Day 1：极限 10 秒秒杀矩阵（展开与差主部）}]
\begin{itemize}
  \item \textbf{等价三剑客}：$x\to 0$ 时，$1-\cos x \sim \frac{1}{2}x^2$；$\ln(1+x)\sim x$；$e^x-1\sim x$。
  \item \textbf{三角差主部速决表}：$x-\sin x \sim \frac{1}{6}x^3$；$\tan x-x \sim \frac{1}{3}x^3$；$\tan x-\sin x \sim \frac{1}{2}x^3$；$\sin x-x\cos x \sim \frac{1}{3}x^3$。
  \item \textbf{$1^\infty$ 型标准公式}：$\lim u^v = \exp(\lim v(u-1))$。
  \item \textbf{Stolz 渐近阶公式}：$x_{n+1}=x_n-cx_n^{p+1} \implies x_n \sim (cpn)^{-1/p}$。
\end{itemize}
\end{cheatcard}

\begin{cheatcard}[title={Day 2：导数与中值定理 8 大辅助函数速记卡}]
\begin{itemize}
  \item \textbf{$f'+\lambda f=0$} $\implies F(x) = e^{\lambda x}f(x)$
  \item \textbf{$xf'+nf=0$} $\implies F(x) = x^n f(x)$
  \item \textbf{$f'g - fg' = 0$} $\implies F(x) = f(x)/g(x)$
  \item \textbf{$f' + g'f = 0$} $\implies F(x) = e^{g(x)}f(x)$
  \item \textbf{中点消一阶导}：在 $c=\frac{a+b}{2}$ 展开 $f(a)$ 和 $f(b)$ 至二阶相减。
  \item \textbf{麦克劳林反求高阶导}：$f^{(n)}(0) = n! \cdot a_n$。
\end{itemize}
\end{cheatcard}

\begin{cheatcard}[title={Day 3：一元积分 6 大杀器速查卡}]
\begin{itemize}
  \item \textbf{区间再现}：$\int_a^b f(x)\,dx = \frac{1}{2}\int_a^b [f(x)+f(a+b-x)]\,dx$。
  \item \textbf{偶乘指数消元}：$\int_{-a}^a \frac{f_{\text{偶}}(x)}{1+e^x}\,dx = \int_0^a f(x)\,dx$。
  \item \textbf{消除自变量 $x$}：$\int_0^\pi x f(\sin x)\,dx = \frac{\pi}{2}\int_0^\pi f(\sin x)\,dx$。
  \item \textbf{点火公式}：$I_n = \frac{n-1}{n}I_{n-2}$（偶数乘 $\pi/2$，奇数乘 1）。
  \item \textbf{变限求导}：$[\int_0^x (x-t)f(t)\,dt]' = \int_0^x f(t)\,dt$。
\end{itemize}
\end{cheatcard}

\begin{cheatcard}[title={Day 4：积分不等式证明武器库}]
\begin{itemize}
  \item \textbf{柯西-施瓦茨}：$(\int fg)^2 \le \int f^2 \int g^2$（等号当且仅当 $f=cg$）。
  \item \textbf{庞加莱型端点为 0 放缩}：$f(a)=0 \implies f^2(x) \le (x-a)\int_a^x [f']^2$。
  \item \textbf{切比雪夫升维}：$\iint_{[a,b]^2} [f(x)-f(y)][g(x)-g(y)]\,dxdy \ge 0$。
  \item \textbf{变上限单调法}：构造 $F(t) = \int_a^t (f-g)\,dx$ 验导数正负。
\end{itemize}
\end{cheatcard}

\begin{cheatcard}[title={Day 5：多元微积分与坐标变换速查卡}]
\begin{itemize}
  \item \textbf{二重极坐标}：$dxdy = r\,dr\,d\theta$；偏移圆 $r \le 2R\cos\theta$。
  \item \textbf{三重球面坐标}：$dV = r^2\sin\varphi\,dr\,d\varphi\,d\theta$（锥面 $\varphi=\pi/4$）。
  \item \textbf{轮换对称三合一}：$\iiint x^2\,dV = \frac{1}{3}\iiint (x^2+y^2+z^2)\,dV$。
  \item \textbf{拉格朗日比例消元}：$\frac{f_x}{\varphi_x} = \frac{f_y}{\varphi_y} = \frac{f_z}{\varphi_z} = -\lambda$。
\end{itemize}
\end{cheatcard}

\begin{cheatcard}[title={Day 6：线面积分、格林/高斯决策树}]
\begin{itemize}
  \item \textbf{格林公式}：$\oint P\,dx+Q\,dy = \iint (Q_x - P_y)\,dxdy$（逆时针正向）。
  \item \textbf{奇点挖洞}：漩涡场挖小圆周 $L_\varepsilon$ 环量恒为 $2\pi$。
  \item \textbf{高斯公式补底面}：开放半球补平面底面圆盘化为封闭球体散度积分。
  \item \textbf{第一型曲面代入}：球面方程代入被积式二次项直接提取常数算面积。
\end{itemize}
\end{cheatcard}

\begin{cheatcard}[title={Day 7：常微分方程与无穷级数通关模型}]
\begin{itemize}
  \item \textbf{一阶线性通解}：$y = e^{-\int P}\left(\int Q e^{\int P} + C\right)$。
  \item \textbf{欧拉方程代换}：$x=e^t \implies xy' = \dot y,\, x^2 y'' = \ddot y - \dot y$。
  \item \textbf{交错级数泰勒拆项}：$u_n = \frac{a}{n} + \frac{b}{n^2} + O(1/n^3)$。
  \item \textbf{傅里叶巴塞尔和}：$\sum 1/n^2 = \pi^2/6,\ \sum (-1)^{n-1}/n^2 = \pi^2/12$。
\end{itemize}
\end{cheatcard}
""")

    # 12. 附录 B：三轮复习路线图与考场得分工程学
    tex_parts.append(r"""
% ==============================================================================
% 附录 B  三轮复习路线图 (ROI模型) 与考场得分工程学
% ==============================================================================
\chapter*{附录 B\texorpdfstring{\quad}{ }三轮复习路线图与考场得分工程学}
\addcontentsline{toc}{chapter}{附录 B 三轮复习路线图与考场得分工程学}
\markboth{附录 B 三轮复习路线图与考场得分工程学}{附录 B\quad 三轮复习路线图与考场得分工程学}

\section*{一、22 知识节点投入产出比 (ROI) 排行榜}
\begin{center}
\small
\begin{tabular}{ccp{4.8cm}cccc}
\toprule
\textbf{梯队} & \textbf{编码} & \textbf{知识节点名称} & \textbf{题数} & \textbf{占比} & \textbf{ROI} & \textbf{战略定位} \\
\midrule
\multirow{5}{*}{\textbf{T1}} 
& M1-02 & 极限求解（综合） & 34 & 18.5\% & \textbf{10.0} & 必保基本盘 \\
& M5-01 & 二重积分（换序/极坐标） & 8 & 4.3\% & \textbf{9.2} & 必保基本盘 \\
& M6-01 & 第二型曲线积分与格林 & 9 & 4.9\% & \textbf{9.0} & 必保基本盘 \\
& M3-03 & 变限积分与反常积分 & 12 & 6.5\% & \textbf{8.8} & 必保基本盘 \\
& M4-01 & 空间解析几何与向量 & 10 & 5.4\% & \textbf{8.6} & 必保基本盘 \\
\midrule
\multirow{7}{*}{\textbf{T2}} 
& M5-02 & 三重积分（柱/球坐标） & 9 & 4.9\% & \textbf{8.2} & 高分计算核心 \\
& M2-01 & 导数与高阶导数计算 & 10 & 5.4\% & \textbf{8.0} & 高分计算核心 \\
& M7-01 & 一阶与可降阶微分方程 & 6 & 3.3\% & \textbf{7.8} & 高分计算核心 \\
& M8-02 & 幂级数与傅里叶级数 & 8 & 4.3\% & \textbf{7.6} & 高分计算核心 \\
& M3-02 & 定积分与区间再现 & 5 & 2.7\% & \textbf{7.5} & 高分计算核心 \\
& M4-02 & 多元偏导与全微分 & 9 & 4.9\% & \textbf{7.3} & 高分计算核心 \\
& M6-02 & 第二型曲面与高斯公式 & 5 & 2.7\% & \textbf{7.1} & 高分计算核心 \\
\midrule
\multirow{6}{*}{\textbf{T3}} 
& M3-04 & 积分不等式与几何应用 & 14 & 7.6\% & \textbf{6.8} & 压轴大题突破 \\
& M8-01 & 常数项级数敛散性 & 14 & 7.6\% & \textbf{6.6} & 压轴大题突破 \\
& M2-02 & 中值定理与不等式证明 & 8 & 4.3\% & \textbf{6.2} & 压轴大题突破 \\
& M4-03 & 隐函数与条件极值 & 5 & 2.7\% & \textbf{6.0} & 压轴大题突破 \\
& M7-02 & 高阶常系数与欧拉方程 & 4 & 2.2\% & \textbf{5.8} & 压轴大题突破 \\
& M5-03 & 第一型曲线与曲面积分 & 5 & 2.7\% & \textbf{5.6} & 压轴大题突破 \\
\midrule
\multirow{3}{*}{\textbf{T4}} 
& M1-03 & 连续性与间断点 & 2 & 1.1\% & \textbf{5.2} & 冷门扫盲 \\
& M2-03 & 极值、凹凸性与曲率 & 2 & 1.1\% & \textbf{4.8} & 冷门扫盲 \\
& M1-01 & 函数性质与构造 & 0 & 0.0\% & \textbf{4.5} & 冷门扫盲 \\
\bottomrule
\end{tabular}
\end{center}

\section*{二、150 分钟考场得分工程学三大黄金军规}
\begin{enumerate}
  \item \textbf{黄金法则一（填空题）}：“只问结果不问过程”，能特值法、代称法、极限法秒杀的绝不求导计算（如对称性代入消元、偶函数取 $f(x)=1$ 等）。
  \item \textbf{黄金法则二（解答题）}：“步骤即分数”，大题开头必须写出定理前提（如“在闭区间连续、开区间可导，由拉格朗日中值定理…”），切勿直接一行等式到底。
  \item \textbf{黄金法则三（防卡壳）}：遇到卡壳超过 15 分钟的证明题，立刻跳过进入下一题；卷末 20 分钟回过头用反证法或端点展开往往柳暗花明！
\end{enumerate}

\end{document}
""")

    full_tex = "".join(tex_parts)
    return full_tex

if __name__ == '__main__':
    tex_content = build_latex()
    out_path = r'D:\math_race_kb\final_output\竞赛通关红宝书.tex'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(tex_content)
    print(f'Successfully generated {out_path}')
    print(f'Total characters: {len(tex_content)}, Total lines: {tex_content.count(chr(10))}')
