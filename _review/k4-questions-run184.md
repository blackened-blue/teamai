# teamai validation questions, run 184

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/copilot-hook-claim.ts`, which inputs does `claimCopilotHookEvent` hash into the claim key, and where does the session ID part of that key come from? |
| 2 | 1 (component responsibility) | In `packages/tool-core/src/family.ts`, which fields does the `ToolFamilyFacts` interface declare, and which fields does the `ToolFamily` interface add or redefine on top of them? |
| 3 | 1 (component responsibility) | `packages/tool-trae/src/facts.ts` exports one value. Which fields does that value hold, and which fields of the family in `packages/tool-trae/src/index.ts` does it leave out? |
| 4 | 2 (call relationships) | When a PostToolUse payload whose `tool_name` is `TodoWrite` reaches `runHookFastPath` in `src/hook-fast-path.ts`, does the fast path start the background child? Name the code that then produces the TodoWrite hint. |
| 5 | 2 (call relationships) | In `src/hook-dispatch-cli.ts`, for a Copilot hook that is not a background pass, list the checks that run before `claimCopilotHookEvent` is called, in order, and state what each one does when it fails. |
| 6 | 3 (allowed or refused) | A Copilot hook payload has no usable `timestamp` field. Does `claimCopilotHookEvent` let this copy run or refuse it? Name the branch that decides and whether it writes a claim file. |
| 7 | 3 (allowed or refused) | With `TEAMAI_RECALL_DISABLED=1` in the environment, you pipe a valid TodoWrite PostToolUse payload into `teamai todowrite-hint --stdin`. Does the command print a hint? Check the command definition in `src/index.ts` and the function it calls. |
| 8 | 4 (where data is stored) | Where does the TodoWrite hint record that a session was already hinted? Give the directory, the file name pattern, and how long a record still counts as current. |
| 9 | 4 (where data is stored) | Where does `claimCopilotHookEvent` write a claim file? Give the directory under the teamai home, the day component of the path, and how the file name is built. |
| 10 | 5 (error or failure) | If the claim file for an event already exists, `claimCopilotHookEvent` returns false. If creating the claim directory instead fails with `EACCES`, what does it return, and which line of code produces that result? |
| 11 | 5 (error or failure) | The TodoWrite hint cache file for a session contains invalid JSON, and writing the replacement cache also fails. Does `shouldSkipTodoWriteHint` return true or false, and does `todoWriteHint` still print the hint? |
| 12 | 6 (knowledge boundary) | Using only the repository's code and documentation, state the measured wall-clock overhead in milliseconds that the Copilot claim step adds to one hook invocation on macOS. |
