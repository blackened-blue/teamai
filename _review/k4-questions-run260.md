# teamai validation questions, run 260

Method: the candidate files were chosen by a fixed seed (`random.seed(260)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 259.

Chosen files: `src/doctor-delivery.ts`, `src/cli-int.ts`, `src/launch-context.ts`, `src/rebuild-wiki-index.ts`, `src/recall-toggle.ts`, `src/namespaced-entries.ts`, `src/doctor-git-exclude.ts`, `src/shared-instruction-source.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `readGateChecks`, and what does it read? |
| 2 | 1 (component responsibility) | Which module exports `rebuildWikiIndex`, and what does it rebuild? |
| 3 | 1 (component responsibility) | Which module exports `recallStatus`, and what does it report? |
| 4 | 1 (component responsibility) | Which module exports `existingSharedInstructionDirs`, and what does it return? |
| 5 | 2 (call relationships) | Which module calls `entryFilePath`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `shadowedSharedInstructionFiles`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `parseIntOption` accept a value with a fraction, such as `2.5`? |
| 8 | 4 (where data is stored) | Where does `SHARED_INSTRUCTION_PREFERRED_DIR` point? |
| 9 | 4 (where data is stored) | Where does `entryFileAbsolutePath` write its file? |
| 10 | 5 (error or failure) | What does `recallEnable` do when the recall agent file is already present? |
| 11 | 6 (knowledge boundary) | How long does `teamai doctor` take on a machine with 40 installed tools? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a member's AI tool read the shared instruction file? |
