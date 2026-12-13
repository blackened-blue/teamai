# Behaviour log 19: workflow, scoring and related commands

- Source document: `../19_CLI_Behaviour_Workflows_and_Scoring.md`
- Code: teamai-cli at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f` (read-only; no teamai command run)
- Commands covered: 41 (models 6, workflow 8, roles set 1, self-improvement run 1, benchmark run/try/plan/report 4, score 10 including 9 verbs, session 10, digest 1). Two modes also documented: `score --drain` and `digest --json`. `benchmark check` is listed as not registered.
- Citations: 373 file-path mentions, of which 361 are line citations. All 361 start lines were checked to exist and to be non-empty. About 400 were also printed and compared with their claim; about 15 wrong or off-by-one citations were corrected in that pass.
- [not verified] markers: 16.
- Gaps: skill-driver output, local-driver output, workflow YAML steps, and session migrate/list/search output details are not traced. See the "Not verified" section of the document.
- Correction to the input reference: `workflow roles set` does not exist; the command is `teamai roles set` (`src/index.ts:472-479`). `benchmark check` is not registered.
