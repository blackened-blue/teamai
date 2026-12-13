# teamai validation questions, run 99

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which source file defines the variables that each default scorer (teamai-routing, teamai-adoption, teamai-correctness) offers to a team replacement, and which function in that file reads the shipped rubric text from the package? |
| 2 | 1 (component responsibility) | `teamai doctor --fix` hands workflow run leftovers to another module. Which module does the doctor code call for that sweep, and what checkout path does the doctor code compute and pass in when the business repo root is unset? |
| 3 | 1 (component responsibility) | In `teamai stats`, which function decides whether the "Session & Usage Statistics" block is printed, and which values does it check to decide? |
| 4 | 2 (call relationships) | When a team override of a default scorer is stored, `defaultScorerRubric` later decides which rubric to return. List, in order, the calls it makes before it returns, and name the fallback it returns when the override is not used. |
| 5 | 2 (call relationships) | A GET request to `/api/scorers` on the dashboard server, in a workspace that has a config, passes through the route in `src/dashboard.ts`. Trace the calls from that route to the function that builds the response body, and say what a non-GET method receives. |
| 6 | 3 (allowed or refused) | A team commits `scorers/teamai-routing.md` whose body reads `{{ skill.description }}`. Will teamai let this file replace the default teamai-routing scorer, and what does the default keep doing? |
| 7 | 3 (allowed or refused) | Can `teamai benchmark try <task-file>` run in a directory where `teamai init` has never been run? |
| 8 | 4 (where data is stored) | In a project-scope install that uses the default data home, under which directory and file name is a team's validated override of a default scorer stored? |
| 9 | 4 (where data is stored) | `teamai stats` reads local skill usage events. For a project-scope config, which file does it read them from, and for a user-scope config whose data home is the shared teamai home, which file does it read? |
| 10 | 5 (error or failure) | If `fillIn` in `src/default-scorers.ts` receives a rubric that does not fill in to a scorer, what does it do, and what does the message it produces name? |
| 11 | 5 (error or failure) | During `teamai doctor --fix`, releasing the team hooks left by removed checkouts throws an error. Do the remaining doctor checks still run, and does that error by itself change the exit code of the command? |
| 12 | 6 (knowledge boundary) | How many milliseconds does `teamai stats` take to finish on a machine whose usage log holds 50,000 events? |
