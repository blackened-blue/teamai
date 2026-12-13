# teamai validation questions, run 94

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module holds the logic that saves a member's tag subscriptions when they run `teamai tags subscribe`, and which command definition in `src/index.ts` calls it? |
| 2 | 1 (component responsibility) | Which module starts the workflow run behind `teamai import --from-repo <url>`, and which function in `src/import.ts` hands control to it? |
| 3 | 1 (component responsibility) | Which module reads the default scorer rubric files that ship with teamai, and which folder does it read them from? |
| 4 | 2 (call relationships) | How does a change to a member's tag subscriptions reach the next `teamai pull`, and which module makes that change? |
| 5 | 2 (call relationships) | When `teamai tags list` reports how many untagged skills are always synced, which module computes that count, and which pull-side resolver does it ask for the delivered skill list? |
| 6 | 3 (allowed or refused) | Can `teamai import --from-repo <url>` write into a team repo whose clone is checked out at a fixed commit rather than on a branch? What refuses it, and does giving `--output` change the answer? |
| 7 | 3 (allowed or refused) | Can `teamai tags add` set tags on a resource type other than skills or rules, for example scorers? What refuses the attempt, and what does the process report? |
| 8 | 4 (where data is stored) | Where does `teamai tags add` store the tag lists, and what decides which team repo checkout it writes into? |
| 9 | 4 (where data is stored) | Where does `teamai import --from-repo <url>` write the teamwiki, and what decides that location? |
| 10 | 5 (error or failure case) | What happens when `teamai tags add` runs while the team repo's `tags.yaml` exists but cannot be parsed, and which module reports it? |
| 11 | 5 (error or failure case) | A remote-repo import started with `teamai import --from-repo <url>` ends with a run that did not succeed. Which module prints the error the member reads, and is that error printed more than once? |
| 12 | 6 (knowledge boundary) | How long does `teamai import --from-repo <url>` take to clone and summarise a 2 GB repository on a typical member laptop, and how much memory does it peak at? |
