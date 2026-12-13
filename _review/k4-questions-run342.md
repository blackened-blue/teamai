# teamai validation questions, run 342

Method: the candidate files were chosen with `random.Random(342).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt (`run342/writer-prompt.txt`), which was checked with the same Python call. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Runner note: the same runner as runs 335 to 341. The writer prompt is the same template with its file list replaced. The steps were the same: a fresh writer, a split into questions and key, a copy of the knowledge base without `_review/` taken at the start of the run, and a fresh answering `claude -p` process limited to Read, Grep and Glob.

Chosen files: `src/codebuddy-team-hooks.ts`, `src/doctor-delivery.ts`, `src/recall-quality.ts`, `src/cli-int.ts`, `src/claude-hook-host.ts`, `src/namespaced-entries.ts`, `src/team-scripts.ts`, `src/code-knowledge-recall.ts`. Six of the eight produced questions; `doctor-delivery.ts` and `namespaced-entries.ts` did not.

## Questions

1. Which module exports `runCodebuddyTeamHook`, and what does it do?
2. Which module exports `recordRecallQuality`, and what does it do?
3. Which module exports `claudeHookOtherHostSkip`, and what does it do?
4. Which module exports `queryCodeKnowledge`, and what does it do?
5. Which module calls `readRecallQuality`, other than its own file?
6. Which module calls `claudeHookRunsInAnotherHost`, other than its own file?
7. Which inputs does `parseIntOption` refuse, and what does it return for the input `' 8080 '` with min 1 and max 65535?
8. Where is `RELATION_WEIGHT` defined, and what does it hold?
9. What does `decodeCodebuddyProjectGate` return when the decoded text is not valid JSON, or is JSON that does not match its schema?
10. What does `runTeamScript` return for `postPull` when the declared script file does not exist yet?
11. How many milliseconds does `queryCodeKnowledge` take to return for a lookup query over a wiki with 10,000 codebase pages?
12. When CodeBuddy IDE on Windows runs the rendered hook command through cmd.exe, does the base64url gate argument reach `runCodebuddyTeamHook` unchanged?

## Answer key (writer's key; not given to the answering agent)

Q1: Exported from codebuddy-team-hooks.ts, it runs one encoded CodeBuddy team hook. It decodes the project gate and returns 0 without running anything when cwd is outside the gate root or inside a child scope. Otherwise it runs the decoded command through runHookCommand in the same cwd with the host's stdin, then writes its stdout and stderr and returns its exit code, or 1 on timeout. | Sources: codebuddy-team-hooks.ts:152, 157-163, 165-167, 181, 183-193

Q2: Exported from recall-quality.ts, it records one recall's outcome in the session's cache file under getSessionStateDir(). It appends the query, keeping only the last 20, and increments count. It updates topScore, and hitCount or missCount depending on whether results is empty, and all errors are swallowed so it never throws. | Sources: recall-quality.ts:114, 43-47, 116-140, 126, 37, 141-143

Q3: Exported from claude-hook-host.ts, it returns the shell prefix placed before a Claude team command so the command is skipped when Cursor or Copilot already runs the same hook. On a non-PowerShell platform it returns CURSOR_HOOK_SKIP alone when there is no Copilot event, and otherwise appends a check for a matching Copilot project hook file. On native Windows without Git Bash it returns the PowerShell equivalent. | Sources: claude-hook-host.ts:161, 135-140, 165-169, 171-172, 175-178, 142-143

Q4: Exported from code-knowledge-recall.ts, queryCodeKnowledge ranks wiki pages for a query with BM25 scoring plus a graph-neighbour boost, with defaults of 5 results and depth 'context'. Codebases withheld by a role are dropped while pages load, before any scoring. At depth 'route' it returns only router.md; otherwise it sorts the scored pages and stops at limit. | Sources: code-knowledge-recall.ts:637-641, 643, 403-406, 647-658, 671-676, 683, 704

Q5: Within non-test source, contribute-check.ts is the only module that calls readRecallQuality: it imports it at line 9 and calls it at line 438. The function is defined in recall-quality.ts at line 151. Test files also call it, but they are not counted here. | Sources: contribute-check.ts:9, contribute-check.ts:438, recall-quality.ts:151, recall-quality.test.ts:32

Q6: hook-dispatch-cli.ts is the only non-test module that calls claudeHookRunsInAnotherHost, at lines 494 and 606, after importing it at line 32. It re-exports the function at line 40. The definition is in claude-hook-host.ts at line 265. | Sources: hook-dispatch-cli.ts:32, 40, 494, 606, claude-hook-host.ts:265

Q7: parseIntOption('--port', ' 8080 ', 1, 65535) returns 8080, because the regex allows surrounding whitespace. It refuses '1.5', '-1', '1e3' and 'abc', since the regex rejects them, and it refuses any value that is not a safe integer, below min, or above max, throwing a "<name> must be ..." error. | Sources: cli-int.ts:7, 8, 10-12, 15

Q8: RELATION_WEIGHT is a Map in code-knowledge-recall.ts, from graph relation name to weight: DEPENDS_ON 3, REFERENCES 2, MAPS_TO 2, CONTAINS 1. computeGraphBoost looks it up for each neighbour, falling back to 1 for an unlisted relation, and scales the boost by 0.8 for one hop and 0.4 for two. | Sources: code-knowledge-recall.ts:55, 211-212, 227-228

Q9: decodeCodebuddyProjectGate returns null in both cases. If the decoded JSON does not match the zod schema of a string root and a string-list children, safeParse fails and it returns null. If the decoded text is not JSON at all, JSON.parse throws and the catch returns null. | Sources: codebuddy-team-hooks.ts:17, 27-35, 31, 33-34

Q10: runTeamScript returns { status: 'absent', code: null } and does not start the script. resolveScript returns 'absent' when the declared file does not exist, and runTeamScript passes that through as the absent result. The result type is declared at lines 54-57. | Sources: team-scripts.ts:111, 116-119, 217-224, 54-57

Q11: The code does not settle it. Each page is scored by counting query tokens in its content, and lookup mode slices page content to a budget-derived length, but the source has no timing, benchmark or size limit that fixes the duration. The duration depends on hardware, disk and page sizes, which the code does not show. | Sources: code-knowledge-recall.ts:671-681, 68-82, 708-710

Q12: The code does not settle it. codebuddy-team-hooks.ts says the IDE runs the entry through cmd.exe and the CLI through Git Bash, and that base64url has no shell metacharacters, but it does not show how cmd.exe or Git Bash passes the argument to the process. The gate regex only accepts base64url characters, so the code cannot confirm the shell delivers the argument intact. | Sources: codebuddy-team-hooks.ts:4-6, 21, 38, 152-156

Key notes: no writer-key errors were found on re-reading against the code. This round re-read the key's citations for Q1 (codebuddy-team-hooks.ts:152, 157-167, 181, 183-193), Q6 (hook-dispatch-cli.ts:32, 40, 494, 606), Q7 (cli-int.ts:7-15), Q9 (codebuddy-team-hooks.ts:17, 27-35), Q10 (team-scripts.ts:53-58, 111-119, 216-224) and Q12 (codebuddy-team-hooks.ts:4-6, 21). The key's Q1 is right that a child scope returns 0, which is the point the answering agent got wrong. The other keys were checked against the code in the grading pass.
