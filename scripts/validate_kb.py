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
    (
        "ch-05-iso-iec-9126-25010",
        "Chapter 3: ISO/IEC 9126 and 25010: Evolving Standards for Software Quality Metrics and Analysis",
    ),
    ("ch-06-halstead-complexity-metrics", "Chapter: Halstead Complexity Metrics"),
    ("ch-07-cyclomatic-complexity", "Chapter X: Cyclomatic Complexity"),
    ("ch-08-agile-and-devops-quality-metrics", "Chapter: Agile and DevOps Quality Metrics"),
    (
        "ch-09-space-framework-software-quality-metrics",
        "Chapter X: The SPACE Framework for Software Quality Metrics and Analysis",
    ),
    ("ch-10-ai-ml-software-quality", "Chapter 17: Al and Machine Learning in Software Quality"),
    (
        "ch-11-google-software-quality-approach",
        "Chapter 1: Google's Approach to Software Quality: Metrics, Practices, and Analysis",
    ),
    ("ch-12-microsoft-quality-management-system", "Chapter X: Microsoft's Quality Management System"),
]

ROOT = Path(".")
README = ROOT / "README.md"

HEADER_RE = re.compile(r"^# ")
KP_LINK_RE = re.compile(r"\]\((kp-[^\)]+\.md)\)")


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

    if not HEADER_RE.match(lines[0]) or not HEADER_RE.match(lines[1]):
        errors.append(f"Index missing bilingual title headers: {index}")

    req_markers = ["Original Title:", "原始标题：", "Original Lines:", "原文行号："]
    text = "\n".join(lines)
    for marker in req_markers:
        if marker not in text:
            errors.append(f"Index missing marker '{marker}': {index}")

    kp_links = KP_LINK_RE.findall(text)
    kp_links = list(dict.fromkeys(kp_links))
    if not (8 <= len(kp_links) <= 12):
        errors.append(f"Index should link 8–12 KPs, found {len(kp_links)}: {index}")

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
        kp_text = "\n".join(kp_lines)
        if "Mapped Original Sections:" not in kp_text:
            errors.append(f"KP missing 'Mapped Original Sections:' line: {kp_path}")
        if "原文对应小节：" not in kp_text:
            errors.append(f"KP missing '原文对应小节：' line: {kp_path}")
        if "Original Line Ranges:" not in kp_text:
            errors.append(f"KP missing 'Original Line Ranges:' line: {kp_path}")
        if "原文行号范围：" not in kp_text:
            errors.append(f"KP missing '原文行号范围：' line: {kp_path}")

        try:
            exp_idx = kp_lines.index("## Explanation")
            zh_idx = kp_lines.index("## 原文解读", exp_idx + 1)
        except ValueError:
            errors.append(f"KP missing Explanation headings: {kp_path}")
        else:
            bullet_lines = []
            for line in kp_lines[zh_idx + 1 :]:
                if line.startswith("## "):
                    break
                if line.startswith("Mapped Original Sections:"):
                    break
                if line.startswith("原文对应小节："):
                    break
                if line.startswith("Original Line Ranges:"):
                    break
                if line.startswith("原文行号范围："):
                    break
                if line.startswith("- "):
                    bullet_lines.append(line)
            if not (3 <= len(bullet_lines) <= 6):
                errors.append(
                    f"KP Explanation should have 3-6 bullets, found {len(bullet_lines)}: {kp_path}"
                )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scope", choices=["readme", "chapters", "all"], default="all")
    parser.add_argument("--chapter", help="Validate a single chapter slug")
    args = parser.parse_args()

    errors: list[str] = []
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
