# Validation questions, run 15

| No. | Type | Question |
|-----|------|----------|
| 1 | Type 1 (component responsibility) | Which module keeps the records that stop `teamai push` from opening a second pull request for a resource already in an unmerged PR, and what does it store after a successful push? |
| 2 | Type 1 (component responsibility) | Which function places new root-level resources into namespaces during `teamai push`, and does `--dry-run` run it or skip it? |
| 3 | Type 1 (component responsibility) | Which module renders the `${TEAMAI_SCORER_DIR}` placeholder in a scorer rubric, and against which copy of the scorer folder does it render? |
| 4 | Type 2 (call relationships between modules) | Which other caller reuses the function that removes the `teamai-recall` rule and agent files, besides `recall disable`, and why does the code say both paths must leave the same files behind? |
| 5 | Type 2 (call relationships between modules) | Where does `teamai hooks remove` call the legacy hook migration, and why does it handle the retired-location records before the current hook pass? |
| 6 | Type 2 (call relationships between modules) | How does the self-mode bootstrap preview relate to the real bootstrap, and which of the two reads the self-mode marker from disk? |
| 7 | Type 3 (what is allowed or refused in a given state) | What does `teamai push` refuse when the workspace is pinned to a team ref, and what exit code does it set? |
| 8 | Type 3 (what is allowed or refused in a given state) | Which commands may run with `--dry-run`, and what does the guard do when a command outside that set receives the flag? |
| 9 | Type 4 (where data is stored or written) | Where is the pending-learnings queue kept for a project-scope install, and where is it kept when the config has a data home? |
| 10 | Type 4 (where data is stored or written) | In a linked git worktree, which directory does teamai write its git hook files into, and what decides whether an existing `core.hooksPath` blocks the install? |
| 11 | Type 5 (error or failure case and how it is reported) | When the legacy-data migration finds the queue lock held by another process, what result does it return, and is the legacy source removed or kept? |
| 12 | Type 6 (knowledge boundary) | How does the `fs-extra` copy function handle symbolic links internally, and which of its versions does teamai pin? |
