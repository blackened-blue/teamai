# teamai validation questions, run 263

Method: the candidate files were chosen by a fixed seed (`random.seed(263)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 262.

Chosen files: `src/tags.ts`, `src/workflow-commands.ts`, `src/teamai-only-files.ts`, `src/tool-home-record.ts`, `src/machine-id.ts`, `src/import-codebase.ts`, `src/resource-relations.ts`, `src/workflow-drive.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `tagsList`, and what does it list? |
| 2 | 1 (component responsibility) | Which module exports `nextToolHomes`, and what does it return? |
| 3 | 1 (component responsibility) | Which module exports `getMachineId`, and what does it identify? |
| 4 | 1 (component responsibility) | Which module exports `localCheckoutSlug`, and what does it name? |
| 5 | 2 (call relationships) | Which module calls `describeNoLongerTeamaiOnly`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `driveRun`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `tagsAdd` add a tag to a resource that the team repo does not declare? |
| 8 | 4 (where data is stored) | Where does `recordToolHomes` store the tool homes it records? |
| 9 | 4 (where data is stored) | Where does `RESOURCE_RELATIONS` define the relation kinds it lists? |
| 10 | 5 (error or failure) | What does `publishStaging` do when the staging folder is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai tags add` take on a team repo with 2,000 resources? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a member's tool read the recorded tool homes? |
