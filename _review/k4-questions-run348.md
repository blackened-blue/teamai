# K4 round 348: questions and writer key

Writer: a fresh `claude -p` process with `--add-dir` on `src/` and `--allowedTools Read Grep Glob`, run from an empty directory outside the knowledge base. It had not read the knowledge base. Sample: `random.Random(348).sample(files, 8)` over the 216 top-level `src/*.ts` files, excluding tests and `.d.ts`: hook-dispatch.ts, tool-home.ts, default-drivers.ts, doctor-git-exclude.ts, env-advisories.ts, member-env.ts, import-org.ts, coauthor-reconcile.ts.

## Questions

1. Which module exports `createDispatcher`, and what does it do?
2. Which module exports `envAdvisories`, and what does it do?
3. Which module exports `memberEnvironment`, and what does it do?
4. Which module exports `buildDeliveredGitExcludeChecks`, and what does it do?
5. Which module calls `reconcileCoAuthorForConfig`, other than its own file?
6. Which module calls `importFromOrg`, other than its own file?
7. Which inputs does `teamaiBin` refuse or allow, and what does it return for an allowed input?
8. Where is `CURSOR_HOOK_CONTEXT_LIMIT` defined, and what does it hold?
9. What does `reloadToolHomesHistory` return when the tool-homes history file does not exist?
10. What does `mergeHookOutputs` return when it is given two outputs and one of them is not a JSON object?
11. How many seconds does `toolHomesAcrossProfiles` take to return on a developer's machine with 200 Hermes profiles on a slow network disk?
12. How many milliseconds does `reloadToolHomes` take to read and parse a 50 MB `tool-homes.json` file?

## Writer answer key

Q1: hook-dispatch.ts exports createDispatcher, which returns a Dispatcher. Its dispatch selects the handlers whose event and matcher both match, narrows them by mode, runs them concurrently with Promise.allSettled and a per-handler timeout, collects outputs and errors, and merges the outputs with mergeHookOutputs. | Sources: hook-dispatch.ts:206-208, hook-dispatch.ts:215-225, hook-dispatch.ts:231-255, hook-dispatch.ts:274-291

Q2: env-advisories.ts exports envAdvisories, which returns the advisories for one scope: a missing-secret advisory for each declared secret with no value, kept-entry advisories for MCP entries an earlier pull kept, secret-also-variable advisories, and ignored-export advisories. It returns an empty list when the team env cannot be resolved for the scope or the declarations failed to read. | Sources: env-advisories.ts:41-45, env-advisories.ts:46, env-advisories.ts:50, env-advisories.ts:68-91, env-advisories.ts:93-105

Q3: member-env.ts exports memberEnvironment, which returns a lookup function giving a key's value in the member's own environment. The lookup returns undefined when the value matches a marker or an export teamai wrote (a recorded env.sh export digest), or when the key is a declared secret and the value equals the scope's env.yaml value; otherwise it returns the value. | Sources: member-env.ts:53-57, member-env.ts:86-106, member-env.ts:93, member-env.ts:98, member-env.ts:101, member-env.ts:103

Q4: doctor-git-exclude.ts exports buildDeliveredGitExcludeChecks, which builds the doctor checks for teamai's delivered git-exclude blocks. It returns no checks when inspection finds no project scope, and one failing check carrying the error when inspection throws. When the setting is on it adds the delivered-paths and foreign-file checks, and it adds a background-pull failure check when the last background pull failed. | Sources: doctor-git-exclude.ts:152, doctor-git-exclude.ts:52, doctor-git-exclude.ts:156-166, doctor-git-exclude.ts:186-225, doctor-git-exclude.ts:227-235

Q5: pull.ts calls reconcileCoAuthorForConfig, the only caller outside coauthor-reconcile.ts. pull.ts loads it with a dynamic import and calls it with teamConfig, localConfig and state. A grep of the non-test files under src/ shows no other caller. | Sources: coauthor-reconcile.ts:535, pull.ts:5184, pull.ts:5186

Q6: import.ts calls importFromOrg, the only caller outside import-org.ts. import.ts imports it at line 5 and calls it at line 110. A grep of the non-test files under src/ shows no other caller. | Sources: import-org.ts:157, import.ts:5, import.ts:110

Q7: teamaiBin refuses, returning undefined, when package.json cannot be read or parsed, when the manifest has no bin entry under that name, when the resolved entry lies outside packageDir, or when it is not a regular file. For an allowed input, a bin entry that resolves to an existing file inside the package, it returns the absolute path path.resolve(packageDir, entry). | Sources: default-drivers.ts:37, default-drivers.ts:40-44, default-drivers.ts:46-48, default-drivers.ts:49, default-drivers.ts:51, default-drivers.ts:53

Q8: CURSOR_HOOK_CONTEXT_LIMIT is an exported constant in hook-dispatch.ts, set to 10_000. It holds the most characters Cursor takes as a hook's additional_context, and the dispatch step uses it to drop yielding handlers' context when a Cursor reply is over that limit. | Sources: hook-dispatch.ts:73-74, hook-dispatch.ts:294-304

Q9: reloadToolHomesHistory returns an empty object, {}, when the history file is missing. It reads the file at toolHomesHistoryPath(), and its catch returns {} for ENOENT (and also for any other read error). | Sources: tool-home.ts:485-494, tool-home.ts:473-475

Q10: mergeHookOutputs returns outputs[0], the first output unchanged. Its parse step throws on a non-object output, and the catch returns outputs[0], which the code notes as preserving the first-output behavior. | Sources: hook-dispatch.ts:136, hook-dispatch.ts:144-154, hook-dispatch.ts:147, hook-dispatch.ts:153

Q11: The code does not settle this. toolHomesAcrossProfiles does a realpath and exists check per candidate home and a readdir per base, so its work grows with the number of homes and profiles, but no timing appears in the code. The time depends on disk and network-filesystem latency and the runtime, which the code does not show. | Sources: tool-home.ts:364-368, tool-home.ts:373-376, tool-home.ts:407-415

Q12: The code does not settle this. reloadToolHomes reads the record with readRegularFileSync and parses it with JSON.parse, and no size limit or timing appears in these files. readRegularFileSync is defined in @teamai/shared, outside the eight files, so the cost depends on disk speed and the JavaScript runtime. | Sources: tool-home.ts:542-549, tool-home.ts:552-566, tool-home.ts:5 (the key's last source is cut off in the key file)

## Key notes (checked during grading)

- Q1: the key's flow is right. Its sources do not include any claim that `createDispatcher` validates stdin or detaches background rows, and the answer made both claims. Checked against `src/hook-dispatch.ts:206-309`: no stdin parse, no detach.
- Q3: the key's rules are right. The marker rule is `markedAsExported` (`src/env-sh-exports.ts:76`), which the key does not cite.
- Q7: the key is right. `teamaiBin` has a second parameter, `packageDir`, which defaults to `teamaiPackageDir()` (`src/default-drivers.ts:37`); the key does not mention it.
- Q9: the key is right. `tool-home.ts:491-493` returns `{}` for ENOENT and for any other read error.
- Q11, Q12: the key says the code does not settle the timing. Right: no timing appears in `tool-home.ts` or in the file the key cites.
- Q12: the key's last source is cut off in the key file (`tool-home.ts:5`). The rest of the key is intact.
