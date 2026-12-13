# teamai validation questions, run 96

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module and function decide whether a line of a workflow step's progress is written to stdout or stderr when a shortcut relays it, and what marks such a line so the shortcut can tell it apart? |
| 2 | 1 (component responsibility) | Which module and exported function decide which fields of a workflow run may leave the member's machine when the run is published to teamai-reports, and which rule tables hold that decision? |
| 3 | 1 (component responsibility) | Which module holds the rules that a team's override of the default score workflow must keep, and which exported object does the checking that pull runs against a team file? |
| 4 | 2 (call relationships) | When pull checks a team workflow file that has the same name as a default workflow, which function does the workflow cache call, and through which lookup does that function reach the score-specific contract checks? |
| 5 | 2 (call relationships) | How does the dashboard's session-sharing answer get its count of labels waiting to be published? Name the route's module, the function it calls, and the module that counts the labels. |
| 6 | 3 (allowed or refused) | A team workflow file named my-team-review sets alias: teamai-score. Does pull accept the file, and which module's function refuses it or lets it through? |
| 7 | 3 (allowed or refused) | A step in a workflow marked private has an absolute path of this machine in its outputs, and the run is published to teamai-reports. Does publishing check those outputs for a local path? Name the function that makes the check, or say that none does. |
| 8 | 4 (where data is stored) | On a member's machine, where is the index that records which data home owns each tool session ID, and which function in which module computes that path? |
| 9 | 4 (where data is stored) | Where is the reported-interventions snapshot written for a scope whose data home is a project's own directory and not the member's ~/.teamai home? Name the function that decides the path and the file name it uses. |
| 10 | 5 (error or failure) | If the update lock path on a member's machine exists as a directory instead of a regular file, what does acquiring the lock do? Name the module and function that report the failure to the person. |
| 11 | 5 (error or failure) | When reading the session-sharing panel for the open workspace throws an error, what does the dashboard server answer to /api/session-sharing, and which module records the cause? |
| 12 | 6 (knowledge boundary) | According to Claude Code's own documentation, what happens to a headless claude -p run when a tool call needs permission and nobody can answer the prompt? |
