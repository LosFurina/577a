# Examples and Interpretation
# 示例与解读

## Abstract
## 摘要
Uses examples to interpret complexity values and relate them to test path counts.
通过示例解释复杂度数值，并与测试路径数量关联。

## Explanation
## 原文解读
- Line 5528–5568: Walks through a simple function example, showing M=2 by both decision counting and CFG formula; 行 5528–5568：通过简单函数示例，用两种方法计算得到复杂度 M=2。
- Line 5571–5602: Uses a nested conditional example to show complexity increases (M=3) and requires more independent test paths; 行 5571–5602：用嵌套条件示例说明复杂度上升（M=3），需要更多独立路径测试。
- Line 5612–5642: Introduces McCabe’s risk categories (1–10, 11–20, 21–50, >50) and links higher complexity to higher risk and refactoring need; 行 5612–5642：给出风险分级，并将高复杂度与高风险、重构需求关联。
- Line 5649–5666: Explains that complexity equals minimum test cases for basis-path/branch coverage and guides testing effort estimation; 行 5649–5666：说明复杂度对应最少测试用例数量，可用于测试工作量估算。
- Line 5673–5699: Discusses maintainability and cognitive load, using complexity trends to identify refactoring candidates and review hotspots; 行 5673–5699：讨论可维护性与认知负担，利用复杂度趋势识别需重构的模块。
- Line 5704–5723: Summarizes defect correlation—higher complexity increases error-proneness and makes exhaustive testing impractical; 行 5704–5723：总结缺陷相关性：复杂度越高，错误机会越多且测试覆盖更困难。

Mapped Original Sections:
原文对应小节：
- 2.4 Practical Calculation Examples (line 5526)
- 2.4 Practical Calculation Examples（行 5526）
- 2.4.1 Simple Function Example (line 5531)
- 2.4.1 Simple Function Example（行 5531）
- 2.4.2 Example with Nested Conditionals (line 5571)
- 2.4.2 Example with Nested Conditionals（行 5571）
- 3 Interpretation and Implications (line 5610)
- 3 Interpretation and Implications（行 5610）

Original Line Ranges:
原文行号范围：
- Line 5526–5551
- 行 5526–5551
- Line 5531–5551
- 行 5531–5551
- Line 5571–5594
- 行 5571–5594
- Line 5610–5726
- 行 5610–5726
