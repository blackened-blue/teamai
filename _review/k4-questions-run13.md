# teamai knowledge base validation questions, run 13

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `src/default-driver.ts` decide for `workflows.driver`, and which parts of starting a run does it leave to other modules? |
| 2 | Type 1 (component responsibility) | What is the difference in responsibility between `scripts/model-prices.ts` and `scripts/update-model-prices.ts`? |
| 3 | Type 1 (component responsibility) | Which dashboard module holds the stylesheet text and which holds the browser script, and what does `src/dashboard-html.ts` do with them? |
| 4 | Type 2 (call relationships between modules) | Which entry points resolve the default driver through `resolveDefaultDriver`, and what does `workflow start` do differently when no `--driver` flag is given? |
| 5 | Type 2 (call relationships between modules) | How does the `teamai/remove-delivered` lint rule relate to the `delivered-copies` helper, and which test covers the helper's file behavior? |
| 6 | Type 2 (call relationships between modules) | How does `scripts/agent-wait-budget.ts` make the agent-wait preload script run inside the processes it measures, and what does the preload log about each process? |
| 7 | Type 3 (what is allowed or refused in a state) | Which `workflows.driver` values does default driver resolution refuse, and what happens to the refused value at its own level? |
| 8 | Type 3 (what is allowed or refused in a state) | Under what condition does `isLocalWrite` in `src/dashboard/http.ts` refuse a dashboard request, and which request properties and port does it check? |
| 9 | Type 4 (where data is stored or written) | Where is the token price catalog stored in the repository, and under what condition does the refresh script rewrite it? |
| 10 | Type 4 (where data is stored or written) | Where does the agent-wait preload write its log, and which script chooses that path? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `scripts/update-model-prices.ts` do when it cannot fetch the LiteLLM price document, and does it leave the catalog file untouched? |
| 12 | Type 6 (knowledge boundary) | How does the LiteLLM project decide which price to publish for a newly released model, and how often does its price JSON change upstream? |
