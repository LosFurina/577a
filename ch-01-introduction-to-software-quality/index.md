# Chapter 1: Introduction to Software Quality
# 第1章：软件质量导论

Original Title: Chapter 1: Introduction to Software Quality
原始标题：Chapter 1: Introduction to Software Quality
Original Lines: 9–2617
原文行号：9–2617

## Abstract
## 摘要
Introduces software quality as a multidimensional concept spanning requirements, user expectations, and long-term maintainability. Surveys authoritative definitions (IEEE/ISO/ASQ), core attributes (ISO/IEC 25010), and classic quality models. Traces the evolution of metrics from the software crisis to Agile/DevOps and AI-assisted measurement, and explains why measurement matters for risk, cost, and decision-making. Categorizes metrics and highlights challenges such as context dependence, data quality, and metric misuse.
本章将软件质量界定为多维概念，涵盖需求符合性、用户期望与可维护性等长期属性。综述权威定义（IEEE/ISO/ASQ）、核心质量特性（ISO/IEC 25010）以及经典质量模型。回顾从“软件危机”到敏捷/DevOps与AI辅助度量的演进，说明度量对风险控制、成本管理与决策支持的重要性。同时给出度量分类并强调情境依赖、数据质量与指标滥用等挑战。

## Chapter Key Points
## 本章重点
- [Software Quality Scope and Impact](kp-01-software-quality-scope-and-impact.md) — Explains how software underpins modern society and why failures can cause financial, safety, and reputational damage. Frames quality as a strategic necessity rather than a purely technical concern.
- [软件质量的范围与影响](kp-01-software-quality-scope-and-impact.md) — 说明软件已成为现代社会基础设施，质量失效会带来财务、安全与声誉风险。强调软件质量是战略性需求，而不只是技术问题。
- [Authoritative Definitions and Stakeholder Perspectives](kp-02-authoritative-definitions-and-stakeholder-views.md) — Compares IEEE/ISO/ASQ definitions, highlighting the tension between meeting specified requirements and satisfying user expectations. Notes that developers, users, managers, and QA practitioners emphasize different quality views.
- [权威定义与利益相关者视角](kp-02-authoritative-definitions-and-stakeholder-views.md) — 对比 IEEE/ISO/ASQ 的定义，强调“满足规范”与“满足用户期望”之间的张力。指出开发者、用户、管理者与质量人员对质量的关注点不同。
- [Objective vs. Subjective Quality and Core Attributes](kp-03-objective-subjective-quality-and-attributes.md) — Distinguishes objective measures (defects, performance) from subjective user experience. Summarizes ISO/IEC 25010 characteristics and emphasizes trade-offs among attributes.
- [主客观质量与核心特性](kp-03-objective-subjective-quality-and-attributes.md) — 区分可量化的客观指标（缺陷、性能）与用户感知的主观体验。概述 ISO/IEC 25010 特性，并强调属性之间的权衡关系。
- [Early History: Software Crisis and Foundational Metrics](kp-04-early-history-and-foundational-metrics.md) — Describes the software crisis and the rise of software engineering discipline. Highlights foundational metrics such as Cyclomatic Complexity, Halstead metrics, SLOC, and Fagan inspections.
- [早期历史：软件危机与基础度量](kp-04-early-history-and-foundational-metrics.md) — 描述“软件危机”与软件工程学科的形成。强调圈复杂度、Halstead 度量、SLOC 与 Fagan 检查等基础度量。
- [Modern Evolution of Metrics](kp-05-modern-evolution-of-metrics.md) — Presents the extended timeline from 1980s standardization to Agile/DevOps and AI-driven analytics. Emphasizes the move toward context-specific metrics, operational quality, UX, and security.
- [度量的现代演进](kp-05-modern-evolution-of-metrics.md) — 梳理从 1980s 标准化到敏捷/DevOps 与 AI 分析的长期演进。强调从“一刀切”转向情境化度量，并关注运维质量、UX 与安全指标。
- [Why Measure Software Quality](kp-06-why-measure-quality.md) — Explains measurement motivations: risk mitigation, cost control, customer satisfaction, maintainability, and better project decisions. Links these goals to measurable outcomes.
- [度量软件质量的动因](kp-06-why-measure-quality.md) — 解释度量动因：风险控制、成本管理、客户满意度、可维护性与项目决策改进，并将这些目标与可度量结果关联。
- [Categories of Software Metrics](kp-07-metrics-categories.md) — Classifies metrics into product, process, and project categories and clarifies what each captures. Provides a basis for combining multiple metric types for a holistic view.
- [软件度量的分类](kp-07-metrics-categories.md) — 将度量分为产品、过程与项目三类并说明各自关注点，为多维度联合度量提供基础。
- [Challenges in Software Quality Measurement](kp-08-measurement-challenges.md) — Discusses unclear goals, context dependence, data quality issues, misinterpretation, and balancing competing attributes. Emphasizes metrics as learning tools rather than punishment mechanisms.
- [软件质量度量的挑战](kp-08-measurement-challenges.md) — 讨论目标不清、情境依赖、数据质量、误读与属性权衡等问题，强调度量应服务于学习改进而非惩罚。
- [Measurement Frameworks and Applications](kp-09-measurement-frameworks-and-applications.md) — Introduces measurement theory and the GQM approach, linking goals to questions and metrics. Summarizes practical applications in QA, project management, process improvement, and ROI analysis.
- [度量框架与应用](kp-09-measurement-frameworks-and-applications.md) — 介绍度量理论与 GQM 方法，将目标、问题与指标串联。概述其在质量保证、项目管理、过程改进与 ROI 评估中的应用。
- [Product Metrics Deep Dive](kp-10-product-metrics-deep-dive.md) — Surveys product metrics definitions and categories aligned with ISO/IEC 25010, including functionality, reliability, usability, efficiency, maintainability, and portability. Covers selection, visualization, lifecycle usage, and pitfalls.
- [产品度量深入](kp-10-product-metrics-deep-dive.md) — 梳理产品度量的定义与类别，涵盖功能性、可靠性、易用性、效率、可维护性与可移植性，并讨论指标选择、可视化、生命周期应用与常见误区。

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
