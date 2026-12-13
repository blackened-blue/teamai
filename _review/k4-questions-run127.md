# teamai validation questions, run 127

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | When resolveTeamwiki receives an --output directory, what wikiRoot and team values does it return, and which function skips the fixed-commit writability check for that target? |
| 2 | 1 (component responsibility) | collectEnvSecrets decides which environment variables count as secrets. Name the two conditions under which it leaves out an environment variable whose name matches its secret-name pattern. |
| 3 | 1 (component responsibility) | What does legacyUserHome return when os.homedir() and the teamai user home resolve to different directories, and what does it return when the teamai user home cannot be determined? Name the two provider modules that call it. |
| 4 | 2 (call relationships) | When redactJson masks a string value, which redact call does it make for that string, does that call reach the built-in secret-shape patterns, and are object keys masked too? |
| 5 | 2 (call relationships) | Starting from whileTeamwikiLocked in src/utils/teamwiki-root.ts, list the functions called in order until the import lock file name is computed, for a wiki root that is a team repo's teamwiki directory. Which path is hashed to name the lock: the teamwiki directory or the team repo root? |
| 6 | 3 (allowed or refused) | Does assertSafeResourceName accept the name skill%41? If it throws, give the exact error message text. |
| 7 | 3 (allowed or refused) | Does assertWithinRoot refuse a candidate that sits under root through a symbolic link whose target lies outside root? Does it refuse the candidate /work/teamai-other/file when root is /work/teamai? |
| 8 | 4 (where data is stored) | On disk, where is the import lock file for a teamwiki written? Give the directory, the file name pattern, and what the name is derived from. |
| 9 | 4 (where data is stored) | A workflow step has called useInstallHome with a different directory. In which home directory is the import lock file for that step's teamwiki written: the directory given to useInstallHome, or the member's home? Name the function that makes that choice. |
| 10 | 5 (error or failure) | A lock file written by an import on another machine, with a different host name, records a start time one hour ago and has no run directory. What happens when this machine runs an import against the same teamwiki? Name the error class thrown, if any, and what its message tells the person to do next. |
| 11 | 5 (error or failure) | The import lock directory under the member's home cannot be created because permission is denied. Does acquireImportLock throw? What happens to the error, and what does the caller receive? |
| 12 | 6 (knowledge boundary) | What was the median wall-clock wait, in milliseconds, that real team imports spent waiting for the import lock over the last 30 days on the team's machines? Answer from the repository only. |
