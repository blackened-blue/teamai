# teamai validation questions, run 186

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which function in `src/dashboard/http.ts` is the write guard for non-GET dashboard requests, and at which line of `src/dashboard.ts` is it applied? |
| 2 | 1 (component responsibility) | How many API routes does the dashboard serve, and how are they split between exact paths and prefixed groups? |
| 3 | 3 (allowed or refused) | Can a non-GET request from a remote address reach the dashboard's write handlers? |
| 4 | 1 (component responsibility) | Which environment variable turns off recall run recording, and under which folder of a member's data home does the recall run line go? |
| 5 | 1 (component responsibility) | Which function removes tombstoned resources at the end of a pull, and at which line of `src/pull.ts` is it called? |
| 6 | 2 (call relationships) | Which function appends a resource name to the tombstone file, and which lines write that file? |
| 7 | 2 (call relationships) | Which function builds the reserved team env warning, and which env command calls it? |
| 8 | 3 (allowed or refused) | Can a team value set an env key that teamai reserves for its own paths? |
| 9 | 4 (where data is stored) | Where is the machine-level session owner index stored? |
| 10 | 5 (error or failure) | What does `teamai stats` write when it runs in dry run mode, and what does it leave alone? |
| 11 | 6 (knowledge boundary) | How long does a `/api/workflows` request take on a store with 10,000 events? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a browser receives the dashboard's SSE updates in real time? |
