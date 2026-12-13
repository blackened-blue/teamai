# teamai validation questions, run 150

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/runtime-t3/src/within.ts`, when the wrapped promise has not settled by the deadline, what does `within` do to that promise itself, what does it do with its timer, and what does it resolve with? |
| 2 | 1 (component responsibility) | In runtime-t3, who decides that a recorded T3 project's folder is gone and calls `t3 project remove`: `added-projects.ts` or `place.ts`? What does the other module do with that list? |
| 3 | 1 (component responsibility) | In `packages/tool-pi/src/pi-session.ts`, which kinds of entries in a Pi session file add to the token total, and what model name does the request record get for an entry that carries no model? |
| 4 | 2 (call relationships) | In `packages/tool-pi/src/session-adapter.ts`, which two `PiAdapter` methods call `projectStorageRoot`, and what does that method return when `PI_CODING_AGENT_SESSION_DIR` was set at the time the adapter was built? |
| 5 | 2 (call relationships) | In `src/teamai-only-files.ts`, `judgeTeamaiOnlyFiles` collects verdicts from several judges before asking git about each file. Name the four judges it calls, and state how it combines two verdicts that name the same file path. |
| 6 | 3 (allowed or refused) | Does teamai launch Trae or Trae CN as the AI backend for a workflow step, keep their chat sessions, or read their version? Answer for each of the three. |
| 7 | 3 (allowed or refused) | Does teamai write MCP server entries for Trae into a user-level Trae configuration file? If it writes Trae MCP entries at the project level, which file does it use? |
| 8 | 4 (where data is stored) | On a member's machine that runs Trae (not Trae CN), and where the team config does not override `toolPaths.trae`, in which file does teamai write the user-level always-apply context block? Give the path relative to the member's home directory. |
| 9 | 4 (where data is stored) | Where does runtime-t3 keep the list of T3 Code projects that teamai added for folders of its own? Give the path relative to the member's home directory. |
| 10 | 5 (error or failure) | In `packages/runtime-t3/src/added-projects.ts`, `added-projects.json` exists but holds text that is not valid JSON. After `drop(id)` is called, what does the file contain, and does `list()` throw? |
| 11 | 5 (error or failure) | In `packages/runtime-t3/src/place.ts`, `removeGoneProjects` calls `t3 project remove`, which throws, and there is still time before the deadline. T3's project listing still shows the project id without a `deletedAt`. What happens to the entry in `added-projects`, and what does teamai tell the member? |
| 12 | 6 (knowledge boundary) | On a MacBook with T3 Code running, and a project holding about 200 threads, how many seconds does a `t3 project remove --force` call take to return, measured from spawn to exit? |
