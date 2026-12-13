# teamai validation questions, run 206

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `WRITER_IDS` and `createDeliveryRecorder`, and what does `createDeliveryRecorder` return? |
| 2 | 1 (component responsibility) | Which module exports `buildAdoptedSummary` and `eligibleUpvotes`, and what does `eligibleUpvotes` select? |
| 3 | 1 (component responsibility) | Which module exports `readWorkspaceChildren`, and what does it read? |
| 4 | 1 (component responsibility) | Which module exports `DefaultFolders`, and what does it provide? |
| 5 | 2 (call relationships) | Which module exports `projectsMembers`, and which command calls it? |
| 6 | 2 (call relationships) | Which module exports `filterHandlersForConfig`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `projectsRemove` remove a project that a workspace child still lists? |
| 8 | 4 (where data is stored) | Where does `DELIVERED_FOLDERS_OWNER` mark the delivered folders in the git exclude file? |
| 9 | 4 (where data is stored) | Where does `readWorkspaceChildren` find the children of a workspace? |
| 10 | 5 (error or failure) | What does `formatProjectsManifestWarning` do when the projects manifest of a child cannot be read? |
| 11 | 6 (knowledge boundary) | How much disk space does `teamai projects` use with 200 projects? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a member's git exclude file keeps delivered files out of commits on every machine? |
