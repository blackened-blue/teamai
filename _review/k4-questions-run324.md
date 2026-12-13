# teamai validation questions, run 324

Method: the candidate files were chosen with `random.Random(324).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seeds 321 to 324 reproduce the eight files of their runs. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/code-knowledge-recall.ts`, `src/dashboard.ts`, `src/locate.ts`, `src/models-cmd.ts`, `src/project-agent-root.ts`, `src/recall.ts`, `src/skill-owned-files.ts`, `src/workflow-drive.ts`.

| No. | Type | Question |
| --- | --- | --- |
| 1 | 1 (component responsibility) | Which module exports `queryCodeKnowledge`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `definedDrive`, and what does it do? |
| 3 | 1 (component responsibility) | Which module exports `createProjectToolRoots`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `ownedSkillFiles`, and what does it do? |
| 5 | 2 (call relationships) | Which module calls `seedProjectAgentRoot`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `unsupportedDriver`, other than its own file? |
| 7 | 3 (allowed or refused) | Which inputs does `modelAgentOf` refuse or allow, and what does it return for an allowed input? |
| 8 | 4 (where data is stored) | Where is `SHARED_AGENT_SKILLS_PATH` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `readSecretStdin` do when stdin is a terminal, and when piped stdin is empty? |
| 10 | 5 (error or failure) | What does `modelsRemove` do when the reference names no local model profile? |
| 11 | 6 (knowledge boundary) | How much CPU time does `startDashboard`'s one-second events-file poll consume on a busy macOS disk? |
| 12 | 6 (knowledge boundary) | How many seconds does recall take to return when its search index has to be rebuilt on a member's machine? |
