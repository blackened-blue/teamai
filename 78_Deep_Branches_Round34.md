# 78 Deep Branches, Round 34: the teamai-adoption rubric path
<!-- search-anchor: Deep Branches, Round 34: the teamai-adoption rubric path, src/default-scorers.ts, src/scorers/cache.ts, src/scorers/adoption.ts, src/scorers/definition.ts, src/workflow/template.ts, src/scorers/generated-questions.ts, src/scorers/score-plan.ts, src/workflow/expression.ts, src/session-flow/session-work.ts, src/session-flow/finished-sessions.ts, parseScorer, fillIn, parseTemplate, templatesOf, defaultScorerRubric, readFileSafe, relativePath, teamai-adoption, syncScorerDefinitions, renderText, readsLikeExpression, splitFrontmatter -->
## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | End-to-end trace of the adoption scorer rubric path: default rubric lookup, placeholder fill, unparseable-template refusal, call chain |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



> Position in the overall architecture: [teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)

Code root: `/Users/blackened-blue/Desktop/codespaces/teamai-cli`, commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Paths are relative to that root. Read and grep only. Nothing was run against `~/.teamai`, a team repo, or any scorer, recall or workflow command.

Citation form: `path:line` or `path:start-end`. Each cited range was printed from the file with line numbers. Items not traced to the end say what was searched.

## Rubric path at a glance

1. **Default rubric resolution**: `defaultScorerRubric`, `src/scorers/cache.ts:90-105`. It is not in `src/default-scorers.ts`, where a grep finds no such function. The shipped-file helper is `src/default-scorers.ts:50-65`.
2. **Placeholder fill**: `fillIn`, `src/default-scorers.ts:146-154`, with `fill` at `src/default-scorers.ts:96-101`.
3. **Parse**: the template parse, `parseTemplate` (`src/workflow/template.ts:143-187`) called from `templatesOf` (`src/default-scorers.ts:82-90`), then the scorer parse, `parseScorer` (`src/scorers/definition.ts:124-145`). The unparseable-template refusal is not in `parseScorer`; it is in `problems` (`src/default-scorers.ts:118-120`).
4. **Caller**: `src/scorers/adoption.ts:96` (rubric), then `:87` (fill). Entry points are `src/session-flow/finished-sessions.ts:328` (question generation) and `src/scorers/score-plan.ts:262` (pinned run).

**Premise correction.** The request placed `defaultScorerRubric` in `src/default-scorers.ts` and placed the unparseable-template refusal in `parseScorer`. The code does neither: see steps 1 and 3. The real order inside the caller is rubric, then template parse (inside `fillIn`), then fill, then scorer parse.

---

## 1. Default rubric resolution (defaultScorerRubric)

**Rule.** The rubric of default `name` is a team file only when the last pull stored one and it still passes `DefaultScorers.problems`. Otherwise teamai's shipped file is used.

- The override cache path is `<dirname(cacheDir(config))>/defaults/<name>.json` (`src/scorers/cache.ts:82-84`).
- The file is read with `readFileSafe` (`src/scorers/cache.ts:91`) and parsed with `CacheEntrySchema.safeParse(JSON.parse(raw))` (`src/scorers/cache.ts:95-96`). A JSON or parse exception leaves `entry` undefined (`src/scorers/cache.ts:97-99`).
- A stored entry is used only if `DefaultScorers.problems(name, entry.relativePath, entry.content)` returns no diagnostics (`src/scorers/cache.ts:101-102`). The comment at line 101 says the check runs again so that a file an older teamai let through runs only while the current one would too.
- Otherwise the function returns the shipped file (`src/scorers/cache.ts:104`).
- `DefaultScorers.shipped(name)` reads `packageRoot()/scorers/<name>.md` once and memoizes it in `shippedTexts` (`src/default-scorers.ts:50-52`, `src/default-scorers.ts:54-65`).

**Result.** `{ file, content, overridden }` (return type at `src/scorers/cache.ts:90`).

- Team file: `file` is the team's `relativePath`, `overridden: true`.
- Shipped file: `file` is `scorers/<name>.md`, `overridden: false`.

For `teamai-adoption` the shipped file is `scorers/teamai-adoption.md`. Its frontmatter reads `{{ doc.id }}` (lines 3-4), and its body reads `{{ doc.path }}` and `{{ doc.file }}` (line 9).

**Where the override is written (pull side).** `syncScorerDefinitions` (`src/scorers/cache.ts:291`) loops over files. A file whose stem is a default name (`DefaultScorers.isName`, `src/scorers/cache.ts:338`) is checked with `DefaultScorers.problems` (`src/scorers/cache.ts:344`). A refused file is pushed to `invalid` and skipped (`src/scorers/cache.ts:345-347`). A valid one is written to `overridePath` (`src/scorers/cache.ts:350`). A default whose override is no longer kept is removed (`src/scorers/cache.ts:398`).

Callers of `syncScorerDefinitions`: `syncScorersThenWorkflows` (`src/scorers/team-sync.ts:120-121`) and `src/scorers/run-scorers.ts:63`.

**Not verified.** `readFileSafe` returns null on a read error (`src/utils/fs.ts:198-204`). `cacheDir` (`src/scorers/cache.ts:66`) starts from the data home. `CacheEntrySchema` (`:47`) holds `relativePath`, `sourceHash` and an optional `teamRevision`. The behavior on a missing override file is taken from the `raw === null` guard at `src/scorers/cache.ts:95`.

---

## 2. Placeholder fill (fillIn)

**Rule.** `fillIn(name, { file, content }, values)` fills the rubric with `values`. The variables a default offers are listed in `VARIABLES` (`src/default-scorers.ts:22-27`). For `teamai-adoption` they are `doc.id`, `doc.path` and `doc.file` (`src/default-scorers.ts:25`). The type `DefaultScorerValues<TName>` makes `values` carry exactly those keys (`src/default-scorers.ts:32`).

**Steps** (`src/default-scorers.ts:146-154`):

1. `templatesOf(content)` splits frontmatter and body and parses each with `parseTemplate(..., ROOTS)` (`src/default-scorers.ts:147`, body at `:82-90`). `ROOTS` is the root of every offered variable, here `doc`, `skill` and `task` (`src/default-scorers.ts:46-47`).
2. If both parse, `text = fill(parsed.split, values)` (`src/default-scorers.ts:148`). If either fails, `text` is the raw `content`, unfilled (`src/default-scorers.ts:148`).
3. `parseScorer(file, text)` (`src/default-scorers.ts:149`). A failure throws `the rubric of teamai's default scorer ... does not fill in for ...` (`src/default-scorers.ts:151`).
4. Returns `{ content: text, definition: scorer.definition }` (`src/default-scorers.ts:153`).

**How `fill` substitutes** (`src/default-scorers.ts:96-101`):

- Context is `{ steps: {}, variables: nested(values) }` (`src/default-scorers.ts:97`). `nested` turns `doc.id` into `{ doc: { id } }` (`src/default-scorers.ts:68-77`).
- In the frontmatter, each rendered value is JSON-escaped and stripped of its outer quotes (`src/default-scorers.ts:98`), so a value cannot end a YAML double-quoted string. The comment at `src/default-scorers.ts:92-95` states the same contract.
- Rendering: `renderText` (`src/workflow/template.ts:241-243`) maps each read through `valueOf` (`src/workflow/template.ts:225-231`). A variable read resolves with `resolvePath({ root: 'inputs', fields: read.variable, column: 1 }, { inputs: context.variables, steps: {} })` (`src/workflow/template.ts:228`).
- `resolvePath` returns `pathValue(...) ?? null` (`src/workflow/expression.ts:749-751`). `readFields` returns undefined at a missing key (`src/workflow/expression.ts:781-792`).
- `textOf(null)` returns `''` (`src/workflow/template.ts:234-236`). A variable missing from `values` therefore renders as an empty string.

**Unknown placeholder, two cases.**

- A read whose root is a default root but whose name is not offered (for example `{{ doc.other }}`, or `{{ skill.name }}` in the adoption rubric). `fillIn` does not check this. The read renders as `''` as described above. The check is in `problems` (`src/default-scorers.ts:124-135`), which refuses such a read with code `default_scorer_variable` (`src/default-scorers.ts:134`). `problems` runs only on team files: at read time (`src/scorers/cache.ts:102`) and at pull (`src/scorers/cache.ts:344`).
- A `{{ ... }}` that does not read like an expression or a path. It stays literal text, because `parseTemplate` pushes a read only when `readsLikeExpression` holds (`src/workflow/template.ts:155-167`, test at `:159`; `src/workflow/expression.ts:703-735`). The path forms are `inputs.`, `steps.`, `with.`, `run.` (`src/workflow/template.ts:71`) plus the variable roots (`src/workflow/template.ts:131-133`).

**Not verified.** What a `{{ foo.bar }}` whose root is in none of the defaults' roots renders as is decided by `readsLikeExpression` (`src/workflow/template.ts:159`): a match that does not read as an expression stays literal text. `src/workflow/expression.ts:703-735` calls `lexAt`, which was not opened. No code was run.

---

## 3. Parse step (parseTemplate, then parseScorer)

**3a. Template parse, `parseTemplate`.**

- `templatesOf` runs `parseTemplate` on the frontmatter and on the body, each with `ROOTS` (`src/default-scorers.ts:84-85`).
- A `{{ ... }}` is a template when it starts with a path or reads like an expression. Every template must parse (`src/workflow/template.ts:136-138`, comment).
- `readOf` takes a variable read only when the text starts with a variable root followed by a dot (`src/workflow/template.ts:110-113`). `with.` and other text are parsed as `with` paths or expressions (`src/workflow/template.ts:116-125`).
- Each failed `{{ }}` adds an error (`src/workflow/template.ts:148-153`). `parseTemplate` returns `{ ok: false, errors }` when any exist (`src/workflow/template.ts:186`).
- `templatesOf` maps the errors to `"<source>: <message>"` strings (`src/default-scorers.ts:89`).

**3b. The unparseable-template refusal, in `problems`.** This refusal is not in `parseScorer`. A failed `templatesOf` becomes diagnostic code `default_scorer_template` with the message `has a template that does not parse: <message>` (`src/default-scorers.ts:118-120`). The code type is at `src/default-scorers.ts:35`. `problems` is the team-file gate: called at `src/scorers/cache.ts:102` and `src/scorers/cache.ts:344`.

**3c. Scorer parse, `parseScorer`** (`src/scorers/definition.ts:124-145`).

- The name is the basename of the path, or of the folder for a folder scorer (`src/scorers/definition.ts:126-127`). It must match `TOKEN` (`src/scorers/definition.ts:129`) and must not end in `.md` (`src/scorers/definition.ts:131`).
- Frontmatter is split with `splitFrontmatter` (`src/scorers/definition.ts:132`). Empty raw frontmatter is refused: `a scorer starts with YAML frontmatter between --- lines` (`src/scorers/definition.ts:134`). A non-mapping is refused (`src/scorers/definition.ts:136`).
- `FrontmatterSchema.safeParse(data)` validates the fields (`src/scorers/definition.ts:137`). Issues are formatted by `issueMessages` (`src/scorers/definition.ts:114-122`). An unknown key gives `uses <key>, which this teamai does not know. Update teamai.` (`src/scorers/definition.ts:117-118`).
- An empty prompt body is refused (`src/scorers/definition.ts:140`).
- Success returns `{ ok: true, definition: { name, ...parsed.data, prompt: body } }` (`src/scorers/definition.ts:144`). The type `ParsedScorer` is at `src/scorers/definition.ts:103`.

**3d. Second scorer-parse gate, after fill, in `problems`.** `problems` fills the rubric with probe values (`src/default-scorers.ts:104-106`, `src/default-scorers.ts:137`). The probe holds `"`, `:`, `#` and a newline, so a value that breaks YAML is caught. A failed `parseScorer` becomes code `default_scorer_invalid` (`src/default-scorers.ts:137-139`).

**Gap.** `fillIn` does not refuse an unparseable template. At `src/default-scorers.ts:148` it falls back to the unfilled `content`, and `parseScorer` runs on text that may still hold `{{ ... }}`. The comment at `src/default-scorers.ts:143-145` says a rubric that pull checked always fills in, so a failure is a teamai bug. That holds only if every rubric passed `problems`. The shipped rubric is trusted and the team override is gated at `src/scorers/cache.ts:102` and `src/scorers/cache.ts:344`.

**Not verified.** The fields of `FrontmatterSchema` (`src/scorers/definition.ts:53`, used at `:137`) are the scorer's frontmatter. The behaviour of `splitFrontmatter` is outside this note. Searched: `src/scorers/definition.ts` for the schema declaration and `src/utils/frontmatter.js` as imported by `src/default-scorers.ts:5`; neither was opened.

---

## 4. Caller chain for a teamai-adoption scorer run

The adoption rubric is used in two ways: generating an adoption question for a finished session, and looking up a named adoption question for a pinned run. Both reach the same three calls.

**4a. Question generation (judging a finished session).**

1. `src/session-flow/finished-sessions.ts:328`: `GeneratedQuestions.questions(config, session, judging.switches)`, only when `judging` is set.
2. `src/scorers/generated-questions.ts:77-82`: keeps the families whose switch is on (`src/scorers/generated-questions.ts:79`) and calls each family's `questions` (`src/scorers/generated-questions.ts:81`). Families are listed at `src/scorers/generated-questions.ts:59`.
3. `src/scorers/adoption.ts:111-113`: `questions` returns `groundedQuestions(config, await adoptionCandidates(config, subject.sessionId))`.
4. `src/scorers/adoption.ts:93-103`, `groundedQuestions`:
   - returns `[]` if there are no docs (`src/scorers/adoption.ts:94`);
   - `canonicalRoots(config)` (`src/scorers/adoption.ts:95`);
   - **call 1, rubric:** `defaultScorerRubric(config, 'teamai-adoption')` (`src/scorers/adoption.ts:96`);
   - per doc, `excerptOf` (`src/scorers/adoption.ts:99`) and `questionOf` (`src/scorers/adoption.ts:101`).
5. `src/scorers/adoption.ts:82-90`, `questionOf`:
   - scorer name `adoptionScorerName(doc.key)` (`src/scorers/adoption.ts:83`, defined at `:34-36`), file `<hash>.md` (`src/scorers/adoption.ts:84`);
   - values `doc.id`, `doc.path`, `doc.file` (`src/scorers/adoption.ts:86`);
   - **call 2, fill:** `DefaultScorers.fillIn('teamai-adoption', { file: 'scorers/<scorer with : replaced by ->.md', content: rubric }, values)` (`src/scorers/adoption.ts:87`).
   - The pin is built from the filled `content`, `variables` and the doc excerpt (`src/scorers/adoption.ts:89`).
6. Inside `fillIn` (`src/default-scorers.ts:146-154`):
   - `templatesOf` (`src/default-scorers.ts:147`), which calls `parseTemplate` (`src/default-scorers.ts:84-85`, `src/workflow/template.ts:143`);
   - `fill` (`src/default-scorers.ts:148`, `src/default-scorers.ts:96-101`), which calls `renderText` (`src/workflow/template.ts:241`);
   - **call 3, scorer parse:** `parseScorer(file, text)` (`src/default-scorers.ts:149`, `src/scorers/definition.ts:124`).

Order of the three named calls: `defaultScorerRubric` (`src/scorers/adoption.ts:96`), then `fillIn` (`src/scorers/adoption.ts:87`), then `parseScorer` (`src/default-scorers.ts:149`). The template parse sits between the second and third.

**4b. Pinned run (a named adoption question).**

1. `src/scorers/score-plan.ts:262`: `SessionWork.pinsOf(config, subject, names)` for names that are given. With no names, `src/scorers/score-plan.ts:257` calls `SessionWork.generatedQuestions` instead.
2. `src/session-flow/session-work.ts:383-396`, `pinsOf`: for each generated name, `GeneratedQuestions.questionOf(config, name, session)` (`src/session-flow/session-work.ts:392`). A found question is pinned at `src/session-flow/session-work.ts:394`.
3. `src/scorers/generated-questions.ts:85-89`: `familyOf(name)` selects the family, then `adoptionQuestions.questionOf` (`src/scorers/adoption.ts:116-129`).
4. `src/scorers/adoption.ts:126`: `groundedQuestions(config, [doc])`, which runs the same calls as 4a steps 4-6.

**Not verified.**

- `adoptionCandidates` (`src/recall-adoption.ts:537`, called at `src/scorers/adoption.ts:112`) and `recalledDocsForSession` (`src/recall-adoption.ts:600`, called at `:117`) return the recalled docs for a session. Which docs reach `groundedQuestions` is outside this note.
- `scorerSourceHash` (`src/scorers/adoption.ts:89`) hashes the scorer source (`src/scorers/cache.ts:38-44`). How a workflow's judge step consumes `pin.content` is outside this note; tracing stopped at `src/scorers/score-plan.ts:262`.
