---
title: "mcp list reported same-name replacements as installed"
author: ydflow
date: 2026-12-08
tags: [typescript, troubleshooting, config]
confidence: 0.85
source_mr: "https://github.com/Tencent/teamai-cli/pull/2346"
---

## Background
The review asked how `mcp list` matches recorded entries against the tool's current config. The author's answer: a matching name alone was enough to report a team server as installed. The review approved the follow-up, which adds Muse regression coverage. The reviewer confirmed that the entry is still listed when only the value hash matches, stops being listed once its arguments change, and leaves the settings and manifest untouched.

After a member replaced a team MCP server with a personal server under the same name, the old installation record remained. `teamai mcp list` still reported the team server as installed, because the active config still had that name.

## Solution
- `mcp list` compares the active entry with the content fingerprint saved in the installation record, not only the name.
- Records made for Muse use the Muse fingerprint, so a missing inferred `type` or reordered object keys does not break the match.
- Each target config is still read once.
- The Codex E2E test checks that the original entry is listed, and that a same-name personal replacement is no longer reported as installed. It also checks that listing does not change the TOML or the manifest.
- A Muse E2E case covers the same behavior.

## Lessons
- A name match is not proof that the installed entry is still the one teamai wrote. Compare content.
- A fingerprint from one tool's format can differ from the raw config after the tool rewrites it. Store the fingerprint form that survives that rewrite.
- A read-only command should prove it changed nothing. Check the config and manifest bytes before and after.

## Related Skills
- none
