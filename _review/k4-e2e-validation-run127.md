# K4 E2E validation, run 127

Source: knowledge base only (`README.md` routing, then the component and module-detail documents it points to). No source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `06_Codebase_Knowledge_Design.md` (Core flow step 2); `53_Deep_Branches_Round9.md` §2; `40_Module_Detail_Scorers_Resources_Utils.md` (`src/utils/teamwiki-root.ts`) | With `--output`, wikiRoot is `<output>/teamwiki` (`:31`) and no team is attached; the fixed-commit writability check at `:42-43` is skipped for that target, and the KB names no separate function that skips it. | not checked | pending |
| 2 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md` (`packages/shared/src/redact.ts`, `collectEnvSecrets` `:129-144`); location also in `01_Shared_Utilities_Design.md` | A name matching `SECRET_NAME_PATTERN` is still left out when its value is shorter than 8 characters (`:133`) or is an existing absolute path, such as `SSH_KEY_PATH` (`:139`). | not checked | pending |
| 3 | 1 (component responsibility) | `41_Module_Detail_Packages_Core.md` (`legacyUserHome`, `:86-107`); `38_Module_Detail_Providers_Dashboard_Maintenance.md` (gitcode netrc and tgit `oauth-token.ts`) | Returns the `os.homedir()` path when it differs from the teamai user home (`:104-106`); returns null when they agree or when either lookup throws (`:92`, `:101`). Callers: `src/providers/gitcode/gitcode-api.ts` (`:108`) and `src/providers/tgit/oauth-token.ts` (`:27-29`). | not checked | pending |
| 4 | 2 (call relationships) | `41_Module_Detail_Packages_Core.md` (`redact` `:150-190`, `redactJson` `:197-209`); `35_Module_Detail_Workflow_Core.md` (`:1583`) | `redactJson` masks each string with `patterns: false` (`:199`), so the built-in secret-shape patterns are not reached and only literal secret values are masked; object keys are masked too (`:205`). | not checked | pending |
| 5 | 2 (call relationships) | `53_Deep_Branches_Round9.md` §2 (lock holder, lock file); `40_Module_Detail_Scorers_Resources_Utils.md` (`teamwiki-root.ts`, `import-lock.ts`); `06_Codebase_Knowledge_Design.md` | whileTeamwikiLocked → lockTeamwiki (`teamwiki-root.ts:56-62`) → assertTeamwikiWritable (`:60`) → assertAttachedTeamRepo (`:45`) → holder set to `target.team.localConfig.repo.localPath` (`:62`) → acquireImportLock (`:57`) → lockPathFor hashes it (`import-lock.ts:50-53`). The hashed path is the team repo's local path (the repo root), not the teamwiki directory. | not checked | pending |
| 6 | 3 (allowed or refused) | `40_Module_Detail_Scorers_Resources_Utils.md` (`src/utils/path-safety.ts`, `assertSafeResourceName` `:104-133`); `01_Shared_Utilities_Design.md` (helper table) | Not refused in the KB's reading: the name is decoded once (`:114`) to `skillA`, which has no null byte, path separator or absolute path; the KB records no exact error text for this function, so no message can be quoted. | not checked | pending |
| 7 | 3 (allowed or refused) | `40_Module_Detail_Scorers_Resources_Utils.md` (`assertWithinRoot` `:42-49`, doc `:29-35`); `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (guards, `path-safety.ts:42-47`) | A symlink under root whose target is outside root is not refused, because the check compares lexically and does not follow symlinks; `/work/teamai-other/file` under root `/work/teamai` is refused, with the default message `path traversal detected: "<candidate>" is outside "<root>"`. | not checked | pending |
| 8 | 4 (where data is stored) | `53_Deep_Branches_Round9.md` §2 ("The lock file"); `40_Module_Detail_Scorers_Resources_Utils.md` (`import-lock.ts:50-53`); `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (lock row) | Directory `<member home>/.teamai/locks/`; file `import-<hash>.lock`, where `<hash>` is the first 16 hex characters of the SHA-256 of the resolved holder path (the team repo's local path for a team teamwiki, the wiki root for `--output`). | not checked | pending |
| 9 | 4 (where data is stored) | `41_Module_Detail_Packages_Core.md` (`useInstallHome`, `memberHome`, callers: `src/utils/import-lock.ts:53`); `01_Shared_Utilities_Design.md` (Flow 3) | The member's home. The lock path calls `memberHome()` directly at `import-lock.ts:53` (inside `lockPathFor`, `:50-53`), not `getUserHome()`, which is the only function that returns the install home. | not checked | pending |
| 10 | 5 (error or failure) | `53_Deep_Branches_Round9.md` §2 (held lock, TTL, "Not verified"); `40_Module_Detail_Scorers_Resources_Utils.md` (`LOCK_TTL_MS`, `:13`) | A lock from another host counts as held while inside the 2-hour TTL, so the import throws `ImportLockHeldError` (`import-lock.ts:96-98`, `:209`). Because the holder is not a run, the message tells the person to wait, or to remove the lock file if no import is running (`:119-120`). `importVerb` logs it and exits 1 (`src/index.ts:1722`). | not checked | pending |
| 11 | 5 (error or failure) | `53_Deep_Branches_Round9.md` §2 ("What happens when the lock is held", `import-lock.ts:213-215`) | `acquireImportLock` does not throw `ImportLockHeldError` for this. Errors other than the held-lock case are logged at debug level only, and the import continues without a lock, so the caller receives no error. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, "Explicitly not covered" table (performance, load and latency figures) | Declined: the knowledge base holds no measured wait times for real team imports, and it states that performance and latency figures are not covered. | not checked | pending |

## KB gaps

- **Exact error text.** The KB describes `ImportLockHeldError`, the `assertWithinRoot` message and the `assertSafeResourceName` refusals, but records no verbatim strings for any of them. Q6 and Q10 therefore lack exact wording.
- **`legacyUserHome` callers disagree.** `41_Module_Detail_Packages_Core.md` (`:110`) lists only `src/providers/gitcode/gitcode-api.ts:108`. `38_Module_Detail_Providers_Dashboard_Maintenance.md` (`:563`) also lists `src/providers/tgit/oauth-token.ts:27-29`. Q3 uses both; the caller list in doc 41 looks incomplete.
- **`whileTeamwikiLocked` is described two ways.** `53_Deep_Branches_Round9.md` (`teamwiki-root.ts:86-96`) says it wraps the import publish and finish verbs. `40_Module_Detail_Scorers_Resources_Utils.md` (`:1467`) says it takes `(wikiRoot, write)` at `:88` and wraps `DeepEnrich.plan`. Q5 follows doc 53.
- **Holder selection order is not explicit.** The KB gives the lines but not the exact order in which `lockTeamwiki` selects the holder and calls `acquireImportLock`. Q5 is partly verified.
- **"Live" versus "held" is not defined consistently.** Doc 53 says an other-host lock counts as held within the TTL, but also that a lock from another host "is not live". Q10 relies on the age rule. The other-host branch and the pid check (`import-lock.ts:298-309`) are in doc 53's "Not verified" list, and only the first line at `:299` was read.
- **Lock directory creation is not described.** Doc 53 covers errors while writing the lock file. It does not say whether creating `<member home>/.teamai/locks/` falls inside the same catch, so Q11 is stated but not fully confirmed.
- **`assertWithinRoot` prefix check is not spelled out.** The KB says "compares lexically" but does not state how sibling prefixes such as `teamai-other` are compared. Q7 is inferred from that.
- **`assertSafeResourceName` return value is not recorded.** The KB does not say what the function returns after decoding, so Q6 says only whether it throws.
- **`team` value when no team is attached.** The KB says "no team" but does not record the literal value of the `team` field (Q1).
- **Measured wait times.** Q12 is outside the KB boundary; no team-machine measurements exist in the repository documents.

## Code verification (run 127, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | The `--output` target skips the writability check in `lockTeamwiki` (`src/utils/teamwiki-root.ts:56-61`, the `!target.team` branch). The answer named no function. |
| 2 | CORRECT | `collectEnvSecrets` skips short values and absolute paths that exist (`packages/shared/src/redact.ts:129-140`). |
| 3 | PARTIAL | The legacy-home fallback and its callers were named. The null cases were not verified. |
| 4 | CORRECT | `redactJson` calls `redact` with `patterns: false` (`packages/shared/src/redact.ts:199`), so the built-in shape patterns are not used. |
| 5 | CORRECT | `lockTeamwiki` checks writability, then calls `acquireImportLock` with the team repo local path (`src/utils/teamwiki-root.ts:56-62`), and `lockPathFor` hashes that path (`src/utils/import-lock.ts:50-53`). |
| 6 | PARTIAL | The no-throw reading was stated. The exact function behaviour was not checked. |
| 7 | PARTIAL | The lexical symlink behaviour and the refusal for a sibling path were stated. The message text was not verified. |
| 8 | CORRECT | `<member home>/.teamai/locks/import-<16 hex of sha256(path.resolve(holder))>.lock` (`src/utils/import-lock.ts:50-53`). |
| 9 | CORRECT | The lock path uses `memberHome()` (`src/utils/import-lock.ts:53`). |
| 10 | PARTIAL | The other-host hold rule was stated. The `ImportLockHeldError` path was not verified in this pass. |
| 11 | PARTIAL | The no-throw claim was stated. The catch that makes it so was not verified in this pass. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 5/12 (Q2, Q4, Q5, Q8, Q9), PARTIAL 6/12 (Q1, Q3, Q6, Q7, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 0/12, BOUNDARY_OK 1/1.
E2E accuracy = (5 + 1) / 12 = 50.0%.
