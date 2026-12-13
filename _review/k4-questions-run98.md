# teamai validation questions, run 98

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When `teamai score` runs without `--driver`, which module decides from the config levels which driver starts the run, and does that module itself open or start any driver? |
| 2 | 1 (component responsibility) | Does a fleet member (`teamai workflow resume --next --pool`) keep a copy of the run's record file in its own data home? Name what it does keep there, and the module whose header comment says so. |
| 3 | 1 (component responsibility) | Which function writes the JSON envelope that a `teamai score` call prints, and which field of that envelope makes the process exit with code 1? |
| 4 | 2 (call relationships) | In the `teamai score --drain` path, which function in `src/score-drain.ts` asks for the default driver, and which function does `driveByDefault` call directly to load the team's `teamai.yaml`? |
| 5 | 2 (call relationships) | For a webhook fired by a hook event, which functions sit between the hook handler and the HTTP POST, and which step runs before the HMAC signature is computed over the request body? |
| 6 | 3 (allowed or refused) | A team's `teamai.yaml` sets `workflows.driver` to `skill`, and the member's own config files set no driver. When the member runs `teamai score --session <id> --scorer <name>` without `--driver`, does the run start on the skill driver, and what happens to the team setting? |
| 7 | 3 (allowed or refused) | A team repo defines a driver whose only runtime entry is a fleet runtime (`use: fleet`). Can a member run `teamai workflow resume --next --pool --driver <that driver>` and take an attempt on it? Name the function that makes the decision. |
| 8 | 4 (where data is stored) | Relative to the data home, in which folder does a session-start capture file go, and what is the file named? |
| 9 | 4 (where data is stored) | A member in self mode caches a benchmark suite named `nightly`. Under which folder of the data home does its cache file go, and how does that path differ for a member outside self mode? |
| 10 | 5 (error or failure) | An endpoint answers every webhook POST with HTTP 429, and its `retries` setting is 2. How many POSTs does one event produce, and can the webhook send throw an error into the command that fired it? |
| 11 | 5 (error or failure) | The lock path given to `acquireLock` holds a directory instead of a lock file. Does `acquireLock` remove the directory, return false, or throw? If it throws, what text does the message begin with? |
| 12 | 6 (knowledge boundary) | When the webhook sender passes a string body to Node's built-in `fetch`, does the runtime add a `Content-Length` header by itself, or does it send the body with chunked transfer encoding? |
