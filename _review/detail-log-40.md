# Detail log 40: Scorers, Resources, Utils

Output: `40_Module_Detail_Scorers_Resources_Utils.md` (1,077 lines). Commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`.

## Counts

- Files covered: 143 of 143 (scorers 44, resources 41, utils 58). Every file has a section.
- Files skipped: none.
- Citation tokens (`:line` or `:range`): about 1,300. About 264 of them are caller citations.
- `[not verified]` marks: 30. Some bullets also say "not read" or "not traced" (26 bullets).

## Verification

- Body citations were checked by `Read` over the cited ranges, with a few exceptions.
- Caller citations (about 264) were confirmed from grep output that prints the matched import or call line. They were not checked with `Read`.
- Some body citations were taken from grep output and not Read. These are export declaration lines and a few body lines. Files affected include:
  - scorers: `judging-workflows.ts`, `results.ts` (`:54`), `check.ts` (`:16`, `:29`), `label.ts` (`:14`, `:18`, `:87`, `:95`), `try-scorer.ts` (`:199`), `cache.ts` (`:38`, `:155`), `engine-hooks.ts` (`:20-24`), `named-subject.ts` (`:221`), `score-plan.ts` (`:168`, `:358`).
  - resources: `agent-folders.ts` (`:128-133`, `:139`), `agents.ts` (`:144`, `:182`, `:201`), `base.ts` (`:36`), `delivered-copies.ts` (`:109`, `:128`, `:143`), `delivered-folders.ts` (`:637`), `desired.ts` (`:47`), `env.ts` (`:60`, `:74`, `:250`, `:334`, `:345`), `folder-files.ts` (`:82`), `inherited-folders.ts` (`:75`), `mcp.ts` (`:53`, `:158-160`), `mcp-format.ts` (`:43`, `:144`, `:147`, `:184`), `opencode-config.ts` (`:53`), `repo-resource.ts` (`:44`, `:116`), `resolver.ts` (`:685`, and `:128-143`), `rule-format.ts` (`:357`), `rules.ts` (`:70`, `:300`, `:391`, `:488`, `:519`, `:1762`), `qoder-rule.ts` and `trae-rule.ts` (render functions and format constants).
  - utils: `search-index.ts` (`:139`), `tool-call.ts` (`:53`, `:86`, `:89`, `:200`, `:257`), `markdown-links.ts` (`:30-47`), `shell-command.ts` (`:57-62`, `:199`, `:242`, `:269`, `:317`), `partition.ts` (`:120-146`), `tool-names.ts` (`:14`, `:33`), `repo-attribution.ts` (`:19`, `:48`, `:115-117`), `pre-push-sync.ts` (`:26-27`), `dedup.ts` (`:20`, `:78`), `toml.ts` (`:2`), `git.ts` (`:21`).
- Bodies of some exports were not read end to end. Those bullets say so: for example `inherited-folders.ts` merge, `dshMcpPatchId`, `rules.ts` read functions, `git.ts` main API, `search-index.ts` rebuild path, `team-history.ts` body.

## Known gaps

- Importers of some utils and resources exports were not captured, and those bullets are marked `[not verified]` (for example `repo-cache.ts`, `reports-branch.ts`, `team-codebase-paths.ts`, `tags.ts`, `teamwiki-root.ts`, `team-revision.ts`, `toml.ts`, `tokenizer.ts`, `session-id.ts`, `tool-call.ts`, `tool-names.ts`, `partition.ts` case probe, `cache-index.ts`).
- Where a caller grep returned only a same-name collision (for example `Subject`, `Refusal`, `isScorerFile` in `status.ts`), the bullet points to a verified importer or is marked `[not verified]`.
- `src/workflow/fleet/record.ts` uses a `LockWait` type whose name matches `jsonl-store.ts`. The match is a name collision and is not treated as a caller.
- Several files carry Chinese source comments (`cache-index.ts`, `repo-cache.ts`, `search-index.ts`, `iwiki-client.ts`, `tokenizer.ts`, `team-codebase-paths.ts`, `dedup.ts`, and others). They were read for purpose only. The output page contains no Chinese text.

## Writes

- Only the output page and this log were written, both in the knowledge base. No repository file, `~/.teamai`, or team repo was touched. No git write was run.
