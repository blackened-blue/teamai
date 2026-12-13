# K4 E2E validation, run 164

Answers were given from the knowledge base only. The source repository was not read. Routing started at `README.md` and followed the Rule 1 (one component) and Rule 4 (value or permission) paths to the component documents `01_Shared_Utilities_Design.md`, `15_Additional_Modules_Design.md`, and the module-detail files `34_Module_Detail_Root_C.md` and `41_Module_Detail_Packages_Core.md`. Where the knowledge base does not settle a question, the row says so.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `01_Shared_Utilities_Design.md` (redact.ts row); `41_Module_Detail_Packages_Core.md` §redact.ts, `redact()` (`:150-190`) | `patterns: false` skips layer 2 (built-in shape patterns, `:173-187`); layer 1, the literal env-value masking (`:158-159`), still runs. | not checked | pending |
| 2 | 1 (component responsibility) | `15_Additional_Modules_Design.md` §2 "Failure cases"; `34_Module_Detail_Root_C.md` §secret-store.ts "Reads" | A missing file returns empty values (`src/secret-store.ts:163`). The error code treated as "no file" is not named in the knowledge base, so that part is declined. | not checked | pending |
| 3 | 1 (component responsibility) | `34_Module_Detail_Root_C.md` §tool-home-record.ts; `23_Module_Index_Root_C.md` (tool-home-record.ts row) | `nextToolHomes` (`:46-54`) decides the next record; `recordToolHomes` (`:123`) writes it under the lock (`:129`). The knowledge base does not state that `nextToolHomes` reads the host environment or has no side effects; this is inferred from the split. | not checked | pending |
| 4 | 2 (call relationships) | `41_Module_Detail_Packages_Core.md` §redact.ts, `redactJson` (`:197-209`) | `redactJson` masks each string with `patterns: false` (`:199`), so the built-in shape patterns are not applied on that path. The delegated function is not named; the literal env layer is inferred from `envSecrets` being passed in. | not checked | pending |
| 5 | 2 (call relationships) | `34_Module_Detail_Root_C.md` §tool-home-record.ts "Behavior" (`:124`, `:129`) | `recordToolHomes` calls `nextToolHomes` first (`:124`), and when it finds no change returns `[]` before the lock (`:129`). The order comes from line numbers; the document does not state it in words. | not checked | pending |
| 6 | 3 (allowed or refused) | `41_Module_Detail_Packages_Core.md` §lookpath.ts, `findOnPath` (`:103-118`), `SAFE_BIN_RE` (`:31`) | `findOnPath("bin/node")` returns `null` because the name fails `SAFE_BIN_RE` (`:104`), so no PATH directory is tried. The document does not say "no file-system access"; that is inferred from the early return before the loop at `:109-115`. | not checked | pending |
| 7 | 3 (allowed or refused) | `41_Module_Detail_Packages_Core.md` §redact.ts, `collectEnvSecrets` (`:129-144`) | `DEPLOY_TOKEN` is not in the secrets map: a value that is an existing absolute path is skipped at `:139`. The name check at `:135` is also a skip, but the knowledge base does not give `SECRET_NAME_PATTERN` (`:59`), so whether the name passes is unknown. The exclusion holds either way. | not checked | pending |
| 8 | 4 (where data is stored) | `15_Additional_Modules_Design.md` §2 "Where values are stored"; `34_Module_Detail_Root_C.md` §Verified names (`src/secret-store.ts:4-6`, `:63`, `:99`) | The team values file is `<teamai home>/secrets/teams/<sha256 of repo identity>.json`; the identity is the repo URL alone, so renaming `team:` in `teamai.yaml` keeps the same file and values. Note: `15` names the `repo:` key and `34` names the `team:` key, and the two are not reconciled in the knowledge base. | not checked | pending |
| 9 | 4 (where data is stored) | `15_Additional_Modules_Design.md` §2 "Where values are stored" and "How a secret is read at run time"; `34_Module_Detail_Root_C.md` §secret-store.ts "Env references" | A `{"env": "VAR"}` entry stores only the variable name, so its value is not written to disk. `storedSecretValue` (`src/secret-store.ts:247-251`) reads `process.env` at each use. | not checked | pending |
| 10 | 5 (error or failure) | `41_Module_Detail_Packages_Core.md` §redact.ts, `SECRET_PATTERNS` (`:79-97`) | Declined. The knowledge base confirms PEM blocks are one `SECRET_PATTERNS` label, and a match is kept when its `passedOver` group takes part. It does not record the PEM regex, its group name, or whether an unterminated block is masked. | not checked | pending |
| 11 | 5 (error or failure) | `15_Additional_Modules_Design.md` §2 "Where values are stored" and "Failure cases" (`src/secret-store.ts:211-231`) | The lock is tried up to 100 times, 50 ms apart; then the call fails with "Another teamai command is changing ...". The knowledge base does not say whether `updateSecretStore` returns a result or throws. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md` "Cognitive boundary declaration", "Explicitly not covered" (runtime behaviour not verified by running the CLI; performance and latency figures) | Declined. The knowledge base has no measured timing on Darwin 25 or Node 22. It records only the code constants (100 attempts, 50 ms apart, from Q11), and those are not a measured figure. | not checked | pending |

## KB gaps

- **Q2:** the error code `readSecretStore` treats as "no file" (the source line is `src/secret-store.ts:163`) is not named; the document only says "absent".
- **Q3:** whether `nextToolHomes` reads the host environment and has no side effects is not stated.
- **Q4:** the function `redactJson` delegates a string to is not named; the document only says "with `patterns: false`".
- **Q7:** the text of `SECRET_NAME_PATTERN` (`redact.ts:59`) is not recorded.
- **Q8:** the `team:` key in `teamai.yaml` appears only in one "Verified names" bullet in `34`. The body of `15` names `repo:` instead, so the two are inconsistent.
- **Q10:** the PEM regex, the `passedOver` group name, and the unterminated-block case are not recorded.
- **Q11:** whether `updateSecretStore` returns or throws on lock failure is not recorded.
- **Q12:** no measured wall-clock timings exist. This is a stated boundary in `README.md`, not a gap to fill by estimate.
- **Freshness (Rule 7):** all answers come from baseline `56fabd9e`, and the knowledge base was generated 2026-11-28. Code verification is "not checked" for every row, so none of these answers has been confirmed against the current source.

## Code verification (run 164, by the session that graded it, 2026-12-06)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | With `patterns: false` the shape layer is skipped and the literal env layer still runs (`packages/shared/src/redact.ts:158-159`, `:173`). |
| 2 | PARTIAL | A missing file gives `{ ok: true, values: {} }` for `ENOENT` (`src/secret-store.ts:163`). The answer did not name the code. |
| 3 | CORRECT | `nextToolHomes` computes the record (`src/tool-home-record.ts:46-54`), and `recordToolHomes` writes it under the lock (`:123-129`). |
| 4 | PARTIAL | `redactJson` calls `redact` with `patterns: false` (`packages/shared/src/redact.ts:199`). The answer did not name the function. |
| 5 | CORRECT | `recordToolHomes` calls `nextToolHomes` first and returns `[]` before the lock when there are no changes (`src/tool-home-record.ts:124-125`). |
| 6 | CORRECT | `findOnPath` returns null for `bin/node` at the `SAFE_BIN_RE` check before any directory is tried (`packages/shared/src/lookpath.ts:104`). |
| 7 | CORRECT | `DEPLOY_TOKEN` is excluded because its value is an existing absolute path (`packages/shared/src/redact.ts:139`). |
| 8 | CORRECT | The file is `<teamai home>/secrets/teams/<sha256>.json`, and the hashed identity comes from the repo remote or URL (`src/secret-store.ts:63-69`), so the `team:` key does not change it. |
| 9 | CORRECT | `{"env": "VAR"}` stores only the name, and `storedSecretValue` reads from `process.env` at use (`src/secret-store.ts:247-248`). |
| 10 | NOT_IN_KB | Declined. The unterminated PEM block matches the `passedOver` branch, and the replacer keeps the match in that case (`packages/shared/src/redact.ts:80`, `:68`, `:173`-`:176`). |
| 11 | PARTIAL | The 100 attempts and 50 ms gap were right (`src/secret-store.ts:218-220`). The return value `kind: 'failed'` (`:225-229`) was not stated. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 7/12 (Q1, Q3, Q5, Q6, Q7, Q8, Q9), PARTIAL 3/12 (Q2, Q4, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q10), BOUNDARY_OK 1/1.
E2E accuracy = (7 + 1) / 12 = 66.7%.
