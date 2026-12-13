# Behaviour log 18: CLI behaviour, machine and hooks

- Document: /Users/blackened-blue/Desktop/codespaces/knowledge/18_CLI_Behaviour_Machine_and_Hooks.md
- Code: teamai-cli at 56fabd9e8e7493efc140133ed095131e6ef26f8f (read only; no command run, no write to the repository)
- Commands covered: 40 command paths (remove; packages and packages install; script and script run; env with list, add, remove, set, unset, exec; source with list, add, remove, add-http, remove-http, browse, reconcile-plugins, a2a-control; doctor; update and --check; uninstall; stats; webhook list and test; bind-project; mcp list, inject, remove; hooks list, inject, remove; hook-dispatch; track; track-slash; todowrite-hint; mr-hint; contribute-check)
- Citations: 508 unique file:line references (534 occurrences). Each was checked: the file exists, the line is inside the file, and the line is not blank.
- [not verified] tags: 35
- File size: 59,251 bytes (limit 60 KB). No non-English text.

## Gaps
- Bare `teamai script` and the `source a2a-control` error exit code depend on commander 12, which is not installed in this checkout.
- Doctor: the check closures in buildChecks were not all read, so writes without --fix are unconfirmed.
- Uninstall: the full RemovalPlan and removeConfirmed paths were read in part only.
- Hook handler bodies, update's npm layout and registered-copy path, and Windows WMI payload handling were not traced.
- Per-tool file paths for hooks and MCP were not traced tool by tool.
