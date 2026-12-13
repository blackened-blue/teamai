# not verified review log: 16_CLI_Command_Reference.md and 17_CLI_Behaviour_Sync_and_Setup.md

Code checked: `/Users/blackened-blue/Desktop/codespaces/teamai-cli` at commit `56fabd9e` (read only; `git rev-parse HEAD` confirmed the commit). No repository file was changed, and no command wrote to `~/.teamai` or a team repo.

## Markers before

- 16_CLI_Command_Reference.md: 15 occurrences.
- 17_CLI_Behaviour_Sync_and_Setup.md: 9 occurrences.
- Total: 24. Two are the tag's own definitions, not claims, and were left as they are: 16 line 41 (component column rule) and 17 line 28 (legend).
- Claim markers: 22.

## Markers resolved (7)

Marker text removed, claim replaced with a citation read in this run.

- 16 line 319, `teamai benchmark check` row. Claim: the check runs as a workflow step, not a command. Cited: `src/benchmark/plan.ts:430` (adds a `check` step with `command: task.judge.check.run`), `src/index.ts:1006` (check steps run each task's own check).
- 16 line 322, Corrections item on `benchmark check`. Claim: a benchmark step reaches its check another way. Cited: `src/benchmark/plan.ts:430`, `src/index.ts:1006`.
- 16 line 495, Not verified item 2. Claim: the runtime path is the workflow check step. Cited: `src/benchmark/plan.ts:430`.
- 17 line 54, `tags add` and `tags remove`. Claim: a later push does not carry `tags.yaml`, and the push refuses while it is uncommitted. Cited: `src/push.ts:1064` (staged set), `src/utils/git.ts:1238` (`git.add(files)`), `src/push.ts:1844-1856` (dirty-tree refusal), `src/push.ts:629-650` (exempt paths).
- 17 line 673, `tags.yaml` bullet. Same claim as line 54. Cited: the same lines.
- 17 line 301, `--carried` row. Claim: the override drops the stop only for a matching placed path and default-branch blob. Cited: `src/index.ts:251`, `src/push.ts:1599-1611` (`carriedVersions`), `src/push.ts:1655-1664` (replacing filter).
- 17 line 534, reports-mode writes. Claim: reading the reports checkout refreshes it and creates it when missing, without publishing the branch. Cited: `src/utils/reports-branch.ts:105-116` (`readableReportsWorktree`, `refresh` with `pushIfCreated: false`), `src/utils/branch-worktree.ts:240` (`openWorktree`), `:321`, `:329`, `:338` (`git worktree add`), `src/members.ts:110-113` (comment).

## Markers still open (15) with the reason

Two of these were narrowed by the code reading; the open part is named.

- 16 line 247, `contribute-check`. Narrowed: the hook event is Stop, not PostToolUse as the doc said (`src/hook-handlers.ts:1396`). The command's own description at `src/index.ts:1588` still says PostToolUse, which is a stale description in the code. Component C7 is still open.
- 16 line 249, `mr-hint`. Narrowed: SessionStart is confirmed (`src/hook-handlers.ts:1365`). Component C7 is still open.
- 16 line 59 (MCP, C2), line 61 (models, C9), line 69 (contribute and recall, C7), line 75 (webhook and bind-project, C1), line 255 (section 10 heading), line 394 (section 18 heading). Open: component numbers come from the KB design docs. The component names "Resource sync" and "Tool adapters" do not occur in `src/`, `docs/dev/` or `scripts/`, and the C1 to C13 in `docs/dev/workflow-engine.md` are a different scheme.
- 16 line 494, Not verified item 1 (behaviour). Open: exit codes and step verbs were checked in code (`INPUT_REJECTED_EXIT = 65` at `src/workflow/protocol.ts:1099`, `judge_pending` at `src/scorers/score-answer.ts:178`, `invoke_denied` at `src/workflow/protocol.ts:293`), but no run was executed.
- 16 line 498, Not verified item 5 (provenance). Open: the repo copy `skill-data/core/references/commands.md` was last committed 2026-11-18 (`git log`), and `scripts/check-docs.mjs` does not name it. The installed copy is not in the checkout.
- 16 line 499, Not verified item 6 (component assignments). Open: see the line 59 reason above.
- 17 line 73 and line 679, Commander usage errors (exit code). Open: no `node_modules/commander` in the checkout, and no `exitOverride` or `CommanderError` in `src/`. The usual value of 1 cannot be confirmed from code here.
- 17 line 365, adapter targets. Open: the `TOOLS` table was located at `src/tools.ts:67`, but its per-tool targets were not read.
- 17 line 681, pull with no config. Narrowed: the code path is cited (`src/pull.ts:3777`, `:3922`, `:4005`, no `requireInit` in `src/pull.ts`). Open: the null branches were not traced, and the exit code and output need a run.

## Corrections the review found

- `teamai contribute-check` is a Stop hook (`src/hook-handlers.ts:1396`), not PostToolUse. The command description at `src/index.ts:1588` is stale.
- A dirty `tags.yaml` in the team clone makes the next `teamai push` refuse (`src/push.ts:1844-1856`). The doc had left this open.

## Not touched

- 16 line 41 and 17 line 28: definitions of the tag, not claims.
