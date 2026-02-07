# McCabe Formula and Decision Counting
# McCabe 公式与决策点计数

## Abstract
## 摘要
Shows McCabe’s formula and the decision-point counting method for practical computation.
介绍 McCabe 公式与决策点计数法的实际计算方式。

## Explanation
## 原文解读
- Line 5468–5481: Presents McCabe’s formula M = E − N + 2P and defines edges, nodes, and connected components in the CFG; 行 5468–5481：给出 McCabe 公式 M = E − N + 2P，并解释控制流图中的边、节点与连通分量。
- Line 5483–5492: Notes the single-entry/single-exit simplification and defines M as the number of linearly independent paths; 行 5483–5492：说明单入口/出口情况下的简化公式，并将 M 解释为独立路径数。
- Line 5497–5503: Introduces decision-point counting as an alternative: complexity equals decision points plus one; 行 5497–5503：介绍决策点计数法：复杂度=决策点数+1。
- Line 5504–5518: Lists typical decision points (if/else, loops, switch/case, logical operators); 行 5504–5518：列出常见决策点（if/else、循环、switch/case、逻辑运算符）。
- Line 5520–5524: Emphasizes compound predicates count as multiple decision points at machine level; 行 5520–5524：强调复合条件在机器层面相当于多个决策点，需要分别计数。

Mapped Original Sections:
原文对应小节：
- 2.2 McCabe's Formula (line 5466)
- 2.2 McCabe's Formula（行 5466）
- 2.3 Decision Point Counting Method (line 5495)
- 2.3 Decision Point Counting Method（行 5495）

Original Line Ranges:
原文行号范围：
- Line 5466–5494
- 行 5466–5494
- Line 5495–5525
- 行 5495–5525
