# K4 coverage log

Document: `/Users/blackened-blue/Desktop/codespaces/knowledge/14_Uncovered_Modules_Design.md` (28303 bytes, under 40 KB).
Code basis: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f. Read and grep only; no repository, ~/.teamai or team-repo writes.

## Sections written

- Summary table (module, file, primary entry function).
- 1. Workflow leftovers (`src/workflow/leftovers.ts`), including the `workflows.retention` default (14d, `src/workflow/retention.ts`:13) and where `doctor --fix` calls the sweep (`src/doctor.ts`:1226-1237).
- 2. Checkout roles (`src/checkout-roles.ts`), including the corrupt-file read and write behaviour and the write return values.
- 3. Team revision pin. Finding: the team revision is `RunState.teamPin` (`src/workflow/types.ts`:527), not `base`. `base` is the workspace start commit (`types.ts`:581-582, 585). Both are described.
- 4. `teamai digest --json` (`src/index.ts`:1423-1446, `src/digest-failures.ts`), read by `src/dashboard/self-improvement.ts`.
- 5. Codex project trust (`src/codex-project-trust.ts`, `src/codex-trust.ts`). Finding: `trustCodexProject` has no non-test caller. The live grant path is `trustCodexHooks` through `ensureProjectTrusted`.
- 6. Dry-run allowlist (`src/dry-run-guard.ts`). An unlisted command is refused, but only when `--dry-run` is passed.
- 7. Driver `fleet` refusal (`src/workflow/driver-name.ts`, `src/workflow/runtimes/definitions.ts`, `src/workflow/reserved-drivers.ts`). A `fleet` runtime is valid and is distinct from a driver named `fleet`.

## Counts

- Citations: 251 in total (64 full-path, 187 short-form `module.ts:N`). Counted by regex on the final document. Summary-table entries written as `` `file.ts`:N `` are not counted.
- Citation check: every full-path citation resolves to an existing file with its lines in range. Every short-form citation resolves to a file of that basename, and four basenames (`hooks.ts`, `index.ts`, `locate.ts`, `types.ts`) exist in more than one place; each use was checked against the intended file.
- [not verified] markers: 26 in total, of which 24 open "Not verified" bullets and 2 are inline.
- Non-ASCII characters: 0.

## Modules not covered fully, and why

- Module 1: `publishRunEnd` (`src/workflow/handoff.ts`:800) and its error codes, `withCleanupLock`/`withFileLock` internals, `WorkflowFolder.prune` (`src/workflow/folder.ts`), and `removeRun` and `deleteBranches` internals. Only their call sites and signatures were traced, to keep within the time budget.
- Module 2: the lock's stale-lock handling in `withFileLock` (`src/update.ts`:845), and the callers that choose the role value.
- Module 3: the cleanup of the temporary clone in `withTeamRevision` (`src/workflow/cache.ts`:1027 onward), the body of `remotelyReachableRevision` (`src/utils/team-revision.ts`:30), and callers of `teamCommitReach`.
- Module 4: internals of `ScorerResults.failures` (`src/scorers/results.ts`:752), `FailureLinks`, `rubricLabelsOf`, and `SelfImprovement.plan`.
- Module 5: the app-server transport in `src/codex-trust.ts` and the enclosing function of the `cleanGitDirectoryHooks` call at `src/hooks.ts`:5363.
- Module 6: the `preAction` hook context in `src/index.ts` beyond lines 155-158.
- Module 7: the exact text `workflow` run commands print for `--driver fleet` (the `askedDriver` unknown kind, `src/workflow-commands.ts`:1102-1106), and the `invalid` helper's message prefix (`src/workflow/runtimes/definitions.ts`:112).

No module was left out entirely. Every gap above is also listed as [not verified] in its section of the document.
