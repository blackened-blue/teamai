---
title: "Benchmark missed changed skills with Git-quoted paths"
author: gouyu-hou
date: 2026-12-08
tags: [typescript, troubleshooting, testing]
confidence: 0.85
source_mr: "https://github.com/Tencent/teamai-cli/pull/2353"
---

## Background
The review approved the switch to NUL-delimited output for both the tree listing and the diff. It asked for no extra test: the E2E case now checks that a change to `skills/fixer/résumé.md` is attributed to `fixer`, while the existing removal is still reported separately.

A benchmark record could omit a changed skill when only a supporting file inside that skill differed between two team revisions. Git quotes paths with non-ASCII characters by default, so `skills/fixer/résumé.md` appeared as a quoted string. That quoted path failed the directory-prefix check, so the comparison missed `fixer`.

## Solution
- Read paths with `git ls-tree -r -z --name-only` and split the output on NUL bytes instead of newlines.
- Parse the diff output the same way, so both sides of the revision comparison use raw paths.
- The baseline listing used by arms that omit paths uses the same parsing, so it stays consistent with the revision comparison.
- The real-CLI benchmark test changes a supporting file alongside a removed skill. The original assertion stays in place.

## Lessons
- Git quotes unusual paths by default. Use `-z` whenever a program parses paths from Git output.
- A test that uses only plain ASCII file names can pass while real Unicode names fail. Include a non-ASCII file name in such tests.
- Check every place that reads the same kind of Git output, not only the one that failed.

## Related Skills
- none
