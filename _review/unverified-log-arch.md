# [not verified] resolution log, architecture set

Code baseline: teamai-cli commit 56fabd9e (read only; no writes to the repo, ~/.teamai or the team repo).

## Markers before

- Factual markers: 25 (Technical 5, Business 1, Deployment 5, 01: 2, 03: 2, 05: 2, 07: 1, 08: 2, 09: 1, 10: 1, 12: 1, 13: 2).
- Describing markers (rule text, notation, README tallies, and the marker's own definition): 15 lines, left unchanged.

## Markers resolved: 7

- teamai-cli-Technical-Architecture.md:297 - the clone callee is `provider.cloneRepo(cloneTarget, localPath)` (`src/init.ts:2466`).
- teamai-cli-Deployment-Architecture.md:216 - `pull` deletes a delivered copy of a team-removed resource unless the member edited it or it holds VCS metadata (`src/pull.ts:514-516`, `:559`, `:823-829`, `:865-878`).
- 01_Shared_Utilities_Design.md:13 - 468 non-test files import `@teamai/shared` by grep (`.ts`/`.tsx`/`.mts`-only gives 466); the claimed 478 did not reproduce and was corrected.
- 03_Git_Providers_Design.md:231 - providers import 19 root-level lines (7 from `src/types.ts`, 11 from `src/utils/{git,prompt,fs}.ts`, 1 from `src/package-info.ts`); the claimed 20 and 8 were corrected. Reproduced by grep of `src/providers`.
- 03_Git_Providers_Design.md:232 - no team or member-typed value reaches the TGit `execSync` strings; the URL comes from OS and arch names (`src/providers/tgit/gf-cli.ts:130-154`), the paths from the teamai home (`:18-24`), and `gfExec` shell-quotes (`:35`, `:62`).
- 09_Sessions_and_Scoring_Design.md:148 - `scoring.sessions` defaults to `off` for attended and `auto` for unattended (`src/scorers/settings.ts:189`).
- 13_CLI_Core_Design.md:176 - init installs hooks at Step 5 through `reconcileHooksForInit` (`src/init.ts:1162`).

## Markers still open: 18

- Technical 315 and 530 (Q10): the user-visible command count needs a run of the CLI; the static count was not re-measured.
- Technical 340: the 24 routes were not exercised at runtime.
- Technical 533 (Q13) and Deployment 76: the endpoint host is team-configured; the source is traced (`src/local-agent.ts:1117-1119`, request at `:1559`), but no host is in the repository.
- Business 223: commercial terms, if any, live outside the repository.
- Deployment 101: the endpoint's own behaviour is outside the repository.
- Deployment 217: whether uninstall deletes the clone. A still-set-up project keeps its data home, which holds a workspace clone (`src/uninstall.ts:927-982`); the user-scope and `<project>/.teamai` clones were not traced.
- Deployment 229: a team's own scheduler setup is outside the repository; no launchd, systemd or cron installer exists in `src` or `packages`.
- 01:218: whether the `src/utils` to root-module inversion is intended is not in the code.
- 05:146: how each sandbox provider isolates an attempt (bwrap, cli, container, native, sbx, seatbelt, vercel) was not read.
- 05:153: whether a run without AI tools skips the runtime was not traced (`local-driver.ts:786-787` covers only the command pin).
- 07:28: models are read in place (`src/models/profile.ts:644-660`); no reader of prompts was found; wiki readers were not traced.
- 08:60: skill driver internals were not traced.
- 08:131: the rest of the driver loop body was not traced end to end.
- 10:204: the full uninstall ordering was not traced beyond the imports.
- 12:78: the full field list of each dashboard response type was not traced.
- 13:146: the command counts against commander at runtime need a run of the CLI.

## Notes

- README.md tallies at lines 96, 108 and 227 describe the earlier batch and were not edited. They now overstate the component-document markers (14 before, 9 open).
