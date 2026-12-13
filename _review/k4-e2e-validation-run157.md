# teamai E2E validation, run 157 (knowledge base only)

Source questions: `_review/k4-questions-run157.md`. Answers come from the knowledge base alone. No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `15_Additional_Modules_Design.md` §2 "Where values are stored"; `34_Module_Detail_Root_C.md` § secret-store.ts (line 282) | Team file is `<teamai home>/secrets/teams/<sha256 of repo identity>.json`, named by `getTeamSecretsPath` (secret-store.ts:63); identity is the remote URL if the remote is a URL, else the configured URL, else the local path, so alias `origin` falls back to the configured URL. | not checked | pending |
| 2 | 1 (component responsibility) | `23_Module_Index_Root_C.md` (teamai-only-files.ts row); `34_Module_Detail_Root_C.md` § teamai-only-files.ts; `15_Additional_Modules_Design.md` §5 | Partly answered: the decider is `src/teamai-only-files.ts` (`judgeTeamaiOnlyFiles`, :52); the git check is `gitTracks` (tracked / untracked / unknown). The verdict-combination rule for two writers is not in the KB. | not checked | pending |
| 3 | 1 (component responsibility) | `15_Additional_Modules_Design.md` §2 "Writes go under `<file>.lock`" and "How a secret is read"; `34_Module_Detail_Root_C.md` § secret-store.ts | Lock is `<file>.lock` beside each store file, taken by `updateSecretStore()` (secret-store.ts:211-231); `storedSecretValue()` (secret-store.ts:247-251) reads the env variable for an `env` entry. The KB does not say `updateSecretStore` is the only lock-taker. | not checked | pending |
| 4 | 2 (call relationships) | `18_CLI_Behaviour_Machine_and_Hooks.md` § `teamai env unset`; `34_Module_Detail_Root_C.md` § Verified names (line 754); `32_Module_Detail_Root_A.md` § env-commands.ts | `envUnset` (env-commands.ts:198) rewrites the same store at mode 0600; when the key is not stored it prints `<key> has no <value>. Nothing was changed.` (env-commands.ts:206) and exits 0. The KB names an `unchanged` case (:227) but not the change callback's return value or its link to `updateSecretStore`. | not checked | pending |
| 5 | 2 (call relationships) | Searched `07`, `14`, `15`, `18` (none cover it); module index `23`; module detail `34` § teamai-only-files.ts | Declined: `retireOpencodeV1Instructions` is not in the KB. The detail gives only the import caller `src/pull.ts:85` and no guard condition. | not checked | pending |
| 6 | 3 (allowed or refused) | `18_CLI_Behaviour_Machine_and_Hooks.md` § `teamai env set` (Refusals); `15_Additional_Modules_Design.md` §2 | Refused with exit 1 and nothing changed, text `Pass either --stdin or --from-env, not both.` (env-commands.ts:93). The KB gives the line, not the name of the enforcing function. | not checked | pending |
| 7 | 3 (allowed or refused) | `15_Additional_Modules_Design.md` §2 "Entry shape" and "Failure cases"; `34_Module_Detail_Root_C.md` § secret-store.ts (lines 283, 285-291) | An entry must be exactly one of `value` or `env` (secret-store.ts:27-50), and `readSecretStore` returns `ok: false` with a reason that names the path and the entry number (secret-store.ts:185-191). The exact reason text for entry 1 is not in the KB. | not checked | pending |
| 8 | 4 (where data is stored) | `15_Additional_Modules_Design.md` §2 "Where values are stored"; `18_CLI_Behaviour_Machine_and_Hooks.md` § `teamai env set`; `34_Module_Detail_Root_C.md` § secret-store.ts (Writes) | Path `<teamai home>/secrets/teams/<sha256 of repo identity>.json`, with mode `0o600` set by `writeSecretStore()` (secret-store.ts:196-198) and `writeJsonAtomic()` (utils/fs.ts:414-416). The effect of 0600 on Windows is marked open. | not checked | pending |
| 9 | 4 (where data is stored) | `18_CLI_Behaviour_Machine_and_Hooks.md` § `teamai env set` (Where values go); `15_Additional_Modules_Design.md` §2 "How a secret is read at run time" | `--global` writes `<teamai home>/secrets/machine.json` (secret-store.ts:145-147). The resolver (env-resolution.ts:333-339) checks the team entry first, then the machine entry, then the process environment, so the team value wins. | not checked | pending |
| 10 | 5 (error or failure) | `15_Additional_Modules_Design.md` §2 "Writes go under `<file>.lock`" and "Failure cases"; `18_CLI_Behaviour_Machine_and_Hooks.md` § `teamai env set` (Refusals) | `updateSecretStore` makes up to 100 attempts, 50 ms apart (secret-store.ts:211-231), then fails with "Another teamai command is changing ...". The KB says `env set` tells the member to run the command again, but the exact text `envSet` prints and the return value on lock failure are not in the KB. | not checked | pending |
| 11 | 5 (error or failure) | `15_Additional_Modules_Design.md` §2 "Failure cases"; `34_Module_Detail_Root_C.md` § secret-store.ts (Reads, line 283); `32_Module_Detail_Root_A.md` § env-commands.ts (line 869) | Invalid JSON gives `ok: false` with a reason (secret-store.ts:177-179) that names the path and not the content. The KB does not say whether the parser's own message is included. `env set` writes nothing, per the store-unusable refusal `<reason> Nothing was changed.` (env-commands.ts:157). | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` § Cognitive boundary (explicitly not covered: CI and team infrastructure; runtime not verified); `51_Deep_Branches_Round7.md` § 1 (wait budget mechanism) | Declined: the KB holds no CI run data, run ID or wait-budget figure. It describes the wait-budget mechanism at baseline `56fabd9e` only. | not checked | pending |

## KB gaps

- **Teamai-only file judgement (questions 2 and 5).** No component document covers `src/teamai-only-files.ts`. Module detail gives only the scope rule and that it combines the MCP and instruction judgements. Missing: how the four verdicts combine when two writers map to one file, `retireOpencodeV1Instructions`, and the guard condition at the `src/pull.ts` caller. Searched: `07`, `14`, `15`, `18`, module index `21`–`31`, module detail `32`–`43`.
- **Exact message and return values (questions 4, 10).** Missing: the return value of the `env unset` change callback, the value `updateSecretStore` returns on lock failure, and the exact text `envSet` prints after a lock failure.
- **Reason strings for bad store files (questions 7, 11).** Missing: the exact reason text for a dual-key entry or invalid JSON, whether the JSON parser message is included, and the entry-1 wording.
- **Enforcing function for the `--stdin` and `--from-env` conflict (question 6).** Only the line number (`env-commands.ts:93`) is given, not the function name.
- **Lock ownership (question 3).** The KB does not state that `updateSecretStore` is the only function that takes the store lock.
- **CI and wait-budget data (question 12).** Out of scope by design. Any answer needs the CI system or the current `main` run, not this KB.

## Code verification (run 157, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `getTeamSecretsPath` (`src/secret-store.ts:63`) hashes the identity with sha256 (`:69`), and the path is right. The alias fallback was not verified: `repoIdentity` takes a URL, and the caller that picks the URL was not read. |
| 2 | PARTIAL | The decider `judgeTeamaiOnlyFiles` was named. The verdict-combination rule was declined. |
| 3 | PARTIAL | The `<file>.lock` path and `updateSecretStore` taking it (`src/secret-store.ts:215`, `:219`, `:242`) are right. The claim that it is the only lock-taker was not checked. |
| 4 | PARTIAL | The unset message `<key> has no <value>. Nothing was changed.` matches `src/env-commands.ts:206`. The change callback's return value was not answered. |
| 5 | NOT_IN_KB | Declined. |
| 6 | PARTIAL | The refusal `src/env-commands.ts:93` is correct, but the answer's quote drops the final sentence `Nothing was changed.`. The enforcing function was not named. |
| 7 | PARTIAL | An entry must be exactly one of `value` or `env`, so a dual-key entry is refused. The entry-1 wording `has an invalid entry (entry 1)` (`src/secret-store.ts:185-191`) was not given exactly. |
| 8 | CORRECT | `<teamai home>/secrets/teams/<sha256>.json` (`src/secret-store.ts:63-69`) with mode `0o600` (`:197`). |
| 9 | CORRECT | `getMachineSecretsPath` gives `<teamai home>/secrets/machine.json` (`src/secret-store.ts:145-147`). The resolver checks the team entry, then the machine entry, then the environment (`src/env-resolution.ts:333-339`). |
| 10 | PARTIAL | The 100 attempts and the 50 ms gap (`src/secret-store.ts:215-220`) and the lock-failure reason (`:227`) are right. The text `envSet` prints after that was not verified. |
| 11 | PARTIAL | The invalid-JSON reason is `<path> is not valid JSON. <fix>` (`src/secret-store.ts:177-179`), so it names no content and no parser message. The answer had this right in substance. Whether `env set` writes nothing was not verified. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q8, Q9), PARTIAL 8/12 (Q1, Q2, Q3, Q4, Q6, Q7, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q5), BOUNDARY_OK 1/1. Total 12.

E2E accuracy = (2 + 1) / 12 = 25.0%.
