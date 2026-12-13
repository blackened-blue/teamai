# teamai validation questions, run 165

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/webhook.ts`, which bytes does the `X-TeamAI-Signature` header's HMAC cover, and which function performs the secret scrub that runs before that signing? |
| 2 | 1 (component responsibility) | For a skill-use event, which function in `src/webhook-formatters.ts` decides whether the Feishu message text gets a `Skill:` line, and does the generic JSON formatter pass the event's `data` field through unchanged or filter it? |
| 3 | 1 (component responsibility) | Which exported function in `src/usage-tracker.ts` enforces the cap on how many events a scope's usage file keeps, and where in `src/pull.ts` is it called relative to the truncate calls? |
| 4 | 2 (call relationships) | What timeout in milliseconds is the update handler registered with in the hook table of `src/hook-handlers.ts`, which constants in `src/update-policy.ts` make up that value, and is the handler registered as a background hook? |
| 5 | 2 (call relationships) | Trace a `describe` request in the skill driver for the workflow `teamai-import-from-mr`: which module's `proposals` function produces the values, and is that module loaded when describe starts or only when it asks for proposals? |
| 6 | 3 (allowed or refused) | In `src/workflow-offers.ts`, would a session be offered a workflow whose definition declares no `invoke` field, and what other conditions make `offerable` return undefined? |
| 7 | 3 (allowed or refused) | Does the `trae` entry in `packages/tool-trae/src/definitions.ts` give teamai a user-scope MCP location it writes to? If not, what reason does the file give, and where does Trae's project MCP file sit? |
| 8 | 4 (where data is stored) | For a config whose data home is the shared teamai home directory, which file holds its usage events, where is the known-skills list stored, and which lock file guards it? |
| 9 | 4 (where data is stored) | For a member whose user home is H, in which directory does the paseo step runtime keep its journal, and which other step runtimes keep state in sibling directories under the same parent? |
| 10 | 5 (error or failure) | A team webhook endpoint with `retries` set to 2 receives an HTTP 503 from its server on every attempt. How many requests does teamai send, what delays separate them, and does `sendWebhook` throw to the command that fired it? |
| 11 | 5 (error or failure) | A live process holds the known-skills lock for the whole wait when a skill use is recorded in `src/skill-use.ts`. Is the usage event still written to the scope's usage file, is the skill added to `known-skills.json`, and does the hook fail? |
| 12 | 6 (knowledge boundary) | How many milliseconds does one successful webhook POST to a Feishu endpoint take from a teamai run on a real member laptop, measured as the median over 100 runs? |
