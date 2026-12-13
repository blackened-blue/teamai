# teamai knowledge base validation questions, run 32

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module decides whether a pending push entry is dropped when its branch is gone from origin, and which helper only matches a pending entry to a resource item? |
| 2 | Type 1 (component responsibility) | What does the benchmark suite cache keep for each suite, and why does loading it parse the stored files again instead of trusting the stored copy? |
| 3 | Type 1 (component responsibility) | Which parser step defines the set of keys a step with no action may carry, and where is that set declared? |
| 4 | Type 2 (call relationships between modules) | In the contribute flow, what happens between saving a learning to the pending queue and its publication to origin, and which function marks it as contributed? |
| 5 | Type 2 (call relationships between modules) | When the migration entry point runs in dry-run mode, which functions does it call in sequence, and what does the planning step hand to the step that performs the move? |
| 6 | Type 2 (call relationships between modules) | How does a forced full pull relate to the revision recorded for other checkouts, and which code clears the last-pull revision that starts that full sync? |
| 7 | Type 3 (what is allowed or refused in a given state) | Under what conditions does a pending push entry survive pruning, and what happens to an entry whose branch is gone from origin? |
| 8 | Type 3 (what is allowed or refused in a given state) | Is a workflow step that is not the first step allowed to omit `needs`, and which diagnostic does the parser report when it does? |
| 9 | Type 4 (where data is stored or written) | Under which folder does teamai keep cached benchmark suites, and how does that folder change for a member whose workspace is managed? |
| 10 | Type 4 (where data is stored or written) | Where does a contribution that has not yet reached origin wait, and which location helper decides that directory? |
| 11 | Type 5 (error or failure case and how it is reported) | If a queued learning cannot be confirmed on origin during contribute, what state does the member see on this machine, and how does the queued learning get retried? |
| 12 | Type 6 (knowledge boundary) | How does the Hermes agent's own internal scheduler decide when to run its background jobs? |
