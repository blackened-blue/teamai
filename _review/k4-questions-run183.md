# teamai validation questions, run 183

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `computeDailyStatsDelta` (`src/session-trends.ts`), which counter is added as a signed difference against the previous report instead of through `positiveDelta`, and why does the code say it must be signed? |
| 2 | 1 (component responsibility) | `summarizeSessionCosts` (`src/session-trends.ts`) averages session costs over two windows. How is each window bounded relative to the current UTC day, which day field places a session in a window, and which sessions are left out of the average? |
| 3 | 1 (component responsibility) | In `takeDailySession` (`src/session-trends.ts`), which flags does the `taken` share carry for `succeeded` and `corrected`, and which flags does the `left` snapshot keep? |
| 4 | 2 (call relationships) | The `/api/trends` handler in `src/dashboard.ts` passes two different inputs to `summarizeTrendWindow` and `summarizeSessionCosts`. What does each one receive, and which function produces the input to `summarizeTrendWindow`? |
| 5 | 2 (call relationships) | In `aggregateDailySessions` (`src/session-trends.ts`), how is a session's `requestDaily` computed when its metric from `aggregateSessionMetrics` has `segments`, and which function supplies it when the metric has none? |
| 6 | 3 (allowed or refused) | `parseRequestDaily` (`src/session-trends.ts`) reads a stored day whose `costMicros` is the string "abc" and whose `pricedRequests` is 3. Is that day kept, and if so, what value does its `costMicros` take? |
| 7 | 3 (allowed or refused) | `recordSessionOwners` (`src/session-owners.ts`) is given the session IDs `pid-123` and one that is already recorded in the owners log. Does either one get appended to `session-owners.jsonl`, and what happens when the append itself fails? |
| 8 | 4 (where data is stored) | `writeReportedDailySessions` in `src/team-push.ts` writes the daily-sessions snapshot through `scopeSnapshotPath`. Give the file path it writes for a scope whose data home is a directory other than the teamai home directory, and the file path it writes for a scope whose data home is the teamai home directory, both relative to the teamai home. |
| 9 | 4 (where data is stored) | Which file in the teamai home holds the session-owners log, which function appends lines to it, and which two fields does each line hold? |
| 10 | 5 (error or failure) | `parseDailySnapshot` (`src/session-trends.ts`) is given a snapshot entry whose `prompts` field is the string "3" instead of a number. Does it throw, and what value does it return? |
| 11 | 5 (error or failure) | `takeDailySession` (`src/session-trends.ts`) is called with a run whose `requestDaily` has a date that the left snapshot's request costs do not hold. What happens to that date's cost in the returned `taken` snapshot and in the returned `left` snapshot? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time, in milliseconds, that `summarizeTrendWindow` takes to run over 50,000 daily buckets on a maintainer's machine? |
