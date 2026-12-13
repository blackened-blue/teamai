# Detail log 39: Session Flow and Pkg

- **Output:** `/Users/blackened-blue/Desktop/codespaces/knowledge/39_Module_Detail_Session_Flow_Pkg.md`
- **Commit baseline:** `56fabd9e8e7493efc140133ed095131e6ef26f8f`
- **Files covered:** 30 of 30 (session-flow 21, including adapters 2; pkg 9, including adapters 2). Tests excluded.
- **Files skipped:** none.
- **Explicit file:line citations:** 173 (full repo-relative paths). Bare in-file line references: about 757. Together about 930.
- **[not verified] markers:** 11. Each names what was searched.
- **Partial coverage (not skipped):** `session-cmd.ts` (bodies of list, show, resume, and the push --all branch), `session-migrate-cmd.ts` (option parsing, JSON output), `sync.ts` (percent-encoded directory migration, rebuild and delete helpers), `session-work.ts` (transcript and skill helpers). Each section lists the ranges read.
- **Verification method:** source lines were read with the Read tool. Caller citations were located by `grep` over `src/` with tests excluded. A few caller lines (for example in `src/scorers/`, `src/workflow/`, `src/score-drain.ts`) were grep-verified only and are not marked as such in the document.
- **Repository and team repo:** read and grep only. No commit, push, or write to `~/.teamai` or the team repo.
