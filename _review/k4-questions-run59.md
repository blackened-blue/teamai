# teamai knowledge base validation questions, run 59

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which function resolves candidate items against the active namespaces, and what happens to a candidate that sits in a namespace that is not active? |
| 2 | Type 1 (component responsibility) | What does `rebuildSessions` build for the dashboard, and which two inputs does it combine? |
| 3 | Type 1 (component responsibility) | Which function checks the `related:` block of a learning before `teamai contribute` publishes it, and which module defines that function? |
| 4 | Type 2 (call relationships between modules) | When a workflow answer step gets no usable reply on its first try, how does its retry allowance reach the tool-caller's reply loop? |
| 5 | Type 2 (call relationships between modules) | How does the pass or fail result of `teamai doctor` reach the process exit status? |
| 6 | Type 2 (call relationships between modules) | How does a sandbox container learn the address of its egress filter proxy, and which constant sets the port? |
| 7 | Type 3 (allowed or refused in a given state) | What does `teamai source add-http` do when the endpoint argument is blank? |
| 8 | Type 3 (allowed or refused in a given state) | When does the GitHub provider refuse to start a login, and which credentials does the refusal message name? |
| 9 | Type 4 (where data is stored or written) | Where is a member's registration file read from in the team repo, which root is read first, and which schema validates its contents? |
| 10 | Type 4 (where data is stored or written) | Where does a benchmark run's record go when its finally step runs, and under what condition is it published to the reports branch? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai benchmark report --fail-on-regression` print, and what exit code does it leave, when no earlier succeeded run exists to compare with? |
| 12 | Type 6 (knowledge boundary) | How does the oxlint parser build its abstract syntax tree internally? |
