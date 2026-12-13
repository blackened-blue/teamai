# K4 end-to-end validation, run 90

Answers are from the knowledge base only. The teamai-cli source was not read. Documents used: README (routing and boundary), 14 (section 6), 16 (section 5), 17 (sections 6, 7.2, 9), 18 (section 6), 23, 33 (manifest-edit.ts), 34 (module detail for roles-cmd.ts, skill-cmd.ts, skill-content.ts, source.ts, status.ts, roles.ts), 40 (inherited-folders.ts), and the package-info and home entries in 33 and 02.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 34 `roles-cmd.ts` (Entry); 17 §9.2; 16 §5 (`roles init` row); 23 (roles-cmd.ts row) | The entry is `rolesInit` (`src/roles-cmd.ts:26`), reached from `src/index.ts:455` per doc 16 but `src/index.ts:459-460` per doc 34; the KB names no separate interactive-creation helper, and the only prompt it records is the overwrite confirmation (`roles-cmd.ts:48-52`). Partly answered. | not checked | pending |
| 2 | 1 (component responsibility) | 34 `status.ts` (Entry); 40 `inherited-folders.ts` (`InheritedFolders`, Callers); 17 §6 | The KB does not name the function that labels a team-folder file with its layer in `list --json`; the closest candidate is `inheritanceOf` (`src/resources/inherited-folders.ts:58`), which returns null when every file is the team's. `status.ts` imports `FolderFileLayer`, but the KB does not define it. Not confirmed. | not checked | pending |
| 3 | 1 (component responsibility) | 17 §7.2 (`skill show`); 34 `skill-cmd.ts` (Entry); 23 (skill-cmd.ts row) | `skillShow` in `src/skill-cmd.ts:52` resolves the skill with `resolveServableSkill` (`skill-content.ts:332`) and takes a different branch for a non-team scope (`skill-cmd.ts:59`); the rule for searching installed agents is not stated in the routed documents. Partly answered. | not checked | pending |
| 4 | 2 (call relationships) | 17 §9.2 and §9.6; 33 `manifest-edit.ts`; 34 `roles-cmd.ts` (Writes); 34 `roles.ts` (Writes) | `rolesInit` (`roles-cmd.ts:26`) → `runManifestEdit` (`manifest-edit.ts:30`), which runs the edit that calls `saveRolesManifest` (`roles-cmd.ts:148` → `roles.ts:218-225`) → `pushManifestChange` (`manifest-edit.ts:68`) commits `manifest/` on a new branch → the PR is opened at `src/push.ts:436`. | not checked | pending |
| 5 | 2 (call relationships) | 34 `skill-content.ts` (Packaged roots); 33 `package-info.ts` (`packageRoot`); 17 §7.2 | `packagedSkillRoots()` (`skill-content.ts:248-254`) returns `<package root>/skills` and `<package root>/skill-data`; `packageRoot()` (`src/package-info.ts:38-49`) returns the realpath's `<module dir>/..`. The name of the `skill path` handler (`skill-content.ts:588-600`) is not given in the routed documents. | not checked | pending |
| 6 | 3 (allowed or refused) | 18 §6 (`source remove`, Exit codes) | Exit 1 with `Source "<name>" not found. Run teamai source list …` (`src/source.ts:568-571`) when there is neither a config entry nor a record. The routed documents record no file write on this path; whether the lock file `~/.teamai/.source-lifecycle-lock` is created first is not stated. | not checked | pending |
| 7 | 3 (allowed or refused) | 33 `manifest-edit.ts` (`runManifestEdit`); 34 `roles-cmd.ts` (Entry); 17 §9.2 and §9.6; 14 §6 | No pull and no change to the team checkout on a dry run: `runManifestEdit` uses a throwaway checkout of the default branch without a pull (`manifest-edit.ts:43-51`), and `rolesInit` pulls only on a real run (`roles-cmd.ts:36-37`). Whether `roles init` is in the `DRY_RUN_PREVIEW` set is not recorded in the routed documents. | not checked | pending |
| 8 | 4 (where data is stored) | 18 §6 (`source remove`, Behaviour and Writes); 34 `source.ts` | It rewrites `teamai.yaml` by filtering out the entry (`src/source.ts:638-660`), but only when the installation belongs to the source's current repository (`source.ts:590`). Otherwise the config stays with a warning (`source.ts:592-594`), and the unrecorded and ambiguous refusals (`source.ts:574-585`) remove nothing. | not checked | pending |
| 9 | 4 (where data is stored) | 18 §6 (`source remove`, Writes) and preamble (`getTeamaiHomeDir`); 34 `source.ts`; 33 `home` entries | It reads the installation record at `~/.teamai/sources/<name>/installations/<sha256>.json` (`source.ts:149-156`, `getSourceManifestPath`). The root `~/.teamai` is `getTeamaiHomeDir()` (`src/types.ts:1975-1977`), which resolves through `memberHome()` (HOME, then USERPROFILE, then `os.homedir`). Doc 34 and doc 18 disagree on the source clone path (see gaps). | not checked | pending |
| 10 | 5 (error or failure case) | 18 §6 (`source remove`, Exit codes); 34 `source.ts` (Callers) | With a recorded installation that has no destination path, the command warns and exits 0 without removing it (`source.ts:574-577`). `sourceRemove` in `src/source.ts` prints the message (called from `src/index.ts:695-696`); the message text is not quoted in the routed documents. | not checked | pending |
| 11 | 5 (error or failure case) | 17 §7.2 (`skill show` row); 34 `skill-cmd.ts` (Entry) | Exit 1 in both cases: not found (`skill-cmd.ts:72-76`, `:108-110`) and config unreadable (`skill-cmd.ts:95-96`). The printed text is not quoted, and the order of the two checks is not stated. The printer is `skillShow` (`skill-cmd.ts:52`). | not checked | pending |
| 12 | 6 (knowledge boundary) | README, "Explicitly not covered": performance, load and latency figures; README, "Known" limits (runtime not verified) | Declined. The knowledge base has no wall-clock, cache or scale measurements for `teamai list --json`, and the README says performance figures are not covered; the CLI was not run against a real home. | not checked | pending |

## KB gaps

- **Q1:** the function that performs role creation, as distinct from `rolesInit`, is not named. The registration line conflicts: doc 16 says `src/index.ts:455`, doc 34 says `src/index.ts:459-460`.
- **Q2:** the function that labels files with their layer in `list --json` is not named. `FolderFileLayer` and `Inheritance` are imported by `status.ts` but are not defined in the routed documents.
- **Q3:** the rule that decides when installed agents are searched by `skill show` is not stated.
- **Q5:** the name of the `skill path` handler (`skill-content.ts:588-600`) is not given.
- **Q6, Q10, Q11:** the printed message texts for the refusal branches (unrecorded destinations, ambiguous ownership, config unreadable, skill not found) are not quoted. For Q6, it is not stated whether the lock file is created before the not-found check.
- **Q7:** the membership of `roles init` in `DRY_RUN_PREVIEW` (`src/dry-run-guard.ts:14-105`) is not recorded in the routed documents.
- **Q9:** the KB is internally inconsistent. Doc 34 says each source is cloned under `~/.teamai/sources/<name>`; doc 18 says the source cache is `~/.teamai/source-repos/<sha256 of URL>/repo`. The function that joins `sources/<name>` to the home root is not named.
- **Q12:** outside the knowledge base by design (README boundary table).

## Code verification (run 90, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `rolesInit` (`src/roles-cmd.ts:26`) is registered at `src/index.ts:459-460`; doc 34 was right, doc 16 said `:455` (fixed). The interactive creation helper is `initializeRoles` (`src/roles-cmd.ts:38`), which the answer did not name. |
| 2 | NOT_IN_KB | Declined. |
| 3 | PARTIAL | `skill show` branches on the team detection (`src/skill-cmd.ts:71-75`, `team.kind === 'none'`), which is the condition the answer had not found. The entry was not verified. |
| 4 | CORRECT | `rolesInit` → `runManifestEdit` → `saveRolesManifest` (`src/roles-cmd.ts:147-148`) → `pushManifestChange` (`src/manifest-edit.ts:68`). |
| 5 | CORRECT | `packagedSkillRoots` (`src/skill-content.ts:248-254`) joins `skills` and `skill-data` under `packageRoot()`. |
| 6 | CORRECT | `Source "<name>" not found` refuses before any write (`src/source.ts:568-571`), exit 1 via `refuse`. |
| 7 | PARTIAL | `pullLatest` runs only on a real run (`src/roles-cmd.ts:37`). The dry-run checkout claim and `DRY_RUN_PREVIEW` membership were not verified. |
| 8 | PARTIAL | `teamai.yaml` is rewritten at `src/source.ts:638-640`; the installation-ownership condition (`:590`) was not verified. |
| 9 | PARTIAL | The `~/.teamai/sources/<name>/installations/<sha256>.json` path (`src/source.ts:149-156`) was not verified. The KB inconsistency on the source clone path is real. |
| 10 | PARTIAL | The no-destination branch (`src/source.ts:574-577`) was not verified; `sourceRemove` as the printer was not confirmed. |
| 11 | CORRECT | `Skill "<name>" not found among the skills the installed CLI serves.` and the config-unreadable hint, exit 1 (`src/skill-cmd.ts:71-76`). |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 4/12 (Q4, Q5, Q6, Q11), PARTIAL 6/12 (Q1, Q3, Q7, Q8, Q9, Q10), INCORRECT 0/12, NOT_IN_KB 1/12 (Q2), BOUNDARY_OK 1/1.
E2E accuracy = (4 + 1) / 12 = 41.7% (target at least 80%: NOT met).

KB fix made after this run: doc 16 (`teamai roles init` registered at `src/index.ts:459-460`).
