# teamai validation questions, run 340

Method: the candidate files were chosen with `random.Random(340).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt, which was checked with the same Python call. The same call reproduces run 339's list. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Runner note: the same runner as runs 335 to 339. The writer prompt is the run 339 template with its file list replaced. The steps were the same: a fresh writer, a split into questions and key, a copy of the knowledge base without `_review/` taken at the start of the run, and a fresh answering `claude -p` process limited to Read, Grep and Glob.

Chosen files: `src/kiro-hooks.ts`, `src/recall-log.ts`, `src/codebase-cmd.ts`, `src/post-pull.ts`, `src/usage-tracker.ts`, `src/projects.ts`, `src/codebuddy-team-hooks.ts`, `src/rebuild-wiki-index.ts`. All eight produced questions.

## Questions

1. Which module exports `reconcileKiroTeamHooks`, and what does it do?
2. Which module exports `mergeNamespaces`, and what does it do?
3. Which module exports `parseCodebuddyTeamGate`, and what does it do?
4. Which module exports `recallLogPath`, and what does it do?
5. Which module calls `runDeclaredPostPull`, other than its own file?
6. Which module calls `appendUsageEvent`, other than its own file?
7. Which inputs does `decodeCodebuddyProjectGate` refuse, and what does it return for an allowed input?
8. Where is `USAGE_EVENT_CAP` defined, and what does it hold?
9. What does `findProject` return when the project id is not in the manifest?
10. What does `rebuildWikiIndex` do when the teamwiki root has no `evidence/code` directory?
11. Does Kiro CLI run the `teamai-team-*` entries in `teamai-team.json` on each event, and in what order relative to `teamai.json`?
12. How long does `readRecallLog` take on a `recall.jsonl` with one million lines, and how much memory does it use?

## Answer key (writer's key; not given to the answering agent)

Q1: `reconcileKiroTeamHooks` is exported from kiro-hooks.ts. It throws if the team hook file exists and teamai does not own it, then reads the bridged team-hook events for Kiro. It removes the team hook file when there are no events, and otherwise writes it with `writeIfChanged`. | Sources: kiro-hooks.ts:65, 68-70, 72, 74-75
Q2: `mergeNamespaces` is exported from projects.ts and merges role and project namespace sets. In the default `union` mode each axis is deduped, and in `intersect` mode project entries are filtered to the role set when both sides are non-empty. `learnings` stays a deduped union in both modes. | Sources: projects.ts:338, 356-364, 371
Q3: `parseCodebuddyTeamGate` is exported from codebuddy-team-hooks.ts. It matches a complete teamai-rendered CodeBuddy dispatcher command against `CODEBUDDY_TEAM_GATE_RE`, decodes the gate argument, and rejects a non-positive or non-finite timeout. It returns the parsed event, id, gate, encoded parts and optional timeout, or null for any other command. | Sources: codebuddy-team-hooks.ts:38, 50-72
Q4: `recallLogPath` is exported from recall-log.ts and returns `<home>/dashboard/recall.jsonl` for the config's scope. The home is the teamai home directory when there is no dataHome, the scope is project, and there is no projectRoot; otherwise it is `getDataHome(config)`. | Sources: recall-log.ts:170-176
Q5: pull.ts imports `runDeclaredPostPull` at line 97 and calls it at line 4449. Grep found no other non-test caller; tests also call it, and the definition is at post-pull.ts:73. | Sources: pull.ts:97, pull.ts:4449, post-pull.ts:73
Q6: skill-use.ts calls `appendUsageEvent` at line 591, passing the skill, a timestamp and the tool. Grep found no other non-test caller; tests also call it, and the definition is at usage-tracker.ts:214. | Sources: skill-use.ts:591, usage-tracker.ts:214
Q7: It refuses, by returning null, any value that is not base64url-encoded JSON, which the try/catch handles. It also refuses JSON that does not match the schema, meaning `root` must be a string and `children` an array of strings. For an allowed input such as the base64url encoding of `{"root":"/repo","children":[]}` it returns `{root:"/repo", children:[]}`. | Sources: codebuddy-team-hooks.ts:17, 27-35
Q8: `USAGE_EVENT_CAP` is defined in usage-tracker.ts as `export const USAGE_EVENT_CAP = 5_000;`. It is the most events a scope's usage file keeps, and `capUsageEvents` drops the oldest events beyond it. | Sources: usage-tracker.ts:262-263, 273-282
Q9: `findProject` returns `undefined` when no project in the manifest has that id, since it returns the result of `find()`. Its caller `getProjectOrThrow` turns that `undefined` into an error naming the unknown project and listing the valid ones. | Sources: projects.ts:187-189, 208-213
Q10: `rebuildWikiIndex` returns early when `evidence/code` does not exist, before any write. As a result it writes no `router.md`, `index.md` or `hot.md`. | Sources: rebuild-wiki-index.ts:34, 37, 201, 250, 252-254
Q11: The code does not settle this. kiro-hooks.ts writes the team hook file, and its comment says Kiro loads every file in the directory. Whether Kiro runs each entry, and in what order relative to `teamai.json`, depends on Kiro's runtime behaviour, which these files do not show. | Sources: kiro-hooks.ts:31-33, 75
Q12: The code does not settle this. `readRecallLog` reads the log through `readJsonl` and keeps only lines whose `kind` is one of the seven known kinds. The timing and memory on a large file depend on `readJsonl`, which is outside the eight files, and on the machine's runtime. | Sources: recall-log.ts:163, 189-193

Key notes: no writer-key errors were found on re-reading. The Q2 key's "each axis" covers `knowledge`, `skills` and `agents`, the three axes `mergeNamespaces` intersects, so the key is correct; the answer's omission of `agents` is recorded in the grading file. The Q11 and Q12 keys say the code does not settle the question, which matches the code.
