# Unverified log 18: CLI behaviour, machine and hooks

- Document: /Users/blackened-blue/Desktop/codespaces/knowledge/18_CLI_Behaviour_Machine_and_Hooks.md
- Code: /Users/blackened-blue/Desktop/codespaces/teamai-cli at 56fabd9e8e7493efc140133ed095131e6ef26f8f (read only; no command run, no write to the repository, ~/.teamai, or the team repo)
- Legend at line 26 explains the marker and is not a claim, so it is not counted.

## Counts

- Markers before: 34 claim markers on 33 lines (line 131 holds two).
- Markers resolved: 23.
- Markers still open: 11.

## Resolved (one line per marker: claim, then the citation read)

- L101, rules/agents/MCP paths: `removeItem` at rules.ts:666, agents.ts:1118, mcp.ts:414; rules at `rules/<name>.md` and `rules/<ns>/` (rules.ts:670, :662-664); agents at `agents/` with `<ns>/` copies (agents.ts:1121, :1115-1116); MCP at `mcp/<ns>/mcp.yaml` or the root file (mcp.ts:409-410).
- L106, self mode and dry run directory: dry run uses an OS-temp preview clone (remove.ts:57-58; reports-branch.ts:494); non-dry-run self mode uses `<repo.localPath>/knowledge-wt` (remove.ts:59-60; reports-branch.ts:307-308; types.ts:3808).
- L131, install locations: npm runs in context.cwd, `--global` for global specs (npm.ts:264-266, :243); Claude runs with cwd context.cwd (claude-plugin.ts:278, :297). Final directories are chosen by npm and the Claude CLI, not this repo.
- L131, adapter dry-run handling: npm logs and returns the local snapshot without executing (npm.ts:249-256); Claude logs and returns an empty section (claude-plugin.ts:202-223).
- L152, other budgets: prePull and postPull use POST_PULL_BUDGET_SEC = 90 (team-scripts.ts:150; post-pull.ts:48); preInit and postInit are prompted with no budget (team-scripts.ts:42, :269-282).
- L235, env follow-up text: set text at env-commands.ts:187-189; env.sh-only line at :335; fallback caller line at :330.
- L341, hook settings paths: scopedToolPaths with user scope, rebased onto member tool roots (types.ts:3717-3735, :3726).
- L356, teardown lines: OpenClaw and Hermes hook removal at local-agent.ts:7488-7489; plugin teardown at :7493; git exclude and workspace models at :7524-7525.
- L365, success output lines: header at source.ts:891; skill lines at :893-895.
- L392, optional JSON fields: doctor.ts:1306 (base), :1309 (packages), :1311 (notes).
- L428, npm layout: prefix from resolveInstallPrefix (update.ts:1312, :145-146) via prefixFromEntryPath (install-prefix.ts:17-29); null prefix refuses (update.ts:1314-1318).
- L464, home-path exit status: warning only, no exit code (uninstall.ts:4569-4571); uninstallHomeOnly called at uninstall.ts:3889 with nothing after it that sets an exit code.
- L482, team clone not removed by name: default path `<teamaiHome>/team-repo` (init.ts:2276); data home from getDataHome (uninstall.ts:1155); workspace sweep empties it except kept entries (uninstall.ts:3431-3439); teamRepoPath used only as docs proof (uninstall.ts:202, :3335).
- L504, stats dry run and refresh: owner file seeded with exclusive create when missing, not in dry run (session-owners.ts:393-395); reports refresh when usesBranchWorktree (stats.ts:66-68; reports-branch.ts:116); dry run reads checkout as it is (reports-branch.ts:110-113).
- L555, bind prompts: `Bind to a project? [y/N] ` at local-agent.ts:2101; `Select a project number (1-N, 0 to skip): ` at :2113; non-interactive list at :2090-2097.
- L653, subagent hooks: subagent-start at hook-handlers.ts:1404-1405; subagent-stop at :1412.
- L656, git hooks: hook-handlers.ts:1444-1447.
- L675, todowrite-hint output: one `hookSpecificOutput` JSON line on stdout (todowrite-hint.ts:166-173); no file write in the function (todowrite-hint.ts:138-174).
- L676, mr-hint output and writes: stdout JSON (mr-hint.ts:758, built at :574); cache via saveCache (mr-hint.ts:133-139); pending hint via stashMrHint (mr-hint.ts:603-612).
- L677, contribute-check path: `<session state dir>/<sanitized id>.json` (contribute-check.ts:114-116); state dir `~/.teamai/sessions` (types.ts:2009-2010).
- L704, team clone location in workspace uninstall: sweep of getDataHome except kept entries (types.ts:3876-3883; uninstall.ts:1155, :3431-3439); default clone at init.ts:2276.
- L707, stats: same as L504, read at session-owners.ts:388-395, stats.ts:66-68, reports-branch.ts:105-116.
- L709, team script kill: not killed; detachChild unrefs and detaches pipes (team-scripts.ts:302-308; packages/shared/src/exec.ts:204-210); logged as still running (team-scripts.ts:305).

Also edited without a marker: the "Not verified" bullet on exact text (line 710) no longer lists the env follow-up hint, because its exact text is now read (env-commands.ts:187-189, :330, :335).

## Still open (11)

- L102, per-tool skill directories: `locate(tool, 'skills', install)` and `writesOf(where)` read (skills.ts:1595, :1600); the per-tool values are in TOOLS (src/tools.ts:67) and were not enumerated.
- L156 and L699, bare `teamai script` and `source a2a-control` exit codes: commander 12 is declared (package.json:75) but there is no node_modules in this checkout; src/index.ts has no exitOverride or configureOutput. Codes come from commander's source, which this repo does not contain.
- L396 and L700, doctor write-free closures: doctor.ts has no direct write call (grep: writeFile, writeJson, ensureDir, mkdir, fs.rm, remove(, unlink, rename(, spawn(), but buildChecks awaits about 30 builders in other modules that were not traced.
- L534 and L693, team commits webhook/HMAC secret: the code shows the field (types.ts:4339) and signing (webhook.ts:68-76), not team practice. The first `docs/guide` matches for "secret" were CI examples.
- L580, per-tool MCP config file list: write helpers read (mcp-reconcile.ts:1010-1020, :1202-1203; 0600 at :4110); the per-tool list sits in TOOLS and locate, not enumerated.
- L599, Kiro and agy skip reason: the code tests directory existence only (hooks-cmd.ts:227, :233); no comment gives the intent, so "tool not installed" stays an inference.
- L618, Codex trust file: config.toml under the Codex home is read (hooks.ts:238, :5070), and teamai's own state uses saveStateForScope (hooks.ts:5009-5010); whether trustCodexForScope writes config.toml was not traced.
- L658, hook handler writes: only the registry (hook-handlers.ts:1400-1447) was read; the handler functions were not opened.
