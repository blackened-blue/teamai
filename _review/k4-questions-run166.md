# teamai validation questions, run 166

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module memoizes OpenCode's major version, what does its memo key on, and what reason does its header comment give for living in a module of its own? |
| 2 | 1 (component responsibility) | Which module decides the folder where step runtimes outside teamai's process keep their state for a member's home, which command removes that folder, and which runtime packages place their own folders under it? |
| 3 | 1 (component responsibility) | When teamai probes a binary's version, which helper creates the scratch folder that holds the probed tool's data, cache and state directories, and when is that folder removed? |
| 4 | 2 (call relationships) | In the tool launch code that runs a headless AI call, under what condition does the launch ask the host for OpenCode's major version, and what value does it use for every other tool? |
| 5 | 2 (call relationships) | In reconcileDshHooks, for a run that is not removing hooks, what calls follow the call to reconcileHooks, in what order, and which of them can rewrite the member's DeepSeek Harness home patch file? |
| 6 | 3 (allowed or refused) | A workflow step result reports the tool name kiro. Does the step's entry in the run record keep kiro as its tool, and which check decides it? |
| 7 | 3 (allowed or refused) | Can teamai launch Qoder CN as a headless AI call for a judge or a workflow step, and which field in the tool definition or registry decides it? |
| 8 | 4 (where data is stored) | For a member whose home directory is H, under which folder does the Paseo runtime write its journal, and which function returns the root that folder sits under? |
| 9 | 4 (where data is stored) | On a member's machine, where does teamai keep the row that mounts its DeepSeek Harness hooks, and which environment variable moves the folder that holds it? |
| 10 | 5 (error or failure) | The member's DeepSeek Harness patch file is not valid YAML and teamai is mounting its hook row without removing hooks. Does teamai rewrite that file, and does the run fail or only report? |
| 11 | 5 (error or failure) | An OpenCode binary takes longer than the version probe's time limit to print its version. What does opencodeMajorVersion resolve to, and does a second call for the same binary in the same run probe the binary again? |
| 12 | 6 (knowledge boundary) | On a macOS machine with qodercli 1.1.81 installed, how many seconds does a headless call with a one-word prompt take to return its reply? |
