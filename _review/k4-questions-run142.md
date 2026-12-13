# teamai validation questions, run 142

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/utils/jsonl-store.ts`, what does `appendJsonl` do with a record when the lock is still held after the hook wait budget, and what does it return to its caller? |
| 2 | 1 (component responsibility) | In `src/utils/canonical-json.ts`, what does `canonicalJson` produce for an object whose keys are not in sorted order, for a field whose value is `undefined`, and for a `Date` value? |
| 3 | 1 (component responsibility) | In `src/utils/hook-source.ts`, what does `hookSourceMatches` compare between the installed hook text and the expected text, which parts of the text does it replace with placeholders before comparing, and what must hold for the launcher paths on disk? |
| 4 | 2 (call relationships) | Which source files import `hookSourceMatches` from `src/utils/hook-source.ts`? In `src/opencode-hooks.ts`, which exported function calls it, and what expected text does that function pass? |
| 5 | 2 (call relationships) | In `packages/runtime-tools/src/confined.ts`, trace how a tool's reported error text reaches the failure code that `outcomeOf` returns. Name the function that reads the text and the function that decides between the `usage_limited` and `confined_failed` codes. |
| 6 | 3 (allowed or refused) | Suppose an installed hook file has the same text as the expected file except that its `const NODE` line names a relative path such as `./node` instead of an absolute path. Does `hookSourceMatches` return true for it? Name the check that decides. |
| 7 | 3 (allowed or refused) | Can `assertSafePath` in `src/utils/path-safety.ts` accept a target inside an allowed root when that target is a symlink whose real location is outside every allowed root? Explain how it resolves the target before comparing. |
| 8 | 4 (where data is stored) | Where does a member's value for a team's declared secret live on their machine? Give the directory and the rule that names the file, including what the file name is a hash of when the team repo has a configured URL. |
| 9 | 4 (where data is stored) | When `appendJsonl` in `src/utils/jsonl-store.ts` writes a record, which files besides the store file can it create beside that file? Give the name pattern of each and say which one is the lock. |
| 10 | 5 (error or failure) | A team's `env/secrets.yaml` declares two secrets: a valid key `API_TOKEN` and a key `db-password` that contains a hyphen. What does the reader in `src/resources/secrets.ts` return for that file, and does the valid key come through? |
| 11 | 5 (error or failure) | A tool's run exits with a non-zero code, and its reported error text is "You've hit your limit · resets 3pm", but its typed error kind is `other`. What failure code does `packages/runtime-tools/src/confined.ts` return for the run, and which branch decides it? |
| 12 | 6 (knowledge boundary) | How many milliseconds does a teamai hook's `appendJsonl` lock wait take at the 95th percentile on a loaded developer laptop, according to teamai's own recorded benchmark or telemetry numbers? |
