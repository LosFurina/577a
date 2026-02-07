# KP original explanations design

## Context
The repository contains chapter key point (kp) summaries. Each kp file has an Abstract/摘要 and a mapping to original 577.txt line ranges, but lacks a readable explanation aligned to the original text. The task is to add original-text explanations for every kp.

## Goals
- Add a new explanation block to every kp file that maps back to 577.txt line ranges.
- Keep explanations accurate, traceable, and compact (3-6 bullets per kp).
- Preserve existing bilingual style and structure.

## Non-goals
- Rewriting the Abstract sections.
- Changing chapter indexes or source mapping metadata.
- Adding new content not grounded in 577.txt.

## Proposed format
Insert a new block immediately after the Abstract/摘要 section in each `kp-*.md`:

```
## Explanation
## 原文解读
- Line 12-20: <English explanation>; 行 12-20：<中文解释>
- Line 21-30: ...
```

Rules:
- 3-6 bullets per file.
- Each bullet includes a single line-range tag once, then English + Chinese in the same bullet.
- 1-2 sentences per language per bullet.
- Use existing "Mapped Original Sections" and "Original Line Ranges" as the primary guide.
- If a range is long, split into smaller contiguous sub-ranges aligned to paragraph boundaries.
- If multiple nonadjacent ranges exist, cover each range with at least one bullet; merge adjacent ranges only when topics are continuous.

## Workflow
1. For each kp file, identify its listed line ranges.
2. Extract the referenced lines from `577.txt` to confirm wording and boundaries.
3. Draft 3-6 bilingual bullets that explain what the original text says.
4. Insert the Explanation block after the Abstract/摘要 section.
5. Repeat chapter by chapter to reduce mistakes.

## Edge cases
- If a kp range spans multiple distinct topics, split it into two bullets to keep clarity.
- If ranges overlap, prefer the range listed in the kp file and note the overlap only if needed for coherence.
- If a kp file has unusually short ranges, keep bullets concise but still cover all key points.

## Verification
- Spot-check each kp against 577.txt line ranges.
- Ensure format and headings are consistent across all kp files.

## Open questions
- None.
