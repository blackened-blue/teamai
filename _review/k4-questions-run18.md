# k4 validation questions, run 18

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which rule in oxlint-plugin-teamai's anti-slop set rejects adjacent array passes, and what must the rule know about the receiver before it reports a pair? |
| 2 | Type 1 (component responsibility) | What does `teamai doctor --json` print, which function builds that object, and which top-level fields appear only in some runs? |
| 3 | Type 1 (component responsibility) | When `teamai codebase --lint` runs in a checkout that has no teamwiki, which function takes the run, and what does it still count? |
| 4 | Type 2 (call relationships between modules) | When `teamai hooks inject` runs, which functions does its handler call to reconcile hooks, and when does the Codex trust step run relative to that reconcile, including when the reconcile fails? |
| 5 | Type 2 (call relationships between modules) | When `teamai source list` runs, which calls does it make for git sources and for the HTTP source, and which errors does it swallow versus rethrow? |
| 6 | Type 2 (call relationships between modules) | When `teamai workflow next <run>` runs, which client method receives the payload, and which function writes the envelope the command prints? |
| 7 | Type 3 (what is allowed or refused in a given state) | Under what conditions does the release workflow refuse to publish, and which of those checks run before the build step? |
| 8 | Type 3 (what is allowed or refused in a given state) | In teamai-self-improvement, which combinations of failure count and open proposal let the `improve` step run, and what must the proposal avoid touching for the whole proposal to be accepted? |
| 9 | Type 4 (where data is stored or written) | Where does the self-improvement workflow write its regression task files and its proposal branch, and which component commits and pushes them? |
| 10 | Type 4 (where data is stored or written) | Where does the bundled `teamai-recall` agent come from in the package, and which per-tool directories does teamai deliver it into? |
| 11 | Type 5 (error or failure case and how it is reported) | When `teamai push` has pushed its branch but cannot create the pull request, what does it print and what exit code does it set? |
| 12 | Type 6 (knowledge boundary) | How does the oxlint native binary parse TypeScript and schedule rule visitors internally, and why is its type-aware mode fast? |
