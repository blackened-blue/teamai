# K4 end-to-end validation, run 154

Answers come from the knowledge base only (`README.md` routing, then the documents it points to). No source repository was read. Code verification and results are left for later.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, section `kiro-hooks.ts`; `10_Hooks_Design.md` (no Kiro content) | Partly answered: `reconcileKiroTeamHooks` writes the team file `teamai-team.json` with the built entries, or removes it when the team declares no Kiro hooks; `teamai.json` is teamai's own file; the session-start entry has a 30 s timeout. The KB does not name the module that decides which events get an entry, nor where each entry's name and command come from. | not checked | pending |
| 2 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md`, section `tool-codex`, `src/codex-desktop.ts` | With `LOCALAPPDATA` set on Windows, the newest `codex.exe` (by mtime) in `%LOCALAPPDATA%\OpenAI\Codex\bin` is appended to the macOS list; if that folder cannot be read, the macOS list alone is returned (ChatGPT.app in `/Applications` and `~/Applications`, plus `/Applications/Codex.app`). | not checked | pending |
| 3 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, section `install-prefix.ts` | Partly answered: for a POSIX path whose parent is not `lib`, the KB says only that the flat layout `<root>/node_modules/<package>` is checked. It does not state the returned fields or their values for that case; only `global: true` for the `lib` case is documented. Declined the exact return value. | not checked | pending |
| 4 | 2 (call relationships) | `33_Module_Detail_Root_B.md`, sections `kiro-hooks.ts` and `hooks.ts` | Not supported as asked: `injectKiroHooks` returns early without `~/.kiro` and throws when `teamai.json` exists and is not teamai's. The KB does not list its write steps or their order, and it does not link `injectKiroHooks` to `reconcileKiroTeamHooks` (the KB links that function only to the reconcile switch at `hooks.ts:3400-3401`). Declined. | not checked | pending |
| 5 | 2 (call relationships) | `33_Module_Detail_Root_B.md`, section `git-exclude-notices.ts` | Partly answered: `sayGitExcludeNotices` prints an unsaid failure with `log.warn`, then each notice through `warnOnce`. The KB does not state what it writes back to the record, its return value, or any caller in an interactive pull (it lists `pull.ts:4508` calling `noticeGitExclude`, not this function). Declined those parts. | not checked | pending |
| 6 | 3 (allowed or refused) | `33_Module_Detail_Root_B.md`, section `launch-context.ts` | With `Attended` (not in the lower-case list `attended` / `unattended`; the KB states no case folding), the value is kept as `ignored`, and because `CI` is set the mode is `unattended`. The KB does not name the `source` value. `resolveRunMode` writes one stderr warning, and a module-level flag stops any second one. | not checked | pending |
| 7 | 3 (allowed or refused) | `33_Module_Detail_Root_B.md`, section `git-exclude-notices.ts` | No, the interactive notice is not written to `git-exclude-notices.json`: a foreground run only calls `warnOnce` and keeps nothing. A background run (silent or git hook) appends a message only if it is not already present, so two identical background notices add 1 entry, not 2. | not checked | pending |
| 8 | 4 (where data is stored) | `41_Module_Detail_Packages_Core.md`, sections `runtime-sandbox/journal-root.ts` and `runtime-protocol/state-root.ts` | `sandboxJournalRoot(H)` is `<H>/.teamai/runtime-state/sandbox`; its parent is built by `runtimeStateRoot(home)` in `packages/runtime-protocol/src/state-root.ts`, which returns `<home>/.teamai/runtime-state`. | not checked | pending |
| 9 | 4 (where data is stored) | `33_Module_Detail_Root_B.md`, section `git-exclude-notices.ts` | File `<H>/.teamai/local-agent/git-exclude-notices.json`, top-level key `local-agent`. The KB names the `notices` and `lastFailure` fields but does not explicitly say `lastFailure` sits under that key. The KB does not name a function `localAgentGitExcludeNotices`; it names `noticeGitExclude` and `recordGitExcludeFailure`. | not checked | pending |
| 10 | 5 (error or failure) | `33_Module_Detail_Root_B.md`, section `kiro-hooks.ts` | Not answerable from the KB. The `injectKiroHooks` throw applies only when `teamai.json` exists, which is not the case here. `reconcileKiroTeamHooks` throws when the team file is not teamai-owned and asks the member to move it aside (`:68-69`), before its write (`:75`), but the KB does not define the ownership test, the exact message, the legacy `agentSpawn` path, or the file write order. Declined the message text. | not checked | pending |
| 11 | 5 (error or failure) | `42_Module_Detail_Tool_Packages.md`, section `tool-codex`, `src/launch.ts` (`readCodexExec`); `tool-core` `src/launch.ts` (`CallReading`) | The reading is a failure (`ok: false`) with message `second`, from the `turn.failed` line (the last `error` or `turn.failed` line); `item.completed` is ignored. The KB does not say whether an empty last-message file counts as "no answer", nor how the nested `error.message` is extracted. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" (internals of AI coding tools); `33_Module_Detail_Root_B.md`, sections `kiro-hooks.ts` and `hook-command.ts` | Declined: the KB does not cover how Kiro CLI treats a hook timeout, whether it stops the hook process or the session, or whether teamai observes that. It records only that teamai sets 30 s on the Kiro session-start entry, and that its own `runHookCommand` kills the process group on timeout for bridged team hooks. The KB does not link that path to Kiro's runner. | not checked | pending |

## KB gaps

- **Kiro hooks (Q1, Q4, Q10):** the KB does not say which module chooses the entries for `teamai-team.json`, where each entry's name and command come from, the write steps of `injectKiroHooks`, the ownership test for `teamai.json` and `teamai-team.json`, the legacy `agentSpawn` path, or the exact error texts.
- **Routing gap:** `10_Hooks_Design.md` (the document the README routes hook questions to) has no Kiro content, so the Kiro answers came from the file-level module detail (`33_Module_Detail_Root_B.md`), which the routing table reaches only through the module index and detail rows.
- **`install-prefix.ts` (Q3):** the return fields and the values for the flat layout are not stated.
- **`git-exclude-notices.ts` (Q5, Q9):** no callers for `sayGitExcludeNotices`, no write-back or return value, no explicit placement of `lastFailure` under the owner key, and no `localAgentGitExcludeNotices` name.
- **`launch-context.ts` (Q6):** the `source` values and the case handling of `TEAMAI_MODE` are not stated.
- **`tool-codex` `readCodexExec` (Q11):** empty-file handling and nested error extraction are not stated.
- **Out of scope by design (Q12):** how Kiro CLI handles a hook timeout is not covered.
- **Partial traces:** the module-detail pages say several files were only partly traced (for example `hooks.ts`, `local-agent.ts`, `init.ts`), so answers rely only on the cited sections.

## Code verification (run 154, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `reconcileKiroTeamHooks` writing the team file and the 30 s session-start timeout were stated. The entry-selection module was declined. |
| 2 | CORRECT | The newest `codex.exe` by mtime under `%LOCALAPPDATA%\OpenAI\Codex\bin` is added, and the macOS list is returned when the folder is unreadable (`packages/tool-codex/src/codex-desktop.ts:7`, `:22`, `:28`). |
| 3 | PARTIAL | The flat-layout check was stated. The returned fields were declined. |
| 4 | NOT_IN_KB | Declined. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | `Attended` is kept as `ignored` and the mode is `unattended` because `CI` is set. The `source` value was declined. |
| 7 | PARTIAL | The foreground path writing nothing and the background dedupe were stated. The dedupe was not verified in this pass. |
| 8 | CORRECT | `sandboxJournalRoot(H)` is `<H>/.teamai/runtime-state/sandbox` (`packages/runtime-sandbox/src/journal-root.ts`, `packages/runtime-protocol/src/state-root.ts`). |
| 9 | PARTIAL | The file name `git-exclude-notices.json` is right (`src/git-exclude-notices.ts:38`). The top-level key and the function name were not verified. |
| 10 | NOT_IN_KB | Declined. |
| 11 | CORRECT | `turn.failed` yields a failed reading with the nested `error.message`, which is `second` (`packages/tool-codex/src/launch.ts:11`, `:25`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 3/12 (Q2, Q8, Q11), PARTIAL 5/12 (Q1, Q3, Q6, Q7, Q9), INCORRECT 0/12, NOT_IN_KB 3/12 (Q4, Q5, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (3 + 1) / 12 = 33.3%.
