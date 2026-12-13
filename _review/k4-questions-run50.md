# teamai knowledge base validation questions, run 50

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module parses a learning document's frontmatter for search, and what happens to a `tags` or `date` value that does not match its schema? |
| 2 | Type 1 (component responsibility) | What does the dashboard's `/events` stream send to a client the moment it connects, and which function builds that payload? |
| 3 | Type 1 (component responsibility) | What does `teamai pull --verbose` add to the per-type sync summary that a plain `teamai pull` does not print? |
| 4 | Type 2 (call relationships between modules) | When `teamai score --drain` runs, which modules does it call, in what order, before it prints the result? |
| 5 | Type 2 (call relationships between modules) | When sessions move into a repo's session directory, which method rebuilds that repo's `_index.json`, and what calls that method? |
| 6 | Type 2 (call relationships between modules) | Which hook handler calls the Cursor user-rules module, and under what condition does that module add nothing? |
| 7 | Type 3 (what is allowed or refused in a given state) | Can `teamai source add` add a source whose name already exists in the team config, and what does the command say when it refuses? |
| 8 | Type 3 (what is allowed or refused in a given state) | A prompt step sets `timeout` but no `on_limit`: does reaching the timeout fail the step or end the turn, and where is that default decided? |
| 9 | Type 4 (where data is stored or written) | Where on disk does the machine-wide dashboard keep the event log it streams? |
| 10 | Type 4 (where data is stored or written) | In a workspace with a project-scope pull, which path does teamai write Cursor rules to, and where does a user-scope Cursor rule file go? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai score --drain` do when it is combined with another option, and which error code does the refusal carry? |
| 12 | Type 6 (knowledge boundary) | How does Cursor's own `LocalCursorRulesService` walk directories and load rules internally, and which Cursor release changed that behavior? |
