# Chapter 1: Introduction to Software Quality
# 第1章：软件质量导论

Original Title: Chapter 1: Introduction to Software Quality
原始标题：Chapter 1: Introduction to Software Quality
Original Lines: 9–2617
原文行号：9–2617

## Abstract
## 摘要
Defines software quality as a multidimensional concept encompassing requirements compliance, user expectations, and maintainability, and situates it within authoritative definitions (IEEE/ISO/ASQ), ISO/IEC 25010 characteristics, and classic quality models. Traces the evolution of metrics from the software crisis through Agile/DevOps and AI-assisted measurement, arguing for measurement to support risk control, cost management, and decision-making while noting context dependence, data quality, and metric misuse as persistent challenges.
本章将软件质量界定为多维概念，涵盖需求符合性、用户期望与可维护性，并结合权威定义（IEEE/ISO/ASQ）、ISO/IEC 25010 质量特性与经典质量模型加以定位。回顾从“软件危机 (software crisis)”到敏捷/DevOps (Agile/DevOps) 与 AI 辅助度量 (AI-assisted measurement) 的演进，指出度量对风险控制、成本管理与决策支持的必要性，同时强调情境依赖 (context dependence)、数据质量 (data quality) 与指标滥用 (metric misuse) 的持续挑战。

## Chapter Key Points
## 本章重点
- [Software Quality Scope and Impact](kp-01-software-quality-scope-and-impact.md) — Frames software quality as a strategic requirement by linking failures to financial, safety, and reputational consequences in modern infrastructure.
- [软件质量的范围与影响](kp-01-software-quality-scope-and-impact.md) — 将软件质量定位为战略性要求 (strategic requirement)，通过财务、安全与声誉后果说明其在现代基础设施中的关键性。
- [Authoritative Definitions and Stakeholder Perspectives](kp-02-authoritative-definitions-and-stakeholder-views.md) — Contrasts IEEE/ISO/ASQ definitions to show the dual emphasis on requirements conformance and user expectations across stakeholder roles.
- [权威定义与利益相关者视角](kp-02-authoritative-definitions-and-stakeholder-views.md) — 对比 IEEE/ISO/ASQ 定义，强调“符合需求 (requirements conformance)”与“满足用户期望 (user expectations)”的双重取向，并指出不同利益相关者的关注差异。
- [Objective vs. Subjective Quality and Core Attributes](kp-03-objective-subjective-quality-and-attributes.md) — Distinguishes objective measures (defects, performance) from subjective user experience and summarizes ISO/IEC 25010 characteristics and their trade-offs.
- [主客观质量与核心特性](kp-03-objective-subjective-quality-and-attributes.md) — 区分客观度量（缺陷、性能）与主观体验，并概述 ISO/IEC 25010 特性及其权衡 (trade-offs)。
- [Early History: Software Crisis and Foundational Metrics](kp-04-early-history-and-foundational-metrics.md) — Summarizes the software crisis and the rise of software engineering while highlighting foundational metrics such as Cyclomatic Complexity, Halstead Metrics, SLOC, and Fagan Inspections.
- [早期历史：软件危机与基础度量](kp-04-early-history-and-foundational-metrics.md) — 概述“软件危机 (software crisis)”与软件工程兴起，并强调圈复杂度 (Cyclomatic Complexity)、Halstead 度量 (Halstead Metrics)、SLOC 与 Fagan 检查 (Fagan Inspections) 等基础度量。
- [Modern Evolution of Metrics](kp-05-modern-evolution-of-metrics.md) — Outlines the evolution from 1980s standardization to Agile/DevOps and AI-driven analytics, emphasizing context-specific metrics and operational, UX, and security concerns.
- [度量的现代演进](kp-05-modern-evolution-of-metrics.md) — 概述从 1980s 标准化到敏捷/DevOps (Agile/DevOps) 与 AI 驱动分析 (AI-driven analytics) 的演进，强调情境化指标与运维、UX 与安全关注。
- [Why Measure Software Quality](kp-06-why-measure-quality.md) — Articulates measurement motivations—risk mitigation, cost control, customer satisfaction, maintainability, and decision support—and links them to actionable outcomes.
- [度量软件质量的动因](kp-06-why-measure-quality.md) — 阐明度量动因——风险控制、成本管理、客户满意度、可维护性与决策支持——并将其与可操作结果关联。
- [Categories of Software Metrics](kp-07-metrics-categories.md) — Classifies metrics into product, process, and project categories and clarifies each category’s diagnostic role in a holistic view.
- [软件度量的分类](kp-07-metrics-categories.md) — 将度量划分为产品、过程与项目三类，并说明各类指标在整体诊断 (holistic view) 中的作用。
- [Challenges in Software Quality Measurement](kp-08-measurement-challenges.md) — Identifies persistent challenges including unclear goals, context dependence, data quality issues, misinterpretation, and attribute trade-offs, and cautions against punitive metric use.
- [软件质量度量的挑战](kp-08-measurement-challenges.md) — 指出目标不清、情境依赖 (context dependence)、数据质量问题、误读与属性权衡等挑战，并强调避免将指标作为惩罚工具。
- [Measurement Frameworks and Applications](kp-09-measurement-frameworks-and-applications.md) — Introduces measurement theory and GQM, linking goals to questions and metrics and summarizing applications in QA, project management, process improvement, and ROI analysis.
- [度量框架与应用](kp-09-measurement-frameworks-and-applications.md) — 介绍度量理论与 GQM 方法，将目标—问题—指标串联，并概述其在质量保证 (QA)、项目管理、过程改进与 ROI 分析中的应用。
- [Product Metrics Deep Dive](kp-10-product-metrics-deep-dive.md) — Surveys product-metrics definitions and ISO/IEC 25010-aligned categories, and covers selection, visualization, lifecycle usage, and common pitfalls.
- [产品度量深入](kp-10-product-metrics-deep-dive.md) — 梳理产品度量定义与 ISO/IEC 25010 对齐的分类，并涵盖指标选择、可视化、生命周期使用与常见陷阱。

## Source Sections
## 来源小节
- 1 Introduction (line 12)
- 1 Introduction（行 12）
- 2 Defining Software Quality (line 48)
- 2 Defining Software Quality（行 48）
- 2.1 Authoritative Definitions (line 57)
- 2.1 Authoritative Definitions（行 57）
- 2.2 Subjective vs. Objective Aspects (line 77)
- 2.2 Subjective vs. Objective Aspects（行 77）
- 2.3 Key Attributes of Software Quality (line 92)
- 2.3 Key Attributes of Software Quality（行 92）
- 2.4 Software Quality Models (line 148)
- 2.4 Software Quality Models（行 148）
- 3 Historical Development of Software Quality Metrics (line 176)
- 3 Historical Development of Software Quality Metrics（行 176）
- 3.1 Early Challenges and the Emergence of Software Engineering (line 186)
- 3.1 Early Challenges and the Emergence of Software Engineering（行 186）
- 3.2 Foundational Metrics and the 1980s (line 205)
- 3.2 Foundational Metrics and the 1980s（行 205）
- 1 Introduction (line 645)
- 1 Introduction（行 645）
- 2 The Genesis of Software Quality Concerns (line 683)
- 2 The Genesis of Software Quality Concerns（行 683）
- 3 The 1980s: Formalization and Early Metrics (line 720)
- 3 The 1980s: Formalization and Early Metrics（行 720）
- 4 The 1990s: Maturation and Standardization Efforts (line 910)
- 4 The 1990s: Maturation and Standardization Efforts（行 910）
- 5 The 2000s: Agile, DevOps, and Evolving Landscape (line 1055)
- 5 The 2000s: Agile, DevOps, and Evolving Landscape（行 1055）
- 6 The 2010s and Beyond: Modern Approaches and (line 1132)
- 6 The 2010s and Beyond: Modern Approaches and（行 1132）
- 4 Why Measure Software Quality? (line 293)
- 4 Why Measure Software Quality?（行 293）
- 4.1 Risk Assessment and Mitigation (line 302)
- 4.1 Risk Assessment and Mitigation（行 302）
- 4.2 Cost Reduction (line 315)
- 4.2 Cost Reduction（行 315）
- 4.3 Improved Customer Satisfaction and User Experience (line 327)
- 4.3 Improved Customer Satisfaction and User Experience（行 327）
- 4.4 Enhanced Maintainability and Evolvability (line 337)
- 4.4 Enhanced Maintainability and Evolvability（行 337）
- 4.5 Better Decision-Making in Project Management (line 348)
- 4.5 Better Decision-Making in Project Management（行 348）
- 5 Categories of Software Quality Metrics (line 373)
- 5 Categories of Software Quality Metrics（行 373）
- 5.1 Product Metrics (line 381)
- 5.1 Product Metrics（行 381）
- 5.2 Process Metrics (line 456)
- 5.2 Process Metrics（行 456）
- 5.3 Project Metrics (line 481)
- 5.3 Project Metrics（行 481）
- 6 Challenges in Software Quality Measurement (line 503)
- 6 Challenges in Software Quality Measurement（行 503）
- 6.1 Defining Clear Measurement Goals (GQM Approach) (line 511)
- 6.1 Defining Clear Measurement Goals (GQM Approach)（行 511）
- 6.2 Context Dependency of Metrics (line 524)
- 6.2 Context Dependency of Metrics（行 524）
- 6.3 Data Collection and Accuracy Issues (line 535)
- 6.3 Data Collection and Accuracy Issues（行 535）
- 6.4 Interpretation and Misuse of Metrics (line 547)
- 6.4 Interpretation and Misuse of Metrics（行 547）
- 6.5 Balancing Multiple Quality Attributes (line 558)
- 6.5 Balancing Multiple Quality Attributes（行 558）
- 1 Introduction (line 1328)
- 1 Introduction（行 1328）
- 2 Historical Context and Evolution of Software Metrics (line 1362)
- 2 Historical Context and Evolution of Software Metrics（行 1362）
- 3 Foundational Concepts and Theoretical Frameworks (line 1440)
- 3 Foundational Concepts and Theoretical Frameworks（行 1440）
- 3.3 The Goal Question Metric (GQM) Approach (line 1471)
- 3.3 The Goal Question Metric (GQM) Approach（行 1471）
- 3.4 Measurement Theory in Software Engineering (line 1492)
- 3.4 Measurement Theory in Software Engineering（行 1492）
- 4 Practical Applications of Software Measurement (line 1510)
- 4 Practical Applications of Software Measurement（行 1510）
- 5 Challenges and Best Practices in Software (line 1592)
- 5 Challenges and Best Practices in Software（行 1592）
- 6 Modern Approaches and Future Trends (line 1645)
- 6 Modern Approaches and Future Trends（行 1645）
- 1 Introduction to Product Metrics (line 1757)
- 1 Introduction to Product Metrics（行 1757）
- 1.1 Definition and Scope of Product Metrics (line 1769)
- 1.1 Definition and Scope of Product Metrics（行 1769）
- 1.2 Importance of Measuring Product Quality (line 1780)
- 1.2 Importance of Measuring Product Quality（行 1780）
- 1.3 Distinction from Process and Project Metrics (line 1795)
- 1.3 Distinction from Process and Project Metrics（行 1795）
- 3 Categories of Product Metrics (line 2050)
- 3 Categories of Product Metrics（行 2050）
- 4 Practical Application of Product Metrics (line 2265)
- 4 Practical Application of Product Metrics（行 2265）
- 5 Challenges and Best Practices in Product Metrics (line 2431)
- 5 Challenges and Best Practices in Product Metrics（行 2431）
- 6 Product Metrics in the Software Development (line 2482)
- 6 Product Metrics in the Software Development（行 2482）
