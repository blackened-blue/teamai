---
title: "Skill driver asked for inputs that had defaults"
author: ydflow
date: 2026-12-08
tags: [typescript, config, testing]
confidence: 0.85
source_mr: "https://github.com/Tencent/teamai-cli/pull/2349"
---

## Background
The review first asked the author to find the first failing CI job and confirm whether it was related to the change. The author traced it to `import-from-mr-describe.test.ts`: the change removed existing input proposals (`dir`, `team_session`, `author`) from describe replies. The follow-up kept those proposals. The reviewer then approved, and noted that the regression check for an explicit `--inputs` override works.

The skill driver treated every declared workflow input as required. When a workflow supplied every value in `defaults.inputs`, `--describe` still printed an `--inputs` placeholder, and preflight refused a start without the flag. An unattended agent could stop before the engine applied the defaults.

## Solution
- Describe keeps every input schema and reports which inputs have defaults.
- The skill driver uses only the inputs without defaults for its question, start command, and preflight checks.
- An explicit value in `--inputs` still overrides a default.
- Regression tests cover a `false` default, which must not be mistaken for a missing value, and a workflow that mixes required and defaulted inputs.

## Lessons
- A default of `false` is a real value. Check for "has a default" rather than truthiness.
- Filtering a list to decide what the user must supply can silently remove other proposals. Test the full proposal list, not only the new case.
- When a CI run is red, find the first failing job before asking for a rerun.

## Related Skills
- none
