# Validation questions, run 4

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module starts the `teamai dashboard` HTTP server, and which module produces the dashboard's HTML page? |
| 2 | Type 1 (component responsibility) | What does `teamai skill exclude` keep track of, and which module owns that list rather than the skill command itself? |
| 3 | Type 1 (component responsibility) | What does the default-scorers module own for the three shipped scorers, and what does it leave to the scorer files a team provides? |
| 4 | Type 2 (call relationships) | When `teamai recall` runs a search, which functions does it call to rank the results and format them, and where does the auto-upvote step fit in? |
| 5 | Type 2 (call relationships) | When pull delivers MCP servers, how does the path go from the pull step to the per-tool config files, and which helper writes the JSON documents? |
| 6 | Type 2 (call relationships) | When `teamai uninstall` removes files that pull delivered, which helper does it call to remove them, and how does that helper relate to the delivered-copies record? |
| 7 | Type 3 (allowed or refused in a state) | Can a request that does not come from the local machine change data through the dashboard's write routes, and what response does it get? |
| 8 | Type 3 (allowed or refused in a state) | Can `teamai env` set a variable whose name teamai reserves for itself, and where is the list of reserved names defined? |
| 9 | Type 4 (where data is stored or written) | Where does `teamai env` keep team-scoped secret values on disk, and where does it keep machine-scoped ones? |
| 10 | Type 4 (where data is stored or written) | Where are the thresholds that gate promoting a learning defined, and where is a learning's promoted status written after the promotion succeeds? |
| 11 | Type 5 (error or failure case) | If a team's scorer file fails to parse or reads a variable the default scorer does not offer, how does pull report the failure, and does pull still deliver the other scorers? |
| 12 | Type 6 (knowledge boundary) | How does the web-tree-sitter library's WASM loader locate and instantiate grammar files internally? |
