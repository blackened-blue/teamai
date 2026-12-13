# Completion log: docs 39 and 40

Source commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only: the repository, `~/.teamai` and the team repo were not written. Every citation added in this pass was checked with the Read tool, except the caller lists, which come from a grep that prints the matched call line.

## Doc 39 (Session Flow, Pkg)

Completed (every range the completion log listed as unread is now read):

- `src/session-flow/session-migrate-cmd.ts`: the whole file (`:1-720`) is now read. Added: the `--push` consent, the archive-root and scrub setup, `archiveInto` (re-read and archive copy), the publication path for teamai-reports and for the team repo, and the `--json` envelopes on each failure.
- `src/session-flow/session-work.ts`: the whole file (`:1-588`) is now read. Added: `transcriptOf`, `maskedArguments`, `ownWork` (run scratch subagents), `firstPromptOnly` (control read, with its two callers), `judgeSession` manifest and body, `judgeDirPath`, `stepEvidenceOf`, `sessionLabel` (no non-test caller found by grep).
- `src/session-flow/sync.ts`: every range the completion log listed is read: `:1323-1361`, `:1374-1437`, `:1442-1524`, `:1731-1769`, `:1775-1796`, `:1823-1853`, `:1858-1899`, `:1931-1965`, `:1972-1988`. Added: `loadSession` body and the `untrusted` flag, `loadEvidence`, `findAuthor`, title parsing, `listSessions`, `listAllSessions`, `listRepos`, `listAllRepoIdentities`, `runGit`, `gitCommit`, `isBehindRemote`, `askGit`, `gitPull` stop cases, `commitRebuiltIndexesLocked`, `conflictedIndexIdentity`, `identityOfRepoDir`, `unmergedPaths`, `getSyncStatus`.
- `src/session-flow/session-cmd.ts`: `:531-547` and `:557-676` (the rest of `push --all`: `archiveInto` and the publication path) are now read.

Still not read in doc 39:

- `src/session-flow/sync.ts` lines that no section cites. The section lists them: `:33-67`, `:80-175`, `:198-265`, `:269-283`, `:291-339`, `:349-352`, `:358-392`, `:397-448`, `:453-497`, `:502-577`, `:612-631`, `:883`, `:987-1063`, `:1091-1111`, `:1117-1175`, `:1241-1279`, `:1284-1300`.
- `src/session-flow/session-cmd.ts` lines that no section cites (the file's top and the subcommand bodies outside the cited ranges). The section does not claim them.
- The other session-flow and pkg files were not in this completion log's list and are unchanged.

Header/Coverage notes updated: the "Coverage notes" section at the end of doc 39, and the per-section "Read in this pass" paragraphs for `sync.ts`, `session-cmd.ts`, `session-migrate-cmd.ts` and `session-work.ts`.

## Doc 40 (Scorers, Resources, Utils)

Completed:

- `src/scorers/cache.ts`: now read in full. Added: `SyncScorerOptions`, `anyScorerChecks`, `cachedScorerNames`, `pinScorers`, `scorerEntries`, `scorerCandidates`, `scorerNamespaces`, `readScorer`, `scorerSources`, `dropUnsettled`, and the remaining branches of `syncScorerDefinitions` (`:291-414`). Ranges read this pass: `:1-35`, `:126-339`, `:392-414` (the others were read earlier).
- `src/scorers/run-judging.ts`: read in full (`:1-208`). Added: the `Unlabelled` kinds, `startedWhy`, `unlabelledOf`, `samplingOf`, `scoreRunsBySubject`, `addUnlabelled` (failed judge usage), `withPins`, `RunJudging.of` and `RunJudging.total`.
- `src/scorers/score-subjects.ts`: read in full (`:1-202`). Added: `callerPrefix`, `isWithin`, `isLeftToLapsed`, `unplannedOf`, `expiredUnmarked`, `listedKeys`, `ScoreSubjects.settled`, `ofRun`, `calibration`, `lapsed`.
- `src/utils/partition.ts`: read in full (`:1-561`). Added: the case probes (`foldsCaseOf`, `foldsCaseOfAWrite`), `safePathPrefix`, `anchorHash`, `legacySlugOf`, `earlierProjectSlugs`, `resolvePartitionDir` and its adoption helpers, `rebaseLocalPathAfterAdoption`, the anchor and root files, `staleWorkspaces` and `pruneWorkspaceDirs`. Ranges read this pass: `:1-59`, `:101-169`, `:179-561`.

Still not read (the ranges are the "Still not read" bullets in each section, unchanged in this pass):

- `src/resources/agents.ts`: `:201-887`, `:892-1030`, `:1047-1219`, `:1241-1629`, `:1641-1721`, `:1738-1783`, `:1789-1880`, `:1990-2095`, `:2142-2380`, `:2570-2707`.
- `src/resources/rules.ts`: `:1-290`, `:305-483`, `:509-601`, `:603-628`, `:630-805`, `:853-1690`, `:1692-1761` (except the cited lines), `:1769-1918`, `:1968-2113`, `:2121-2176`.
- `src/resources/skills.ts`: `:1-315`, `:334-427`, `:483-490`, `:524-552`, `:554-627`, `:656-1079`, `:1104-1407`, `:1427-1687` (except the cited lines).
- `src/utils/git.ts`: most of `:1-1820`, `:1878-2030`, `:2061-2456`.
- `src/utils/search-index.ts`: `:108-138`, `:140-280`, `:281-1046`, `:1098-1157`, `:1159-1293`, `:1303-1356`, `:1358-1394`, `:1396-1589`.
- `src/utils/branch-worktree.ts`: `:1-235`, `:257-479`, `:572-837`, `:851-1594`, `:1615` to the end.

Header/Coverage notes updated: the "Coverage" section at the end of doc 40 states the completion pass and the six large files that remain partial.

## Summary

- Doc 39: the four partial files' listed unread ranges are read. `session-migrate-cmd.ts` and `session-work.ts` are complete. `sync.ts` and `session-cmd.ts` still have uncited lines, listed above.
- Doc 40: `cache.ts`, `run-judging.ts`, `score-subjects.ts` and `partition.ts` are complete. Six large files (`agents.ts`, `rules.ts`, `skills.ts`, `git.ts`, `search-index.ts`, `branch-worktree.ts`) remain partial, with the ranges above.
