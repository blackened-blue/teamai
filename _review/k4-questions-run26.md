# teamai knowledge base validation questions, run 26

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module decides whether a session counts as finished for scoring, and which two conditions make a session finished? |
| 2 | Type 1 (component responsibility) | Which module owns draining the recall log, and which command triggers that drain? |
| 3 | Type 1 (component responsibility) | What does the dashboard's events stream read, and what makes it rebuild the session list it serves? |
| 4 | Type 2 (call relationships between modules) | Which commands refresh `.codebuddy-plugin/marketplace.json` after a skill change, and under what condition does each one call the refresh? |
| 5 | Type 2 (call relationships between modules) | When `teamai codebase --deep-enrich` runs, which workflow does it start, and which lock does it hold when a team repo holds the teamwiki? |
| 6 | Type 2 (call relationships between modules) | Which teamai workflows invoke `recall maintenance` subcommands such as `draft-context` or `promote-candidate`, and which checkouts does `promote-candidate` refresh before it reads them? |
| 7 | Type 3 (allowed or refused in a given state) | Does the dashboard's `/kb-report` route ever write to the v1 votes files, and which module builds the report body? |
| 8 | Type 3 (allowed or refused in a given state) | Which options may not be combined with `teamai score --drain`, and what error code does the refusal carry? |
| 9 | Type 4 (where data is stored or written) | Where does `teamai skill exclude` persist excluded skill names, and does changing that list ever touch the team repo? |
| 10 | Type 4 (where data is stored or written) | Where does teamai write its own Kiro hook file and the team's Kiro hook file, and how does teamai recognise a team hook file as its own? |
| 11 | Type 5 (error or failure case and how it is reported) | When a scorer judgment fails during `teamai score --drain`, does the next drain retry it, and how is the failure text reported to the person? |
| 12 | Type 6 (knowledge boundary) | How does the Kiro CLI decide the order in which it runs hooks from the files in its hook directory? |
