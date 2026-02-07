# Testing in Production
# 生产环境测试

## Abstract
## 摘要
Describes canary releases, A/B testing, and feature flags to manage release risk.
描述金丝雀发布、A/B 测试与特性开关用于降低发布风险。

## Explanation
## 原文解读
- Line 9311–9316: Testing in production validates behavior with real users when pre-prod cannot catch everything; 行 9311–9316：生产环境测试利用真实用户反馈验证行为，因为预发布环境无法覆盖所有问题。
- Line 9318–9324: Canary releases roll out to a small subset first to detect issues before full launch; 行 9318–9324：金丝雀发布先向小范围用户放量，以便在全面上线前发现问题。
- Line 9325–9332: A/B testing compares variants with real users to decide which changes improve key metrics; 行 9325–9332：A/B 测试通过真实用户对比评估，决定哪些改动提升关键指标。
- Line 9333–9349: Feature flags allow dynamic enable/disable and staged rollouts without redeploying code; 行 9333–9349：特性开关支持无需重新部署即可动态启停功能并进行分阶段发布。

Mapped Original Sections:
原文对应小节：
- 4.2 Testing in Production (TiP) Strategies (line 9311)
- 4.2 Testing in Production (TiP) Strategies（行 9311）
- 4.2.1 Canary Releases (line 9318)
- 4.2.1 Canary Releases（行 9318）
- 4.2.2 A/B Testing (line 9325)
- 4.2.2 A/B Testing（行 9325）
- 4.2.3 Feature Flags (line 9333)
- 4.2.3 Feature Flags（行 9333）

Original Line Ranges:
原文行号范围：
- Line 9311–9349
- 行 9311–9349
- Line 9318–9324
- 行 9318–9324
- Line 9325–9332
- 行 9325–9332
- Line 9333–9349
- 行 9333–9349
