# teamai-cli Error Code Component Map
<!-- search-anchor: error code, error mapping, error code ownership, InvalidParameter, driver_running, copy_busy, runtime_exited, RepoNotFoundError, troubleshooting direction -->

## 🤖 AI Quick Reference
| Dimension | Key Information |
|-----------|-----------------|
| Document scope | Answers the retrieval question "which module owns this error, and where do I start debugging it?" |
| Core value | Owner for each error string, status and class; external signal to internal code mapping; how each component reports failure to its caller. |
| Key fact | teamai defines no numeric error-code ranges. It uses three styles: snake_case string codes (workflow, tools, runtimes), HTTP status with a JSON `error` text (dashboard), and typed error classes or thrown English messages (providers, shared helpers, CLI). Every CLI command error leaves as one stderr line with exit 1 (13 §Business rules BR-06). |
| Use cases | Mapping a message from a member's log to a component, finding the file that emits a code, mapping a platform error (for example GitHub "not found") to the internal class. |

Labels: `[E]` EXTRACTED, the code or a component document states it (1.0). `[I:x]` INFERRED with score x. `[A:x]` AMBIGUOUS with score x.

Basis: `13 §Business rules` is `13_CLI_Core_Design.md`. `path:line` is repository code at commit 56fabd9e.

## Error code range allocation
teamai has no range scheme. The table lists each style, its owner, and where it appears.

| Style | Pattern | Owning component | Example | Source |
|---|---|---|---|---|
| Snake_case string codes | `lower_snake` in a JSON envelope or a thrown `code` | C3 (workflow), C9 (tools), C10 (runtimes) | `driver_running`, `copy_busy` | 08 §Error codes, 04 §Interface |
| Process exit status with one stderr line | exit 1 | C1 (CLI core) | any command failure | 13 §BR-06 [E] |
| HTTP status plus JSON `error` text | 400, 403, 404, 405, 500 | C4 (dashboard) | `{"error":"Unknown workspace"}` | 12 §Error responses |
| Typed error classes | class name, sometimes carrying data | C6, C7, C9, C12 | `RepoNotFoundError`, `GitStalledError` | 03 §Contract, 01 §Interface |
| Thrown English message, no code | `Error(message)` | C2, C6, C7, C10, C11 | `No API key configured...` | 07, 03, 06, 05, 09 |
| Child process failure reason | text from child exit | C10 | `it exited with status N` | 05 §Common issues |
| Teamai-bug errors | thrown when a shipped default is broken | C11 | `is not a valid workflow folder` | 02 §Interface |

No string code is claimed by two components in the documents. Two codes sit on a boundary and are noted in the owner table below.

## Internal error owner table

### Workflow and runtime codes
| Code | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| `driver_running` | C3 | Another local driver holds the run lock | `src/workflow/drivers/local/local-driver.ts:500-503` | Check `runs/<id>.lock` holder; resume after it exits | 08 §Common issues [E] |
| `wrong_attempt` | C3 | `workflow next --attempt` names an attempt the run no longer leases to this driver | `src/index.ts:904-906` (option text) | Re-run `workflow next` without `--attempt` | 08 §Interface [E] |
| `runtime_not_accepted` | C10 (acceptance in `locate.ts`) | A team runtime is not accepted on this machine; an unattended run fails | `src/index.ts:885` (option text), `src/workflow/runtimes/locate.ts:499` | Accept the runtime or use a built-in one | 05 §Data Flow, 08 §Error codes [E, boundary C3/C10] |
| `runtime_not_found` | C10 | Driver names `use: skill` or `use: host`, or a name no layer defines | `src/workflow/runtimes/locate.ts:305-311`, `:331` | Use `tools`, or define the runtime under `runtimes/` | 05 §Common issues [E] |
| `runtime_exited` | C10 | External runtime could not start, or exited | `src/workflow/runtimes/stdio.ts:377-379` | Check the binary on PATH and the marker `entry` | 05 §Monitoring, 08 [E, boundary C3/C10] |
| `tool_unsupported` | C9 (emitted in C10 code) | A step names a tool with no launch profile | `packages/runtime-tools/src/step.ts:108` | Tool's `launch` must not be `none`; id must be in `STEP_LAUNCH_ADAPTERS` (`src/tools.ts:52`) | 04 §Common issues [E] |
| `tool_unavailable` | C9 | Target platform cannot be written or probed (`ToolUnavailableError`) | `src/session-flow/agent-session.ts:358` | Platform is read-only or missing; see the read-only list | 04 §Interface [E] |
| `copy_busy` | C9 | Another copy of the same session holds the lock file | `src/session-flow/agent-session.ts:332` | Wait, or remove the stale lock file named in the message | 04 §Common issues [E] |
| `write_failed` | C9 | `writeSession` threw; partial copy deleted with `deleteSession` | `src/session-flow/agent-session.ts:372-377` | Read the platform error that follows | 04 §Interface [E] |
| `ToolUnavailableError` read-only variants | C9 | Hermes, Copilot, Muse, Pi throw from `writeSession`; Agy throws `READ_ONLY` | `packages/tool-hermes/src/session-adapter.ts:266-267`, `packages/tool-copilot/src/session-adapter.ts:218-219`, `packages/tool-muse/src/session-adapter.ts:255-256`, `packages/tool-pi/src/session-adapter.ts:406-407`, `packages/tool-agy/src/session-adapter.ts:232-233` | Copy to a writable platform instead | 04 §Common issues [E] |

### Hook and dispatch
| Code or signal | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| (no code) handler failure | C5 | Failing handler is isolated; host sees no error code; the failure goes to `debug.log`, and to the console only under `--verbose` | `src/hook-dispatch.ts`, `src/hook-dispatch-cli.ts:442` | Read `~/.teamai/debug.log` | 10 §Error codes [E] |
| `hook-dispatch: unexpected error` | C5 | An error escaped the dispatch pass: a warning on stderr (none for a git hook) and a line in `debug.log` | `src/hook-dispatch-cli.ts:707-710` | Read the warning or `~/.teamai/debug.log` | 10 §Error codes [E] |
| Stale `TodoWrite` matcher entry | C5 | Old entry still runs until next pull | `src/hook-fast-path.ts:107` | Run pull | 10 §Common issues [E] |
| Hook timeout | C5 | Handler exceeded its budget (4500 ms foreground, others per row) | `src/hook-handlers.ts:74-109` | Raise the row budget or make work background | 10 §Configuration [E] |

### Pull and resource sync
| Message or condition | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| `--team-ref cannot be previewed: a dry run would show the workspace's current team revision` | C2 | Refused combination | `src/pull.ts:3790` | Drop `--dry-run` or `--team-ref` | 07 §Error messages [E] |
| `No API key configured. Re-run teamai init --http <url> --token <key> or set TEAMAI_API_TOKEN.` | C2 | http team repo with no key | `src/pull.ts:183` | Set the token | 07 §Error messages [E] |
| Partition sync lock timeout | C2 | Inline pull waited 60 s for the lock | `src/pull.ts:138`, `:3880` | Retry after the other writer ends | 07 §Exception handling [E] |
| Copy with no ledger record kept, not overwritten | C2 | Not an error; a deliberate keep | `src/resources/delivered-copies.ts:16-23` | Remove the copy by hand if unwanted | 07 §Exception handling [E] |
| `Refusing ...` on symbolic link | C7 (see below) | Refused link write | `src/codebase-extract.ts:829` | Replace the link with a regular file | 06 §Common issues [E] |

### CLI core
| Message or condition | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| Any command error, one stderr line | C1 | Caught by `reportCommandError`; exit 1; stack to `debug.log` | `src/index.ts:91-98`, `:2728` | Read `debug.log` for the stack | 13 §BR-06 [E] |
| `NotInitializedError` message | C1 (class in `src/config.ts`) | Command needs a team | `src/index.ts:66-79` | Run `teamai init` | 13 §BR-10 [E] |
| `Auto-migration failed` | C1 | Legacy checkout migration failed; source intact | `src/index.ts:186-190`, `:188` | Run the command again | 13 §Common issues [E] |
| `--dry-run` refused | C1 | Command has no preview (`dryRunRefusal`) | `src/index.ts:157-158`, `src/dry-run-guard.ts` | Drop the flag | 13 §BR-03 [E] |
| Queued learning blocks command in linked worktree | C1 | Learning queued in a worktree | `src/index.ts:199-203` | Move the queue first | 13 §BR-11 [E] |
| `Current working directory is unavailable` | C1 | Startup failure | `src/index.ts:175` | Restore the working directory | 13 §Monitoring [E] |
| `command not found` for hidden command | C1 | Hidden internal command | 13 §Common issues 7 | Not an error to fix; internal command | 13 [E] |

### Dashboard HTTP
| Status and body | Owning component | Condition | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| 403 `Write requests must come from the local dashboard.` | C4 | Non-GET request fails `isLocalWrite` | `src/dashboard.ts:505-509` | Use the page itself | 12 §BR-01/BR-02 [E] |
| 403 `Answer HITL requests from the dashboard page.` | C4 | `/api/workflows/respond` without `Origin` | `src/dashboard.ts:362` | Answer from the page | 12 §BR-07 [E] |
| 400 `{"error":"Unknown workspace"}` | C4 | `?workspace=` names no workspace | `src/dashboard.ts:520-526` | Reload after the 30 s workspace TTL | 12 §Error responses [E] |
| 400 `{"ok":false,"error":"invalid_json"}` | C4 | Exclusion body is not JSON | `src/dashboard.ts:853` | Send JSON | 12 §Error responses [E] |
| 400 `invalid_request` | C4 with C2 config | Body fails `SkillExclusionRequestSchema` or no workspace config | `src/dashboard.ts:863` | Check the body and the workspace config | 12 §Error responses [E] |
| JSON result `unknown_skill` | C2 (resource lookup, via C4) | Skill name not known to the workspace | `setSkillExclusion` result, `src/dashboard.ts:836-900` | Check the skill name | 12 §Flow A [E] |
| 404 and 405 `Not supported.` | C4 | Unknown sub-route or wrong method | `src/dashboard.ts:221,318,324,387,431,464` | Use the documented route | 12 §Error responses [E] |
| 500 `Internal error` | C4 | Unhandled route error; detail to debug log | `src/dashboard.ts:1019` | Read `debug.log` | 12 §BR-08 [E] |
| `Port N is already in use` and exit 1 | C4 | `EADDRINUSE` on 127.0.0.1 | `src/dashboard.ts:1026-1031` | Use `--port` | 12 §Common issues 1 [E] |

### Providers (git hosts)
| Message or class | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| `Cannot create PR: gh CLI is not installed and GITHUB_TOKEN is not set.` | C6 | No GitHub PR path | `src/providers/github/gh-cli.ts:570-582` | Install `gh` or export `GITHUB_TOKEN` | 03 §Interface [E] |
| `GitLab authentication unavailable. Set GITLAB_TOKEN ...` | C6 | No GitLab token | `src/providers/gitlab/gitlab-api.ts:117-119`, `:175` | Set a token variable | 03 §Interface [E] |
| `Detected self-hosted GitLab at <url>. Set GITLAB_URL=<url> ...` | C6 | Host probe found a self-hosted GitLab | `src/providers/registry.ts:131-137` | Set `GITLAB_URL`, run init again | 03 §Common issues 2 [E] |
| `Automatic repository creation is not supported for generic Git hosts. Create the repository first.` | C6 | Generic git provider | `src/providers/git/index.ts:117-121` | Create the repo by hand | 03 §Common issues 4 [E] |
| `Automatic pull/merge request creation is not supported for generic Git hosts.` | C6 | Generic git provider | `src/providers/git/index.ts:123-127` | Open the PR by hand | 03 §Common issues 4 [E] |
| `gf CLI download integrity check failed (mirror advertised no SHA-256 digest)` | C6 | Install refused, fail closed | `src/providers/tgit/gf-cli.ts:238`, digest mismatch `:248` | Check the mirror | 03 §Common issues 5 [E] |
| `RepoNotFoundError` | C6 | Repo not found on platform | `packages/provider-core/src/contract.ts:91-120` | Check the URL | 03 §Error classes [E] |
| `OrganizationNotFoundError` (carries `createUrl`) | C6 | Org missing | `contract.ts:91-120` | Create the org at `createUrl` | 03 §Error classes [E] |
| `RepoCreatePermissionError` (carries `createUrl`) | C6 | No permission to create | `contract.ts:91-120` | Ask for permission | 03 §Error classes [E] |

### Shared helpers
| Class or message | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| `GhRepoNotFoundError` mapped to `RepoNotFoundError` | C6 | Adapter-level mapping | `src/providers/github/index.ts:45-56` | Same as RepoNotFoundError | 03 §Error classes [E] |
| `GitStalledError` | C12 | Git produced no output for `gitBlockTimeoutMs()` (30 s default) | `src/utils/git.ts:384` | Raise `TEAMAI_INIT_PUSH_TIMEOUT_MS` | 01 §Interface [E] |
| `NotRegularFileError` | C12 | Path is a link, FIFO, directory, device or socket | `packages/shared/src/regular-file.ts:39` | Replace with a regular file | 01 §Common issues 3 [E] |
| `RefusedWriteError` | C12 | Write refused by a guard | `src/utils/fs.ts:136` | Check the guard's reason | 01 §Interface [E] |
| `ImportLockHeldError` | C12 (used by C7) | Another import holds the lock | `src/utils/import-lock.ts` | Wait for the other import | 01 §Interface [E] |
| `Command timed out after Nms` (credentials redacted) | C12 | `execCommand` deadline (default 120 s) | `packages/shared/src/exec.ts:79-82` | Pass a larger `timeoutMs` | 01 §Flow 1 [E] |
| Throw when no home resolves (message text not quoted in 01) | C12 | `memberHome()` finds no `HOME`, `USERPROFILE` or `homedir` | `packages/shared/src/home.ts:67-72` | Set `HOME` | 01 §Common issues 4 [E] |

### Import and codebase knowledge
| Message | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| `Directory not found: <path>` | C7 | `--dir` path missing | `src/import.ts:248` | Check the path | 06 §Common issues [E] |
| `<RUN_DIR> is not set. teamai import stage is a step of a teamai-import-from-repo run` | C7 | `stage` run outside its workflow | `src/import-from-repo.ts:183` | Run through the workflow | 06 §Interface [E] |
| `Refusing to write source manifest through a symbolic link` | C7 | Manifest is a symlink | `src/codebase-extract.ts:829` | Replace with a regular file | 06 §Common issues [E] |
| Refused: evidence of another source | C7 | Slug owned by another checkout | `src/import-codebase.ts:236-245` | Import from a directory with another name, or remove the old evidence | 06 §Common issues [E] |

### Sessions and scoring
| Condition | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| Agent session refused `teamai score` | C8 | Agent sessions may not start a score (`insteadOf`) | `src/score-commands.ts:295` | Person runs it in a terminal | 09 §Common issues [E] |
| Try run stores nothing | C8 | `store: false` input | `workflows/teamai-score.yaml:20` | Expected for try runs | 09 §Common issues [E] |
| `score --drain` exit 1 | C8 | A judgment or publish failed | `src/score-drain.ts:472-473` | Read the per-kind line | 09 §Monitoring [E] |

### Runtime child process
| Message | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| `Runtime <name> serves runtime protocol 1 only when teamai starts it` | C10 | Binary run by hand | `packages/runtime-kit/src/serve.ts:116` | Run it as a driver runtime | 05 §Common issues [E] |
| `Step runtime "<name>" could not start` | C10 | Missing binary or wrong marker `entry` | `src/workflow/runtimes/stdio.ts:379` | Check PATH and `locate.ts:40-45` | 05 §Common issues [E] |
| `it exited with status N` or `it was killed by SIGNAL` | C10 | Child ended | `src/workflow/runtimes/stdio.ts:388` | Read the stderr tail | 05 §Flow [E] |
| Non-protocol output on stdout | C10 | Runtime wrote a non-protocol line; teamai stops it | `packages/runtime-kit/src/serve.ts:122-123` | Move logs to stderr | 05 §Interface [E] |
| `still ran <type> <op> 15 s past the attempt's deadline` | C10 | Cancel warning | `src/workflow/runtimes/stdio.ts:365` | Check the runtime's op timing | 05 §Monitoring [E] |

### Default resources
| Message | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| `teamai's default ${relativePath} is not a valid workflow folder` | C11 (teamai bug) | Shipped workflow fails to parse | `src/default-workflows.ts:47` | Report as a teamai bug | 02 §Interface [E] |
| `ships ... as an executable file` | C11 | Executable bit on Windows drop | `src/default-workflows.ts:51-57` | Report as a teamai bug | 02 §Interface [E] |
| `does not parse`, `does not start with teamai-`, `does not read its files` | C11 | Shipped file is broken | `src/default-workflows.ts:62,64,70` | Report as a teamai bug | 02 §Interface [E] |
| `teamai's default folder ${dir} cannot be read` | C11 | Shipped folder missing | `src/default-folders.ts:399` | Reinstall the package | 02 §Interface [E] |
| Hook parameter out of range | C11 (contract) / C5 (use) | Value outside `PARAMS` range | `src/default-folders.ts:67-92` | Fix the value in `params.yaml` | 02 §Common issues 3 [E] |
| Team scorer refused by the scorer sync | C11 contract, C8 scorer sync enforces (run by pull and by workflow start) | Scorer reads a variable not in `VARIABLES` | `src/default-scorers.ts:35`, `:23-27` | Use the allowed variables | 02 §Common issues 2 [E] |

### Dev and verification
| Message | Owning component | Meaning | Emitted at | Troubleshooting direction | Source |
|---|---|---|---|---|---|
| `Unknown verb` | C13 | Verify dispatcher | `scripts/verify/verify.ts:188` | Run `npm run -s verify -- help` | 11 §Interface [E] |
| World creation refused on Windows | C13 | `createWorld` refuses | `scripts/verify/world.ts:362` | Use another OS; say so in PR | 11 §Common issues 2 [E] |
| `world.json` lock error after 30 s | C13 | Live holder still writing | `scripts/verify/world.ts:514` | Wait or find the holder | 11 §Common issues 7 [E] |
| `make a new world` warning | C13 | Checkout moved after world built | `scripts/verify/verify.ts:32` | Create a new world | 11 §Common issues 1 [E] |

## External to internal error mapping
Where a platform or the OS reports a condition, the table gives the internal code or class that teamai produces, and the owner.

| External signal | Source system | Internal code or class | Owner | Degradation or next step | Confidence |
|---|---|---|---|---|---|
| `gh` not on PATH and no token | GitHub CLI and REST | `Cannot create PR ...` message | C6 | Install `gh` or set `GITHUB_TOKEN` | E |
| GitHub repo not found | api.github.com via `gh` | `GhRepoNotFoundError` mapped to `RepoNotFoundError` | C6 | Caller decides; push surfaces it | E (03 §Error classes) |
| GitLab missing token | GitLab REST | `GitLab authentication unavailable` | C6 | Set `GITLAB_TOKEN` | E |
| Unknown GitLab host | Host probe at `src/providers/gitlab/probe.ts:68` | `Detected self-hosted GitLab ...` | C6 | Set `GITLAB_URL` | E |
| Org not found on platform | Platform API | `OrganizationNotFoundError` with `createUrl` | C6 | Create at `createUrl` | E |
| No create permission | Platform API | `RepoCreatePermissionError` with `createUrl` | C6 | Ask an admin | E |
| Mirror digest missing or wrong | `mirrors.tencent.com` download | gf install integrity error | C6 | Fail closed; check mirror | E |
| Git stops responding on a remote | git binary | `GitStalledError` | C12 | Raise timeout; process tree is killed | E |
| Connection reset by server on fetch | Network | `ignoreTypeOfServiceRefusal` (`src/index.ts:121`) suppresses an unsupported `setTypeOfService` error; a server reset fails only that request | C12, C1 | Per request only (13 §BR-08) | E |
| Git prompts for credentials | git | Non-interactive env sets `GIT_TERMINAL_PROMPT=0` | C12, C1 | Fails rather than blocks (13 §BR-07) | E |
| http team repo has no key | teamai config | `No API key configured` | C2 | Set `TEAMAI_API_TOKEN` | E |
| Sandbox provider child exits | Container or sandbox process | `it exited with status N` | C10 | Read stderr tail (4000 chars) | E |
| Sandbox runtime binary missing | PATH | `Step runtime could not start`, `runtime_exited` | C10 | Check PATH and marker | E |
| AI tool CLI missing for a step | Local tool install | `tool_unavailable` or `tool_unsupported` | C9 | Check the tool's launch profile | E |
| Port 3721 taken | OS bind | `Port ... already in use`, exit 1 | C4 | Use `--port` | E |
| Browser request with no Origin | Browser | 403 on respond | C4 | Use the dashboard page | E |

Platform calls that fail are swallowed on purpose in one place. `src/push-file.ts:345` catches PR lookup failures with `.catch(() => undefined)` (03 §Monitoring) [E]. Other callers rethrow.

## Failure reporting policy by component
| Component | Policy | Caller sees | Source |
|---|---|---|---|
| C1 CLI core | Catch-all at `program.parseAsync`; one line; exit 1 | Stderr line | 13 §BR-06 [E] |
| C2 Resource sync | Thrown messages from pull; handler failures stop the item | Pull output | 07 §Exception handling [E] |
| C3 Workflow engine | Envelope with `kind` and code; failure written as envelope when `--json` | JSON envelope | 08 §Flow B [E] |
| C4 Dashboard | Route catch logs with `log.debug`, answers a generic message | HTTP status and text | 12 §BR-08 [E] |
| C5 Hooks | Per-handler timeout and isolation; host output only from foreground | Handler failures: no error code to host (debug.log; console only under `--verbose`). Escaped error: stderr warning (`src/hook-dispatch-cli.ts:708`) | 10 §Error codes [E] |
| C6 Git providers | Throw typed errors; lookups optional at caller | Thrown message | 03 §Monitoring [E] |
| C7 Codebase knowledge | Refusal messages; staging root removed unless evidence | Workflow step failure | 06 §Core flows [E] |
| C8 Sessions and scoring | Drain exit status 1 only on judgment or publish failure | Exit 1 | 09 §Monitoring [E] |
| C9 Tool adapters | Error code returned; partial copy removed | `status: failed` plus code | 04 §Interface [E] |
| C10 Runtimes | Failed request answered, so teamai never waits on a missing reply | Failure reply | 05 §Child side [E] |
| C11 Default resources | Teamai-bug thrown errors | Crash with message | 02 §Flow [E] |
| C12 Shared utilities | Log writes swallow I/O errors; timeouts reject | Caller-specific | 01 §Exception handling [E] |
| C13 Dev and verification | Exit code and one-line message | Shell exit | 11 §Interface [E] |

## Gaps
- Structured error codes are absent in C1, C2, C6, C7, C8, C11 and C12. Callers match on class or text. A message change is a breaking change for any caller that matches text. Not a finding in the documents, recorded here for G7.
- Two codes sit across the C3 and C10 boundary (`runtime_not_accepted`, `runtime_exited`). Their owner is claimed by both documents (see G1 D6).
- `tool_unsupported` is emitted from C10 code and documented under C9 (04). The owner is C9 by document, C10 by location.
