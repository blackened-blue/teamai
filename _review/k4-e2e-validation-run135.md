# K4 end-to-end validation, run 135

Method: answered from the knowledge base only. Started at `README.md`, followed its routing rules to the Module Index and Module Detail documents (`21`–`43`), the CLI Behaviour documents (`17`, `20`), the Dashboard Design (`12`), and the Deep Branches files that name the same symbols. No source repository was read. Declined answers are marked `Declined`; partial answers say what is missing.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, section `known-agents.ts` (`src/known-agents.ts:38-43`); `22_Module_Index_Root_B.md` | Partial: the KB says `normalizeAgentList` returns `[]` for undefined or empty input and drops duplicates; it does not state how `'claude, '` and `'codex,claude'` are trimmed or split, nor whether ids are checked against a registry, so the exact output is not stated. | not checked | pending |
| 2 | 1 (component responsibility) | `33_Module_Detail_Root_B.md`, section `known-agents.ts` (`src/known-agents.ts:360-386`) | Partial: `getEffectiveAgents` starts from `KNOWN_AGENTS` and merges the team's skills paths; a known id keeps its entry, and an unknown id is added with its id as name and category `coding`. The KB does not describe an entry with no `skills` key. | not checked | pending |
| 3 | 1 (component responsibility) | `34_Module_Detail_Root_C.md`, section `tool-home.ts`; `23_Module_Index_Root_C.md` | Declined: `toolHomesAcrossProfiles` is not named in any KB document. The nearest entry, `toolHome(tool, host)` (`src/tool-home.ts:282-283`), is not the same function. | not checked | pending |
| 4 | 2 (call relationships) | `33_Module_Detail_Root_B.md`, section `known-agents.ts` (`detectHomeInstalledAgents`, `src/known-agents.ts:328-358`) | Declined for the question as asked: `detectInstalledAgents` and `absoluteSkillsPath` are not in the KB. Nearest: `detectHomeInstalledAgents` reports an agent installed when its tool root exists under the home directory or its relocated root (for example `CLAUDE_CONFIG_DIR`) exists. | not checked | pending |
| 5 | 2 (call relationships) | `34_Module_Detail_Root_C.md`, sections `tool-home-record.ts` and `tool-home.ts` | Declined for the question as asked: `rememberToolHome` is not in the KB. Nearest: `recordToolHomes` and `nextToolHomes` in `tool-home-record.ts` (`:46-55`, `:124`). `nextToolHomes` decides what to record and `recordToolHomes` returns `[]` when nothing changes; the callers are listed only as imports (`src/init.ts:257`, `src/pull.ts:41`). The conditions for a history entry are not stated. | not checked | pending |
| 6 | 3 (allowed or refused) | `43_Module_Detail_Scripts_Plugin_Website.md`, section `shipped-homes.ts` (`:38`) | Declined: the KB says only that `parseToolHomes` reads `~/.teamai/tool-homes.json`. It has no accept or reject rule for a relative path and no `kind` values. | not checked | pending |
| 7 | 3 (allowed or refused) | `17_CLI_Behaviour_Sync_and_Setup.md`, `init` option table (`--agent`, `src/init.ts:2918-2922`) and self-mode refusals (`:191`) | Declined: the KB records that `--agent` sets `enabledAgents`, and that `--scope user` is refused in self mode. It does not record a refusal for an unknown `--agent` id in `init --self`, so the exit status is not stated. | not checked | pending |
| 8 | 4 (where data is stored) | `34_Module_Detail_Root_C.md`, section `tool-home.ts` (`:473-475`, `:515`); `23_Module_Index_Root_C.md` (`tool-home-record.ts`) | Partial: the history file is `~/.teamai/tool-homes-history.json`, written with `writeJsonAtomic`. The KB does not describe what the history contains or what "replaced" means. "Per machine" is my reading of the `~/.teamai` path, not a KB statement. | not checked | pending |
| 9 | 4 (where data is stored) | `36_Module_Detail_Workflow_Runtime.md`, sections `place/record.ts` (`kept` phase carries the place role, `record.ts:140`) and `place.ts` (`releasePlace`, `:1300-1303`); `35_Module_Detail_Workflow_Core.md`, section `parse-roles.ts` | Partial: the team role appears in the place record, and the `kept` phase carries the place role. The KB does not state where the team role for each copy is stored in those terms, and it gives no reason for keeping it out of `state.json`. `state.json` is the run snapshot at `workflows/runs/<run>/state.json` on teamai-reports (`snapshot.ts:151-155`). | not checked | pending |
| 10 | 5 (error or failure) | `34_Module_Detail_Root_C.md`, section `tool-home.ts` | Declined: `reloadToolHomesHistory` is not in the KB. The KB says only that the history is written with `writeJsonAtomic`; it does not describe a reader, a relative-path check, or what happens to the valid entries. | not checked | pending |
| 11 | 5 (error or failure) | `38_Module_Detail_Providers_Dashboard_Maintenance.md`, section `distribution.ts` (`:203-228`, throw at `:217`; `UNRESOLVED` at `:91`) | Partial: `previewDistribution` throws `HttpError(409, UNRESOLVED)` when delivery cannot resolve. The fixed message text at `:91` is not recorded in the KB. Conflict: `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (line 100) lists the distribution routes' statuses as 400, 404, 405 and 500, with no 409. | not checked | pending |
| 12 | 6 (knowledge boundary) | `README.md`, cognitive boundary ("Performance, load and latency figures"); `33_Module_Detail_Root_B.md` | Declined: the KB records no latency or timing figures, and it does not name `toolHomesAcrossProfiles`. The README states performance figures are not covered. | not checked | pending |

## KB gaps

- **Functions not documented anywhere outside `_review/`:** `toolHomesAcrossProfiles` (Q3, Q12), `rememberToolHome` (Q5), `reloadToolHomesHistory` (Q10), `detectInstalledAgents` and `absoluteSkillsPath` (Q4). The `tool-home.ts` entry in `34_Module_Detail_Root_C.md` covers only `toolHome`, the record files, and `saveToolHomes`.
- **`parseToolHomes` rules (Q6):** the accept and reject rules for a `tool-homes.json` value, and the `kind` values it returns, are not documented.
- **`normalizeAgentList` input handling (Q1):** trimming, comma splitting and any registry check are not stated, so the output for mixed input is unknown.
- **`getEffectiveAgents` edge cases (Q2):** an entry without a `skills` key is not described.
- **`init --self --agent` with an unknown id (Q7):** no refusal and no exit status are recorded for this case in `17_CLI_Behaviour_Sync_and_Setup.md`.
- **Tool-homes history (Q8):** the content of `tool-homes-history.json` and its scope are not stated in words.
- **Team role storage (Q9):** the reason the role is kept out of `state.json` is not documented.
- **Distribution error text (Q11):** the wording of the `UNRESOLVED` message is not recorded. `38_Module_Detail_Providers_Dashboard_Maintenance.md` (409) and `20_CLI_Behaviour_Knowledge_and_Dashboard.md` (no 409 in the status list) disagree; one needs checking against code.
- **Performance (Q12):** timing data is outside the KB by design.

## Code verification (run 135, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. `normalizeAgentList` exists (`src/init.ts`, `src/source.ts`), but its output for mixed input is not in the KB. |
| 2 | PARTIAL | The merge from `KNOWN_AGENTS` was named. The entry without a `skills` key was declined. |
| 3 | NOT_IN_KB | Declined. `toolHomesAcrossProfiles` exists in `src/tool-home.ts`, which the KB does not name. |
| 4 | NOT_IN_KB | Declined. `absoluteSkillsPath` exists in `src/known-agents.ts` and `src/status.ts`. |
| 5 | NOT_IN_KB | Declined. `rememberToolHome` exists in `src/tool-home-record.ts`. |
| 6 | NOT_IN_KB | Declined. `parseToolHomes` exists in `src/tool-home.ts`. |
| 7 | NOT_IN_KB | Declined. |
| 8 | PARTIAL | The history file `~/.teamai/tool-homes-history.json` is in the KB. The "replaced" meaning was not given. |
| 9 | PARTIAL | The place-record role was named. The reason for keeping it out of `state.json` was not given. |
| 10 | NOT_IN_KB | Declined. `reloadToolHomesHistory` exists in `src/init.ts` and `src/uninstall.ts`, which the KB does not name. |
| 11 | PARTIAL | The 409 status is right (`src/dashboard/distribution.ts:217`). The message text (`UNRESOLVED`, `:91`) was not given. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 0/12, PARTIAL 4/12 (Q2, Q8, Q9, Q11), INCORRECT 0/12, NOT_IN_KB 7/12 (Q1, Q3, Q4, Q5, Q6, Q7, Q10), BOUNDARY_OK 1/1.
E2E accuracy = (0 + 1) / 12 = 8.3%.
