# teamai validation questions, run 185

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module holds the sha256 table of files each release shipped under the CLI-owned skill trees, and which module decides whether a file on disk is CLI-owned? Does the table module decide ownership itself? |
| 2 | 1 (component responsibility) | The `family` export in `packages/tool-zcode/src/index.ts` sets `launch`, `platforms`, `tokens` and `detect` to empty objects. Which file holds ZCode's tool descriptor, and which field in that descriptor declares that teamai launches no ZCode? |
| 3 | 1 (component responsibility) | Which file declares the `RUNTIME_PROTOCOL` version constant, and which environment variable name does teamai set to `1` on each runtime process it starts? |
| 4 | 2 (call relationships) | In `src/resources/skills.ts`, which method calls `removeOwnedFiles` for a packaged skill directory at line 1654, and which options argument does that call pass? |
| 5 | 2 (call relationships) | Of the call sites of `ownedSkillFiles`, which one passes a second argument? Name the variable it passes and the expression that variable is computed from. |
| 6 | 3 (allowed or refused) | Under what conditions does `removeOwnedFiles` in `src/skill-owned-files.ts` delete a file in a skill directory? List every condition that can stop a delete, not only the one that allows it. |
| 7 | 3 (allowed or refused) | A member edited a shipped skill's Python script, so its bytes no longer match any packaged digest. A `.pyc` for that script sits in the skill's `__pycache__`. Will `removeOwnedFiles` delete that `.pyc`? Would the answer change if the `.py` was never in the directory? |
| 8 | 4 (where data is stored) | Where does the T3 runtime keep its state directory (its journal, its `settings.lock` and its `added-projects.json`) for a member whose user home is H? Give the full path expression and name the function that builds the state root it uses. |
| 9 | 4 (where data is stored) | Give the path of the sandbox runtime's journal for a member whose home is H, and name the module that builds that path. |
| 10 | 5 (error or failure) | When copying a file into the backup directory fails inside `removeOwnedFiles`, for example because the disk is full, is the original file deleted? Where does the failure appear in the returned result, and does the `backedUp` count change? |
| 11 | 5 (error or failure) | A packaged skill directory is removed by another tool after its digests are loaded but before `removeOwnedFiles` walks it. What does `removeOwnedFiles` return, and would the caller in `src/resources/skills.ts` record the directory as removed? |
| 12 | 6 (knowledge boundary) | The ZCode tool definition sets a 32768-byte hook output limit and cites ZCode's documentation for it. Can the repository alone show, by a measured run, that ZCode 3.16.2 drops a hook reply longer than that limit? If not, say what the repository does contain for that claim. |
