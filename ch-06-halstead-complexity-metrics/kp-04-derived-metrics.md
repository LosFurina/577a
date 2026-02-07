# Derived Metrics
# 派生度量

## Abstract
## 摘要
Derives vocabulary, length, volume, difficulty, effort, time, and defect estimates from the fundamental counts.
从基础计数推导词汇量、长度、体积、难度、工作量、时间与缺陷估计。

## Explanation
## 原文解读
- Line 4690–4693: States that higher-level metrics are derived from n1, n2, N1, N2 to quantify size, complexity, effort, and errors; 行 4690–4693：说明由 n1、n2、N1、N2 推导出更高层指标，用于量化规模、复杂度、工作量与错误。
- Line 4697–4711: Defines Program Vocabulary (n) and Program Length (N) as distinct/total token counts indicating complexity and size; 行 4697–4711：定义词汇量 n 与程序长度 N，分别反映记号多样性与规模。
- Line 4719–4723: Introduces estimated length as a theoretical check against actual length to flag redundancy or style issues; 行 4719–4723：提出估算长度用于与实际长度对比，以发现冗余或风格问题。
- Line 4729–4747: Describes Volume as bit-level size and Difficulty as comprehension/maintenance burden driven by operator/operand ratios; 行 4729–4747：说明体积表示比特级规模，难度反映理解与维护负担。
- Line 4752–4768: Defines Effort and Time (E and T) as mental work and estimated programming time derived from difficulty and volume; 行 4752–4768：将工作量与时间视为由难度与体积推导的心智劳动与估算时间。
- Line 4774–4787: Presents delivered bugs estimate (B) linking volume to potential defects and overall reliability risk; 行 4774–4787：给出缺陷估计 B，将体积与潜在缺陷及可靠性风险联系起来。

Mapped Original Sections:
原文对应小节：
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

Original Line Ranges:
原文行号范围：
- Line 4688–4790
- 行 4688–4790
- Line 4695–4704
- 行 4695–4704
- Line 4705–4715
- 行 4705–4715
- Line 4716–4726
- 行 4716–4726
- Line 4727–4738
- 行 4727–4738
- Line 4739–4749
- 行 4739–4749
- Line 4750–4760
- 行 4750–4760
- Line 4761–4771
- 行 4761–4771
- Line 4772–4790
- 行 4772–4790
