# teamai validation questions, run 170

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/tool-joycode`, which file does every teamai command load, which file constructs the JoyCode session adapter, and why is the adapter kept out of the file every command loads? |
| 2 | 1 (component responsibility) | What does the `ToolFamily` interface in `packages/tool-core/src/family.ts` add beyond `ToolFamilyFacts`, and when does teamai load those added parts? |
| 3 | 1 (component responsibility) | In `packages/tool-muse/src/muse-session.ts`, which process runs the session-log reader, and why must that reader read `XDG_DATA_HOME` when it runs rather than once at an earlier time? |
| 4 | 2 (call relationships) | When the local workflow driver checks whether the tool a step names is on PATH, which two functions does the check call, in what order, and in what case does it return false without looking for an executable? |
| 5 | 2 (call relationships) | A session platform name is not a key of `ADAPTER_REGISTRY` in `src/session-flow/adapters/index.ts`, but it belongs to a declared instance. Which function resolves its adapter factory, and which object's method does that factory call? |
| 6 | 3 (allowed or refused) | A caller asks for a session adapter of platform `muse` with use `write`. What does `noAdapter` in `src/session-flow/agent-session.ts` return, and under which code and reason? |
| 7 | 3 (allowed or refused) | Does teamai write a SubagentStop built-in hook for the JoyCode tool? Name the descriptor field that decides it and the function that reads it. |
| 8 | 4 (where data is stored) | `XDG_DATA_HOME` is set to a blank string, the user's home directory is `/Users/x`, and the session id is a valid UUID. Where does the Muse Code session-log lookup search, in what order do it visit the folders, and what does it return when no file exists? |
| 9 | 4 (where data is stored) | A member sets `JOYCODE_HOME` to `/srv/jc`, an absolute path, and has no other JoyCode home setting. Which directory holds the JoyCode session transcripts that teamai reads? |
| 10 | 5 (error or failure) | A Muse Code `exec --json` stream ends with a `run.terminal.completed` record whose payload has `terminal` set to `completed`, a `text` of only spaces, and no `reason`. What does the Muse stdout reader return? |
| 11 | 5 (error or failure) | `TEAMAI_AI_TOOL` is set to `joycode`. A workflow prompt step names no tool, no `--tools` or `workflows.tools` setting applies, and there is no runtime default. What does `launchToolFor` return, with which failure code and message? |
| 12 | 6 (knowledge boundary) | On a real member machine, what is the median wall-clock time from spawn to the terminal record for one headless `muse exec` call that teamai launches for a one-line prompt? |
