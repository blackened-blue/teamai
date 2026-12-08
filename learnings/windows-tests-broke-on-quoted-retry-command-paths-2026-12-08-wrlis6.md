---
title: "Windows tests broke on quoted retry-command paths"
author: gouyu-hou
date: 2026-12-08
tags: [typescript, testing, troubleshooting]
confidence: 0.85
source_mr: "https://github.com/Tencent/teamai-cli/pull/2352"
---

## Background
The review approved the retry-hint assertions for directory, single-repository, and multi-repository imports. It called the change a test-only fix for the Windows quoting mismatch seen in #2350. It left one non-blocking note: the assertions that call `shellQuoteValue()` check caller wiring only, so the quoting helper still needs its own direct coverage.

Three import tests failed on native Windows when deep enrichment was incomplete. The CLI quotes the output directory in its suggested retry command because a Windows path contains backslashes. The tests expected a bare path, so the result also depended on whether the temporary directory contained spaces.

## Solution
- Give each import test a destination with a space in its name, so quoting is required on every platform.
- Keep the full retry-command assertions, which check the project and the destination.
- Add a separate case that passes a simple directory to the warning formatter, so the unquoted form stays covered.
- No CLI behavior changed.

## Lessons
- A test that depends on the temp directory's path shape can pass on Linux and fail on Windows. Make the input explicit.
- When the output quoting depends on the input, test both a plain value and a value that needs quoting.
- Keep the helper's own unit coverage separate from tests that only check that a caller uses it.

## Related Skills
- none
