# 55 Deep Branches, Round 11
<!-- search-anchor: Deep Branches, Round 11, src/hooks.ts, src/dashboard.ts, src/scorers/cache.ts, src/codex-trust.ts, src/tools.ts, src/session-flow/finished-sessions.ts, src/session-flow/session-work.ts, src/scorers/run-scorers.ts, src/git-hook.ts, src/tool-registry.ts, codex-internal, trustCodexForScope, startDashboard, handleWorkflows, pinScorers, installGitHook, baseToolOf, AGENT_TYPE_ALIASES, codexTrustTools, trustCodexHooks, workflow-runs, loadReportedHistory -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: dashboard on-demand loading, scorer pinning callers, hooks dynamic import, Codex trust for internal tool ids |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (read-only; no command writes to HOME, the team repo, hooks, dashboard, scorers or init). Every `file:line` below was opened with Read or a line-range print unless marked as a grep-only hit in its own text.

## 1. Dashboard module loading (lazy import of hook-related handler)

**Premise check.** The item expects the module at `src/dashboard.ts` around line 329 to serve hook-related handlers. It does not. Line 329 imports `./dashboard/workflow-runs.js`, a workflow-run module. Grep for `hook` in `src/dashboard.ts` finds no hook route; the matches are comments only. Whether a hook-related handler lives in another dashboard file is open: the grep covered `src/dashboard.ts` only, and the matches in `src/dashboard/` were not read as handlers.

**Import form.** Dynamic `await import('./dashboard/workflow-runs.js')`, evaluated at runtime, not a static import.
- Static imports at the top of `src/dashboard.ts` (lines 2-24) do not include `workflow-runs`. Line 25 is `import type { ReportedHistory } from './dashboard/workflow-runs.js';` (type-only, erased at build), `src/dashboard.ts:25`.
- The `startDashboard` function is declared at `src/dashboard.ts:52`.
- The handler `handleWorkflows` is declared at `src/dashboard.ts:306`, inside `startDashboard`.

**When it runs.** Only when a request reaches the workflows route:
- Dispatch: `src/dashboard.ts:737-738` sends `/api/workflows` and `/api/workflows/...` to `handleWorkflows`.
- Route allowlist: `src/dashboard.ts:314-317` (route slice, method, and a 404 for any route not in `['', '/run', '/respond']`).
- The import is at `src/dashboard.ts:329`, after the route and method checks and before the `try` at `src/dashboard.ts:331`. An import failure at 329 is therefore outside that try block.
- Within the same handler, `src/dashboard.ts:333` dynamically imports `./dashboard/judging-health.js`, only in the `route === ''` branch (`src/dashboard.ts:332`).

**Other lazy loads in the same file (read).** `src/dashboard.ts:226` imports `./dashboard/distribution.js` inside the distribution handler (`src/dashboard.ts:217-228`). `src/dashboard.ts:278` imports `./dashboard/workflow-runs.js` again inside `loadReportedHistory` (`src/dashboard.ts:276-279`), so the same module is reached by two dynamic sites.

**Not verified.** Whether Node caches the module after the first request (standard ESM behavior; not traced in code). The handler at 306 is a closure, so every request re-evaluates the import expression, which resolves from the module cache.

## 2. Scorer pinning (`pinScorers`)

**Definition.** `src/scorers/cache.ts:155` `export async function pinScorers(config: LocalConfig, names: Iterable<string>): Promise<Record<string, PinnedScorer>>`. The doc comment at `src/scorers/cache.ts:151-154` says it pins the names that have a valid cached version, and leaves out a name without one and a generated name that holds a colon. `PinnedScorer` is imported from `./pin.js` at `src/scorers/cache.ts:16`.

**Inputs.**
- `config: LocalConfig` and `names: Iterable<string>` (`src/scorers/cache.ts:155`).
- `new Set(names)` dedupes (`src/scorers/cache.ts:158`).

**Per-name logic.**
- A name containing `:` is skipped (`src/scorers/cache.ts:159-160`). The comment on 159 says generated scorers such as `teamai:correctness:<task>` come with the run that lists them.
- `readCache(config, name)` is read at `src/scorers/cache.ts:161`. The name is skipped when there is no entry or `loadCachedScorer(config, name)` returns falsy (`src/scorers/cache.ts:163`).

**Output.** A record keyed by name (`src/scorers/cache.ts:156`). Each pin holds `sourceHash`, `relativePath` and `content` (`src/scorers/cache.ts:164`), plus `teamRevision` when the cache entry has one (`src/scorers/cache.ts:166`) and `files` when present (`src/scorers/cache.ts:168`). The result is written at `src/scorers/cache.ts:169` and returned at `src/scorers/cache.ts:172`.

**Callers (non-test).**
| Caller | Line | Context read |
|---|---|---|
| `src/benchmark/start.ts` | 237 | `pinScorers(config, [...found.scorers, ...task scorers])`; the import is at `src/benchmark/start.ts:14`. Read 232-238. |
| `src/session-flow/finished-sessions.ts` | 162 | Inside `namedScorers` (comment at `src/session-flow/finished-sessions.ts:160`). Read 158-164. Import at `src/session-flow/finished-sessions.ts:10`. |
| `src/session-flow/session-work.ts` | 355 | `sessionScorers`, pins `cachedScorerNames(config)`. Read 352-356. |
| `src/session-flow/session-work.ts` | 385 | `pinsOf`, pins the names it was given. Read 383-386. Import at `src/session-flow/session-work.ts:13`. |
| `src/scorers/judges-here.ts` | 25 | `verifiedScorers` uses `pinned ?? await pinScorers(config, names)`, so a caller-supplied pin skips the call. Read 20-26. Import at `src/scorers/judges-here.ts:5`. |
| `src/scorers/named-subject.ts` | 179 | Pins the team scorers of a demand. Read 176-180. Import at `src/scorers/named-subject.ts:17`. |
| `src/scorers/run-scorers.ts` | 56 | `teamScorersAt`, when `teamPin === undefined`, pins `cachedScorerNames(config)`. Read 52-58. |
| `src/scorers/run-scorers.ts` | 72 | Same function, inside `TeamPin.withTree`, pins the cache of the pinned checkout `at`. Read 70-73. Import at `src/scorers/run-scorers.ts:18`. |

Test files also call `pinScorers` (`src/__tests__/scorers-cache.test.ts`, `src/__tests__/finished-sessions.test.ts`). Those are grep-only hits and are not cited by line.

**Not verified.** `loadCachedScorer` and `readCache` internals (not read). `cachedScorerNames` (`src/scorers/cache.ts:143-149`) was read and only lists names with a valid cache.

## 3. Dynamic import of `git-hook.js` in `hooks.ts` (around line 5690)

**Module.** `src/hooks.ts:5690` is `const { installGitHook } = await import('./git-hook.js');`. `installGitHook` is exported at `src/git-hook.ts:227`. Grep for `git-hook` in `src/hooks.ts` finds only the doc comment at `src/hooks.ts:5683` and the import at `src/hooks.ts:5690`, so `hooks.ts` has no static import of the module.

**Why it is dynamic.** No comment at the import explains it. The doc comment above the function (`src/hooks.ts:5683-5687`) describes the purpose and says installation errors propagate. The reason for lazy loading is not stated in the code. I read `src/git-hook.ts` imports at lines 24-33 (`./builtin-hooks.js`, `./workflow/worktree.js`, and others), and none of them is `./hooks.js`, so a direct cycle is not shown. The other dynamic imports in `hooks.ts` follow the same pattern (e.g. `src/hooks.ts:916`, `src/hooks.ts:1375`, `src/hooks.ts:3400`, `src/hooks.ts:4423`, `src/hooks.ts:5009`), all found by grep and not read.

**Function that uses it.** `installProjectGitHook` (`src/hooks.ts:5688`).
- It returns early unless `localConfig.scope === 'project'` and `projectRoot` is set (`src/hooks.ts:5689`).
- It calls `installGitHook(localConfig.projectRoot, opts)` in a `try`, and wraps any error in a new `Error` that tells the member to run `teamai pull` (`src/hooks.ts:5691-5697`, read through 5700).
- Callers, both in `reconcileTeamHooksForConfig` (`src/hooks.ts:5275`):
  - `src/hooks.ts:5327` in the dry-run branch, `installProjectGitHook(localConfig, { dryRun: true })`, guarded by `!opts.removeAll`.
  - `src/hooks.ts:5495`, the write path, `installProjectGitHook(localConfig)`, guarded by `!opts.removeAll`. The comment at `src/hooks.ts:5493-5494` says this runs last so that agent hooks are written before a failing repository write reaches the caller.

**Not verified.** The content of `installGitHook` (`src/git-hook.ts:227-...`) beyond its signature.

## 4. Trust for `codex-internal` and `tcodex`

**Trust gate set.** `src/hooks.ts:244` `const CODEX_TRUST_GATE_TOOLS = new Set(['codex']);`. Its doc comment at `src/hooks.ts:236-243` says only the public Codex trust-gates non-managed hooks and that `codex-internal` and `tcodex` are "intentionally excluded". The helper `isCodexTrustGatedTool` (`src/hooks.ts:250-252`) returns `CODEX_TRUST_GATE_TOOLS.has(baseToolOf(tool))`.

**Base resolution.** `baseToolOf` is at `src/tool-registry.ts:76-78` (`toolOf(name)?.base ?? name`). The registry resolves a shipped id to itself: `packages/tool-core/src/registry.ts:96-98`. An instance returns its `extends` value (`registry.ts:96`), and a shipped id returns `base: name` (`registry.ts:98`). So `baseToolOf('codex-internal')` and `baseToolOf('tcodex')` return their own ids, and the gate does not match, unless a declared instance uses one of those names.

**Tool ids.** Both are shipped ids.
- `src/tools.ts:20` (`'codex-internal'`) and `src/tools.ts:23` (`'tcodex'`) are in `TOOL_IDS`.
- `src/tools.ts:70` and `src/tools.ts:73` map them to `BUILT_IN_FACTS.codex.tools[...]`.
- Their home directories are in `packages/tool-codex/src/definitions.ts:69-70` (`home: { dir: '.codex-internal' }`) and `packages/tool-codex/src/definitions.ts:112-113` (`home: { dir: '.tcodex' }`).
- `src/types.ts:494-496` says the two run the same Codex from their own home root and take the codex shape. Their paths are at `src/types.ts:498-502` and `src/types.ts:512-516`.
- A separate map, `AGENT_TYPE_ALIASES` in `src/utils/tool-names.ts:33-36`, maps `tcodex` and `codex-internal` to `codex` for agent typing. It is not used by the trust path. Its call sites are outside this note (`AGENT_TYPE_ALIASES` is at `src/utils/tool-names.ts:33-41`).

**Which pass covers which tool.** `codexTrustTools()` (`src/hooks.ts:2851-2853`) returns `[CODEX_TOOL_ID, ...instances]`, where instances are `toolInstancesFor('use')` entries with `kind === 'instance'` and `baseToolOf(name) === CODEX_TOOL_ID`. A shipped `codex-internal` or `tcodex` is not an instance, so it is not in the list. `toolInstancesFor('use')` returns the loaded instance table (`src/tool-registry.ts:54-66`, with `instanceTable` set at `src/tool-registry.ts:40-41`).

**Trust application chain.**
1. `trustCodexForScope` (`src/hooks.ts:4999`) builds targets with `codexTrustTargetsOfScope` (`src/hooks.ts:4926-4934`), which calls `codexTrustTools()` (`src/hooks.ts:4931`).
2. `codexTrustTargets` (`src/hooks.ts:4851`) returns `null` when the tool has no `settings` path (`src/hooks.ts:4861`).
3. For each target, `trustCodexHooks` (`src/codex-trust.ts:586`) asks `codex app-server` to trust the hook hashes. `src/hooks.ts:5029` is the call in `trustCodexForScope`. Its doc comment is `src/codex-trust.ts:18-27`, which states that the public Codex gates non-managed hooks.

**Trust value.** The `trusted_hash` written for each hook is the `currentHash` Codex reported for it: `trustCodexHooks` writes it at `src/codex-trust.ts:612` and `keepCodexHookTrust` at `src/codex-trust.ts:689`. teamai never recomputes the hash (`src/codex-trust.ts:22-26`), and how Codex checks the stored value at run time is outside this code.

**Write path.** `editCodexHookFile` (`src/hooks.ts:2748`) checks `!isCodexTrustGatedTool(tool)` at `src/hooks.ts:2809`. When the tool is not gated, it writes the file and returns at `src/hooks.ts:2812`. The trust bookkeeping and withdrawal are skipped for `codex-internal` and `tcodex`.

**Agent hooks.** `src/local-agent.ts:5705` sets `codexTrust` only when `isCodexTrustGatedTool(tool)` is true, so agent hooks for these two tools skip trust.

**Callers of `trustCodexForScope`** (all read): `src/pull.ts:4939`, `src/init.ts:1214`, `src/hooks-cmd.ts:162`, `src/uninstall.ts:4337`, `src/bootstrap.ts:326`.

**Result.**
- `codex` (public) gets a trust pass through `trustCodexForScope` and writes go through the trust bookkeeping.
- `codex-internal` and `tcodex` get no trust pass and no trust bookkeeping on write, per the gate set at `src/hooks.ts:244`.
- A team-declared instance whose base is `codex` is trusted (`src/hooks.ts:2851-2853`).

**Not verified.**
- That the internal builds lack the trust gate. The code comment at `src/hooks.ts:240` asserts it, and I did not test a build.
- Whether a declared instance can reuse the name `codex-internal` or `tcodex`. The instance table lookup (`packages/tool-core/src/registry.ts:96`) checks instances first, so a collision would make `baseToolOf` return `codex`. where instances are loaded is outside this note.
- The test fixture `src/__tests__/codex-trust.test.ts:43` declares a `codex-internal` settings path. I did not read the assertions that use it.
