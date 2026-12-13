# teamai validation questions, run 210

Method: the candidate files were chosen by a fixed seed (`random.seed(210)`) over the non-test files in `src/`, before any knowledge-base text was read. The first exports of the chosen files were used. The questions were written from export names and file names only.

Chosen files: `src/install-prefix.ts`, `src/agent-skills.ts`, `src/session-share.ts`, `src/source.ts`, `src/known-agents.ts`, `src/dashboard.ts`, `src/session-trends.ts`, `src/api-key.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `prefixFromEntryPath`, and what does it derive from an entry path? |
| 2 | 1 (component responsibility) | Which module exports `classifySkill`, and what does it classify a skill as? |
| 3 | 1 (component responsibility) | Which module exports `SessionShare`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `getEffectiveAgents`, and what does it return? |
| 5 | 2 (call relationships) | Which module exports `startDashboard`, and which command starts it? |
| 6 | 2 (call relationships) | Which module exports `aggregateDailySessions`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `saveApiKey` save an empty key? |
| 8 | 4 (where data is stored) | Which port does `startDashboard` listen on by default? |
| 9 | 4 (where data is stored) | Where does `SessionShare` write a shared session? |
| 10 | 5 (error or failure) | What does `aggregateDailySessions` do with a malformed daily snapshot? |
| 11 | 6 (knowledge boundary) | How long does `teamai dashboard` take to start on a machine with 5,000 sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a session shared by `SessionShare` is read by a teammate? |
