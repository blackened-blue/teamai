# teamai validation questions, run 187

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `resolveDoctorContext`, `runChecks` and `doctor`, and what does `runChecks` run? |
| 2 | 1 (component responsibility) | Which module exports `planBenchmark` and `tryBenchmarkTask`, and what does `planBenchmark` return? |
| 3 | 1 (component responsibility) | Which module decides the git exclude entries for MCP server files? |
| 4 | 1 (component responsibility) | Which module exports `uninstall`, and which function does it call to remove files that teamai delivered? |
| 5 | 2 (call relationships) | Which module resolves namespace names for entries, and which module imports it? |
| 6 | 2 (call relationships) | Which function in `src/hermes-config.ts` is called by the Hermes hook installer? |
| 7 | 3 (allowed or refused) | Does `teamai uninstall` remove a file in a tool home that teamai did not write? |
| 8 | 4 (where data is stored) | Where does the OpenCode version cache live, and which module reads it? |
| 9 | 5 (error or failure) | What does `planBenchmark` do when a benchmark task names a step that does not exist? |
| 10 | 4 (where data is stored) | Which file does the pid monitor write, and where is it placed? |
| 11 | 6 (knowledge boundary) | How much memory does `teamai doctor` use on a workspace with 10,000 files? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Hermes accepts the hook configuration that teamai writes? |
