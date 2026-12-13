# teamai validation questions, run 159

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/checkout-roles.ts`, which exported function applies a workflow copy's recorded team role to a config at load time, and what does that function return when `checkout-roles.json` exists but cannot be read? |
| 2 | 1 (component responsibility) | `packages/runtime-sandbox/src/journal-root.ts` exports `sandboxJournalRoot`. Which path segment does it add to the root that `runtimeStateRoot` returns, and what reason does its doc comment give for living in its own module? |
| 3 | 1 (component responsibility) | The ZCode family export in `packages/tool-zcode/src/index.ts` sets several fields to empty objects. Which fields are they, and what does the file's doc comment say teamai does not do for ZCode? |
| 4 | 2 (call relationships) | In `src/config.ts`, `applyRoleAssignment` makes two calls in sequence. Name both, in the order they run, and say which call's result the function returns. |
| 5 | 2 (call relationships) | In `removeHome` in `src/uninstall.ts`, where is `removeSandboxWarm` called relative to `removeAllBut`, and what two conditions must hold for it to run? |
| 6 | 3 (allowed or refused) | Does the `trae` tool definition in `packages/tool-trae/src/definitions.ts` declare a user-scope read path for workflow agents? If it does not, what reason does the code comment give? |
| 7 | 3 (allowed or refused) | Can an entry in `checkout-roles.json` ever set `stepRole` on a config whose scope is user rather than project? Answer from the condition in `withCheckoutRole` in `src/checkout-roles.ts`. |
| 8 | 4 (where data is stored) | For a project-scope config, where on disk is `checkout-roles.json` kept, and what value is used as the key of each copy's entry in it? |
| 9 | 4 (where data is stored) | For a member whose home directory is `H`, under which folder does the sandbox runtime keep its journal, according to `packages/runtime-sandbox` and `packages/runtime-protocol`? |
| 10 | 5 (error or failure) | A project's `checkout-roles.json` exists but is not valid JSON. A workflow copy's place step then calls `recordCheckoutRole` for that copy. What does the call return, and does it rewrite the file? |
| 11 | 5 (error or failure) | If another writer holds the `checkout-roles.json` lock for the whole wait, what does `recordCheckoutRole` return, and how many lock attempts does it make before it gives up? |
| 12 | 6 (knowledge boundary) | On a macOS laptop running the 2026 release, what is the measured wall-clock time in milliseconds that `withCheckoutRole` adds to a project config load when `checkout-roles.json` holds 500 entries? |
