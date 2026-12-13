# teamai knowledge base validation questions, run 60

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | How does recall's merged ordering rank a codebase hit against a learnings hit, and which score do the printed output and `teamai recall --check` keep? |
| 2 | Type 1 (component responsibility) | How does `refreshMarketplace` order the entries it rewrites in the marketplace file, and which entries stay in front of the managed ones? |
| 3 | Type 1 (component responsibility) | When a member's config exists in both the reports worktree and the default-branch clone, which copy does the member config reader use, and what happens to the other? |
| 4 | Type 2 (call relationships between modules) | Which modules call `appendEvent` to write the dashboard event log, and which module defines the path it writes to? |
| 5 | Type 2 (call relationships between modules) | Where in `recall` is codebase freshness annotated relative to the `--check` early return and the top-five limit, and which function performs it? |
| 6 | Type 2 (call relationships between modules) | Which hook event runs the Cursor user-rules handler, and which module builds the text that handler adds? |
| 7 | Type 3 (what is allowed or refused in a given state) | When a benchmark suite's new revision reports diagnostics, under what condition does the suite cache keep the last valid cached version instead of dropping it? |
| 8 | Type 3 (what is allowed or refused in a given state) | When a run is handed over to another machine, which step lease fields does the snapshot keep and which does it drop, including `expiresAt`? |
| 9 | Type 4 (where data is stored or written) | Where does pull keep the file that replaces a default scorer's rubric, and how does that location change in self mode? |
| 10 | Type 4 (where data is stored or written) | Where is the dashboard event log stored on disk, and is it inside the team repo or outside it? |
| 11 | Type 5 (error or failure case and how it is reported) | What does the sessionStart hook do for Cursor when the user-scope rules text is longer than Cursor's hook context limit, and does the member see any message? |
| 12 | Type 6 (knowledge boundary) | How does Cursor's internal `LocalCursorRulesService` walk ancestor directories and cache the rules it loads? |
