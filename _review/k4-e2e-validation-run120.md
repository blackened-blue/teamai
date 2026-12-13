# K4 end-to-end validation, run 120

Source: knowledge base only (`/Users/blackened-blue/Desktop/codespaces/knowledge`). No source repository was read.
Route: README.md routing rules, then the documents each rule points to. Questions: `_review/k4-questions-run120.md`.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | 10_Hooks_Design.md (AI Quick Reference; Sub-modules; Data Model `TeamHookSchema`; Flow C) | Partial: names `reconcileTeamHooksForConfig` (src/hooks.ts:5275) as the team-hook reconcile and the `tools` field as the per-tool restriction, but does not name the filter function or the file that defines the bridged-tool event set. | not checked | pending |
| 2 | 1 (component responsibility) | 13_CLI_Core_Design.md (Startup files; Core mechanisms); 10_Hooks_Design.md (handler table) | Declined: the KB places the local agent in src/local-agent.ts (C1) but does not describe `local_agent_id`, its 16-character derivation, the hashed inputs, or whether it writes to disk. | not checked | pending |
| 3 | 1 (component responsibility) | 07_Resource_Sync_Design.md (Sub-modules "Placement"; Interface); teamai-cli-Deployment-Architecture.md §7 | Partial: the module is `locate` (src/locate.ts:358) with `writable` (:415) and `writesOf` (:435); the KB shows the call as `locate(tool, res, install)` but does not list the full inputs, and does not say whether it reads `process.env` or the filesystem directly. | not checked | pending |
| 4 | 2 (call relationships) | 14_Uncovered_Modules_Design.md §5 ("How the check learns the verdict"; "codexProjectTrust steps"; "Manual fix text") | Partial: confirms `readGateVerdict` (src/read-gates.ts:75) calls `codexProjectTrust` (src/codex-project-trust.ts:30); it names `codexTrustFix` (:65-88) as the fix-text builder but does not say `readGateVerdict` calls it, so the two-call order is not confirmed. | not checked | pending |
| 5 | 2 (call relationships) | 13_CLI_Core_Design.md (Flows A to F); 10_Hooks_Design.md (Flow B) | Declined: the routed documents do not describe the local-agent id resolver, its machine-id or install-path arguments, or the order of those calls. | not checked | pending |
| 6 | 3 (allowed or refused) | 10_Hooks_Design.md (Data Model; BR-02; IF-03 session-end; CF-12) | Declined: the KB does not describe a bridge for `agy`, does not say whether `SessionEnd` maps to `agy`, and does not describe what teamai reports when a hook is not written. It only notes that `agy` is in `FULL_DISPATCH_TOOLS` and that hook names are mapped per tool. | not checked | pending |
| 7 | 3 (allowed or refused) | 17_CLI_Behaviour_Sync_and_Setup.md §1.1 (exit codes), §3.5 (push options); 16_CLI_Command_Reference.md §1 and §3 | Refused: `--message` is not among the documented `push` options, and commander refuses an unknown option with exit 1 (the KB's test used a bundled commander, not the repo's `^12.1.0`). | not checked | pending |
| 8 | 4 (where data is stored) | teamai-cli-Deployment-Architecture.md §5 (hook files) and §7 (what teamai writes); 10_Hooks_Design.md | Declined: the KB lists hook files for Claude Code, Codex, Cursor, Copilot, JoyCode and Qoder only; it gives no `pi` bridge file and no path for `/Users/alex`. | not checked | pending |
| 9 | 4 (where data is stored) | 01_Shared_Utilities_Design.md (Data Model; Configuration); 13_CLI_Core_Design.md | Declined: no machine-identity reader is documented, so persistence and the second-call behaviour are not covered. The routed docs list only debug.log, projects/<slug>, and cache/repos under ~/.teamai. | not checked | pending |
| 10 | 5 (error or failure) | 01_Shared_Utilities_Design.md; 13_CLI_Core_Design.md; 10_Hooks_Design.md | Declined: the KB does not mention `ioreg`, the platform UUID, or the machine-id reader's fallback or error behaviour. The shared `execCommand` timeout (120 s default, rejects with "Command timed out") is documented, but that is a different caller. | not checked | pending |
| 11 | 5 (error or failure) | 14_Uncovered_Modules_Design.md §5 ("How the check learns the verdict"; steps 3; "Failure and refusal cases") | Partial: a TOML parse error gives `unreadable` in `codexProjectTrust` (codex-project-trust.ts:45-49), which `readGateVerdict` maps to `blocked` (read-gates.ts:84); the fix text is said to name the config file, but the KB does not state the exact action the member must take. | not checked | pending |
| 12 | 6 (knowledge boundary) | README.md "Explicitly not covered" (performance, load and latency figures); "Low-confidence areas" | Declined: the KB does not record latency or timing figures, and it says the repo has no performance data. The command is not documented either. | not checked | pending |

## KB gaps

1. **Machine identity and local agent id.** No routed document covers the machine-id reader, `ioreg` / platform UUID, `deriveLocalAgentId`, `local_agent_id`, or `TEAMAI_LOCAL_AGENT_ID` (Q2, Q5, Q9, Q10). The routing table has no row for the local agent or machine identity. The closest pointer is "Webhooks and project binding" in 16, tagged "best fit" to C1.
2. **Team-hook filtering per tool.** 10_Hooks_Design.md names `reconcileTeamHooksForConfig` and `TeamHookSchema`, but not the function that decides whether a Claude-event team hook reaches a given tool, nor the file that defines a bridged tool's event set (Q1).
3. **Bridged tools.** The KB has no entry for a "bridge" (agy, pi). It does not say how `SessionEnd` maps to a tool, what teamai writes into a bridge file, or where that file lives (Q6, Q8).
4. **Codex gate fix text.** The call from `readGateVerdict` to `codexTrustFix` is not stated, and the exact member action for an unreadable config is not given (Q4, Q11).
5. **`locate()` contract.** The inputs `locate()` depends on, and whether it reads `process.env` or the filesystem directly, are not documented (Q3).
6. **Performance figures.** Out of scope by design (Q12). The README already declares this; the question still needed a declined answer, which it got.
7. **Routing.** The deep-branch documents (44 to 81) are indexed in the README but not reached by any routing row. This run did not open them, so it cannot say whether they hold any of the missing answers. Whether they should be routed is a decision for the KB maintainer.

## Code verification (run 120, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | PARTIAL | `reconcileTeamHooksForConfig` is at `src/hooks.ts:5275`, as the answer said. The bridged-tool event filter was not named. |
| 2 | NOT_IN_KB | Declined. |
| 3 | PARTIAL | `locate` (`src/locate.ts:358`), `writable` (`:415`) and `writesOf` (`:435`) are the right exports. The input list and the `process.env` question were declined. |
| 4 | PARTIAL | `readGateVerdict` calls `codexProjectTrust` (`src/read-gates.ts:78`) and then `codexTrustFix` (`:85`). The answer said the order was not confirmed. |
| 5 | NOT_IN_KB | Declined. |
| 6 | NOT_IN_KB | Declined. |
| 7 | CORRECT | `push` (`src/index.ts:236`) defines no `--message` option, so the parser refuses it. The answer gave exit 1 with the commander caveat. |
| 8 | NOT_IN_KB | Declined. |
| 9 | NOT_IN_KB | Declined. |
| 10 | NOT_IN_KB | Declined. |
| 11 | PARTIAL | A TOML parse error gives `kind: 'unreadable'` (`src/codex-project-trust.ts:45-49`), and `readGateVerdict` maps it to `blocked` (`src/read-gates.ts:82-85`). The member action in the fix text was not given. |
| 12 | BOUNDARY_OK | Declined correctly. |

Score: CORRECT 1/12 (Q7), PARTIAL 4/12 (Q1, Q3, Q4, Q11), INCORRECT 0/12, NOT_IN_KB 6/12 (Q2, Q5, Q6, Q8, Q9, Q10), BOUNDARY_OK 1/1 (Q12).
E2E accuracy = (1 + 1) / 12 = 16.7%.
