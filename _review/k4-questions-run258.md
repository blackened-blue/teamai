# teamai validation questions, run 258

Method: the candidate files were chosen by a fixed seed (`random.seed(258)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 257.

Chosen files: `src/secret-store.ts`, `src/cli-int.ts`, `src/cursor-user-rules.ts`, `src/project-agent-root.ts`, `src/manifest-edit.ts`, `src/digest-failures.ts`, `src/config.ts`, `src/session-collector.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `updateSecretStore`, and what does it update? |
| 2 | 1 (component responsibility) | Which module exports `parseIntOption`, and what does it parse? |
| 3 | 1 (component responsibility) | Which module exports `cursorUserRulesText`, and what does it return? |
| 4 | 1 (component responsibility) | Which module exports `DigestFailures`, and what does it collect? |
| 5 | 2 (call relationships) | Which module calls `pushManifestChange`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `isValuable`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `storedEntryKind` report a team secret as a machine secret? |
| 8 | 4 (where data is stored) | Where does `cursorUserRulesDir` point? |
| 9 | 4 (where data is stored) | Where does `appendMonthlyLog` write its monthly file? |
| 10 | 5 (error or failure) | What does `loadTeamConfig` do when the team config file is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai secret set` take with 1,000 stored secrets? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Cursor applied the user rules text to a session? |
