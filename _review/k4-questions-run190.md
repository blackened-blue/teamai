# teamai validation questions, run 190

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `previewSelfBootstrap` and `bootstrapSelfMode`, and what does a preview do differently from the bootstrap? |
| 2 | 1 (component responsibility) | Which module exports `KNOWN_AGENTS` and `seedSelfModeToolDirs`, and what does `seedSelfModeToolDirs` create? |
| 3 | 1 (component responsibility) | Which module exports `LAUNCH_ORDER` and `executablesOf`, and what does `LAUNCH_ORDER` decide? |
| 4 | 1 (component responsibility) | Which module exports `kiroTeamHookFile` and `reconcileKiroTeamHooks`, and where does the Kiro team hook file sit? |
| 5 | 2 (call relationships) | Which module exports `agyHookReply`, and which module imports it? |
| 6 | 2 (call relationships) | Which module exports `createProjectToolRoots`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `teamai` treat a Kiro hook file that it did not write as its own? |
| 8 | 4 (where data is stored) | Where does `PI_HOOK_FILE` place the Pi hook file for a project? |
| 9 | 4 (where data is stored) | Which file does `resolvePiProjectExtensionsDir` return, and does it create the directory? |
| 10 | 5 (error or failure) | What does `previewSelfBootstrap` do when the self-mode marker cannot be read? |
| 11 | 6 (knowledge boundary) | How long does `teamai bootstrap` take on a machine with ten installed agents? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Kiro runs the team hook file that teamai writes? |
