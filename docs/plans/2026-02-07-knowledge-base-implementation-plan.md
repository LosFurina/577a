# Knowledge Base Restructure Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a bilingual (EN/CN) knowledge base with a root TOC and per-chapter folders, fully traceable to `577.txt` line ranges.

**Architecture:** Generate a fixed directory structure (`README.md` + `ch-XX-.../index.md` + `kp-XX-...md`). Every page is bilingual line-by-line, with explicit original chapter names and line ranges. Validation is done via a lightweight Python script to confirm structure, links, and bilingual formatting.

**Tech Stack:** Markdown, Python 3 (validation script), shell utilities.

---

### Task 1: Add validation script for structure and bilingual format

**Files:**
- Create: `scripts/validate_kb.py`

**Step 1: Write the validation script**

```python
#!/usr/bin/env python3
from __future__ import annotations
import argparse
import re
from pathlib import Path

CHAPTERS = [
    ("ch-01-introduction-to-software-quality", "Chapter 1: Introduction to Software Quality"),
    ("ch-02-project-metrics-measuring-the-context", "Chapter 1: Project Metrics: Measuring the Context"),
    ("ch-03-mccalls-quality-model", "Chapter 1: McCall's Quality Model"),
    ("ch-04-boehms-quality-model", "Chapter: Boehm's Quality Model: A Hierarchical Approach to Software Quality"),
    ("ch-05-iso-iec-9126-25010", "Chapter 3: ISO/IEC 9126 and 25010: Evolving Standards for Software Quality Metrics and Analysis"),
    ("ch-06-halstead-complexity-metrics", "Chapter: Halstead Complexity Metrics"),
    ("ch-07-cyclomatic-complexity", "Chapter X: Cyclomatic Complexity"),
    ("ch-08-agile-and-devops-quality-metrics", "Chapter: Agile and DevOps Quality Metrics"),
    ("ch-09-space-framework-software-quality-metrics", "Chapter X: The SPACE Framework for Software Quality Metrics and Analysis"),
    ("ch-10-ai-ml-software-quality", "Chapter 17: Al and Machine Learning in Software Quality"),
    ("ch-11-google-software-quality-approach", "Chapter 1: Google's Approach to Software Quality: Metrics, Practices, and Analysis"),
    ("ch-12-microsoft-quality-management-system", "Chapter X: Microsoft's Quality Management System"),
]

ROOT = Path(".")
README = ROOT / "README.md"

HEADER_RE = re.compile(r"^# ")
KP_LINK_RE = re.compile(r"\]\((kp-[^\)]+\.md)\)")


def check_bilingual_pair(lines: list[str], idx: int) -> tuple[bool, str]:
    if idx + 1 >= len(lines):
        return False, f"Line {idx+1} missing bilingual pair"
    if not lines[idx].strip() or not lines[idx + 1].strip():
        return False, f"Line {idx+1} or {idx+2} empty in bilingual pair"
    return True, ""


def validate_readme() -> list[str]:
    errors = []
    if not README.exists():
        return ["README.md missing"]
    text = README.read_text(encoding="utf-8")
    for slug, _orig in CHAPTERS:
        link = f"{slug}/index.md"
        if link not in text:
            errors.append(f"README missing link: {link}")
    return errors


def validate_chapter(slug: str) -> list[str]:
    errors = []
    ch_dir = ROOT / slug
    index = ch_dir / "index.md"
    if not ch_dir.exists():
        return [f"Missing chapter dir: {slug}"]
    if not index.exists():
        return [f"Missing chapter index: {index}"]

    lines = index.read_text(encoding="utf-8").splitlines()
    if len(lines) < 10:
        errors.append(f"Index too short: {index}")
        return errors

    # Check first two lines are bilingual headers
    if not HEADER_RE.match(lines[0]) or not HEADER_RE.match(lines[1]):
        errors.append(f"Index missing bilingual title headers: {index}")

    # Check required metadata lines
    req_markers = ["Original Title:", "原始标题：", "Original Lines:", "原文行号："]
    for marker in req_markers:
        if marker not in "\n".join(lines):
            errors.append(f"Index missing marker '{marker}': {index}")

    # Extract knowledge point links and check count
    kp_links = KP_LINK_RE.findall("\n".join(lines))
    kp_links = list(dict.fromkeys(kp_links))
    if not (8 <= len(kp_links) <= 12):
        errors.append(f"Index should link 8–12 KPs, found {len(kp_links)}: {index}")

    # Check each kp file exists and has bilingual header + mapping lines
    for kp in kp_links:
        kp_path = ch_dir / kp
        if not kp_path.exists():
            errors.append(f"Missing KP file: {kp_path}")
            continue
        kp_lines = kp_path.read_text(encoding="utf-8").splitlines()
        if len(kp_lines) < 6:
            errors.append(f"KP too short: {kp_path}")
            continue
        if not HEADER_RE.match(kp_lines[0]) or not HEADER_RE.match(kp_lines[1]):
            errors.append(f"KP missing bilingual title headers: {kp_path}")
        if "Mapped Original Sections:" not in "\n".join(kp_lines):
            errors.append(f"KP missing 'Mapped Original Sections:' line: {kp_path}")
        if "原文对应小节：" not in "\n".join(kp_lines):
            errors.append(f"KP missing '原文对应小节：' line: {kp_path}")
        if "Original Line Ranges:" not in "\n".join(kp_lines):
            errors.append(f"KP missing 'Original Line Ranges:' line: {kp_path}")
        if "原文行号范围：" not in "\n".join(kp_lines):
            errors.append(f"KP missing '原文行号范围：' line: {kp_path}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scope", choices=["readme", "chapters", "all"], default="all")
    parser.add_argument("--chapter", help="Validate a single chapter slug")
    args = parser.parse_args()

    errors = []
    if args.scope in ("readme", "all"):
        errors.extend(validate_readme())

    if args.scope in ("chapters", "all"):
        if args.chapter:
            errors.extend(validate_chapter(args.chapter))
        else:
            for slug, _ in CHAPTERS:
                errors.extend(validate_chapter(slug))

    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1

    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

**Step 2: Run validation (expected FAIL because README/chapters not created)**

Run: `python3 scripts/validate_kb.py --scope readme`
Expected: FAIL with missing README

**Step 3: Commit (if repo exists)**

```bash
git add scripts/validate_kb.py
git commit -m "chore: add knowledge base validator"
```

---

### Task 2: Create root TOC (README.md)

**Files:**
- Create: `README.md`

**Step 1: Run README validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --scope readme`
Expected: FAIL with missing README

**Step 2: Write README.md**

```markdown
# Software Quality Metrics Knowledge Base
# 软件质量度量知识库

## Table of Contents
## 目录

### [Chapter 1: Introduction to Software Quality](ch-01-introduction-to-software-quality/index.md)
### [第1章：软件质量导论](ch-01-introduction-to-software-quality/index.md)
Original Title: Chapter 1: Introduction to Software Quality
原始标题：Chapter 1: Introduction to Software Quality
Original Lines: 9–2617
原文行号：9–2617

### [Chapter 2: Project Metrics: Measuring the Context](ch-02-project-metrics-measuring-the-context/index.md)
### [第2章：项目度量：语境与背景](ch-02-project-metrics-measuring-the-context/index.md)
Original Title: Chapter 1: Project Metrics: Measuring the Context
原始标题：Chapter 1: Project Metrics: Measuring the Context
Original Lines: 2618–3122
原文行号：2618–3122

### [Chapter 3: McCall's Quality Model](ch-03-mccalls-quality-model/index.md)
### [第3章：McCall 质量模型](ch-03-mccalls-quality-model/index.md)
Original Title: Chapter 1: McCall's Quality Model
原始标题：Chapter 1: McCall's Quality Model
Original Lines: 3123–3473
原文行号：3123–3473

### [Chapter 4: Boehm's Quality Model](ch-04-boehms-quality-model/index.md)
### [第4章：Boehm 质量模型](ch-04-boehms-quality-model/index.md)
Original Title: Chapter: Boehm's Quality Model: A Hierarchical Approach to Software Quality
原始标题：Chapter: Boehm's Quality Model: A Hierarchical Approach to Software Quality
Original Lines: 3474–4140
原文行号：3474–4140

### [Chapter 5: ISO/IEC 9126 and 25010](ch-05-iso-iec-9126-25010/index.md)
### [第5章：ISO/IEC 9126 与 25010](ch-05-iso-iec-9126-25010/index.md)
Original Title: Chapter 3: ISO/IEC 9126 and 25010: Evolving Standards for Software Quality Metrics and Analysis
原始标题：Chapter 3: ISO/IEC 9126 and 25010: Evolving Standards for Software Quality Metrics and Analysis
Original Lines: 4141–4455
原文行号：4141–4455

### [Chapter 6: Halstead Complexity Metrics](ch-06-halstead-complexity-metrics/index.md)
### [第6章：Halstead 复杂度度量](ch-06-halstead-complexity-metrics/index.md)
Original Title: Chapter: Halstead Complexity Metrics
原始标题：Chapter: Halstead Complexity Metrics
Original Lines: 4456–5412
原文行号：4456–5412

### [Chapter 7: Cyclomatic Complexity](ch-07-cyclomatic-complexity/index.md)
### [第7章：圈复杂度（Cyclomatic Complexity）](ch-07-cyclomatic-complexity/index.md)
Original Title: Chapter X: Cyclomatic Complexity
原始标题：Chapter X: Cyclomatic Complexity
Original Lines: 5413–5982
原文行号：5413–5982

### [Chapter 8: Agile and DevOps Quality Metrics](ch-08-agile-and-devops-quality-metrics/index.md)
### [第8章：敏捷与 DevOps 质量度量](ch-08-agile-and-devops-quality-metrics/index.md)
Original Title: Chapter: Agile and DevOps Quality Metrics
原始标题：Chapter: Agile and DevOps Quality Metrics
Original Lines: 5983–7491
原文行号：5983–7491

### [Chapter 9: The SPACE Framework](ch-09-space-framework-software-quality-metrics/index.md)
### [第9章：SPACE 框架](ch-09-space-framework-software-quality-metrics/index.md)
Original Title: Chapter X: The SPACE Framework for Software Quality Metrics and Analysis
原始标题：Chapter X: The SPACE Framework for Software Quality Metrics and Analysis
Original Lines: 7492–8679
原文行号：7492–8679

### [Chapter 10: AI and Machine Learning in Software Quality](ch-10-ai-ml-software-quality/index.md)
### [第10章：软件质量中的 AI/ML](ch-10-ai-ml-software-quality/index.md)
Original Title: Chapter 17: Al and Machine Learning in Software Quality
原始标题：Chapter 17: Al and Machine Learning in Software Quality
Original Lines: 8680–9078
原文行号：8680–9078

### [Chapter 11: Google’s Approach to Software Quality](ch-11-google-software-quality-approach/index.md)
### [第11章：Google 的软件质量实践](ch-11-google-software-quality-approach/index.md)
Original Title: Chapter 1: Google's Approach to Software Quality: Metrics, Practices, and Analysis
原始标题：Chapter 1: Google's Approach to Software Quality: Metrics, Practices, and Analysis
Original Lines: 9079–9749
原文行号：9079–9749

### [Chapter 12: Microsoft’s Quality Management System](ch-12-microsoft-quality-management-system/index.md)
### [第12章：Microsoft 质量管理体系](ch-12-microsoft-quality-management-system/index.md)
Original Title: Chapter X: Microsoft's Quality Management System
原始标题：Chapter X: Microsoft's Quality Management System
Original Lines: 9750–10439
原文行号：9750–10439
```

**Step 3: Run README validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --scope readme`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add README.md
git commit -m "docs: add knowledge base TOC"
```

---

### Task 3: Chapter 1 content (Introduction to Software Quality)

**Files:**
- Create: `ch-01-introduction-to-software-quality/index.md`
- Create: `ch-01-introduction-to-software-quality/kp-01-software-quality-scope-and-impact.md`
- Create: `ch-01-introduction-to-software-quality/kp-02-authoritative-definitions.md`
- Create: `ch-01-introduction-to-software-quality/kp-03-subjective-vs-objective-quality.md`
- Create: `ch-01-introduction-to-software-quality/kp-04-quality-attributes-iso25010.md`
- Create: `ch-01-introduction-to-software-quality/kp-05-quality-models-overview.md`
- Create: `ch-01-introduction-to-software-quality/kp-06-history-of-quality-metrics.md`
- Create: `ch-01-introduction-to-software-quality/kp-07-reasons-to-measure-quality.md`
- Create: `ch-01-introduction-to-software-quality/kp-08-metrics-categories-and-challenges.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-01-introduction-to-software-quality`
Expected: FAIL (missing chapter directory/files)

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (12–2617), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-01-introduction-to-software-quality`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-01-introduction-to-software-quality
git commit -m "docs: add chapter 1 knowledge base"
```

---

### Task 4: Chapter 2 content (Project Metrics)

**Files:**
- Create: `ch-02-project-metrics-measuring-the-context/index.md`
- Create: `ch-02-project-metrics-measuring-the-context/kp-01-project-metrics-purpose-and-context.md`
- Create: `ch-02-project-metrics-measuring-the-context/kp-02-gqm-and-context-specific-selection.md`
- Create: `ch-02-project-metrics-measuring-the-context/kp-03-project-metric-categories.md`
- Create: `ch-02-project-metrics-measuring-the-context/kp-04-effort-schedule-resource-metrics.md`
- Create: `ch-02-project-metrics-measuring-the-context/kp-05-defect-discovery-and-rework.md`
- Create: `ch-02-project-metrics-measuring-the-context/kp-06-scope-change-and-risk.md`
- Create: `ch-02-project-metrics-measuring-the-context/kp-07-implementation-lifecycle.md`
- Create: `ch-02-project-metrics-measuring-the-context/kp-08-trends-and-case-studies.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-02-project-metrics-measuring-the-context`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (2621–3122), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-02-project-metrics-measuring-the-context`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-02-project-metrics-measuring-the-context
git commit -m "docs: add chapter 2 knowledge base"
```

---

### Task 5: Chapter 3 content (McCall's Quality Model)

**Files:**
- Create: `ch-03-mccalls-quality-model/index.md`
- Create: `ch-03-mccalls-quality-model/kp-01-model-overview-and-motivation.md`
- Create: `ch-03-mccalls-quality-model/kp-02-historical-context-and-origins.md`
- Create: `ch-03-mccalls-quality-model/kp-03-quality-factors.md`
- Create: `ch-03-mccalls-quality-model/kp-04-quality-criteria.md`
- Create: `ch-03-mccalls-quality-model/kp-05-quality-metrics.md`
- Create: `ch-03-mccalls-quality-model/kp-06-hierarchical-structure-visualization.md`
- Create: `ch-03-mccalls-quality-model/kp-07-sdlc-application.md`
- Create: `ch-03-mccalls-quality-model/kp-08-strengths-limitations-comparisons.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-03-mccalls-quality-model`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (3125–3473), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-03-mccalls-quality-model`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-03-mccalls-quality-model
git commit -m "docs: add chapter 3 knowledge base"
```

---

### Task 6: Chapter 4 content (Boehm's Quality Model)

**Files:**
- Create: `ch-04-boehms-quality-model/index.md`
- Create: `ch-04-boehms-quality-model/kp-01-model-origin-and-purpose.md`
- Create: `ch-04-boehms-quality-model/kp-02-hierarchical-structure.md`
- Create: `ch-04-boehms-quality-model/kp-03-high-level-characteristics.md`
- Create: `ch-04-boehms-quality-model/kp-04-intermediate-level-factors.md`
- Create: `ch-04-boehms-quality-model/kp-05-low-level-constructs.md`
- Create: `ch-04-boehms-quality-model/kp-06-comparison-with-other-models.md`
- Create: `ch-04-boehms-quality-model/kp-07-application-steps.md`
- Create: `ch-04-boehms-quality-model/kp-08-practical-implications.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-04-boehms-quality-model`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (3478–4140), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-04-boehms-quality-model`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-04-boehms-quality-model
git commit -m "docs: add chapter 4 knowledge base"
```

---

### Task 7: Chapter 5 content (ISO/IEC 9126 & 25010)

**Files:**
- Create: `ch-05-iso-iec-9126-25010/index.md`
- Create: `ch-05-iso-iec-9126-25010/kp-01-standards-introduction-context.md`
- Create: `ch-05-iso-iec-9126-25010/kp-02-iso9126-structure.md`
- Create: `ch-05-iso-iec-9126-25010/kp-03-iso9126-strengths-limitations.md`
- Create: `ch-05-iso-iec-9126-25010/kp-04-evolution-to-sqare-25010.md`
- Create: `ch-05-iso-iec-9126-25010/kp-05-iso25010-product-quality-model.md`
- Create: `ch-05-iso-iec-9126-25010/kp-06-iso25010-quality-in-use-model.md`
- Create: `ch-05-iso-iec-9126-25010/kp-07-9126-vs-25010-comparison.md`
- Create: `ch-05-iso-iec-9126-25010/kp-08-practical-application-and-gqm.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-05-iso-iec-9126-25010`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (4145–4455), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-05-iso-iec-9126-25010`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-05-iso-iec-9126-25010
git commit -m "docs: add chapter 5 knowledge base"
```

---

### Task 8: Chapter 6 content (Halstead Metrics)

**Files:**
- Create: `ch-06-halstead-complexity-metrics/index.md`
- Create: `ch-06-halstead-complexity-metrics/kp-01-software-science-overview.md`
- Create: `ch-06-halstead-complexity-metrics/kp-02-operators-operands-concepts.md`
- Create: `ch-06-halstead-complexity-metrics/kp-03-basic-measures-n1-n2-n1-n2.md`
- Create: `ch-06-halstead-complexity-metrics/kp-04-derived-vocabulary-length.md`
- Create: `ch-06-halstead-complexity-metrics/kp-05-derived-volume-difficulty-effort.md`
- Create: `ch-06-halstead-complexity-metrics/kp-06-estimated-bugs-and-time.md`
- Create: `ch-06-halstead-complexity-metrics/kp-07-practical-applications.md`
- Create: `ch-06-halstead-complexity-metrics/kp-08-advantages-limitations-modern-use.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-06-halstead-complexity-metrics`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (4458–5412), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-06-halstead-complexity-metrics`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-06-halstead-complexity-metrics
git commit -m "docs: add chapter 6 knowledge base"
```

---

### Task 9: Chapter 7 content (Cyclomatic Complexity)

**Files:**
- Create: `ch-07-cyclomatic-complexity/index.md`
- Create: `ch-07-cyclomatic-complexity/kp-01-concept-and-purpose.md`
- Create: `ch-07-cyclomatic-complexity/kp-02-control-flow-graphs.md`
- Create: `ch-07-cyclomatic-complexity/kp-03-mccabe-formula.md`
- Create: `ch-07-cyclomatic-complexity/kp-04-decision-point-counting.md`
- Create: `ch-07-cyclomatic-complexity/kp-05-examples-and-interpretation.md`
- Create: `ch-07-cyclomatic-complexity/kp-06-risk-categorization.md`
- Create: `ch-07-cyclomatic-complexity/kp-07-testing-and-maintainability.md`
- Create: `ch-07-cyclomatic-complexity/kp-08-tools-automation-guidelines.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-07-cyclomatic-complexity`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (5415–5982), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-07-cyclomatic-complexity`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-07-cyclomatic-complexity
git commit -m "docs: add chapter 7 knowledge base"
```

---

### Task 10: Chapter 8 content (Agile & DevOps Quality Metrics)

**Files:**
- Create: `ch-08-agile-and-devops-quality-metrics/index.md`
- Create: `ch-08-agile-and-devops-quality-metrics/kp-01-evolution-to-agile-devops.md`
- Create: `ch-08-agile-and-devops-quality-metrics/kp-02-agile-quality-principles.md`
- Create: `ch-08-agile-and-devops-quality-metrics/kp-03-agile-throughput-metrics.md`
- Create: `ch-08-agile-and-devops-quality-metrics/kp-04-agile-flow-metrics.md`
- Create: `ch-08-agile-and-devops-quality-metrics/kp-05-defect-and-code-quality-metrics.md`
- Create: `ch-08-agile-and-devops-quality-metrics/kp-06-devops-quality-principles.md`
- Create: `ch-08-agile-and-devops-quality-metrics/kp-07-dora-metrics.md`
- Create: `ch-08-agile-and-devops-quality-metrics/kp-08-integrating-metrics-and-pitfalls.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-08-agile-and-devops-quality-metrics`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (5986–7491), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-08-agile-and-devops-quality-metrics`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-08-agile-and-devops-quality-metrics
git commit -m "docs: add chapter 8 knowledge base"
```

---

### Task 11: Chapter 9 content (SPACE Framework)

**Files:**
- Create: `ch-09-space-framework-software-quality-metrics/index.md`
- Create: `ch-09-space-framework-software-quality-metrics/kp-01-productivity-challenge-and-limitations.md`
- Create: `ch-09-space-framework-software-quality-metrics/kp-02-space-overview-and-principles.md`
- Create: `ch-09-space-framework-software-quality-metrics/kp-03-satisfaction-wellbeing.md`
- Create: `ch-09-space-framework-software-quality-metrics/kp-04-performance-dimension.md`
- Create: `ch-09-space-framework-software-quality-metrics/kp-05-activity-dimension.md`
- Create: `ch-09-space-framework-software-quality-metrics/kp-06-communication-collaboration.md`
- Create: `ch-09-space-framework-software-quality-metrics/kp-07-efficiency-flow.md`
- Create: `ch-09-space-framework-software-quality-metrics/kp-08-implementation-and-anti-gaming.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-09-space-framework-software-quality-metrics`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (7495–8679), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-09-space-framework-software-quality-metrics`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-09-space-framework-software-quality-metrics
git commit -m "docs: add chapter 9 knowledge base"
```

---

### Task 12: Chapter 10 content (AI/ML in Software Quality)

**Files:**
- Create: `ch-10-ai-ml-software-quality/index.md`
- Create: `ch-10-ai-ml-software-quality/kp-01-foundations-ai-ml.md`
- Create: `ch-10-ai-ml-software-quality/kp-02-ai-ml-vs-traditional-sqa.md`
- Create: `ch-10-ai-ml-software-quality/kp-03-predictive-defect-detection.md`
- Create: `ch-10-ai-ml-software-quality/kp-04-automated-test-generation.md`
- Create: `ch-10-ai-ml-software-quality/kp-05-intelligent-ui-regression.md`
- Create: `ch-10-ai-ml-software-quality/kp-06-nlp-bug-triage.md`
- Create: `ch-10-ai-ml-software-quality/kp-07-test-suite-optimization-continuous-testing.md`
- Create: `ch-10-ai-ml-software-quality/kp-08-benefits-challenges-hitl-future.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-10-ai-ml-software-quality`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (8683–9078), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-10-ai-ml-software-quality`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-10-ai-ml-software-quality
git commit -m "docs: add chapter 10 knowledge base"
```

---

### Task 13: Chapter 11 content (Google’s Approach)

**Files:**
- Create: `ch-11-google-software-quality-approach/index.md`
- Create: `ch-11-google-software-quality-approach/kp-01-quality-definition-and-pillars.md`
- Create: `ch-11-google-software-quality-approach/kp-02-culture-productivity-dx.md`
- Create: `ch-11-google-software-quality-approach/kp-03-testing-pyramid-and-strategy.md`
- Create: `ch-11-google-software-quality-approach/kp-04-feature-flags-and-shadow-testing.md`
- Create: `ch-11-google-software-quality-approach/kp-05-automated-testing-infrastructure.md`
- Create: `ch-11-google-software-quality-approach/kp-06-code-review-and-static-analysis.md`
- Create: `ch-11-google-software-quality-approach/kp-07-metrics-dora-and-user-feedback.md`
- Create: `ch-11-google-software-quality-approach/kp-08-data-driven-improvement-and-tools.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-11-google-software-quality-approach`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (9082–9749), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-11-google-software-quality-approach`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-11-google-software-quality-approach
git commit -m "docs: add chapter 11 knowledge base"
```

---

### Task 14: Chapter 12 content (Microsoft Quality Management)

**Files:**
- Create: `ch-12-microsoft-quality-management-system/index.md`
- Create: `ch-12-microsoft-quality-management-system/kp-01-quality-management-overview.md`
- Create: `ch-12-microsoft-quality-management-system/kp-02-sdl-origin-trustworthy-computing.md`
- Create: `ch-12-microsoft-quality-management-system/kp-03-sdl-phases-overview.md`
- Create: `ch-12-microsoft-quality-management-system/kp-04-sdl-practices-and-tools.md`
- Create: `ch-12-microsoft-quality-management-system/kp-05-sdl-impact-on-quality.md`
- Create: `ch-12-microsoft-quality-management-system/kp-06-qa-role-evolution.md`
- Create: `ch-12-microsoft-quality-management-system/kp-07-devops-ci-cd-and-azure-devops.md`
- Create: `ch-12-microsoft-quality-management-system/kp-08-metrics-challenges-future.md`

**Step 1: Run chapter validation (expected FAIL)**

Run: `python3 scripts/validate_kb.py --chapter ch-12-microsoft-quality-management-system`
Expected: FAIL

**Step 2: Write chapter index and KP files**

- `index.md` must include bilingual title, original title + line range (9753–10439), abstract, 8 key points (linked), and source sections list (translated).
- Each `kp-XX` file must include bilingual title, short bilingual abstract, mapped original sections, and line ranges.

**Step 3: Run chapter validation (expected PASS)**

Run: `python3 scripts/validate_kb.py --chapter ch-12-microsoft-quality-management-system`
Expected: PASS

**Step 4: Commit (if repo exists)**

```bash
git add ch-12-microsoft-quality-management-system
git commit -m "docs: add chapter 12 knowledge base"
```

---

## Execution Handoff

Plan complete and saved to `docs/plans/2026-02-07-knowledge-base-implementation-plan.md`. Two execution options:

1. Subagent-Driven (this session) — I dispatch a fresh subagent per task, review between tasks.
2. Parallel Session (separate) — Open a new session with executing-plans, run tasks with checkpoints.

Which approach?
