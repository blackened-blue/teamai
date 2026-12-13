# K4 CLI command reference: coverage log

Document: `16_CLI_Command_Reference.md` (48 KB). Code baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`.

| Item | Count |
|---|---|
| Commands in the document (registrations, each with a row) | 175 (165 visible, 10 hidden) |
| Rows for global options | 3 |
| Reference-only entries kept as a row, marked "not registered" | 1 (`benchmark check`) |
| Registrations verified in `src/index.ts` (cited file:line, each line checked to contain a `.command(` call) | 164 of 164 (44 root, 120 nested) |
| Registrations verified in `src/session-flow/` and `src/pkg/` | 9 and 2, all cited |
| Named imports in action bodies resolving to an export of their module | 431 of 431 (390 dynamic-import sites; one relative-path site checked by hand) |
| Corrections against the reference (listed per section) | 24 |
| Reference flags missing from code | 0 |
| Code flags missing from the reference | 8 (`init --replace-token`, `push --file`, `push --path`, `list --json`, `source add-http --replace-token`, `uninstall --keep-shared-hooks`, `workflow resume --pool`, `workflow cancel --release`) |
| Reference command not registered in code | 1 (`benchmark check`) |
| `[not verified]` markers | 15 |

Groups covered: all. Groups 1 to 22 of the document, plus the Quick Reference, cover every registration.

Gaps:
- No command was executed; behaviour is taken from help text and checked only as far as action imports (see the document's Not verified section).
- `teamai benchmark check`: documented as not registered; its runtime path is `[not verified]`.
- The 9 session-flow commands are registered only when argv includes `session`; their behaviour was not run.
- The reference file's build time is unknown, so its differences are reported as corrections without deciding which side is newer.
- Component assignment for some groups (contribute and recall, mcp, models, webhook, bind-project, and two hook-plumbing commands) is a best fit, marked `[not verified]`.
