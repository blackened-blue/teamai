# teamai knowledge base validation questions, run 56

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does the git hook module install on `post-checkout`, `post-merge` and `post-rewrite`, and why does each hook command end in `|| :`? |
| 2 | Type 1 (component responsibility) | Which module decides the place a workflow step's `workspace` value opens, and which values does the protocol accept for `workspace`? |
| 3 | Type 1 (component responsibility) | Which template variables does each default scorer offer (`teamai-routing`, `teamai-adoption`, `teamai-correctness`), and what does pull refuse in a team file that reads any other variable? |
| 4 | Type 2 (call relationships between modules) | How does `teamai dashboard --port` get from its command definition in the CLI entry module to the server that listens on the port? |
| 5 | Type 2 (call relationships between modules) | When `teamai contribute` queues a learning, which module does the command hand it to, and which helper picks the queue directory? |
| 6 | Type 2 (call relationships between modules) | Which module builds the "Sync state" lines that `teamai status` prints, and which other module supplies the team repo reference notice it prints first? |
| 7 | Type 3 (what is allowed or refused in a given state) | What does `teamai uninstall --keep-shared-hooks` refuse when the checkout is not a workspace install, and what message does it give? |
| 8 | Type 3 (what is allowed or refused in a given state) | A workflow step sets `deliver: pr` but runs read-only: what does the workspace check refuse, and what two fixes does its message suggest? |
| 9 | Type 4 (where data is stored or written) | In a normal team repo versus self mode, where does `teamai contribute` keep a learning that has not reached origin yet? |
| 10 | Type 4 (where data is stored or written) | Where does the pending review store write its entries for a checkout, and which constant names that path? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai dashboard` print and do when the chosen port is already in use? |
| 12 | Type 6 (knowledge boundary, should decline) | How does Git itself order and select config hooks internally when several match the same event, and what does a Git 2.54 release change in that algorithm? |
