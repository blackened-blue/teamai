# K4 end-to-end validation, run 362 (2026-12-12)

**Result: 66.7% strict (8 of 12: CORRECT 8). Sensitivity: 75.0% if Q10 or Q12 counts as a pass; 83.3% if both do.**

## Set

- Sample: `random.Random(362)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `tool-home.ts`, `plugin-lifecycle.ts`, `pid-monitor.ts`, `review-cmd.ts`, `import-repo-list.ts`, `env-advisories.ts`, `outcomes.ts`, `secret-store.ts`. The seed reproduces the list in the writer prompt, in order.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 361 template with only the rule-1 file list changed (`diff`: line 4 only). The writer ran on its first attempt (exit 0, no retry notes). The first attempt of this round hung and was restarted; see the run 361 record, section "Run 362 restart".
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/` (95 `.md` files), limited to Read, Grep and Glob. The copy equals the KB after the run 361 fixes (`diff -rq`: no differences before this round's edits).
- Pipeline: started 13:02:44, done 13:04:55 (+07); `writer.exit` 0, `answers.exit` 0, `split ok 12 12`; `writer.err` and `answers.err` are empty.
- Grading: against the code, with the cited KB lines checked. The writer key was compared, not used as the reference.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `reconcilePlugins` (`plugin-lifecycle.ts:126`) | CORRECT | Installs and runs a plugin that is not ready, skipped inside the failure cooldown (`:138-143`). Updates a ready plugin whose version or command fingerprint changed (`:153-170`). Phase B uninstalls plugins no longer desired (`:207`). Effects go through `ReconcileDeps` (`:128`). |
| 2 | `parseProcessTable` (`pid-monitor.ts:40`) | CORRECT | A Map keyed by pid, with `{ ppid, comm }` values. The name is the last column and may hold spaces; non-matching lines are skipped (`:43-48`). Exported so a POSIX job can test the Windows parse (`:34-39`). |
| 3 | `importFromRepoList` (`import-repo-list.ts:61`) | CORRECT | Imports the list through one run, `concurrency` defaulting to 3 (`:62`). The exact error text for a bad value is at `:64-65`. Org entries are skipped with a warning (`:73-75`). `import.ts:206` sets exit 1 when a preview has failures. |
| 4 | `envAdvisories` (`env-advisories.ts:41`) | CORRECT | Returns `[]` when the team env does not resolve (`:46`) or the declarations fail (`:50`). With no declarations, only the ignored-export advisories (`:54`). `pull.ts:5042` and `doctor.ts:1277` print it; `reportMissingSecrets` runs it for `mcpList` (`mcp-cmd.ts:68`) and `envList` (`env-commands.ts:68`). |
| 5 | callers of `updateSecretStore` | CORRECT | `env-commands.ts:173` and `:221`. The definition is `secret-store.ts:211`. No other production caller. |
| 6 | callers of `resolveMonitorPid` | CORRECT | Only `dashboard-collector.ts:1138`. |
| 7 | `toolHomeOf` returns `undefined` (`tool-home.ts:330`) | NOT_IN_KB | The KB never says when `toolHomeOf` returns `undefined`. The code does: it returns `undefined` when `toolOf(name)` does, a custom tool id (`:330-333`). The second part is right: an instance with its own home returns that home (`:336`). Fixed in `34_`. |
| 8 | `FAILURE_COOLDOWN_MS` (`plugin-lifecycle.ts:79`) | CORRECT | `10 * 60 * 1000`, ten minutes. The check at `:140` skips a retry inside it. |
| 9 | `parseToolHomes` on a missing file (`tool-home.ts:552`) | CORRECT | ENOENT returns `{ kind: 'missing' }` (`:558`). Read, JSON and schema errors return `invalid` (`:560`, `:568`, `:573`). |
| 10 | `readSecretStore` on invalid JSON (`secret-store.ts:155`) | PARTIAL | `ok: false` is right (`:177-179`). The reason text is missing: it names the path and says the file is not valid JSON, then tells the member how to fix it. The KB gave only "Invalid JSON returns `ok: false`". Fixed in `34_`. |
| 11 | `readProcessTable` first call on a loaded Windows host | INCORRECT | Type 6. The answer says the notes do not show the call inside the session-start budget. The code caps the Windows query at 3000 ms (`pid-monitor.ts:124`), and its comment leaves 1.5 s of the 4.5 s budget for the rest of the handler (`:106-112`). So the first call returns or gives up within 3 s, inside the budget. The duration under load is not measured; the code records only an idle 1.27 s (`:107`). The writer key said the code does not settle it; the code settles the cap. Fixed in `33_`. |
| 12 | `queryPsProcessTable` output size vs `maxBuffer` | NOT_IN_KB | Type 6. The KB gives the 2000 ms timeout but not the `maxBuffer`. The code sets 16 MiB (`pid-monitor.ts:91`), which settles the limit. The code does not settle the output size on a large process table. Fixed in `33_`. |

Totals: CORRECT 8 (Q1 to Q6, Q8, Q9); PARTIAL 1 (Q10); INCORRECT 1 (Q11); NOT_IN_KB 2 (Q7, Q12); BOUNDARY_OK 0. Strict pass is 8 of 12, 66.7%.

## Judgement calls

- Q10 is PARTIAL, not NOT_IN_KB: the KB gives the `ok: false` return, and only the reason text is missing. Counted as a pass: 75.0%.
- Q11 is INCORRECT, not BOUNDARY_OK: the code caps the first call at 3 s, inside the 4.5 s budget, so "the notes do not show it" is false. Counted as a boundary pass: 75.0%.
- Q12 is NOT_IN_KB, not BOUNDARY_OK: the output size is not settled, but the code settles the 16 MiB limit, which the answer did not have. Counted as a boundary pass: 75.0%; with Q10 also passing, 83.3%.

## KB fixes (this round)

- `34_Module_Detail_Root_C.md` (tool-home.ts section): a `toolHomeOf` bullet (the undefined rule and the two return shapes). The `readSecretStore` read bullet: invalid JSON returns `ok: false` with a path-naming reason.
- `33_Module_Detail_Root_B.md`: the `ps` bullet (the 16 MiB `maxBuffer`, and that the output size is not measured). The Windows bullet (the 3 s cap, that the first call returns or gives up within 3 s inside the 4.5 s budget, and the 1.27 s idle measurement).
- `23_Module_Index_Root_C.md` (secret-store row): 3 names (`StoredEntryKind`, `SecretStoreRead`, `SecretStoreUpdate`).

These fixes were applied before run 363 started, so run 363 measures them.

## Name check

- Eight sample files: 83 exports, 3 unnamed before this round (all in `secret-store.ts`), 0 after.
- Global unnamed count: 494 before, 491 after (`/tmp/k4_unnamed.txt`).

## Validation

- `validate_kb.py`: all links valid (904 files). Bidirectional 81/81. Overall 60/100 (not a gate).

## Stop rule

- Run 362 (66.7%) is below 80%. Runs 361 (91.7%) and 362 are not a pair. The next pair candidates are runs 363 and 364; both must reach 80%.
