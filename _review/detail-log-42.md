# Detail log 42: tool-* packages

- Output: `knowledge/42_Module_Detail_Tool_Packages.md`
- Commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f`
- Package count: 21 (tool-agy, tool-claude, tool-codebuddy, tool-codex, tool-copilot, tool-core, tool-cursor, tool-definitions, tool-dsh, tool-hermes, tool-joycode, tool-kiro, tool-launch, tool-muse, tool-openclaw, tool-opencode, tool-pi, tool-qoder, tool-testing, tool-trae, tool-zcode)
- File count: 142 non-test `.ts` files under `src/` (matches the file lists in 29 and 30). A coverage check found each file named in its package section.
- Citation count: 327 `file.ts:line` citations.
- not verified count: 15 `[not verified]` tags (callers and consumers not traced).
- Files skipped: none. Test files, `*.type-test.ts` and `__tests__/` were out of scope.

## Method and limits

- Each cited line was checked against the source at the commit. Small files were read whole with the Read tool. Larger files were checked with Read on ranges, or with `grep -n` and `sed -n` on the cited lines. Citations were not each checked by a separate Read call. The line range of every citation was checked by script.
- Large files (`tool-core/src/formats/codex.ts`, `tool-core/src/formats/claude-code.ts`, `tool-codebuddy/src/ide-history.ts`, `tool-launch/src/run-step-launch.ts`, the session adapters) are covered by their exports and states, not line by line.
- Callers were found by grep of the export name in `src` and `packages`, excluding test files. Callers that were not found are `[not verified]`.
- Read-only: no repository file was changed, no git command was run, and no tool or `~/.teamai` path was written. One stray file was created by a shell redirect at `/Users/blackened-blue/tmp_nope` and was removed right after.
