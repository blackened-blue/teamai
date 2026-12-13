# teamai validation questions, run 120

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In the teamai CLI, which function decides whether a team hook declared on a Claude event reaches a given AI tool, and which module defines the set of events that a bridged tool's team hooks are filtered against? Name the function, its file, and the set's file. |
| 2 | 1 (component responsibility) | Which module derives the 16-character `local_agent_id` used in agent status reports, and which inputs does that derivation hash? Does the derivation itself write anything to the member's disk? |
| 3 | 1 (component responsibility) | The module that decides where a tool's resource is written and where that tool reads it states what its answer may depend on. Name that module, list the inputs its answer may depend on, and say whether it may read `process.env` or the filesystem directly. |
| 4 | 2 (call relationships) | When a Codex project read gate is evaluated, `readGateVerdict` calls two functions from the Codex project trust module: one that determines whether the project is trusted, and one that builds the fix text. Name both functions, in the order they are called. |
| 5 | 2 (call relationships) | In the function that resolves the local agent id for a hook run, with `TEAMAI_LOCAL_AGENT_ID` unset, which call supplies the machine id argument and which supplies the install path argument to `deriveLocalAgentId`? In what order are those two calls evaluated? |
| 6 | 3 (allowed or refused) | A team's `hooks/hooks.yaml` declares a hook on the `SessionEnd` event, and a member's pull targets the `agy` tool, whose hooks are delivered through a bridge. Does teamai write that hook into the file the bridge runs? Answer yes or no, and say what teamai reports to the member when it does not. |
| 7 | 3 (allowed or refused) | A member runs `teamai push --message "update rules"`. Does the CLI accept the `--message` option on `push`? Answer accepted or refused, and say how the command-line parser handles it. |
| 8 | 4 (where data is stored) | On a macOS member whose home directory is `/Users/alex`, at what absolute path does teamai keep the team-hook file that the `pi` tool's bridge reads? Name the directory under the member's home that holds it. |
| 9 | 4 (where data is stored) | Does teamai persist the machine identity it reads for agent status reports anywhere on the member's disk? If not, where does a second call to the machine-id reader in the same process get its value? |
| 10 | 5 (error or failure) | On macOS, the `ioreg` command used to read the platform UUID fails or does not answer within its timeout. What does the machine-id reader return, and does the failure reach its caller as an error? |
| 11 | 5 (error or failure) | A member's Codex config file for a project read gate exists but is not valid TOML. What verdict kind does `readGateVerdict` return for that gate, and what must the member do according to the fix text? |
| 12 | 6 (knowledge boundary) | How many milliseconds does the macOS command `ioreg -rd1 -c IOPlatformExpertDevice` take to return on a typical Apple Silicon Mac, measured from a cold process start? |
