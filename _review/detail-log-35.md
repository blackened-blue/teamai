# Detail log 35: Workflow core (src/workflow)

Doc: `35_Module_Detail_Workflow_Core.md`, commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`.

| Measure | Count |
|---|---|
| Files covered | 74 (59 top-level non-test files, 15 in `drivers/local` and `drivers/skill`) |
| Sections in doc | 74 |
| Distinct cited lines | about 1,548 (212 full `file:line`, the rest `(:N)` in their section) |
| Cited lines checked with Read | about 1,541 |
| Cited lines not Read (grep-only or missed) | about 7, for example `worktree.ts:715`, the `preparedClone` name in `protocol.md`, and the `runtime-steps` caller text |
| [not verified] notes in body | 47 |
| Files skipped | none; pure-export files are marked as having no file I/O |

Excluded by scope, not skipped: tests, `conformance-interpreter.ts`, `limits-conformance.ts`, and the subfolders `discovery/`, `fleet/`, `place/`, `runtimes/`, `steps/`.

Known limits: the verification counts are approximate, because citations were extracted by pattern and some `(:N)` references were resolved against their section's file. Large-file sections list exports and handled states, not every line.
