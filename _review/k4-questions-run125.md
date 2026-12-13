# teamai validation questions, run 125

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | After a team push is confirmed delivered, which function clears the locally staged vote deltas, and what would go wrong if that clearing ran before the push instead? |
| 2 | 1 (component responsibility) | Which function in the votes module may write a v1-to-v2 migration of a member's votes file to disk, and which function must a read-only caller, such as a dry-run preview, use instead? |
| 3 | 1 (component responsibility) | Does the read-gate code for Claude Code's project MCP approvals ever write an approval for a team server, or only read the approval state? Name the function that evaluates that gate. |
| 4 | 2 (call relationships) | Which module supplies the lock acquire and release functions used by the votes module's lock wrapper, and does the votes module import them statically or on each call? |
| 5 | 2 (call relationships) | Which two modules call `stageVotesMerge`, and how does each one arrange for `confirmVotesSynced` to run only after its push has been confirmed? |
| 6 | 3 (allowed or refused) | A team repository ships `tools/acme-pi.yaml` containing `name: acme-pi` and `extends: pi`. Does teamai load it as an instance of pi, and which tools can an instance extend? |
| 7 | 3 (allowed or refused) | In a checkout, `.claude/settings.local.json` sets `disableAllHooks` to false, `.claude/settings.json` sets it to true, and the user's `settings.json` sets it to true. What verdict does teamai's `claude-hooks-enabled` read gate return: met, unanswered, or blocked? |
| 8 | 4 (where data is stored) | Where does a member's undelivered vote deltas live before they are pushed, and where does the team's copy of that member's votes file live in the team repository checkout? |
| 9 | 4 (where data is stored) | Where is the per-session upvote dedup ledger kept, which timestamp starts its window, and how long does a session's entry last before it is pruned? |
| 10 | 5 (error or failure) | A member's local votes file exists but holds text that is not valid YAML, such as `version: [2`. A recall then runs `autoUpvote` for one doc while the file is still corrupt. After the call, what does the votes file contain, and what does `incrementRecalled` return? |
| 11 | 5 (error or failure) | On macOS, the `ps` query behind the hook's process-tree lookup fails with a timeout. The hook's parent PID is 4321 and every lookup fails. What does `resolveMonitorPid(4321)` return, and does a later lookup in the same process run `ps` again? |
| 12 | 6 (knowledge boundary) | On a stock macOS 25.6 machine with about 600 running processes, what is the median wall-clock time in milliseconds of one run of `ps -A -o pid=,ppid=,comm=`, measured over 20 runs? |
