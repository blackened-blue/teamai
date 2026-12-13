# Detail log 41: packages core

Output: `41_Module_Detail_Packages_Core.md` (commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`).

- Files covered: 89 of 89 (shared 15, provider-core 2, runtime-kit 8, runtime-paseo 25, runtime-protocol 3, runtime-sandbox 36). The `find` count matches the index rows. Zero files skipped.
- Sections: 76 headings. 18 files share five grouped headings (see the document header).
- Citations: 293 full `path:line` citations. About 1,950 `:NN` line references in total, counted by regex, including the shorthand form used inside a section.
- `[not verified]` marks: 31 (on 30 lines). They mark code that was located by grep or whose body was not read. Examples: sandbox `exec.ts` past line 206, `providers/container.ts`, `sbx.ts` and `vercel.ts` beyond their factory heads, the test harnesses, and `paseo/daemon/connect.ts` interface members.
- Read method: most citations were checked with the Read tool. Some were checked with `cat -n` or `sed` in Bash (paseo `host-commands.ts`, `main.ts`, `options.ts`, `process-state.ts`, `usage.ts`, `judge.ts`, and sandbox `this-machine.ts`). Callers were found by `grep -rw` on export names. Those citations rest on the Bash output, not on a Read call; re-check them with Read before relying on them.
- No repository files were modified. No git write, no runtime start, no write under `~/.teamai` or the team repo.
