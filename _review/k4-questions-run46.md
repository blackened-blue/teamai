# Validation questions, run 46

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module renders the output of `teamai status`, and which helper does it call for the team repo's ahead, behind and modified counts? |
| 2 | 1 (component responsibility) | Which two sources feed the output of `teamai hooks list`, and which module supplies each one? |
| 3 | 1 (component responsibility) | Which module parses a learning document's frontmatter, and what happens to a field whose value has the wrong type? |
| 4 | 2 (call relationships) | When `teamai contribute` saves a learning, which module holds it in the durable queue, and which module decides whether it reached origin and can be dropped from that queue? |
| 5 | 2 (call relationships) | Which entry points call `sendWebhook`, and which events does each one send? |
| 6 | 2 (call relationships) | Which modules set, send and check the sandbox runtime protocol version, and where is the constant itself defined? |
| 7 | 3 (allowed or refused) | What does `teamai contribute --namespace <ns>` refuse, and what does `--namespace ""` do instead? |
| 8 | 3 (allowed or refused) | What does teamai do with a runtime whose RUNTIME.yaml declares a protocol other than the one this teamai speaks? |
| 9 | 4 (data storage) | Where does `teamai status` read its "last push" and "last pull" values from on a machine? |
| 10 | 4 (data storage) | Which key in the local config.yaml records a team repo's git remote URL, and which file holds it for a user-scope install? |
| 11 | 5 (error or failure) | When a push or pull webhook endpoint still fails after its retries, what does teamai print, and does the push or pull command's result change? |
| 12 | 6 (knowledge boundary) | How does Vitest schedule test files across its worker threads internally? |
