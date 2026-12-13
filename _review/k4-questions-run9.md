# k4 validation questions, run 9

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `readWorkspaceChildren` attach to the workspace config, and what does it refrain from doing to the child repos it finds? |
| 2 | Type 1 (component responsibility) | Which evidence folder does `rebuildWikiIndex` read, and what per-project fields does it collect from each project's files before writing the index? |
| 3 | Type 1 (component responsibility) | What is the difference between `log.persist` and `log.error` in the shared logging helper, and where does each one's message end up? |
| 4 | Type 2 (call relationships between modules) | When `readTokenUsage` is called with the `agy-transcript` or `opencode-db` format, which store directory does it hand to the format reader, and where does that directory come from? |
| 5 | Type 2 (call relationships between modules) | For an scp-style SSH remote such as `git@host:group/repo.git`, which functions does the provider registry call, in what order, to arrive at a provider name? |
| 6 | Type 2 (call relationships between modules) | Which module must a runtime package use to read and answer protocol requests instead of parsing them itself, and which lint rule enforces that? |
| 7 | Type 3 (what is allowed or refused in a given state) | Under what conditions does `WorkflowFolder.read` report a workflow folder as invalid instead of returning its files? |
| 8 | Type 3 (what is allowed or refused in a given state) | Which shell pattern does the `teamai/piped-git` lint rule refuse, and what does the rule's message tell the author to do instead? |
| 9 | Type 4 (where data is stored or written) | Where does the benchmark suite cache store a cached suite's file, and how does that location differ between a self-mode config and an ordinary one? |
| 10 | Type 4 (where data is stored or written) | Where does the verify-world ledger write its report, and how is the next report's file name chosen? |
| 11 | Type 5 (error or failure case and how it is reported) | What happens in `detectProviderForInit` when the host is unknown and a self-hosted GitLab instance is detected, and how does the caller learn what to do next? |
| 12 | Type 6 (knowledge boundary) | How does the upstream LiteLLM project decide which prices go into its model price list, and how often does it publish a new version? |
