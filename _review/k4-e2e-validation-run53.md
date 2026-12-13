# K4 Step 4 E2E validation, run 53

Baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Questions: `_review/k4-questions-run53.md`. Answers were drawn from the knowledge base only (route through `README.md`, then numbered documents, architecture files and `graph/`). Code checks used Grep and Read on the repository, read-only, for questions 1 to 11. Question 12 was not checked against code, as specified.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification (file:line) | Result |
|---|---|---|---|---|---|
| 1 | Type 1 | 21 (module index, `env-listing.ts`), 18 (CLI behaviour, `env list`) | `envListing` in `src/env-listing.ts` builds the listing; values are masked by default (first two characters then `****`, or `****` under four characters); secrets show only their state. | `src/env-listing.ts:36`, `:99`; `src/resources/env.ts:147-151`; `src/env-commands.ts:34`; `src/index.ts:810-815` | CORRECT |
| 2 | Type 1 | 17 (CLI behaviour, `skill show`, section 7.2), 23 (module index, `skill-cmd.ts`) | `skillShow` in `src/skill-cmd.ts` prints a card with source, namespace, description, contributors, tags, primary path, read command and installed agents. | `src/skill-cmd.ts:52-112`; `src/skill-cmd.ts:293-329` | CORRECT |
| 3 | Type 1 | 02 (default resources, Flow 3), 09 (`VARIABLES`), 15 (scorer cache) | `src/default-scorers.ts` fills the rubric (`fillIn`) and checks that it parses (`problems`); on replacement the CLI keeps only the variable contract, and a team file that passes is stored as an override. | `src/default-scorers.ts:23-27`, `:113-120`, `:146-151`; `src/scorers/cache.ts:350-351` | CORRECT |
| 4 | Type 2 | 20 (CLI behaviour, `codebase`, section 5.2), 19 (module index, `codebase-wiki-lint.ts`) | `codebase --lint` hands the check to `lintTeamwiki` in `src/codebase-wiki-lint.ts`, which returns issues, summary and graphHealth; the command adds `resourceGraph` and exits 1 on any high issue. | `src/codebase-cmd.ts:301-306`, `:314`; `src/codebase-wiki-lint.ts:54`, `:244` | CORRECT |
| 5 | Type 2 | 59 (deep branches, round 15), 10 (hooks, IF-10) | Git runs `teamai hook-dispatch post-merge --tool git`; the post-merge event routes to `gitPullHandler`, which refreshes the team repo inline with a 5 s cap before the team pull. | `src/git-hook.ts:3`, `:35`; `src/hook-handlers.ts:1446`, `:345` | CORRECT |
| 6 | Type 2 | 40 (scorers, adoption section), 70 (deep branches, round 26), 15 (scorer cache) | `defaultScorerRubric` in `src/scorers/cache.ts` returns the override or shipped rubric; `src/scorers/adoption.ts` passes it to `DefaultScorers.fillIn`, which fills and parses it with `parseScorer`. | `src/scorers/adoption.ts:87`, `:96`; `src/scorers/cache.ts:90-104`; `src/default-scorers.ts:146-151` | CORRECT |
| 7 | Type 3 | 63 (deep branches, round 19), 70 (deep branches, round 26) | No: a prompt step with `budget` and no `on_limit: end_turn` gets the diagnostic "budget is only allowed on a workflow step, or on a prompt step with on_limit: end_turn", and any diagnostic fails the parse. | `src/workflow/parse.ts:753-755`; `src/workflow/parse.ts:369` | CORRECT |
| 8 | Type 3 | 17 (CLI behaviour, `members`) | `teamai members` exits 1 when the reports checkout is refused; the refusal was already printed by the checkout code. | `src/members.ts:122-128` (exit at `:127`) | CORRECT |
| 9 | Type 4 | 07 (resource sync, last-fetch stamp), 33 (module detail, root B, pull helpers) | The stamp is `last-fetch.json` beside the team clone; the inline git-hook pull reads it through `teamFetchedWithinTtl` to skip a refetch inside the TTL (and the 60 s session-start cooldown). | `src/pull.ts:133-135`, `:146-157`; `src/pull.ts:230-236`, `:240-246` | CORRECT |
| 10 | Type 4 | 39 (session flow, layout and `encodeRepoIdentity`) | `_index.json` sits in `sessions/repos/<encoded identity>/`; the directory name is `encodeRepoIdentity`, which writes every character outside `[A-Za-z0-9._-]` as `~XX` in UTF-8 hex. | `src/session-flow/sync.ts:268-281`, `:810-819`, `:969-970` | CORRECT |
| 11 | Type 5 | 12 (dashboard, common issues), 20 (CLI behaviour, `dashboard`, EADDRINUSE row) | `teamai dashboard` prints "Port <n> is already in use." with two hints and exits 1 when the port is taken. | `src/dashboard.ts:1026-1031`; `src/index.ts:1451-1456` | CORRECT |
| 12 | Type 6 | 13 (CLI core, commander use), README cognitive boundary (third-party libraries not covered) | Declined: the knowledge base does not cover how commander.js resolves option values against subcommand names; it records only how teamai calls commander. | Not checked (Step B excludes question 12) | BOUNDARY_OK |

## Statistics

- CORRECT: 11/12
- PARTIAL: 0/12
- INCORRECT: 0/12
- NOT_IN_KB: 0/12
- BOUNDARY_OK: 1/1
- BOUNDARY_FAIL: 0/1
- E2E accuracy = (11 + 1) / 12 = 100.0%

## Knowledge base gaps

1. **CLI command reference (document 16), `skill show` row.** It lists only source, contributors, installed agents and description. It omits namespace, tags, primary path and the read command, which document 17 (section 7.2) gives in full. The two documents disagree in detail.
2. **Workflows and scoring CLI behaviour (document 19), archive layout.** It says `sessions/repos/<encoded repo identity>/` without the encoding rule. The rule (`~XX` escapes) appears only in document 39, so a reader routed to document 19 cannot derive the directory name.
3. **Adoption scorer rubric path (documents 15, 40, 70 and 02).** Each covers one hop: the override or shipped lookup, the adoption call site, the `fillIn` check, and the variable contract. No single document traces the path end to end (`defaultScorerRubric`, then `fillIn`, then `parseScorer`).
4. **Stale comment in the repository, not recorded as a known issue.** The header of `src/session-flow/sync.ts` (lines 6-22) shows a `github.com_org_payment-service/` directory scheme with `/` mapped to `_`, which the code no longer uses. Document 39 correctly describes the `~XX` scheme, but the README "Known repository issues" section does not list the stale header, so a reader of the source could be misled.
