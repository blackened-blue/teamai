# K4 round 347: questions and writer key

Writer: a fresh `claude -p` process with `--add-dir` on `src/` and `--allowedTools Read Grep Glob`, run from an empty directory outside the knowledge base. It had not read the knowledge base. Sample: `random.Random(347).sample(files, 8)` over the 216 top-level `src/*.ts` files, excluding tests and `.d.ts`: import-iwiki.ts, resource-namespaces.ts, models-cmd.ts, team-push.ts, git-exclude-delivered.ts, openclaw-hooks.ts, default-scorers.ts, status.ts.

## Questions

1. Which module exports `reconcileIwikiWithCodebase`, and what does it do?
2. Which module exports `withStepRoleKnowledge`, and what does it do?
3. Which module exports `deliveredUnion`, and what does it do?
4. Which module exports `teamHookPluginBlocker`, and what does it do?
5. Which module calls `applyDeliveredGitExclude`, other than its own file?
6. Which module calls `reportDeliveredGitExclude`, other than its own file?
7. Which inputs does `parseIWikiInput` refuse or allow, and what does it return for an allowed input?
8. Where is `OPENCLAW_A2A_CONTROL_RECORD` defined, and what does it hold?
9. What does the `fetch` function in import-iwiki.ts return or report when the page tree holds no pages?
10. What does `teamContext` in models-cmd.ts return when `autoDetectInit` throws `NotInitializedError`, and what does it do for any other error?
11. How long does OpenClaw let the team-hooks plugin's `before_tool_call` handler run before it fails the tool call closed, given `OPENCLAW_MAX_HANDLER_MS`?
12. How many bytes will `downloadDocuments` in import-iwiki.ts write to disk for a 200-page iWiki space, and how long will the download take?

## Writer answer key

Q1: `reconcileIwikiWithCodebase` is exported by import-iwiki.ts. It links iWiki documents to the teamwiki code graph by matching extracted terms against code node labels (confidence 0.8) or the full text of code evidence pages (confidence 0.6), and it writes new MAPS_TO edges into graph-index.json only when it finds any. | Sources: import-iwiki.ts:253, import-iwiki.ts:309-317, import-iwiki.ts:323-332, import-iwiki.ts:339-354

Q2: `withStepRoleKnowledge` is exported by resource-namespaces.ts. It returns the member's namespaces with every knowledge-purpose type replaced by the step role's namespaces, and it throws when the manifest is missing or the role is undeclared, so a step never falls back to the member's knowledge. | Sources: resource-namespaces.ts:54, resource-namespaces.ts:55-61, resource-namespaces.ts:66-68

Q3: `deliveredUnion` is exported by git-exclude-delivered.ts. It returns the union of the live checkouts' delivered paths, dropping any path that is foreign in another live checkout and reporting those in `foreign`. | Sources: git-exclude-delivered.ts:232, git-exclude-delivered.ts:249-258, git-exclude-delivered.ts:267-285

Q4: `teamHookPluginBlocker` is exported by openclaw-hooks.ts. It returns the reason OpenClaw will not load the team-hooks plugin (plugins switched off, listed in `deny`, missing from a non-empty `allow` list, or entry disabled), or null when nothing blocks it. | Sources: openclaw-hooks.ts:608, openclaw-hooks.ts:613, openclaw-hooks.ts:615, openclaw-hooks.ts:618, openclaw-hooks.ts:621, openclaw-hooks.ts:623

Q5: Outside its own file, `applyDeliveredGitExclude` is called by pull.ts at line 4502 (the sync) and line 4616 (the dry run). A test file also calls it, which I saw only through Grep and did not open. | Sources: git-exclude-delivered.ts:363, pull.ts:4502, pull.ts:4616, __tests__/git-exclude-delivered.test.ts:228

Q6: Outside its own file, `reportDeliveredGitExclude` is called only by doctor-git-exclude.ts at line 85, which places the result in its `reports` field. The function is read-only, as its doc comment says. | Sources: git-exclude-delivered.ts:439, git-exclude-delivered.ts:435-438, doctor-git-exclude.ts:85

Q7: `parseIWikiInput` refuses any input that is neither all digits nor a URL containing a `/p/` or `/pages/` segment, and throws "Unrecognized iWiki input format". For an allowed input it trims whitespace first, so `'  4521  '` returns `{ type: 'space', id: '4521' }`, and a URL with `/p/<id>` returns `{ type: 'page', id }`. | Sources: import-iwiki.ts:34-38, import-iwiki.ts:41-45, import-iwiki.ts:47-50

Q8: `OPENCLAW_A2A_CONTROL_RECORD` is defined in openclaw-hooks.ts as the string `'openclaw-a2a-control.json'`. That name is the file under `~/.teamai/local-agent/` that holds a JSON array of `{configPath, pluginFile}` records, which teamai appends to and reads back for removal. | Sources: openclaw-hooks.ts:64, openclaw-hooks.ts:229-231, openclaw-hooks.ts:66-70, openclaw-hooks.ts:243-249, openclaw-hooks.ts:391-392

Q9: When the page tree holds no pages, `fetch` logs "no pages found, import aborted" and returns `none`. That value has source `iwiki://<id>` and empty `documents`, `candidates` and `dual_context`, and the function returns before it creates any directory or writes any file. | Sources: import-iwiki.ts:97, import-iwiki.ts:107, import-iwiki.ts:124-128, import-iwiki.ts:147-148

Q10: When `autoDetectInit` throws `NotInitializedError`, `teamContext` returns `{ team: { version: 1, profiles: [] } }` with no `localConfig`. Any other error from `autoDetectInit` is rethrown. | Sources: models-cmd.ts:72-83, models-cmd.ts:80, models-cmd.ts:82

Q11: The code does not settle this. It sets `OPENCLAW_MAX_HANDLER_MS` to 600000 and makes the generated plugin end its own run 10 seconds earlier, and a comment says a `before_tool_call` past that limit fails closed. How OpenClaw enforces the timeout, and whether it blocks the call, depends on the OpenClaw runtime, which these files do not show. | Sources: openclaw-hooks.ts:415-416, openclaw-hooks.ts:425-426, openclaw-hooks.ts:438, openclaw-hooks.ts:510

Q12: The code does not settle this. `downloadDocuments` fetches five pages at a time and `fetchAllPages` is capped at 200 pages, but the size of each document and the network and server latency are not in the source. | Sources: import-iwiki.ts:54, import-iwiki.ts:57-80, import-iwiki.ts:116

## Key notes (checked during grading)

- Q3: the key's drop rule is right. The code drops a path that is foreign in another live checkout from `paths` (`git-exclude-delivered.ts:258`). The knowledge base said `paths` is "what the delivered blocks list", which was wrong.
- Q5: the key adds the dry-run call (`pull.ts:4616`) and a test file. The module answer is right either way.
- Q11: the key says the code does not settle the limit. The code does set it: `OPENCLAW_MAX_HANDLER_MS = 600000` (`openclaw-hooks.ts:416`), passed as `timeoutMs` for the `PreToolUse` handler (`:510`), with the team-hooks run ending 10 s earlier (`:438`). Only the OpenClaw runtime's enforcement lies outside these files. The key is wrong in part, as in run 346 Q12.
- Q12: the key is right. The code gives five pages per batch and the 200-page cap; bytes and time are not in the source. `MAX_CONTENT_PER_PAGE` caps the dual context (`iwiki-dual.ts:19`, `:40`), not the disk write.
