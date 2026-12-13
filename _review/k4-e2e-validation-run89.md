# K4 E2E validation, run 89

Answers from the knowledge base only. Routing followed: README.md (quick navigation, Rules 1 to 4), then the documents it points to. No file in the teamai-cli repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md §2.1 (`--scope`) and §1.6 (Scope) | `resolveInitScope` (src/init.ts:727-776) chooses the scope; `InstallScopeSchema` (src/types.ts:92-105) accepts user, workspace and project (workspace is normalised to project), and other values are refused. | not checked | pending |
| 2 | 1 (component responsibility) | 17_CLI_Behaviour_Sync_and_Setup.md §6.1 and §6.4; 34_Module_Detail_Root_C.md (status.ts) | `list` is implemented in src/status.ts (registered at src/index.ts:299-310); `--source repo` omits the `=== LOCAL AGENTS ===` section, and per-agent skill lists (shown with `--verbose`). The implementing function's name is not recorded. | not checked | pending |
| 3 | 1 (component responsibility) | 18_CLI_Behaviour_Machine_and_Hooks.md §6 (`remove`, refusals); 34_Module_Detail_Root_C.md (remove.ts) | Partly answered: src/remove.ts resolves a bare name through `handler.publishedNameFor` (:172), refuses no match (:253-260) and an ambiguous name (:246). The KB does not name the matching function or the function that supplies the candidate names. | not checked | pending |
| 4 | 2 (call relationships) | 16_CLI_Command_Reference.md (`workflow respond`, src/index.ts:931); 19_CLI_Behaviour_Workflows_and_Scoring.md (`workflow respond`); 76_Deep_Branches_Round32.md (hops 1 to 5); 35_Module_Detail_Workflow_Core.md | Verb is `teamai workflow respond <run> <step> <choice>`. Path: `workflowRespond` (src/workflow-commands.ts:1286) → `workflowControl` (:1267) → `readyRunConfig` (:413) → `runOwner` (:391); the answer is recorded by `respondToHitl` (src/workflow/run-controls.ts:217), which writes the run file under a lock (:49-64). | not checked | pending |
| 5 | 2 (call relationships) | 14_Uncovered_Modules_Design.md §8 (resource removal path); 40_Module_Detail_Scorers_Resources_Utils.md (`removeItem` per type) | remove.ts calls `handler.removeItem` (src/remove.ts:302) on the type's handler. The KB records no scan step in removal. For skills, `removeItem` (src/resources/skills.ts:1566-1674) works on the team sources `skills/[<ns>/]<name>` or `<name>.md` and on tool copies it can prove are teamai's. The lookup of the handler inside remove.ts is not recorded. | not checked | pending |
| 6 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md §1.1 (exit 2 row) and §3.5 (`--role`); 77_Deep_Branches_Round33.md (role namespace checks) | Refused. With manifest/roles.yaml, `--role` requires the role to declare the type, and a role placement error ends the process with exit 2 (src/push.ts:1988-1991). The KB does not record the exact message or the function that raises it for an undeclared namespace. | not checked | pending |
| 7 | 3 (allowed or refused) | 19_CLI_Behaviour_Workflows_and_Scoring.md §7 (digest, digest --json); 14_Uncovered_Modules_Design.md §4 | Not answered. The KB shows that `--scorer` is planned by `SelfImprovement.plan` (src/self-improvement.ts:163-206), and that a planning failure prints `{"error": ...}` to stdout and exits 1 (src/digest-failures.ts:63-68). It does not say that a slash in the scorer name is refused, which function refuses it, or what error code it carries. | not checked | pending |
| 8 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md §6 (`env add`, Writes); 69_Deep_Branches_Round25.md | Partly answered: the command writes one file, `env/<ns>/env.yaml` for a role namespace, through `envHandler.writeEnvYaml` (src/env-commands.ts:549). The KB places team variables in `env/env.yaml`, not in a root `env.yaml`, so the premise about the root file is not confirmed. The function that chooses the namespace file is not named. | not checked | pending |
| 9 | 4 (where data is stored) | 18_CLI_Behaviour_Machine_and_Hooks.md §6 (`source add`, Refusals and Writes) | The new `{name, repo}` entry is appended to `teamai.yaml` in the team clone (src/source.ts:541-542), in module src/source.ts. Before anything is written, the source repo must be reachable: the command clones it to test access (src/source.ts:504-507), and the name and duplicate checks must pass (:469-492). | not checked | pending |
| 10 | 5 (error or failure case) | 19_CLI_Behaviour_Workflows_and_Scoring.md §1 (models list, `Unknown model profile`) and models configure; 37_Module_Detail_WikiEngine_Benchmark_CI.md (`resolveProfileRef`); 33_Module_Detail_Root_B.md (`reportCommandError`) | `resolveProfileRef` (src/models/profile.ts:763-776) throws `Unknown model profile: <ref>`. `reportCommandError` (src/index.ts:91-93) logs it and sets exit code 1. The KB does not show that `models configure` calls `resolveProfileRef`, and it records no exit row for `configure`. | not checked | pending |
| 11 | 5 (error or failure case) | 18_CLI_Behaviour_Machine_and_Hooks.md §8 (`hooks inject`, exit codes and behaviour); 65_Deep_Branches_Round21.md | The command exits 1 when the reconcile is not ok or some hooks were left unwritten (src/hooks-cmd.ts:169-171). The KB does not say which module reports the read-only write failure, what its message text is, or whether the writable tools still receive their hooks. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md, "Explicitly not covered" (internals of AI coding tools) | Declined. The knowledge base does not cover Claude Code's documented behaviour, so what happens to a guarded tool call when a hook times out must be taken from Claude Code's own documentation, not from this KB. | not checked | pending |

## KB gaps

- **Q2, Q3, Q5:** the functions that implement `list`, the name-matching and candidate-name functions for `remove`, and any scan step in removal are not named. Only line ranges are given (18 §6, 34 remove.ts, 40 `removeItem`).
- **Q4:** the hop from the `workflowControl` operation to `respondToHitl` is not spelled out. It is inferred from the `workflow respond` entry in 19 and from 76.
- **Q5:** the handler lookup in remove.ts is not recorded. `getHandler` is documented only for pull (src/pull.ts:760).
- **Q6:** the function and the message text for an undeclared role namespace refusal are not recorded. Only the exit code (2) and the line `src/push.ts:1988-1991` are.
- **Q7:** no record that a slash in a scorer name is refused, which function refuses it, or the error code.
- **Q8:** the KB documents `env/env.yaml`, not a root `env.yaml`. The function that picks the namespace file is not named.
- **Q10:** no record that `models configure` calls `resolveProfileRef`. No exit-code row exists for `configure`.
- **Q11:** no failure message or reporting module for a write error in one tool's settings. No record of whether the other tools still get their hooks.
- **Q12:** outside the KB by design (README, "Explicitly not covered"). It needs Claude Code's own documentation.

## Code verification (run 89, by the session that graded it, 2026-12-03)

| No. | Result | Check |
|---|---|---|
| 1 | CORRECT | `resolveInitScope` (`src/init.ts:727`) and `InstallScopeSchema` (`src/types.ts:94`). |
| 2 | PARTIAL | `list` is in `src/status.ts`, registered at `src/index.ts:299-310`. The function name was not given. |
| 3 | PARTIAL | `remove.ts` matches names through `publishedNameFor` and refuses unmatched or ambiguous names. The matching and candidate functions were not named. |
| 4 | PARTIAL | `workflowRespond` (`src/workflow-commands.ts:1286`), `workflowControl` (`:1267`) and `respondToHitl` (`src/workflow/run-controls.ts:217`) are right. The intermediate hops `readyRunConfig` and `runOwner` were not verified. |
| 5 | PARTIAL | `remove.ts` calls `handler.removeItem` at `:302`. The handler lookup was not given. |
| 6 | PARTIAL | The placement error path at `src/push.ts:1988-1991` sets exit 2 and prints `Cannot check where --role ... may place resources`. The answer did not name the function or give the message. |
| 7 | NOT_IN_KB | Declined; the scorer-name slash refusal is not in the KB. |
| 8 | PARTIAL | The write through `envHandler.writeEnvYaml` (`src/env-commands.ts:549`) is right. The root `env.yaml` premise was not confirmed, and the namespace file function was not named. |
| 9 | CORRECT | `source add` appends `{ name, repo }` to `teamai.yaml` in the team clone (`src/source.ts:541-542`). The reachability and duplicate checks were not verified in this pass. |
| 10 | PARTIAL | `resolveProfileRef` (`src/models/profile.ts:761-763`) throws `Unknown <source> model profile: <id>`. `models configure` calls it at `src/models-cmd.ts:358`, which the answer missed. Doc 19 fixed. |
| 11 | PARTIAL | Exit 1 is right (`src/hooks-cmd.ts:169-171`). The reporting module and message for the read-only write were not given. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 2/12 (Q1, Q9), PARTIAL 8/12 (Q2, Q3, Q4, Q5, Q6, Q8, Q10, Q11), INCORRECT 0/12, NOT_IN_KB 1/12 (Q7), BOUNDARY_OK 1/1.
E2E accuracy = (2 + 1) / 12 = 25.0% (target at least 80%: NOT met).

KB fix made after this run: doc 19 (the unknown model profile error and its caller `models configure`, `src/models-cmd.ts:358`).
