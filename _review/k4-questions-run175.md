# teamai validation questions, run 175

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In review mode, `teamai import write-sections --review true` queues each non-empty section. Which module computes the `target.file` value stored in each queued item, and which module serializes the writes to `.teamai/pending-review.jsonl`? |
| 2 | 1 (component responsibility) | `packages/tool-openclaw` exports `facts` from `facts.ts` and `family` from `index.ts`. Which fields does `facts` carry, and which fields does `family` add beyond them? |
| 3 | 1 (component responsibility) | Which OpenClaw file decides that teamai keeps no OpenClaw session store, and what is the `sessions` value there? Which file holds the argv teamai runs to read OpenClaw's version, and what is that argv? |
| 4 | 2 (call relationships) | Trace the call path of `teamai import write-sections`: which module does its action load and call? In which module is `buildDualContext` imported, and where is it called? |
| 5 | 2 (call relationships) | After `useInstallHome(X)` is called in `packages/shared/src/home.ts`, which of `getUserHome`, `memberHome` and `expandHome` return a value based on X? By what route does `expandHome` reach that value? |
| 6 | 3 (allowed or refused) | A team sets an MCP server to project scope, and its tool is OpenClaw. What does `mcpScopeFor('openclaw', 'project')` in `src/tool-registry.ts` return, and which two descriptor fields cause that result? |
| 7 | 3 (allowed or refused) | `teamai import write-sections` runs with review off, and its reply is `{"business-api": "Orders API", "glossary": 42}`. `external-knowledge.md` already exists with all three managed anchors. Is the reply refused, and which managed sections change on disk? |
| 8 | 4 (where data is stored) | With `--review true`, where on disk does each queued section land? Give the file path form, what `target.file` is relative to, and what `source` the item records. |
| 9 | 4 (where data is stored) | For OpenClaw, from which file and under which key path does teamai read the MCP servers? Relative to which base is that file, and which syntax parser reads it? |
| 10 | 5 (error or failure) | `teamai import write-sections` runs with review off. Its reply has all three sections as empty strings, and `--sections-dir` names a folder that does not exist yet. What exists on disk afterward, and what does the run log? |
| 11 | 5 (error or failure) | `external-knowledge.md` has the glossary section heading, followed by a glossary open anchor with no matching close anchor. The reply supplies a glossary body and review is off. What happens to the existing open anchor, and where is the new anchor block placed? |
| 12 | 6 (knowledge boundary) | teamai reads OpenClaw's `openclaw.json` through the `json5` package, which `package.json` pins at `^2.2.3`. Does that parser accept a number with a leading plus sign, such as `+1`, and a hexadecimal literal, such as `0x1F`? Answer from the parser's own behavior, not from teamai's code. |
