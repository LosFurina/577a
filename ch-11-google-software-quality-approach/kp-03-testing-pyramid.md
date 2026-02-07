# Testing Pyramid
# 测试金字塔

## Abstract
## 摘要
Explains the layered testing pyramid of unit, integration, and E2E tests for balanced coverage.
解释单元、集成与端到端测试构成的层级测试金字塔。

## Explanation
## 原文解读
- Line 9272–9278: Google uses a testing pyramid emphasizing many fast, low-cost tests at the base and fewer comprehensive tests at higher layers; 行 9272–9278：Google 采用测试金字塔，在底层放大量快速低成本测试，高层仅保留少量全面测试。
- Line 9279–9288: Unit tests make up the majority (~70–80%), are fast and isolated, and catch bugs early with hermetic, focused coverage; 行 9279–9288：单元测试占比最高（约 70–80%），快速且隔离，能在早期以密封测试发现问题。
- Line 9289–9300: Integration tests (~15–20%) verify component interactions and contracts, trading speed for catching cross-module issues; 行 9289–9300：集成测试占中层（约 15–20%），验证组件交互与契约，以较慢速度换取跨模块问题发现。
- Line 9301–9310: E2E tests (~5%) cover critical user journeys but are minimized due to cost and maintenance, relying on strong lower layers; 行 9301–9310：端到端测试占比很小（约 5%），用于关键路径，因成本与维护高而尽量减少，依赖底层测试支撑。

Mapped Original Sections:
原文对应小节：
- 4 Google's Battle-Tested Software Quality Practices (line 9265)
- 4 Google's Battle-Tested Software Quality Practices（行 9265）
- 4.1 The Google Testing Pyramid: A Layered Approach (line 9272)
- 4.1 The Google Testing Pyramid: A Layered Approach（行 9272）
- 4.1.1 Unit Tests (line 9279)
- 4.1.1 Unit Tests（行 9279）
- 4.1.2 Integration Tests (line 9289)
- 4.1.2 Integration Tests（行 9289）
- 4.1.3 End-to-End (E2E) Tests (line 9301)
- 4.1.3 End-to-End (E2E) Tests（行 9301）

Original Line Ranges:
原文行号范围：
- Line 9265–9408
- 行 9265–9408
- Line 9272–9310
- 行 9272–9310
- Line 9279–9288
- 行 9279–9288
- Line 9289–9300
- 行 9289–9300
- Line 9301–9310
- 行 9301–9310
