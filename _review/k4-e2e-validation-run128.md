# teamai E2E validation, run 128

Scope: answers from the knowledge base only (no source repository read). Questions: `_review/k4-questions-run128.md`. Baseline commit of the knowledge base: `56fabd9e`.

Result key: **answered** = the KB states the answer; **partial** = the KB states part of it; **declined** = the KB does not cover it.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md, "src/utils/fs.ts" (lines 1008-1016); 01_Shared_Utilities_Design.md, "Domain-free helpers" table | [answered] `isIgnored(name)` (fs.ts:37-39) is true for names in `IGNORED_NAMES` (`__pycache__`, `.pyc`, `.DS_Store`, `node_modules`, `.git`), for names ending in `.pyc`, for "staging names" (not defined in the KB), and for sync names matched by `SYNC_NAME` (fs.ts:23), which cover the `<tag>.teamai-sync` and `<tag>.teamai-prev` folders a pre-push sync leaves behind | not checked | pending |
| 2 | 1 (component responsibility) | 40_Module_Detail_Scorers_Resources_Utils.md, "src/utils/path-safety.ts" (resolveReal, lines 67-75) | [declined] The KB says only that `resolveReal` "resolves the parent of a missing path". It does not record the result for a dangling link or whether the link is followed | not checked | pending |
| 3 | 1 (component responsibility) | 41_Module_Detail_Packages_Core.md, "json.ts" (lenientList, lines 59-61) | [answered, derived from the recorded rule, not run] Output `["a", "b"]`. Each element is `.nullable().catch(null)`, so `3` becomes null; `lenientList` drops nulls (json.ts:60), which removes it and the `null` | not checked | pending |
| 4 | 2 (call relationships) | 15_Additional_Modules_Design.md, "writeJsonKeepingComments" (line 186); 66_Deep_Branches_Round22.md, section 2, hops 5-6 and "Not verified" (lines 78-86) | [answered] For a file that is not plain JSON, `editJsonText` computes the new text key by key and `writeFileAtomic` performs the write. For an absent, blank or plain-JSON file the callback is `writePlain` in doc 15 (called `writeJson` in doc 66, which reaches `writeFile` and `fse.writeFile`); the two docs name it differently | not checked | pending |
| 5 | 2 (call relationships) | 40_Module_Detail_Scorers_Resources_Utils.md, "src/utils/branch-worktree.ts" (`refusedFetch`, lines 190-202) | [partial] The KB never names `refusedWriteIn`. The closest entry, `refusedFetch`, names a filesystem refusal when git's message is not in English, then probes the git directory, the shared directory, `objects` and `refs` for a refused write (lines 195-201). The caller of `refusedWriteIn` and the exact condition are not confirmed | not checked | pending |
| 6 | 3 (allowed or refused) | 33_Module_Detail_Root_B.md, "pi-hooks.ts" (injectPiHooks, line 750); 66_Deep_Branches_Round22.md, section 1 (hasPiHooks, line 55) | [declined] The KB records that `injectPiHooks` warns and skips a file that is `foreign` (pi-hooks.ts:272-275), but it does not name the function that decides "foreign" or what happens for an unreadable (mode 000) file | not checked | pending |
| 7 | 3 (allowed or refused) | 40_Module_Detail_Scorers_Resources_Utils.md, "src/utils/fs.ts" (IGNORED_NAMES, isIgnored, DRAFT_SUFFIX); 41_Module_Detail_Packages_Core.md, "regular-file.ts" (copyRegularTree, copyEntry) | [declined] The KB has no `copyDir`. It records that `.git` and `.pyc` are in `IGNORED_NAMES`, and that `.draft.md` files (DRAFT_SUFFIX, fs.ts:45) are not delivered by pull. It does not say whether a copy applies these checks, or whether `copyRegularTree`'s filter does | not checked | pending |
| 8 | 4 (where data is stored) | 15_Additional_Modules_Design.md, "writeJsonAtomic" (line 111); 41_Module_Detail_Packages_Core.md, "regular-file.ts" (stagingFolder, lines 426-435); 45_Deep_Branches_Config_Stores_Ledger.md, "writeJsonAtomic" (line 248) | [declined] The KB records the location of `writeFileAtomic` (fs.ts:272-283) but not its temp file location or name. Related but different: `writeJsonAtomic` writes a random-named temp file (fs.ts:410), and `stagingFolder` is `.<name>.<8 hex>.staging` beside the target | not checked | pending |
| 9 | 4 (where data is stored) | 40_Module_Detail_Scorers_Resources_Utils.md, "src/utils/fs.ts" (lines 1011-1012); "src/utils/pre-push-sync.ts" (lines 1267-1271) | [partial] The names are `<tag>.teamai-sync` (staged) and `<tag>.teamai-prev` (previous), where the tag holds the process id and 6 random bytes (fs.ts:31). The KB does not say what `dir` is, so the parent folder relative to the skill folder is not recorded | not checked | pending |
| 10 | 5 (error or failure) | 40_Module_Detail_Scorers_Resources_Utils.md, "src/scorers/attempts-upgrade.ts" (lines 49-61); 66_Deep_Branches_Round22.md, section 1 (line 42); 32_Module_Detail_Root_A.md (line 158) | [declined] The "returns undefined" rule in doc 40 is for a local `readJson` in attempts-upgrade.ts, not fs.ts. For fs.ts, doc 66 records only that `readJson` returns null when content is null (fs.ts:303-306). `readJsonObject` has no definition in the KB, and the KB records no result or logging for `[1, 2]` | not checked | pending |
| 11 | 5 (error or failure) | 06_Codebase_Knowledge_Design.md (line 109, symbolic-link refusal for source-manifest, codebase-extract.ts:829); 41_Module_Detail_Packages_Core.md, "regular-file.ts" (lines 169-171) | [declined] The KB has no record of `writeFileAtomic` behaviour for a symbolic-link loop. The recorded symlink refusals belong to other functions (the source-manifest write; the regular-file write helpers, which turn ELOOP into NotRegularFileError). Error text and temp-file creation are not recorded | not checked | pending |
| 12 | 6 (knowledge boundary) | 41_Module_Detail_Packages_Core.md, "yaml.ts" (lines 158-163); 43_Module_Detail_Scripts_Plugin_Website.md, "teamai/yaml-parse" (line 966) | [partial] teamai's code: `parseYaml` uses `resolveKnownTags: false` (yaml.ts:17), throws the first document error (yaml.ts:23), and sends other warnings to `process.emitWarning` (yaml.ts:19-21). Whether a duplicate key is a thrown error or a warning is decided by the `yaml` library, which the KB does not record; the KB cannot say whether this input throws, warns or returns | not checked | pending |

## KB gaps

- **`refusedWriteIn`** (Q5) is not named anywhere in the KB. The caller and its trigger condition are not recorded.
- **`copyDir`** (Q7) is not in the KB. Neither is whether the copy in `fs.ts` or `copyRegularTree` applies `isIgnored` or `isDraft`.
- **`writeFileAtomic` internals** (Q8, Q11): temp file location, temp file name pattern, and symbolic-link handling are not recorded. Only its line range (fs.ts:272-283) appears.
- **`readJsonObject`** (Q10) has no definition in the KB. The fs.ts `readJson` result for a non-object JSON value is not recorded, and neither is any logging.
- **Name collision** (Q10): two `readJson` functions appear in the KB, one local to attempts-upgrade.ts and one in fs.ts. The KB does not flag this.
- **`resolveReal` on a dangling link** (Q2) is not recorded. Only "resolves the parent of a missing path" appears.
- **The function that decides "foreign"** in `injectPiHooks` (Q6), and how an unreadable file is classified, are not recorded.
- **Pre-push sync internals** (Q9): the `dir` argument of `syncFolders`, its callers, and the location of the staged and previous folders relative to the skill folder are not recorded. `src/utils/pre-push-sync.ts` has only a one-line caller entry.
- **"Staging names"** in `isIgnored` (Q1) are not defined. The KB gives the regular-file staging form `.<name>.<8 hex>.staging` but does not say whether `isIgnored` uses it.
- **Duplicate-key behaviour of the `yaml` library** (Q12) is outside the KB. The KB records only teamai's wrapper behaviour.
- **Naming inconsistency** (Q4): doc 15 calls the plain-JSON branch `writePlain`; doc 66 calls it `writeJson`. The KB does not reconcile them.

## Code verification (run 128, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `isIgnored` checks `IGNORED_NAMES`, `.pyc`, staging names and `SYNC_NAME`, which covers the `.teamai-sync` and `.teamai-prev` folders (`src/utils/fs.ts:23-39`). |
| 2 | NOT_IN_KB | Declined. `resolveReal` is at `src/utils/path-safety.ts:66`, which the KB records only as "resolves the parent of a missing path". |
| 3 | CORRECT | `lenientList` maps each element to `.nullable().catch(null)` and drops nulls (`packages/shared/src/json.ts:59-61`), so `["a", 3, null, "b"]` gives `["a", "b"]`. |
| 4 | PARTIAL | The plain-JSON branch name conflict between the two docs was flagged. The callback was not verified in code. |
| 5 | NOT_IN_KB | Declined. `refusedWriteIn` exists in `src/utils/branch-worktree.ts`, which the KB does not name. |
| 6 | NOT_IN_KB | Declined. |
| 7 | NOT_IN_KB | Declined. `copyDir` exists in `src/utils/fs.ts`, which the KB does not name. |
| 8 | NOT_IN_KB | Declined. |
| 9 | PARTIAL | The `.teamai-sync` and `.teamai-prev` names and the tag are right (`src/utils/fs.ts:31`, `syncFolders`). The parent folder was declined; the code places them beside the skill folder (`path.dirname(dir)`). |
| 10 | NOT_IN_KB | Declined. `readJsonObject` exists at `src/utils/fs.ts:331`, which the KB does not name. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | The answer gave the teamai wrapper behaviour (`packages/shared/src/yaml.ts:14-24`: throws the first error, forwards other warnings) and declined the library part. |

Score: CORRECT 2/12 (Q1, Q3), PARTIAL 2/12 (Q4, Q9), INCORRECT 0/12, NOT_IN_KB 7/12 (Q2, Q5, Q6, Q7, Q8, Q10, Q11), BOUNDARY_OK 1/1 (Q12).
E2E accuracy = (2 + 1) / 12 = 25.0%.
