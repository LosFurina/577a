# Chapter 6: Halstead Complexity Metrics
# 第6章：Halstead 复杂度度量

Original Title: Chapter: Halstead Complexity Metrics
原始标题：Chapter: Halstead Complexity Metrics
Original Lines: 4456–5412
原文行号：4456–5412

## Abstract
## 摘要
Introduces Halstead’s software science and its token-based view of programs. Defines fundamental measures, derives complexity metrics, and discusses applications, advantages, and limitations.
介绍 Halstead 软件科学及其基于操作符/操作数的度量视角。定义基础度量、推导复杂度指标，并讨论应用、优势与局限。

## Chapter Key Points
## 本章重点
- [Context and Motivation](kp-01-context-and-motivation.md) — Revisits why software metrics matter and sets the context for code-based complexity measurement.
- [背景与动机](kp-01-context-and-motivation.md) — 回顾软件度量的重要性，为代码复杂度度量奠定背景。
- [Halstead Theory and Tokens](kp-02-halstead-theory-and-tokens.md) — Introduces Halstead’s origin and the idea of modeling programs as operators and operands.
- [Halstead 理论与记号](kp-02-halstead-theory-and-tokens.md) — 介绍 Halstead 的起源及将程序视为操作符与操作数集合的思想。
- [Fundamental Measures](kp-03-fundamental-measures.md) — Defines n1, n2, N1, N2 and clarifies what each count represents.
- [基础度量](kp-03-fundamental-measures.md) — 定义 n1、n2、N1、N2，并说明各自含义。
- [Derived Metrics](kp-04-derived-metrics.md) — Derives vocabulary, length, volume, difficulty, effort, time, and defect estimates from the fundamental counts.
- [派生度量](kp-04-derived-metrics.md) — 从基础计数推导词汇量、长度、体积、难度、工作量、时间与缺陷估计。
- [Practical Application and Tools](kp-05-practical-application.md) — Walks through calculation steps, interpretation, and tool support for automated Halstead metrics.
- [实践应用与工具](kp-05-practical-application.md) — 给出计算步骤、结果解读与自动化工具支持。
- [Advantages](kp-06-advantages.md) — Summarizes strengths such as objectivity, conceptual language-independence, early estimation, and correlation with effort/defects.
- [优势](kp-06-advantages.md) — 总结客观性、概念层面的语言无关性、早期估算能力与对工作量/缺陷的相关性等优势。
- [Limitations](kp-07-limitations.md) — Outlines limitations including simplistic token views, structural blind spots, style sensitivity, and inconsistent validation.
- [局限](kp-07-limitations.md) — 指出操作符/操作数视角过于简化、忽视结构、对编码风格敏感以及验证不一致等局限。
- [Comparison and Modern Relevance](kp-08-comparison-and-modern-relevance.md) — Compares Halstead with cyclomatic complexity, LOC, and function points, and discusses modern usage in static analysis and research.
- [对比与现代意义](kp-08-comparison-and-modern-relevance.md) — 对比 Halstead 与圈复杂度、LOC、功能点，并讨论其在现代静态分析与研究中的意义。

## Source Sections
## 来源小节
- 1 Introduction to Software Quality Metrics (line 4458)
- 1 Introduction to Software Quality Metrics（行 4458）
- 1.1 Importance of Software Quality (line 4460)
- 1.1 Importance of Software Quality（行 4460）
- 1.2 Overview of Software Metrics (line 4480)
- 1.2 Overview of Software Metrics（行 4480）
- 1.3 Historical Context of Software Measurement (line 4512)
- 1.3 Historical Context of Software Measurement（行 4512）
- 2 Introduction to Halstead Complexity Metrics (line 4550)
- 2 Introduction to Halstead Complexity Metrics（行 4550）
- 2.1 Origin and Proponent (Maurice H. Halstead) (line 4553)
- 2.1 Origin and Proponent (Maurice H. Halstead)（行 4553）
- 2.2 Core Idea: Program as a Collection of Tokens (line 4573)
- 2.2 Core Idea: Program as a Collection of Tokens（行 4573）
- 2.3 Operators and Operands: Definitions and Examples (line 4589)
- 2.3 Operators and Operands: Definitions and Examples（行 4589）
- 3 Fundamental Halstead Measures (line 4643)
- 3 Fundamental Halstead Measures（行 4643）
- 3.1 n1: Number of Distinct Operators (line 4649)
- 3.1 n1: Number of Distinct Operators（行 4649）
- 3.2 n2: Number of Distinct Operands (line 4659)
- 3.2 n2: Number of Distinct Operands（行 4659）
- 3.3 N1: Total Number of Operators (line 4667)
- 3.3 N1: Total Number of Operators（行 4667）
- 3.4 N2: Total Number of Operands (line 4675)
- 3.4 N2: Total Number of Operands（行 4675）
- 4 Derived Halstead Metrics and Their Significance (line 4688)
- 4 Derived Halstead Metrics and Their Significance（行 4688）
- 4.1 Program Vocabulary (n= n1+n2) (line 4695)
- 4.1 Program Vocabulary (n= n1+n2)（行 4695）
- 4.2 Program Length (N = N1 + N2) (line 4705)
- 4.2 Program Length (N = N1 + N2)（行 4705）
- 4.3 Calculated Estimated Program Length (N4 = nl log2 n1 + n2 log2 (line 4716)
- 4.3 Calculated Estimated Program Length (N4 = nl log2 n1 + n2 log2（行 4716）
- 4.4 Program Volume (V = N * log2 n) (line 4727)
- 4.4 Program Volume (V = N * log2 n)（行 4727）
- 4.5 Program Difficulty (D = (n1/2) * (N2/n2)) (line 4739)
- 4.5 Program Difficulty (D = (n1/2) * (N2/n2))（行 4739）
- 4.6 Program Effort (E = D * V) (line 4750)
- 4.6 Program Effort (E = D * V)（行 4750）
- 4.7 Time Required to Program (T=E / 18) (line 4761)
- 4.7 Time Required to Program (T=E / 18)（行 4761）
- 4.8 Number of Delivered Bugs (B = V / 3000) (line 4772)
- 4.8 Number of Delivered Bugs (B = V / 3000)（行 4772）
- 5 Practical Application and Examples (line 4791)
- 5 Practical Application and Examples（行 4791）
- 5.1 Step-by-step Calculation for a Simple Program (line 4798)
- 5.1 Step-by-step Calculation for a Simple Program（行 4798）
- 5.2 Interpreting the Results of Halstead Metrics (line 4978)
- 5.2 Interpreting the Results of Halstead Metrics（行 4978）
- 5.3 Tools for Automated Halstead Metric Calculation (line 5021)
- 5.3 Tools for Automated Halstead Metric Calculation（行 5021）
- 6 Advantages of Halstead Metrics (line 5044)
- 6 Advantages of Halstead Metrics（行 5044）
- 6.1 Quantitative and Objective Measurement (line 5050)
- 6.1 Quantitative and Objective Measurement（行 5050）
- 6.2 Language Independence (Conceptual) (line 5062)
- 6.2 Language Independence (Conceptual)（行 5062）
- 6.3 Early Estimation Capabilities (line 5073)
- 6.3 Early Estimation Capabilities（行 5073）
- 6.4 Correlation with Effort, Time, and Defects (line 5083)
- 6.4 Correlation with Effort, Time, and Defects（行 5083）
- 7 Limitations and Criticisms of Halstead Metrics (line 5097)
- 7 Limitations and Criticisms of Halstead Metrics（行 5097）
- 7.1 Simplistic View of Operators and Operands (line 5107)
- 7.1 Simplistic View of Operators and Operands（行 5107）
- 7.2 Lack of Consideration for Program Structure and Control Flow (line 5119)
- 7.2 Lack of Consideration for Program Structure and Control Flow（行 5119）
- 7.3 Sensitivity to Programming Style and Language Constructs (line 5134)
- 7.3 Sensitivity to Programming Style and Language Constructs（行 5134）
- 7.4 Empirical Validation Challenges and Inconsistencies (line 5147)
- 7.4 Empirical Validation Challenges and Inconsistencies（行 5147）
- 7.5 Difficulty in Defining Operators and Operands Consistently Across (line 5159)
- 7.5 Difficulty in Defining Operators and Operands Consistently Across（行 5159）
- 8 Comparison with Other Software Complexity Metrics (line 5177)
- 8 Comparison with Other Software Complexity Metrics（行 5177）
- 8.1 Cyclomatic Complexity (McCabe) (line 5186)
- 8.1 Cyclomatic Complexity (McCabe)（行 5186）
- 8.2 Lines of Code (LOC) (line 5221)
- 8.2 Lines of Code (LOC)（行 5221）
- 8.3 Function Points (line 5251)
- 8.3 Function Points（行 5251）
- 9 Modern Relevance and Usage (line 5303)
- 9 Modern Relevance and Usage（行 5303）
- 9.1 Integration in Modern Software Development Practices (line 5311)
- 9.1 Integration in Modern Software Development Practices（行 5311）
- 9.2 Role in Code Quality Analysis and Static Analysis Tools (line 5324)
- 9.2 Role in Code Quality Analysis and Static Analysis Tools（行 5324）
- 9.3 Research and Academic Interest (line 5335)
- 9.3 Research and Academic Interest（行 5335）
- 10 Conclusion (line 5353)
- 10 Conclusion（行 5353）
