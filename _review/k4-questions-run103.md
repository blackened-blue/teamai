# teamai validation questions, run 103

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module and function decide which dashboard events survive a compaction of the event log? For a stale session that teamai launched, what does a compaction keep of its events when its first launched event is 10 days old, and what when that event is 40 days old? |
| 2 | 1 (component responsibility) | Which function decides whether a workspace can be pinned to one team revision with a team ref, and in what order does it run its checks? |
| 3 | 1 (component responsibility) | When `teamai workflow cancel` finds an attempt whose tool still runs on its step runtime, which module stops that work and releases the attempt's login? In what order does it take the steps, from stopping the exec to writing the login back? |
| 4 | 2 (call relationships) | Inside the team-ref transition function, when the ref given equals the team repo's default branch name, does the code call the ref resolver? Which transition does it return? |
| 5 | 2 (call relationships) | In the workflow cancel handler, which results of the locked `cancelRun` call lead the code on to `stopCancelledAttempts`, and which do not? |
| 6 | 3 (allowed or refused) | A member passes a 6-character hexadecimal prefix of a commit that is on the team repo's default branch as the team ref. Is the ref accepted? |
| 7 | 3 (allowed or refused) | A commit that holds `teamai.yaml` is pointed to by the tag `v2`, but no remote branch contains it. A member passes its full 40-character SHA as the team ref. Is the ref accepted? |
| 8 | 4 (where data is stored) | Where on a member's machine does the dashboard keep its event log? Which sibling file do appends and compaction both lock? |
| 9 | 4 (where data is stored) | In a workspace's local config object, which field holds a team-ref pin? What does that field hold after the pin is removed? |
| 10 | 5 (error or failure) | A team repo checkout is on its default branch with one tracked file modified. A member pins a workspace to a tag that points at a different commit. Does the checkout switch, which error is raised, and what does the message name? |
| 11 | 5 (error or failure) | A member pins a workspace to the branch `feature-x`, which exists on origin, but the branch tip has no `teamai.yaml`. Which error is thrown, does the checkout change, and what does the message list? |
| 12 | 6 (knowledge boundary) | teamai parses YAML with the `yaml` npm package at the version in the lockfile. A mapping in a document repeats one key, and the call passes no parse options. Does `YAML.parseDocument` throw, or does the returned document record an error? If it records one, what is its message? |
