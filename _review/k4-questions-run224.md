# teamai validation questions, run 224

Method: the candidate files were chosen by a fixed seed (`random.seed(224)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after run 223.

Chosen files: `src/checkout-roles.ts`, `src/default-scorers.ts`, `src/members.ts`, `src/cli-skill-names.ts`, `src/projects-cmd.ts`, `src/driver-identity.ts`, `src/codebase-extract.ts`, `src/machine-id.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `withCheckoutRole`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `DefaultScorers`, and what does it hold? |
| 3 | 1 (component responsibility) | Which module exports `memberReadRoots`, and what does it return? |
| 4 | 1 (component responsibility) | Which module exports `isCliOwnedSkillName`, and what does it decide? |
| 5 | 2 (call relationships) | Which module calls `checkoutName`? |
| 6 | 2 (call relationships) | Which module calls `detectMachineId`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `projectsRemove` remove a project that still has members assigned? |
| 8 | 4 (where data is stored) | Where does `recordCheckoutRole` record the checkout role? |
| 9 | 4 (where data is stored) | Where does `getMachineId` get its value from? |
| 10 | 5 (error or failure) | What does `driverIdentity` return when no driver can be identified? |
| 11 | 6 (knowledge boundary) | How long does `teamai projects list` take with 500 projects? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that two members on different machines get different machine IDs? |
