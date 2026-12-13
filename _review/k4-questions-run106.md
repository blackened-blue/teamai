# teamai validation questions, run 106

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In the teamai dashboard server, which module decides whether a non-GET request may proceed, and which module sends the refusal response when it may not? |
| 2 | 1 (component responsibility) | In src/update.ts, which function returns the live, stale or missing verdict for the update lock file, and does the exported lockState function ever modify the lock file? |
| 3 | 1 (component responsibility) | Which module defines the environment variable TEAMAI_PROGRESS_STREAMS, and which module sets it on the process environment of a command step? |
| 4 | 2 (call relationships) | In src/utils/fs.ts, does writeJsonAtomic delegate its temp-file write to writeFileAtomic, or does it carry its own temp-file code, and which fs-extra calls does it make to write and replace the target? |
| 5 | 2 (call relationships) | When teamai source add runs, which functions does it call before the duplicate-name check, in what order, and which of those calls can end the command before that check runs? |
| 6 | 3 (allowed or refused) | A POST to the teamai dashboard server has Content-Type application/json, a Host header of localhost on the dashboard port, and an Origin header of https://localhost on that same port. Is it accepted as a local write, and if refused, which status code and message does the server return? |
| 7 | 3 (allowed or refused) | A source named alpha is configured for repo URL X. A user runs teamai source add with URL X and --name beta. Does the command refuse, does it contact the remote repository before refusing, and what exit code does it leave? |
| 8 | 4 (where data is stored) | While writeFileAtomic in src/utils/fs.ts writes a file, where does its temp file live, and what does the temp file's name contain? |
| 9 | 4 (where data is stored) | Where does teamai keep its update lock file, and which fields does the JSON payload written for the process that took the lock contain? |
| 10 | 5 (error or failure) | The update lock file contains the text "not a lock" and names no owner. Does teamai count the lock as held or as stale, and what does it write to the user? |
| 11 | 5 (error or failure) | A delivered team path is listed in teamai's git exclude block, but a rule in a git ignore file re-includes it, so git still sees it. What does the teamai doctor check "Delivered team resources are kept out of git" return, what fix text does it give, and does the check itself remove the re-including rule? |
| 12 | 6 (knowledge boundary) | How many milliseconds does teamai dashboard take to answer its first HTTP request on a team repo with 1,000 sessions, as measured on a typical developer machine? Name the repository file that records the measurement. |
