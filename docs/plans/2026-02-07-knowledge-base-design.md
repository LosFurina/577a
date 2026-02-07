# Knowledge Base Restructure Design (Software Quality Metrics)
# 知识库重构设计（软件质量度量）

Date: 2026-02-07
日期：2026-02-07
Source: `577.txt`
来源：`577.txt`

## Goals
## 目标
- Build a clean knowledge-base layout with a root TOC and chapter subdirectories.
- 构建清晰的知识库结构：根目录 TOC + 章节子目录。
- Preserve traceability to the raw text via original chapter names and line ranges.
- 通过原章节名与行号范围保持对原文的可追溯性。
- Provide bilingual (EN first, CN second) content for every page and list item.
- 所有页面与列表项采用双语对照（英文在前，中文在后）。

## Scope
## 范围
In scope:
在范围内：
- README.md as TOC linking to each `ch-XX-.../index.md`.
- README.md 作为 TOC，链接到每章 `ch-XX-.../index.md`。
- Chapter folders `ch-XX-<slug>` following the reordered 1–12 sequence.
- 使用重排 1–12 顺序创建章节目录 `ch-XX-<slug>`。
- Each chapter index with title, abstract, key points, and traceability metadata.
- 章节 `index.md` 包含标题、摘要、重点与可追溯信息。
- Knowledge point files `kp-XX-<slug>.md` (8–12 per chapter).
- 知识点文件 `kp-XX-<slug>.md`（每章 8–12 个）。

Out of scope (this pass):
不在范围内（本次）：
- Editing or rewriting the raw textbook prose.
- 修改或重写原书内容。
- Fixing typos or formatting inside `577.txt`.
- 修复 `577.txt` 内部错别字或排版。

## Key Decisions
## 关键决策
- TOC file: `README.md` at repo root.
- TOC 文件：根目录 `README.md`。
- Chapter naming: `ch-01-<english-slug>` style.
- 章节命名：`ch-01-<英文slug>` 风格。
- Knowledge point naming: `kp-01-<english-slug>.md`.
- 知识点命名：`kp-01-<英文slug>.md`。
- Bilingual format: English line first, Chinese line second everywhere.
- 双语格式：所有内容“英文行在前、中文行在后”。
- Chinese translation style: direct translation with English terms in parentheses.
- 中文翻译：直译为主，关键术语保留英文括注。
- Mapping: every chapter and knowledge point includes original title + line range.
- 映射：每章与每个知识点都标注原始标题与行号范围。
- Knowledge point strategy: mixed approach (source list + 8–12 merged topics).
- 知识点策略：混合方式（保留来源小节清单 + 8–12 个主题合并）。

## Information Architecture
## 信息架构
Root:
根目录：
- `README.md` (TOC)
- `README.md`（TOC）
- `ch-01-.../index.md`
- `ch-01-.../index.md`
- `ch-01-.../kp-01-...md` (8–12 files)
- `ch-01-.../kp-01-...md`（8–12 个）

Each chapter index (`index.md`) contains:
每章索引页包含：
- Chapter Title (reordered) + Chinese title
- 重排章节标题 + 中文标题
- Original Chapter Title (raw) + Chinese line
- 原始章节标题（原文）+ 中文行
- Original line range (start–end) in `577.txt`
- `577.txt` 中的原文行号范围（起止）
- Abstract (EN, then CN)
- 摘要（先英文，后中文）
- Chapter Key Points list (8–12), each linked to a `kp-XX` file
- 本章重点列表（8–12 条），每条链接到 `kp-XX` 文件
- Source Sections list (original 1/2/3… headings) for traceability
- 来源小节清单（原文 1/2/3… 小节标题）

Each knowledge point file (`kp-XX-...md`) contains:
每个知识点文件包含：
- Knowledge Point Title (EN/CN)
- 知识点标题（英/中）
- Short Abstract (EN/CN)
- 简短摘要（英/中）
- Mapped Original Sections (section numbers) + line ranges
- 对应原文小节编号 + 行号范围
- Notes (if any anomalies or duplications exist)
- 备注（如有异常或重复）

## Chapter Order (Reordered 1–12)
## 章节重排顺序（1–12）
1. Introduction to Software Quality
1. 软件质量导论
2. Project Metrics: Measuring the Context
2. 项目度量：语境与背景
3. McCall's Quality Model
3. McCall 质量模型
4. Boehm's Quality Model
4. Boehm 质量模型
5. ISO/IEC 9126 and 25010
5. ISO/IEC 9126 与 25010
6. Halstead Complexity Metrics
6. Halstead 复杂度度量
7. Cyclomatic Complexity
7. 圈复杂度（Cyclomatic Complexity）
8. Agile and DevOps Quality Metrics
8. 敏捷与 DevOps 质量度量
9. The SPACE Framework
9. SPACE 框架
10. AI and Machine Learning in Software Quality
10. 软件质量中的 AI/ML
11. Google’s Approach to Software Quality
11. Google 的软件质量实践
12. Microsoft’s Quality Management System
12. Microsoft 质量管理体系

## Workflow
## 工作流程
1) Extract chapter ranges from `577.txt` by `Chapter` headings.
1）用 `Chapter` 标题切分 `577.txt` 的章节范围。
2) Record original title + line range for each chapter.
2）记录每章原始标题与行号范围。
3) Extract top-level section headings (1/2/3…) per chapter.
3）提取每章一级小节标题（1/2/3…）。
4) Cluster those sections into 8–12 knowledge points.
4）将这些小节合并为 8–12 个知识点。
5) Write README TOC, each chapter index, and all knowledge point files.
5）生成 README TOC、每章 index 和全部知识点文件。
6) Verify links and bilingual formatting consistency.
6）验证链接与双语格式一致性。

## Validation Checklist
## 验证清单
- All TOC links resolve to existing `index.md` files.
- 所有 TOC 链接均指向存在的 `index.md`。
- Each chapter has 8–12 `kp-XX` files.
- 每章有 8–12 个 `kp-XX` 文件。
- Every heading/list item has EN line + CN line.
- 每个标题/列表项均为“英文行 + 中文行”。
- Each knowledge point lists original section numbers and line ranges.
- 每个知识点都标注原文小节编号与行号范围。

## Risks / Notes
## 风险/备注
- Raw text has inconsistent chapter numbering; keep original names for traceability.
- 原文章节编号不一致，必须保留原始标题以便定位。
- Page-break artifacts may affect line ranges; prefer conservative, exact ranges.
- 分页符可能影响行号，行号范围需保守精确。

## Next Step
## 下一步
Ask to proceed with implementation and create the directory structure + files.
确认是否开始实施并创建目录结构与文件。
