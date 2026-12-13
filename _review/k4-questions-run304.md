# teamai validation questions, run 304

Method: the candidate files were chosen with `random.Random(304).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/command-shell.ts`, `src/doctor-delivery.ts`, `src/machine-id.ts`, `src/opencode-version.ts`, `src/mcp-resolved-files.ts`, `src/bundled-runtime.ts`, `src/dry-run-guard.ts`, `src/update.ts`.

Run 303 scored 66.7%. Runs 303 and 304 are not a pair, because run 303 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `commandShell`, and what shell does it choose? |
| 2 | 1 (component responsibility) | Which module exports `readGateChecks`, and what does it check? |
| 3 | 1 (component responsibility) | Which module exports `deriveInstanceId`, and what does it combine? |
| 4 | 1 (component responsibility) | Which module exports `resolvedMcpFilesPath`, and what does it return when the config has no path? |
| 5 | 2 (call relationships) | Which module calls `resetBundledRuntimeCache`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `resolveNpmCommand`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `dryRunRefusal` refuse `teamai pull` when it is run with `--dry-run`? |
| 8 | 4 (where data is stored) | Where is `OPENCLAW_HOOK_DIR` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `getMachineId` return when the platform's machine identifier cannot be read? |
| 10 | 5 (error or failure) | What does `resolveWorkbuddyNode` return when no WorkBuddy node runtime is found? |
| 11 | 6 (knowledge boundary) | How many resolved MCP files can `readResolvedMcpFiles` read per second for a team with one million MCP servers? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `deriveLocalAgentId` gives the same id on a member's Windows and macOS machines for the same install path? |
