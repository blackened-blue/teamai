# Deep Branches, Round 28
<!-- search-anchor: Deep Branches, Round 28, src/skill-cmd.ts, src/workflow/engine.ts, src/skill-content.ts, src/viz.ts, src/viz-render.ts, src/workflow/fan-out.ts, src/workflow/output.ts, src/dashboard/client.ts, src/dashboard/improvement.ts, src/workflow/scope.ts, childInputs, startWorkflowStep, printSkillCard, outputMismatch, skillGet, renderStrings, listServableSkills, renderSkill, renderSilentSection, inputsMismatch, itemLimitMismatch, max_parallel -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Three branches: workflow child-input check, skill output block order, zero-count silent labels |
| **Architecture layer** | Workflow engine (item 1), skill serving and skill commands (item 2), dashboard and report rendering (item 3) |
| **Upstream components** | Callers cited per item |
| **Downstream components** | Output streams cited per item |
| **Code entry** | `childInputs`, `startWorkflowStep`, `skillGet`, `renderSkill`, `printSkillCard`, `renderSilentSection` |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |

Source: `/Users/blackened-blue/Desktop/codespaces/teamai-cli` at commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. All paths are relative to that repo root. Lines were read with the Read tool, or with read-only grep or sed prints of the same lines. Nothing was executed: these are code-reading traces, not runtime observations.

Tags: a claim not traced to the end says what was searched next to it. "Not verified" notes list what the section does not establish.

---

## 1. Child-input runtime check (`childInputs`)

**Trigger.** A step that runs a named workflow reaches `childInputs` in two places: `startWorkflowStep` calls it at `src/workflow/engine.ts:1011`, and the whole-run path calls it as a gate at `src/workflow/engine.ts:1138` before deciding to lease the child whole. An inline child, one whose definition has no `name`, returns `{ inputs: undefined }` with no check at all (`src/workflow/engine.ts:988`).

**What it compares.**
1. The step's `with` is rendered in the calling workflow's context: `renderStrings(step.with ?? {}, contextOf(scope, states, state))` (`src/workflow/engine.ts:989`). A template that does not parse returns `code: 'invalid_template'` (`src/workflow/engine.ts:991`, built at `src/workflow/engine.ts:272-273`).
2. The rendered value is merged over the child's declared defaults, but only when it is a record: `{ ...definition.defaults?.inputs, ...inputs }`, otherwise `undefined` (`src/workflow/engine.ts:992`, `src/workflow/engine.ts:1441-1443`).
3. `inputsMismatch` checks the merged value (or the raw rendered value when the merge gave `undefined`) against the child's declared inputs (`src/workflow/engine.ts:993`, `src/workflow/engine.ts:1447-1456`):
   - a non-object is refused with `inputs must be a JSON object` (`src/workflow/engine.ts:1448`);
   - the shape is checked by `outputMismatch` against an object whose fields are the declared inputs (`src/workflow/engine.ts:1449`);
   - any key the child does not declare is refused, `inputs.<key> is not an input workflow "<name>" declares` (`src/workflow/engine.ts:1453-1455`).
4. `itemLimitMismatch` checks that every `max_parallel` template in the child's steps renders a whole number from 1 (`src/workflow/engine.ts:996`, `src/workflow/fan-out.ts:158-170`). It recurses only into inline children (`src/workflow/fan-out.ts:163-166`). The doc comment says a named child is checked when it starts (`src/workflow/fan-out.ts:155-156`).

**Result on mismatch.** `childInputs` returns `{ code: 'invalid_inputs', message: 'step "<id>" with does not fit workflow "<name>": <reason>' }` (`src/workflow/engine.ts:995`, `src/workflow/engine.ts:998`). On success it returns `{ inputs }`, where `inputs` is the merged value only when the child declares inputs and the value is a record, and `undefined` otherwise (`src/workflow/engine.ts:1001`).

**What the caller does with the failure.**
- `startWorkflowStep` returns the failure before `start()` runs (`src/workflow/engine.ts:1013`), so no child step is inserted (`src/workflow/engine.ts:1016-1017`, `src/workflow/engine.ts:1030`).
- On the whole-run path, a mismatch makes the clause `!('code' in childInputs(...))` false (`src/workflow/engine.ts:1138`), so the child is not leased whole. The code falls through to `startWorkflowStep` (`src/workflow/engine.ts:1142`).
- The failure is recorded with `failStep(state, failure, run.revision)` (`src/workflow/engine.ts:1144`). The comment at `src/workflow/engine.ts:1135-1137` says a mismatched child fails at the same point of the run whichever path is taken.

**Not verified.**
- `outputMismatch` (imported at `src/workflow/engine.ts:25`, from `src/workflow/output.ts`): its body was not read, so the exact rule for each declared field is not established here. The definition is `outputMismatch` (`src/workflow/output.ts:22`), which checks by the schema type: string, number, boolean and enum. It found the definition at `src/workflow/output.ts:22` (body not read) and the engine call at `src/workflow/engine.ts:1449`.
- `renderStrings` and `contextOf` (`src/workflow/scope.ts:286`): only the call sites were read. `renderStrings` is in `src/workflow/template.ts:406`, and `whole-workflow.ts:168` calls it. Its template semantics are outside this note.
- On the whole-run path, `childInputs` is evaluated twice for the same child: once at `src/workflow/engine.ts:1138` and again inside `startWorkflowStep` at `src/workflow/engine.ts:1011`. The code shows both calls. Whether this has a runtime cost or a difference in result was not checked.

---

## 2. Skill output block order

"Skill output blocks" here means the stdout blocks that the skill commands print. There are three commands: `teamai skill get` prints skill content, `teamai skill show` prints a card, and `teamai skill list` prints a listing. Each is listed in emitted order.

### 2a. `teamai skill get` (`skillGet`)

For each target skill, in the order the names were given (or the servable listing order under `--all`):
1. The raw `SKILL.md`, frontmatter included, with `{SKILL_DIR}` replaced by the packaged directory, then a trailing newline ensured (`src/skill-content.ts:444-447`, `src/skill-content.ts:435-437`).
2. Only with `--full`: files from `SUPPLEMENTARY_DIRS = ['references', 'templates']`, in that order (`src/skill-content.ts:33`, `src/skill-content.ts:449-450`). Each directory is walked recursively and its files are sorted by relative path (`src/skill-content.ts:415`, `src/skill-content.ts:420-422`). Each file is preceded by the separator `\n--- <relativePath> ---\n\n` (`src/skill-content.ts:451`) and followed by its content with a trailing newline (`src/skill-content.ts:452`).

Between skills the rendered strings are joined with `\n---\n\n` (`src/skill-content.ts:578`). Stdout is written once, after all targets are rendered (`src/skill-content.ts:574-578`).

Diagnostics never go to stdout. The helper `diagnostic` writes with `console.error` (`src/skill-content.ts:460-462`). The diagnostics are:
- `Unknown flag ignored` for a name that starts with `-` (`src/skill-content.ts:516`);
- under `--all`, a blocked skill is skipped with its headline and hint (`src/skill-content.ts:533-537`, `src/skill-content.ts:536`);
- `Skill not found`, with the available names (`src/skill-content.ts:464-468`, `src/skill-content.ts:548-551`);
- a blocked skill named directly is refused (`src/skill-content.ts:554-556`).

Not verified: under `--all`, the order of targets follows the `servable` array from `listServableSkills` (`src/skill-content.ts:528`). `listServableSkills` (`src/skill-content.ts:281-283`) reads the packaged directories in sorted name order (`readSkillDirs`, `:268`). No search was run.

### 2b. `teamai skill show` (`skillShow` and `printSkillCard`)

The card is printed by `printSkillCard` (`src/skill-cmd.ts:291-330`). Its blocks, in order:
1. A blank line, a bar of 60 `=` characters, `skill: <name>`, the bar, and a blank line (`src/skill-cmd.ts:292-297`).
2. `Source` (`src/skill-cmd.ts:299`).
3. `Namespace`, only when the card has one (`src/skill-cmd.ts:301-303`).
4. `Description`, printed as `(none)` when empty (`src/skill-cmd.ts:305`).
5. `Contributors` (`src/skill-cmd.ts:306`).
6. `Tags` (`src/skill-cmd.ts:307`).
7. The path line. Its label depends on the origin: `Repo path` for team, `Source path` for agent, `Package dir` for builtin (`src/skill-cmd.ts:273-277`, `src/skill-cmd.ts:308`). A trailing `/` is added unless the team path is a file (`src/skill-cmd.ts:308`).
8. `Read it with : teamai skill get <name>`, for builtin only (`src/skill-cmd.ts:310-312`).
9. `Installed in`. With no installed agent it prints `(served by the CLI, not installed)` for builtin and `(not installed in any agent yet)` for the others (`src/skill-cmd.ts:314-318`). Otherwise it prints the first agent, then one continuation line per further agent (`src/skill-cmd.ts:320-326`).
10. A trailing blank line (`src/skill-cmd.ts:329`).

After the card, for a skill found on disk, `--verbose` adds `Verbose: SKILL.md path is <path>` (`src/skill-cmd.ts:143-158`). For a builtin served by the CLI with no team, the card is printed first (`src/skill-cmd.ts:81-90`), then a dim note (`src/skill-cmd.ts:92-94`).

Not verified: `log.dim` and `log.error` (`src/skill-cmd.ts:93`, `src/skill-cmd.ts:95`) are imported from the shared logger. The comment at `src/skill-content.ts:25-26` says `log.warn()` and `log.info()` write to stdout outside hook mode. `log.error` writes to stderr (`packages/shared/src/log.ts:86-89`), and `log.dim` goes through `writeInfoLine`, which writes to stdout unless stderr mode is on (`:96-99`, `:55-61`) module. No search was run.

### 2c. `teamai skill list` (`skillList`)

1. With `--json`, the output is one JSON object, `{ skills: catalog }`, and the function returns (`src/skill-cmd.ts:172-175`).
2. Otherwise the team part is printed first, in one of three ways (`src/skill-cmd.ts:182-192`):
   - a team exists: the `status.js` `list('skills')` listing (`src/skill-cmd.ts:183-184`);
   - no team: a dim `Not initialized` note and a blank line (`src/skill-cmd.ts:185-187`);
   - a config that cannot be loaded: an error, a blank line, and exit code 1 (`src/skill-cmd.ts:188-191`).
3. The heading `=== BUILT-IN SKILLS (served by the CLI) ===` and a blank line (`src/skill-cmd.ts:194-195`).
4. If the catalog is empty, `(none — the installed package ships no skill content)` (`src/skill-cmd.ts:197-198`).
5. Otherwise, for each entry: the name, with `(<blockNote>)` appended when blocked (`src/skill-cmd.ts:200-201`); the truncated description (`src/skill-cmd.ts:202`); and `teamai skill get <name>` (`src/skill-cmd.ts:203`).
6. A trailing blank line (`src/skill-cmd.ts:207`).

The team section is emitted before the built-in heading, because step 2 runs first (`src/skill-cmd.ts:182-192` before `src/skill-cmd.ts:194`).

Not verified: the body of `list('skills')` in `src/status.ts` was not read, so the lines it prints are not described.

---

## 3. Silent count label ("0 (silent)")

**Search.** `grep -rn "(silent)"` over `src`, `scripts` and `docs` found no match. A wider search over the whole repo, limited to `*.ts`, `*.tsx`, `*.md`, `*.mjs`, `*.js`, `*.json` and `*.html` and excluding `node_modules` and `.git`, also found no match. A grep for `Silent` in non-test `src` files and a grep for `silent` in `src/dashboard`, `scripts`, `docs` and `skill-data` found only the labels and counts below. No source string `(silent)` exists in `src` (grep), so the literal label named in the item was not found in the source. The statements below cover the real zero-count renderings that are closest to it.

**Zero-count renderings.** The count is the number of entries with zero recalls in the report's scope.

(a) Dashboard Knowledge Base card. The statusline is `number(kb.totalEntries) + ' Entries · ' + number(kb.silentCount) + ' Never recalled'` (`src/dashboard/client.ts:88`). It has no zero check, so at zero it renders `0 Never recalled` after the entries count. The guard `kb?` (`src/dashboard/client.ts:88`) means the label appears only once the report has loaded. `kb` starts as `null` (`src/dashboard/client.ts:33`). `kb.silentCount` is `data.silent.length` (`src/viz.ts:692`). `data.silent` is `metrics.filter((m) => m.recalledCount === 0)` (`src/viz.ts:579`), returned in the report object as `silent` (`src/viz.ts:627`). The type field is declared at `src/viz.ts:130`.

(b) Dashboard Improvement list. The row `knowledge entries never recalled` is added only when the count is truthy: `if(m.silent)add(...)` (`src/dashboard/improvement-client.ts:47`). At zero there is no row, so no `0` is shown. The count comes from the `silent` argument of `buildImprovement` (`src/dashboard/improvement.ts:138-141`), stored at `src/dashboard/improvement.ts:245`.

(c) Report HTML, never-recalled section. When the list is empty, the heading has no count and the body says `All entries have been recalled at least once.` (`src/viz-render.ts:244-248`). The count form `Never-Recalled Entries (N)` is built only on the non-empty path (`src/viz-render.ts:280`), so the report never prints `(0)` for this section.

(d) Report HTML, relation health. At zero, the line reads `Silent and without a relation: none` (`src/viz-render.ts:312-315`, with the `none` at `src/viz-render.ts:314`). The list is `graph.withoutRelation` filtered by the silent paths (`src/viz.ts:537`), and its field type is at `src/viz.ts:114`.

**Not verified.**
- The `metrics` entries are built with `recalledCount: voteData?.recalledCount ?? 0` (`src/viz.ts:556-565`), where `voteData` is `votesAgg[docId]`. `votesAgg` comes from `aggregateTeamVotes(paths.votesDir)` (`src/viz.ts:549-551`), which sums `entry.recalled_count` per document into `byDoc` (`src/viz.ts:334-349`). A grep for `recalledCount` in `src/votes.ts` found no match, so that module is not the producer. Where `entry.recalled_count` is written was not traced. No writer of `recalled_count` is in `src` (grep finds only the schema at `src/types.ts:2789`, which reads it with a default of 0).
- Dashboard label translations exist in `src/dashboard/locales.ts` for these English strings. They were located by grep and not quoted here, since this document is English only.
