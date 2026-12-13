# teamai validation questions, run 139

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | A team's root `hooks/hooks.yaml` parses as YAML, lists a built-in hook key under `builtin.disabled`, and also contains one team hook that fails the schema. Which function in `src/resources/hooks.ts` reports whether that built-in key is listed, and why does it still give that answer when the schema fails? |
| 2 | 1 (component responsibility) | Does `mergeTeamConfig` in `src/utils/yaml.ts` write the merged `teamai.yaml` text to disk? If not, which module and function write it, and into which directory? |
| 3 | 1 (component responsibility) | Of `deliverHookFolders` and `pruneHookFolders` in `src/resources/hooks.ts`, which one removes hook folders from disk, and what keeps a folder whose path an installed entry's command still names from being removed? |
| 4 | 2 (call relationships) | Inside `reconcileTeamHooksForConfig` in `src/hooks.ts`, if `deliverHookFolders` throws during a run, is `pruneHookFolders` still called in that same run? Name the variable that decides it. |
| 5 | 2 (call relationships) | In `src/push.ts`, which function contains the `mergeTeamConfig` call that merges a self-mode `teamai.yaml` edit, and what does that function write to the worktree before it calls `pushCore`? |
| 6 | 3 (allowed or refused) | A namespace `team-a` in a team repo contains `hooks/teamai-mr-hint/HOOK.yaml`, a folder named like teamai's default hook. Is that folder delivered from the namespace, and what happens to teamai's own default? |
| 7 | 3 (allowed or refused) | A root `hooks/hooks.yaml` has a hook entry whose `command` is `bash ${TEAMAI_HOOK_DIR}/check.sh`. Is that hook delivered from the file, and where does the code say the hook should be defined instead? |
| 8 | 4 (where data is stored) | A project-scope config has no `dataHome` set and its `projectRoot` is `/work/repo`. Where does `saveStateForScope` write the state file, and where does `saveState` write it? |
| 9 | 4 (where data is stored) | After `saveLocalConfigForScope` saves a project config whose `dataHome` is its own project partition, which second file does it write, in which directory, and what does that file contain? |
| 10 | 5 (error or failure) | `mergeTeamConfig` is called with base `a: 1`, pending `a: 2`, and destination `a: 3`. What does it do, and what exact error message does it raise? |
| 11 | 5 (error or failure) | The root `hooks/hooks.yaml` exists but its YAML does not parse. What do `readBuiltinDisabledListing` (for any key) and `readBuiltinOverride` return? |
| 12 | 6 (knowledge boundary) | Measured on Node 22 on an Apple Silicon Mac, how many milliseconds does `mergeTeamConfig` take to merge two `teamai.yaml` texts that each hold 500 top-level keys? |
