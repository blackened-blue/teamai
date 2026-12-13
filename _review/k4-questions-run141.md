# teamai validation questions, run 141

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/resources/inherited-folders.ts`, what does `InheritedFolders.merge` do with a file that the team folder and teamai's default both hold in the same language family, and in what order does it return the merged `files`? |
| 2 | 1 (component responsibility) | What does `FolderFiles.text` in `src/resources/folder-files.ts` change in a file's raw text, and in what order? Which rule does its doc comment name as the reason it exists? |
| 3 | 1 (component responsibility) | In `packages/shared/src/entries-under.ts`, how does `entriesUnder` treat a symbolic link to a folder found inside `dir`, and what does its doc comment say would go wrong with Node's recursive `readdir` form? |
| 4 | 2 (call relationships) | In `src/pull.ts`, the function that calls `resetWarnOnce()` has an early exit before that call. When `options.teamRef` is set and `options.dryRun` is true, what does that exit print, what does it set on `process.exitCode`, and is `resetWarnOnce()` reached? |
| 5 | 2 (call relationships) | In `src/hook-fast-path.ts`, `runHookFastPath` reads a hook's stdin and then either hands it to the full dispatch or spawns a background child. Under which two conditions does it hand the stdin off, and which call in `src/hook-dispatch-cli.ts` picks up that handed-off stdin? |
| 6 | 3 (allowed or refused) | A team folder merged through `InheritedFolders.merge` with marker `MARKER.md` holds a file whose language family teamai's folder does not have, and the team folder holds no file of the marker's family. Is that file in the merged `files` result, and where does it go instead? |
| 7 | 3 (allowed or refused) | A team's `tags.yaml` gives skill `alpha` the tag `backend`. A member subscribes to `frontend` only, and a skill `beta` has no entry in the tags table. Under `filterByTags` in `src/utils/tags.ts`, is `alpha` included or skipped, and is `beta` included or skipped? |
| 8 | 4 (where data is stored) | Where does `src/utils/warn-once.ts` keep the record of messages it has already shown, how long does that record live, and what clears it? |
| 9 | 4 (where data is stored) | When the hook fast path hands stdin to the full dispatch, under which global name is the text stored, and why does `src/utils/hook-stdin.ts` store it there instead of in a module variable? |
| 10 | 5 (error or failure) | In `src/utils/warn-once.ts`, a message was already passed to `warnOnce` earlier in the same run. If the identical message is then passed to `errorOnce`, is it logged at error level? Explain what `errorOnce` does with it. |
| 11 | 5 (error or failure) | In `src/utils/hook-stdin.ts`, a host writes a hook payload but never closes stdin. What does `readStdin` return, how long does it wait before giving up, and what does it do to the stream when that deadline passes first? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time, in milliseconds, of one `FolderFiles.read` call on a folder of 1,000 files, measured on a maintainer's macOS laptop with an SSD? |
