# K4 validation questions, run 10

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `writeChildBrief` (`src/workflow/drivers/skill/child-brief.ts`), what does the child's "How to work" section say about git and about which paths it may read for each `changes` value, and what does `confined` forbid? |
| 2 | 1 (component responsibility) | What does `UsageLimits.resetOf` (`src/workflow/usage-limits.ts`) return for a message of the form `usage limit reached|<n>`, and how does it decide whether `<n>` is in seconds or milliseconds? |
| 3 | 1 (component responsibility) | What does `isCalibrationSampled` (`src/benchmark/calibration.ts`) use as its sampling key, and why does that choice let a resumed run sample the same trials? |
| 4 | 2 (call relationships) | Which driver passes previously kept usage limits into `UsageLimits.open`, and which driver opens an empty book without passing any kept state? |
| 5 | 2 (call relationships) | When `removeRunWorktree` (`src/workflow/worktree.ts`) finds a run worktree whose directory no longer exists, which function does it call instead of `removeWorktree`? |
| 6 | 2 (call relationships) | Which modules call `parseSnapshot` on text read from `teamai-reports`, and what do they receive from it? |
| 7 | 3 (allowed or refused in a state) | In `UsageLimitBook.whenIdle` called without `attended`, under what condition does it return a `past_cap` result instead of a `wait` result for a tool that is still held? |
| 8 | 3 (allowed or refused in a state) | In `comparePair` (`src/benchmark/pairing.ts`), which decider combinations exclude a pair, and does a pair where one side has no decider get excluded? |
| 9 | 4 (where data is stored or written) | Where does `ensureWorktree` (`src/workflow/worktree.ts`) place the workflow worktree for a branch, and where is the `teamai-setup-unfinished` marker kept for that worktree? |
| 10 | 4 (where data is stored or written) | Where does the benchmark suite cache (`src/benchmark/suite-cache.ts`) keep a member's last valid copy of a suite, and how is that location shared or separated across checkouts in self mode? |
| 11 | 5 (error or failure case) | What does `parseSnapshot` (`src/workflow/snapshot.ts`) return for a snapshot whose `snapshot` field is not `1`, which error code does it carry, and what hint does it give the operator? |
| 12 | 6 (knowledge boundary) | How does the ICU time zone database compile a zone's daylight-saving rules, and how would a zone whose rules changed after this Node build be resolved by `Intl.DateTimeFormat` internally? |
