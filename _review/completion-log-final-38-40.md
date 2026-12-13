# Completion log: final pass on docs 38, 39 and 40

Source commit: `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read and grep only: the repository, `~/.teamai` and the team repo were not written. Line reads used the Read tool, `sed`, `awk` or `grep` (the same line text). Two read-only node scripts parsed the two data files; their counts are labelled as such in the documents.

## Doc 38 (Providers, Dashboard, Maintenance)

Completed:
- Format readers behind `FORMATS` (`src/token-usage/index.ts:12-22`). They are defined in the tool packages, not in `@teamai/tool-definitions`: `packages/tool-core/src/formats/claude-jsonl.ts` and `codex-rollout.ts`, `packages/tool-pi/src/pi-session.ts`, `packages/tool-muse/src/muse-session.ts`, `packages/tool-opencode/src/opencode-db.ts`, `packages/tool-codebuddy/src/codebuddy-tokens.ts`, `packages/tool-agy/src/agy-transcript.ts`. Added a "Format readers" section with file:line facts. The `[not verified]` tag is removed.

Still open:
- `src/token-usage/model-prices.json` (1288 lines): checked by a read-only node script over all 1282 entries. Read by line only at `:1-14`, `:16`, `:46-47`, `:51-52`, `:58`, `:73-74`, `:153`, `:288-289` and the last 12 lines. The rest is not read by line. Rates are not compared with upstream.
- `src/dashboard/locales.ts` (1211 lines): checked by a read-only script over all 1208 pairs. Read by line only at `:1-3` and `:1209-1211`. Translation wording is not reviewed.

## Doc 39 (Session Flow, Pkg)

Completed:
- `src/session-flow/sync.ts`: every line is now read (`:1-1988`). The uncited ranges (`:33-283`, `:291-339`, `:349-352`, `:358-448`, `:453-577`, `:612-631`, `:658-663`, `:801-803`, `:883`, `:987-1063`, `:1091-1175`, `:1241-1300`) have a new "Names, paths and index shapes" section.
- `src/session-flow/session-cmd.ts`: every line is now read (`:1-1072`). The uncited ranges have a new "Other ranges (fourth pass)" section.
- Resolved the `[not verified]` caller tag for `withSessionIndexLock` and `withSessionPublicationLock` by grep.

Still open:
- Other `[not verified]` tags in doc 39 outside sync.ts and session-cmd.ts (about eight, in session-cmd-shared.ts, pkg and session-flow helpers). They are not in this pass's scope.

## Doc 40 (Scorers, Resources, Utils)

Completed:
- `src/resources/rules.ts`: all lines read (`:1-2176`). Facts added for every handler method and helper.
- `src/resources/skills.ts`: all lines read (`:1-1687`). Facts added for every handler method and helper.
- `src/utils/search-index.ts`: all lines read from `:108` to `:1589`. `:1-107` is from the earlier pass.
- `src/utils/branch-worktree.ts`: all lines read from `:1` to `:1615`. `:480-571` is from the earlier pass.
- `src/utils/git.ts`: all lines read from `:1` to `:2456`, except `:1833-1877` (`readAnchors` and `WorktreeListEntry`), which is from the earlier pass.
- `src/resources/agents.ts`: read from `:201` to `:2707`, plus the cited lines before `:201`.
- Caller bullets (grep over non-test files) added to the six large-file sections.
- Coverage section and "How to read" note updated to state what was read.

Still open:
- `src/resources/agents.ts` lines `:1-111`, `:145-181` and `:183-200` (imports and module-level selectors). Only the cited parts are described. Trivial lines `:2113-2117` and `:2141-2142` are not described.
- `src/utils/git.ts` lines `:1833-1877` were not re-read in this pass.
- Doc 40 still has `[not verified]` tags in files outside the six large files, and in other sections (for example `src/resources/`, `src/utils/` caller lists). They are out of scope.

## Finding for maintainers (not changed: read-only pass)

- `src/resources/agents.ts:669`: a CLI warning string is in Chinese (`比较文件内容失败`). `AGENTS.md` requires English CLI output. Doc 40 now records it.
- Stacked JSDoc blocks with no function between them: `src/resources/agents.ts:1086-1090` and `:1609-1610`, and `src/resources/rules.ts:1612-1614`. Cosmetic only.
