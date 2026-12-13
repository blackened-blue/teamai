# Validation questions, run 51

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module normalizes the `approve` and `choose` declarations of a workflow step into one HITL request, and where do malformed declarations get reported? |
| 2 | Type 1 (component responsibility) | Which module produces the teamwiki consistency report that `teamai codebase --lint` prints, and which module produces the resource-graph counts that the same command appends? |
| 3 | Type 1 (component responsibility) | Which type separates doctor checks into `local` and `provider` sources, and why does the post-pull pass filter on that split? |
| 4 | Type 2 (call relationships between modules) | When a person runs `teamai workflow respond`, through which modules does the call pass before the run state is changed? |
| 5 | Type 2 (call relationships between modules) | When `teamai push` opens a pull request for a branch, which function records that branch as pending, and which field of the local state holds the record? |
| 6 | Type 2 (call relationships between modules) | Which module builds the sandbox profile checks that `teamai doctor` runs, and under which stage value does `doctor.ts` call it? |
| 7 | Type 3 (allowed or refused in a given state) | Can `teamai workflow respond` answer a step that has no approve or choose request, or a step that is not waiting for an answer, and which error code does each case return? |
| 8 | Type 3 (allowed or refused in a given state) | Does a driver's run start when its named sandbox profile is defined twice in the member's own sandboxes, and which failure code and message does the refusal carry? |
| 9 | Type 4 (where data is stored or written) | Where does a member keep a personal sandbox profile, and which other layers does the sandbox runtime search for a profile name, and in what order? |
| 10 | Type 4 (where data is stored or written) | After `teamai hooks remove` runs on a workspace-scope install that is not in self mode, which base directory does it remove hooks from? |
| 11 | Type 5 (error or failure case and how it is reported) | When a person runs `teamai pull` and the team repo fetch throws, what message does the CLI print, and under which conditions does it set the process exit code to 1? |
| 12 | Type 6 (knowledge boundary) | How does Git's pack negotiation decide which objects a fetch transfers over the wire? |
