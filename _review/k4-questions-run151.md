# teamai validation questions, run 151

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/update-policy.ts`, which three timeout constants does `UPDATE_BUDGET_MS` add together, and what fixed margin does it add on top of them? |
| 2 | 1 (component responsibility) | In `packages/tool-qoder/src/launch.ts`, what executable name and what argument list does the headless `call` give Qoder CLI for a prompt, and which function reads its reply? |
| 3 | 1 (component responsibility) | Why does `sandboxJournalRoot` in `packages/runtime-sandbox/src/journal-root.ts` sit in its own module instead of inside the sandbox runtime's code, and which directory under a member's home does it return? |
| 4 | 2 (call relationships) | Starting from `sendWebhook` in `src/webhook.ts`, list the functions called in order until the Feishu message text is built. |
| 5 | 2 (call relationships) | Starting from the hidden `track --stdin` branch in `src/index.ts`, which function in `src/usage-tracker.ts` does it call, which function in another module resolves the config for the hook payload, and which function receives the payload for crediting? |
| 6 | 3 (allowed or refused) | Does `OpIdSchema` in `packages/runtime-protocol/src/protocol.ts` accept an operation id made of `op-` followed by eight uppercase hex digits, such as `op-ABCDEF01`? |
| 7 | 3 (allowed or refused) | In `packages/runtime-protocol/src/protocol.ts`, on Linux with `expandsHome` set to true, does `runsCommand` return true when the executable is `~/bin/t3` and the command is `t3`? What changes when `expandsHome` is false? |
| 8 | 4 (where data is stored) | For a usage event whose config data home resolves to the shared teamai home directory, which file and directory receive it? For a scope whose data home is another folder, which file receives it? (`src/usage-tracker.ts`) |
| 9 | 4 (where data is stored) | For a member whose home is H, under which relative path below H does the T3 runtime keep its state, per `packages/runtime-t3/src/main.ts` and `packages/runtime-protocol/src/state-root.ts`? |
| 10 | 5 (error or failure) | A feishu webhook endpoint has `retries` set to 2. Its URL returns HTTP 429 on the first two attempts and HTTP 200 on the third. How many fetch calls are made, what delays separate them, and what does `sendToEndpoint` in `src/webhook.ts` return? |
| 11 | 5 (error or failure) | A command's stdout is 65,537 UTF-16 code units long, and its second code unit is U+DC00 (a low surrogate). What does `boundedStdout` in `packages/runtime-protocol/src/protocol.ts` return: does it begin with `STDOUT_CUT`, and how many code units follow that cut text? |
| 12 | 6 (knowledge boundary) | What is the measured wall-clock time the detached update dispatch takes on a typical member's machine, and how often does it finish within `UPDATE_BUDGET_MS`? |
