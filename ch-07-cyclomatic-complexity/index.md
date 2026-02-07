# Chapter 7: Cyclomatic Complexity
# 第7章：圈复杂度（Cyclomatic Complexity）

Original Title: Chapter X: Cyclomatic Complexity
原始标题：Chapter X: Cyclomatic Complexity
Original Lines: 5413–5982
原文行号：5413–5982

## Abstract
## 摘要
Explains cyclomatic complexity as a structural complexity measure based on control-flow. Covers calculation methods, interpretation, limitations, and strategies for reduction and automation.
介绍圈复杂度这一基于控制流的结构复杂度指标。涵盖计算方法、解读方式、局限性及降低复杂度与自动化实践。

## Chapter Key Points
## 本章重点
- [Concept and Purpose](kp-01-concept-and-purpose.md) — Defines cyclomatic complexity and explains why it measures control-flow complexity.
- [概念与目的](kp-01-concept-and-purpose.md) — 定义圈复杂度并说明其用于衡量控制流复杂性。
- [Control-Flow Graphs](kp-02-control-flow-graphs.md) — Explains control-flow graphs as the basis for reasoning about paths and complexity.
- [控制流图](kp-02-control-flow-graphs.md) — 说明控制流图是路径分析与复杂度计算的基础。
- [McCabe Formula and Decision Counting](kp-03-mccabe-formula-and-decision-counting.md) — Shows McCabe’s formula and the decision-point counting method for practical computation.
- [McCabe 公式与决策点计数](kp-03-mccabe-formula-and-decision-counting.md) — 介绍 McCabe 公式与决策点计数法的实际计算方式。
- [Examples and Interpretation](kp-04-examples-and-interpretation.md) — Uses examples to interpret complexity values and relate them to test path counts.
- [示例与解读](kp-04-examples-and-interpretation.md) — 通过示例解释复杂度数值，并与测试路径数量关联。
- [Risk Categorization and Testing](kp-05-risk-categorization-and-testing.md) — Explains risk categorization and how cyclomatic complexity informs testing effort and planning.
- [风险分级与测试](kp-05-risk-categorization-and-testing.md) — 说明风险分级方式以及圈复杂度如何影响测试工作量与计划。
- [Maintainability and Defect Correlation](kp-06-maintainability-and-defects.md) — Discusses maintainability, cognitive load, and the correlation between high complexity and defects.
- [可维护性与缺陷相关性](kp-06-maintainability-and-defects.md) — 讨论可维护性、认知负担以及高复杂度与缺陷之间的相关性。
- [Limitations and Critiques](kp-07-limitations-and-critiques.md) — Highlights limitations including cognitive complexity, context dependence, and misleading numeric focus.
- [局限与批评](kp-07-limitations-and-critiques.md) — 强调圈复杂度在认知复杂度、情境依赖与指标误导方面的局限。
- [Reduction Strategies and Tools](kp-08-reduction-strategies-and-tools.md) — Presents refactoring strategies, design patterns, reviews, and tool automation in CI/CD.
- [降低复杂度的策略与工具](kp-08-reduction-strategies-and-tools.md) — 介绍重构、设计模式、评审以及 CI/CD 中的工具化自动检测。

## Source Sections
## 来源小节
- 1 Introduction to Cyclomatic Complexity (line 5415)
- 1 Introduction to Cyclomatic Complexity（行 5415）
- 2 Theoretical Foundations and Calculation (line 5436)
- 2 Theoretical Foundations and Calculation（行 5436）
- 2.1 Control Flow Graphs (CFG) (line 5443)
- 2.1 Control Flow Graphs (CFG)（行 5443）
- 2.2 McCabe's Formula (line 5466)
- 2.2 McCabe's Formula（行 5466）
- 2.3 Decision Point Counting Method (line 5495)
- 2.3 Decision Point Counting Method（行 5495）
- 2.4 Practical Calculation Examples (line 5526)
- 2.4 Practical Calculation Examples（行 5526）
- 2.4.1 Simple Function Example (line 5531)
- 2.4.1 Simple Function Example（行 5531）
- 2.4.2 Example with Nested Conditionals (line 5571)
- 2.4.2 Example with Nested Conditionals（行 5571）
- 3 Interpretation and Implications (line 5610)
- 3 Interpretation and Implications（行 5610）
- 3.1 McCabe's Risk Categorization (line 5616)
- 3.1 McCabe's Risk Categorization（行 5616）
- 3.2 Impact on Software Testing (line 5649)
- 3.2 Impact on Software Testing（行 5649）
- 3.3 Impact on Maintainability and Cognitive Load (line 5671)
- 3.3 Impact on Maintainability and Cognitive Load（行 5671）
- 3.4 Correlation to Number of Defects (line 5702)
- 3.4 Correlation to Number of Defects（行 5702）
- 4 Limitations and Criticisms (line 5727)
- 4 Limitations and Criticisms（行 5727）
- 4.1 Cyclomatic Complexity vs. Cognitive Complexity (line 5733)
- 4.1 Cyclomatic Complexity vs. Cognitive Complexity（行 5733）
- 4.2 Context Dependency of Metrics (line 5759)
- 4.2 Context Dependency of Metrics（行 5759）
- 4.3 Misleading Numeric Metrics (line 5770)
- 4.3 Misleading Numeric Metrics（行 5770）
- 5 Strategies for Reducing Cyclomatic Complexity (line 5784)
- 5 Strategies for Reducing Cyclomatic Complexity（行 5784）
- 5.1 Refactoring Large Functions (line 5791)
- 5.1 Refactoring Large Functions（行 5791）
- 5.2 Simplifying Conditional Logic (line 5810)
- 5.2 Simplifying Conditional Logic（行 5810）
- 5.3 Applying Standard Design Patterns (line 5847)
- 5.3 Applying Standard Design Patterns（行 5847）
- 5.4 Collaborative Reviews and Pair Programming (line 5863)
- 5.4 Collaborative Reviews and Pair Programming（行 5863）
- 6 Tools and Automation (line 5872)
- 6 Tools and Automation（行 5872）
- 6.1 Static Analysis Tools (line 5881)
- 6.1 Static Analysis Tools（行 5881）
- 6.2 Integration into CI/CD Pipelines (line 5910)
- 6.2 Integration into CI/CD Pipelines（行 5910）
- 7 Conclusion (line 5930)
- 7 Conclusion（行 5930）
