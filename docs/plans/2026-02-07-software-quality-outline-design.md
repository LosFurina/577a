# Software Quality Metrics Textbook Cleanup Design

Date: 2026-02-07
Source: `577.txt`

## Goal
Create a coherent, navigable structure for a messy Software Quality Metrics text by:
- Defining consistent level-1 chapters from the raw text.
- Recording each chapter's content start line.
- Summarizing each chapter at a uniform depth.
- Proposing a clean chapter order that removes numbering ambiguity.

## Scope
In scope:
- Outline extraction based on `Chapter ...` headings.
- Chapter summaries (120–180 Chinese characters each).
- Reordering proposal for a cleaned table of contents.

Out of scope (for this pass):
- Editing prose, fixing typos, or rewriting sections.
- Reflowing figures, visual assets, or references.
- Creating a final publish-ready TOC.

## Decisions & Assumptions
- **Level-1 headings** are lines starting with `Chapter` (case-sensitive in file).
- **Content start line** is the first non-empty line after a chapter heading block.
- Embedded section numbers (e.g., `1.1`, `2.3`) remain internal to chapters.
- Current file contains inconsistent chapter numbering (multiple “Chapter 1”, “Chapter X”).

## Extracted Level-1 Outline (with content start line)

1) Chapter 1: Introduction to Software Quality — start line 12
Summary: 本章界定软件质量的多维内涵，结合IEEE/ISO/ASQ定义区分主客观质量，并引入ISO/IEC 25010特性与McCall、Boehm等模型；回顾软件危机到现代度量演进，说明度量对风险、成本、满意度与可维护性的价值；提出产品/过程/项目指标分类及GQM、情境依赖、数据准确性和指标滥用等测量难题。

2) Chapter 1: Project Metrics: Measuring the Context — start line 2621
Summary: 本章聚焦项目度量的目的与语境，强调GQM与情境化选择指标；梳理常见项目指标类别与示例（工期/工作量/资源、缺陷发现率、返工、范围变更等），说明它们对解释产品与过程质量的作用；提出度量项目落地的生命周期步骤（目标、指标、采集、分析、报告、改进）及实施阻力、案例与敏捷/DevOps趋势。

3) Chapter 1: McCall's Quality Model — start line 3125
Summary: 本章系统介绍McCall质量模型的三层结构：质量因素—质量准则—质量度量，并将11个因素归入产品运行、产品修订、产品转移三大视角；说明模型在SDLC各阶段的应用路径与可视化表达；讨论其优势、局限与与其他模型对比，并强调其在沟通质量目标上的价值。

4) Chapter: Boehm's Quality Model: A Hierarchical Approach to Software Quality — start line 3478
Summary: 本章阐释Boehm质量模型的层级思想与形成背景，说明从“主要用途”到“质量因素”再到“原始构造”的分解逻辑；列举高层/中层/低层特性的含义与度量映射；对比McCall等模型并给出实践步骤（设定目标、分解因素、定义指标、嵌入过程与持续反馈），强调可操作性与权衡。

5) Chapter 3: ISO/IEC 9126 and 25010: Evolving Standards for Software Quality Metrics and Analysis — start line 4145
Summary: 本章梳理ISO/IEC 9126标准的结构（质量模型、内外部度量、使用中质量）与历史背景，继而说明SQuaRE体系下25010的演进动因与产品质量/使用中质量模型；比较9126与25010在特性覆盖与细化上的差异；提供将标准嵌入SDLC与基于GQM选择指标的实践指引。

6) Chapter: Halstead Complexity Metrics — start line 4458
Summary: 本章介绍Halstead软件科学的基本假设与“操作符/操作数”度量思想，定义n1、n2、N1、N2等基础量并推导词汇量、长度、体积、难度、工作量等派生指标；通过示例说明应用场景与估算价值；同时评估其优势、局限与与其他复杂度度量的差异，并讨论在现代开发中的适用性。

7) Chapter X: Cyclomatic Complexity — start line 5415
Summary: 本章讲解圈复杂度的理论基础与计算方式，围绕控制流图、McCabe公式与决策点计数提供示例；说明复杂度与测试路径数量、缺陷风险、可维护性之间的联系，并引用风险分级用于评估；介绍工具化与自动化检测的实践建议，强调在可读性、重构与测试策略中的应用。

8) Chapter: Agile and DevOps Quality Metrics — start line 5986
Summary: 本章对敏捷与DevOps质量度量进行分层梳理：敏捷侧强调速度与反馈（velocity、燃尽/燃起、lead/cycle time、缺陷密度与逃逸率、覆盖率/技术债等），DevOps侧强调交付与稳定性（DORA四指标：部署频率、变更交付周期、变更失败率、恢复时间）；讨论指标整合、案例、未来趋势与度量误用风险。

9) Chapter X: The SPACE Framework for Software Quality Metrics and Analysis — start line 7495
Summary: 本章引入SPACE框架以改进开发者生产力与质量度量，指出传统单一指标的局限；系统解释S/P/A/C/E五维度（满意度、绩效、活动、协作、效率）及示例指标，并强调与软件质量的关联；提供落地步骤、数据收集与仪表盘建议，结合案例强调平衡与防止指标游戏化。

10) Chapter 17: Al and Machine Learning in Software Quality — start line 8683
Summary: 本章概述AI/ML在软件质量中的角色与基础概念，对比传统SQA；列举关键应用如缺陷预测、自动化测试生成、UI回归识别、NLP缺陷分类、测试套件优化与CI/CD连续测试；总结效率、准确性与覆盖面的收益，同时指出数据质量、偏见、可解释性与集成成本等挑战，并强调HITL与未来趋势。

11) Chapter 1: Google's Approach to Software Quality: Metrics, Practices, and Analysis — start line 9082
Summary: 本章以Google为案例，阐述其质量四支柱（过程、代码、系统、产品）与强调工程生产力和DX的文化；描述测试金字塔、持续测试、特性开关、影子测试、代码评审与静态分析、治理不稳定测试等实践；列举指标体系（覆盖率、缺陷密度、DORA指标、用户反馈、发布频率）及工具支撑，展示数据驱动改进机制。

12) Chapter X: Microsoft's Quality Management System — start line 9753
Summary: 本章介绍微软质量管理体系，重点是SDL的起源与七阶段流程（培训、需求、威胁建模、实现、验证、发布、响应）及其对安全与质量的贡献；回顾QA角色从STE到SDET再到开发者自负责的演进；说明DevOps与Azure DevOps工具链如何嵌入质量控制，并讨论指标实践、挑战与未来方向。

## Proposed Reordering (clean 1–12 sequence)
1. Introduction to Software Quality
2. Project Metrics: Measuring the Context
3. McCall's Quality Model
4. Boehm's Quality Model
5. ISO/IEC 9126 and 25010
6. Halstead Complexity Metrics
7. Cyclomatic Complexity
8. Agile and DevOps Quality Metrics
9. The SPACE Framework
10. AI and Machine Learning in Software Quality
11. Google’s Approach to Software Quality
12. Microsoft’s Quality Management System

## Notes / Cleanup Opportunities
- Multiple “Chapter 1” and “Chapter X” labels indicate inconsistent numbering.
- Page breaks (`\f`) and stray numeric lines appear in the source and should be cleaned later.
- Some chapters contain duplicated conclusions/references or repeated headings.
- Visual asset callouts are embedded inline and may be moved to appendices later.
