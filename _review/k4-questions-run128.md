# teamai validation questions, run 128

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/utils/fs.ts`, what does `isIgnored(name)` decide? Name each kind of pattern it checks beyond the fixed names in `IGNORED_NAMES`, including the one that covers the folders a cut-short pre-push sync leaves behind. |
| 2 | 1 (component responsibility) | `resolveReal` in `src/utils/path-safety.ts` is called with `D/link/new.txt`, where `D` is an existing real directory and `link` is a dangling symbolic link inside it. What path does it return, and does it follow `link`? |
| 3 | 1 (component responsibility) | `lenientList(z.string())` from `packages/shared/src/json.ts` parses the input `["a", 3, null, "b"]`. What is the output, and which part of the schema drops the bad entries? |
| 4 | 2 (call relationships) | In `writeJsonKeepingComments` (`src/utils/fs.ts`), when the file already holds JSON with comments, which function computes the text that is written and which function performs the write? For an absent or plain-JSON file, which callback is used instead? |
| 5 | 2 (call relationships) | Which function in `src/utils/branch-worktree.ts` calls `refusedWriteIn`, under what condition does it reach that call, and which folders does it probe? |
| 6 | 3 (allowed or refused) | A file exists at the pi extension hook path, has no teamai marker, and this process has no read permission on it (mode 000). Does `injectPiHooks` overwrite it? Name the function that decides and what it returns for this file. |
| 7 | 3 (allowed or refused) | `copyDir` in `src/utils/fs.ts` copies a skill folder that contains `review.draft.md`, `cache.pyc` and a `.git/` folder. Which of these reach the destination, and which check excludes each one? |
| 8 | 4 (where data is stored) | When `writeFileAtomic` is called on a path that is a symbolic link to a regular file in another directory, in which directory is its temporary file created, and what is the temporary file's name pattern? |
| 9 | 4 (where data is stored) | When the pre-push sync builds an updated copy of a skill folder, where do its `staged` and `previous` folders live relative to the skill folder, and what name pattern do they follow? |
| 10 | 5 (error or failure) | A file holds the text `[1, 2]`. Compare `readJson` and `readJsonObject` in `src/utils/fs.ts` on this file: what does each return, and is anything logged? |
| 11 | 5 (error or failure) | Two symbolic links `a` and `b` in the same directory point at each other. When `writeFileAtomic` is called on `a`, which check fails, what error message is thrown, and is any temporary file created before the error? |
| 12 | 6 (knowledge boundary) | `parseYaml` in `packages/shared/src/yaml.ts` is given a document with the mapping key `a` written twice (`a: 1` then `a: 2`). Does it throw, print a warning, or return a value? Which part of that behavior is decided by teamai's code, and which part by the library it calls? |
