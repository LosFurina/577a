# DORA Stability Metrics
# DORA 稳定性指标

## Abstract
## 摘要
Covers change failure rate, time to restore service, and detection time, emphasizing the balance between speed and reliability.
涵盖变更失败率、恢复时间与检测时间，强调速度与可靠性的平衡。

## Explanation
## 原文解读
- Line 7010–7013: States stability metrics complement throughput to ensure speed does not compromise reliability; 行 7010–7013：说明稳定性指标与吞吐指标互补，避免速度牺牲可靠性。
- Line 7019–7024: Defines change failure rate as the percentage of production changes causing degraded service; 行 7019–7024：定义变更失败率为导致服务降级的生产变更比例。
- Line 7028–7037: Explains CFR balances speed/quality, with low CFR indicating robust testing and delivery; 行 7028–7037：指出 CFR 用于平衡速度与质量，低 CFR 反映交付与测试稳健。
- Line 7066–7070: Defines time to restore service (TTRS/MTTR) as the time from detection to recovery; 行 7066–7070：定义恢复时间为从检测到服务恢复的时长。
- Line 7074–7089: Describes why low TTRS matters and the practices behind it (observability, automation, trained response); 行 7074–7089：说明低恢复时间的重要性及其依赖的可观测性、自动化与响应训练。
- Line 7095–7113: Lists improvement strategies such as monitoring, incident procedures, automated rollbacks, and postmortems; 行 7095–7113：列出改进策略，如监控、事件流程、自动回滚与事后复盘。

Mapped Original Sections:
原文对应小节：
- 3.2.3 Change Failure Rate (CFR) (line 6285)
- 3.2.3 Change Failure Rate (CFR)（行 6285）
- 3.2.4 Mean Time to Recovery (MTTR) (line 6294)
- 3.2.4 Mean Time to Recovery (MTTR)（行 6294）
- 3.2.5 Mean Time to Detect (MTTD) (line 6305)
- 3.2.5 Mean Time to Detect (MTTD)（行 6305）
- 4 Stability Metrics: Ensuring Reliability and Resilience (line 7008)
- 4 Stability Metrics: Ensuring Reliability and Resilience（行 7008）
- 4.1 Change Failure Rate (CFR) (line 7015)
- 4.1 Change Failure Rate (CFR)（行 7015）
- 4.2 Time to Restore Service (TTRS) (line 7062)
- 4.2 Time to Restore Service (TTRS)（行 7062）

Original Line Ranges:
原文行号范围：
- Line 6285–6293
- 行 6285–6293
- Line 6294–6304
- 行 6294–6304
- Line 6305–6313
- 行 6305–6313
- Line 7008–7114
- 行 7008–7114
- Line 7015–7061
- 行 7015–7061
- Line 7062–7114
- 行 7062–7114
