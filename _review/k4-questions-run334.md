# teamai validation questions, run 334

Method: the candidate files were chosen with `random.Random(334).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Chosen files: `src/command-shell.ts`, `src/env-commands.ts`, `src/import-org.ts`, `src/init.ts`, `src/local-agent.ts`, `src/push.ts`, `src/tool-home-record.ts`, `src/update.ts`. Six of the eight produced questions; `src/local-agent.ts` and `src/push.ts` produced none.

## Questions

1. Which module exports `commandShell`, and what does it do?
2. Which module exports `envAdd`, and what does it do?
3. Which module exports `resolveInitScope`, and what does it do?
4. Which module exports `nextToolHomes`, and what does it do?
5. Which module calls `recordToolHomes`, other than its own file?
6. Which module calls `importFromOrg`, other than its own file?
7. Which inputs does `resolveInheritUserScope` refuse, and what does it return for an allowed input?
8. Where is `INIT_RECORDS` defined, and what does it hold?
9. What does `resolveActiveProjects` return or throw when a `--project` flag is given but the team repo has no `manifest/projects.yaml`?
10. What does `envUnset` report when the key has no stored value and `--dry-run` is not set?
11. How many seconds may the npm install step in `doUpdate` run before it is timed out?
12. What timeout does `refreshTeamRepo` apply to its team-repo pull, and after how many seconds does it give up?

## Answer key (writer's key; not given to the answering agent)

Q1: `commandShell` is exported from command-shell.ts. Off Windows it returns `{ shell: true, env }`. On Windows it looks up Git Bash once via `findGitBashWindows` and caches the result in `gitBash`, warns and falls back to cmd.exe when none is found, and otherwise returns the Git Bash path as `shell`. | Sources: command-shell.ts:12-13, command-shell.ts:15-18, command-shell.ts:22
Q2: `envAdd` is exported from env-commands.ts and adds or updates an env variable in the team repo's env.yaml, or declares a secret when `secret` is set (via `declareSecret`). It rejects an invalid key, a secret given a value, and a variable given no value. It refreshes the team repo first, writes env.yaml, and tells the user to run `teamai push` because changes are deferred. | Sources: env-commands.ts:424, env-commands.ts:434, env-commands.ts:438-443, env-commands.ts:449-454, env-commands.ts:461, env-commands.ts:463-466, env-commands.ts:549, env-commands.ts:553
Q3: `resolveInitScope` is exported from init.ts. With an explicit scope it parses it, and it throws when the scope is project and the cwd is the home directory. With no scope it returns project scope rooted at cwd, or user scope with a `fallbackReason` when cwd is the home directory. | Sources: init.ts:727, init.ts:736-751, init.ts:739-744, init.ts:754-768
Q4: `nextToolHomes` is exported from tool-home-record.ts and computes the tool-home record from the host environment. When `by` is `init` and a tool's variable is set blank, it drops that record and returns a change with `dir: null`. Otherwise it records a moved home, unless the kind's rule (`INIT_RECORDS` or `PULL_RECORDS`) forbids replacing an existing record, the home does not exist, or an instance's dir is the user's home. | Sources: tool-home-record.ts:46-50, tool-home-record.ts:55-61, tool-home-record.ts:66-68, tool-home-record.ts:71-77, tool-home-record.ts:83
Q5: init.ts calls `recordToolHomes('init')` inside `initHttp` at init.ts:1120. pull.ts also calls it, with `'pull'`, at pull.ts:1987; that call was found by Grep and pull.ts was not read. | Sources: init.ts:1120, pull.ts:1987 (Grep), tool-home-record.ts:123
Q6: import.ts calls `importFromOrg` at import.ts:110; that call was found by Grep and import.ts was not read. `importFromOrg` is defined at import-org.ts:157. | Sources: import.ts:110 (Grep), import-org.ts:157
Q7: `resolveInheritUserScope` throws `--inherit-user-scope can only be used with workspace scope.` when `requested` is true and `scope` is not `'project'`. For any other non-project scope it returns `undefined`. For scope `'project'` it returns `requested ?? existing`. | Sources: init.ts:777-789, init.ts:782-784, init.ts:786, init.ts:788
Q8: `INIT_RECORDS` is a module-level `Readonly<Record<EnvToolHome['kind'], RecordRule>>` in tool-home-record.ts. It maps `own` to `{ replacesRecord: true, needsExistingHome: false }`, `xdg` to `{ replacesRecord: true, needsExistingHome: true }`, and `platform-default` to `{ replacesRecord: false, needsExistingHome: true }`. The sibling constant `PULL_RECORDS` is `{ replacesRecord: false, needsExistingHome: true }`. | Sources: tool-home-record.ts:11, tool-home-record.ts:20-26
Q9: `resolveActiveProjects` throws `--project given but no projects manifest (manifest/projects.yaml) exists in the team repo.` It only reaches that throw when the flag names at least one id. With no flag it returns `{ projects: [] }` before it reads any manifest. | Sources: init.ts:595-606, init.ts:608-614
Q10: `envUnset` logs an info line, `<key> has no <value>. Nothing was changed.`, through `hasNoValue`, and it does not set `process.exitCode`. The same line is printed under `--dry-run` when the stored key is absent. In the real run, the store-update callback returns `null` when no stored name matches, and the `'unchanged'` case calls `hasNoValue`. | Sources: env-commands.ts:206, env-commands.ts:214, env-commands.ts:221, env-commands.ts:226-227
Q11: The eight files do not settle this. `doUpdate` passes `timeout: INSTALL_TIMEOUT` to the npm install, but `INSTALL_TIMEOUT` is imported from `./update-policy.js`, which is not among the eight files, so its value is not in the source. The actual duration also depends on the registry and the network at run time. | Sources: update.ts:12, update.ts:1404-1405
Q12: The eight files do not settle this. `refreshTeamRepo` calls `pullRepo` with only the repo path and no timeout option, so any limit would live in `utils/git.js`, which is not among the eight files. The pull's duration also depends on the member's network and the size of the repo. | Sources: env-commands.ts:748, env-commands.ts:752-753
