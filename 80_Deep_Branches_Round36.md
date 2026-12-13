# 80 Deep Branches, Round 36: contribute related-link warnings, learning roots search scope, answer step workspace values
<!-- search-anchor: Deep Branches, Round 36: contribute related-link warnings, learning roots search scope, answer step workspace values, src/contribute.ts, src/workflow/parse.ts, src/resource-relations.ts, src/utils/learnings-roots.ts, src/lint-resource-graph.ts, src/workflow/workspace.ts, src/workflow/drivers/local/local-driver.ts, src/utils/pending-learnings.ts, packages/runtime-protocol/src/protocol.ts, src/workflow/types.ts, read-only, learningRoots, pendingLearningsDir, ForeignCheckoutError, parseStepWorkspace, splitFrontmatter, parseRelatedBlock, gray-matter, targetExists -->
> Position in the overall architecture: [📘 teamai-cli Technical Architecture](./teamai-cli-Technical-Architecture.md)


## 🤖 AI Quick Reference
| Dimension | Key information |
|---|---|
| **Core responsibility** | Specific branches: contribute related-link warnings, learning roots search scope, answer step workspace values |
| **Architecture layer** | As in the module detail documents for the same modules |
| **Upstream components** | Callers cited per item |
| **Downstream components** | I/O cited per item |
| **Code entry** | Functions cited per item |
| **Core mechanisms** | Not applicable as a summary |
| **Mutual exclusion** | Not applicable as a summary |
| **Data flow** | Stated per item |
| **Tech stack** | TypeScript, Node.js |
| **Scheduled tasks** | None stated |



Code read at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (main). Read and grep only. Paths are repo-relative under the teamai-cli checkout. Each cited line was read with the Read tool. Anything that could only be seen in grep output is listed in the unverified marker at the end of the document.

## 1. Contribute related-link warnings

**Rule.** `teamai contribute` checks the `related:` block of the learning it is about to publish and reports each finding as a warning. Findings never block publishing. The check is `relationWarningsForLearning(localConfig, relPath, content)` (src/contribute.ts:281). Its doc comment says every finding is a warning and contribute still publishes (src/contribute.ts:275-280).

**Caller and ordering.** The call is at src/contribute.ts:425. Its result is logged with `log.warn` one line each (src/contribute.ts:425-427). Any exception thrown by the check is swallowed by `.catch(() => [])` (src/contribute.ts:425). The loop runs before the `--dry-run` return (src/contribute.ts:429-433), so a dry run also prints the warnings.

**Own path.** The learning's own tree path is `learnings/<relPath without .md>` (src/contribute.ts:283). A relation to that path is reported as "names this learning itself" (see the list below).

**Branch A: `related:` fails to parse as YAML.**
- Condition: `matter(content)` throws (src/contribute.ts:307-308) AND the raw frontmatter matches `/^related[ \t]*:/m` (src/contribute.ts:311). The regex is tested on the raw frontmatter text from `splitFrontmatter` (src/contribute.ts:309).
- Warning text: `related: could not be parsed (<first line of the error message>); all of it is ignored.` (src/contribute.ts:312-313).
- The function then returns the warnings collected so far (src/contribute.ts:316).
- If `matter` throws and no top-level `related:` line exists, no warning is emitted and the function returns an empty list (src/contribute.ts:311, 316).

**Branch B: `related:` parses.** The parsed value goes to `parseRelatedBlock(rawRelated, 'learning', ownTreePath, 'warn', targetExists, reporter)` (src/contribute.ts:319-320). The reporter prefixes every message with `related: ` (src/contribute.ts:320). The structural severity is fixed to `warn`, so contribute never reports a `fail` (src/contribute.ts:319).

The messages from `parseRelatedBlock` (src/resource-relations.ts:155-245), each printed as `related: <message>`:

| Condition | Message (text after `related: `) | Source |
|---|---|---|
| `related` is set, is not a mapping, or is a list | `` `related` is not a mapping; all of it is ignored.`` | src/resource-relations.ts:164-170 (message at 167) |
| `related` is null or absent | no message, nothing is returned | src/resource-relations.ts:164 |
| Key is DEPENDS_ON, CONTAINS or IMPLEMENTS (case-insensitive) | `<KEY> relates code to code and cannot be declared on a learning. Use MAPS_TO, REFERENCES, SUPERSEDES or CONFLICTS_WITH.` | src/resource-relations.ts:177-182 (message at 180), code-only set at 30 and 34 |
| Key is none of the four resource relations | `"<rawKey>" is not a relation. Use MAPS_TO, REFERENCES, SUPERSEDES or CONFLICTS_WITH.` | src/resource-relations.ts:184-187 (message at 185), relation list at 25 |
| Value is neither a string nor a list | `<KEY> is not a string or a list; that key is ignored.` | src/resource-relations.ts:190-195 (message at 193), value schema at 41 |
| List mixes strings with other values | `<KEY> mixes strings with other values; the strings are kept, the rest ignored.` | src/resource-relations.ts:203-205 (message at 204) |
| Target is absolute, climbs out with `..`, or has no known prefix | `<KEY> <target> is absolute, climbs out with '..', or has no known prefix; this relation is ignored.` | src/resource-relations.ts:208-213 (message at 211), normalisation at 112-119 |
| Target is the learning itself | `<KEY> <target> names this learning itself; this relation is ignored.` (always `warn`) | src/resource-relations.ts:215-218 (message at 216) |
| Target kind is not allowed for this relation from a learning | `a learning cannot <KEY> a <kind> (<target>).` plus ` Use CONFLICTS_WITH;` for SUPERSEDES of a rule, then ` this relation is ignored.` | src/resource-relations.ts:222-229 (message at 227), alternative text at 223-225, allowed table at 77-82 |
| Target does not exist | `<KEY> <target> names no team resource; this relation is ignored.` (always `warn`) | src/resource-relations.ts:231-234 (message at 232), default note at 162 |

Duplicate declarations of the same relation and target are silently merged (src/resource-relations.ts:236-239). A relation that survives every check is returned as a declared relation (src/resource-relations.ts:240).

**Not verified.** Whether `gray-matter` throws for any input other than a YAML parse error. The check at src/contribute.ts:311 only sees a top-level key at the start of a line, so a `related:` key nested or indented differently gets no warning. Not verified: whether the publish step after the queue write (src/contribute.ts:435 onward) reads the warnings. It does not, since the warnings are only logged at src/contribute.ts:425-427.

## 2. Learning roots search scope

**Rule.** The existence check that decides whether a declared target exists (`targetExists`, src/contribute.ts:294-302) selects its search roots by target kind:
- kind `learning`: the learning roots, `learningRoots` (src/contribute.ts:299).
- every other kind (rule, doc, skill, teamwiki): only the repository root, `localConfig.repo.localPath` (src/contribute.ts:292, 299).

So only learning targets search the learning roots. Rules, docs, skills and teamwiki pages are looked up only in the team clone on disk.

**How a target is looked up.**
- A learning target path is rewritten to `<id>.md` by dropping the `learnings/` prefix (src/contribute.ts:295-297).
- Other kinds keep their tree path (src/contribute.ts:297).
- Existence is `fs.existsSync(path.join(root, ...rel.split('/')))` for any root in the chosen list (src/contribute.ts:301).
- Normalisation before the lookup: rule, doc and teamwiki targets get `.md` appended (src/resource-relations.ts:121-123); a skill target drops a trailing `/SKILL.md`, so the lookup is the skill directory (src/resource-relations.ts:125-127).

**Contents of `learningRoots`.** Built at src/contribute.ts:287 as `[pendingLearningsDir(localConfig), ...await indexableLearningsRoots(localConfig, [])]`.
- `pendingLearningsDir` (src/utils/pending-learnings.ts:27-33): in self mode it is `<data home>/pending-learnings`; otherwise it is `pending-learnings` beside the team clone (`path.dirname(localConfig.repo.localPath)`).
- `indexableLearningsRoots` (src/utils/learnings-roots.ts:112-131) returns `learningsRoots(localConfig).read` (src/utils/learnings-roots.ts:120), except when the learnings checkout belongs to another repository (`ForeignCheckoutError`). Then the write root is removed from the list (src/utils/learnings-roots.ts:129).
- A non-foreign error from `checkOwner` is not rethrown here, because contribute passes `[]` as the `unreadable` argument and the check `if (!unreadable) throw e` (src/utils/learnings-roots.ts:123) does not fire on an empty array. The read roots are returned as they are (src/utils/learnings-roots.ts:124-126).
- `learningsRoots` read order, highest precedence first (src/utils/learnings-roots.ts:76-98): the write root, the `teamai-learnings` worktree's `learnings/` (src/utils/learnings-roots.ts:68-70, 78); the machine-wide user mirror only when scope is `user` (src/utils/learnings-roots.ts:83-85); the per-scope data-home partition, skipped when it cannot be resolved (src/utils/learnings-roots.ts:90-94); the knowledge clone's inherited `learnings/` (src/utils/learnings-roots.ts:59-61, 96). The result is de-duplicated (src/utils/learnings-roots.ts:98).
- The `catch` at src/contribute.ts:288-289 falls back to the pending directory alone. Given the reasoning above, that fallback is reached only if `pendingLearningsDir` or the call itself throws.

**Lint mirror.** `scopeTargetExists` in src/lint-resource-graph.ts:174-194 applies the same selection (learning kind to `learningRoots`, other kinds to the repo root) and states that it mirrors contribute so the two never disagree (src/lint-resource-graph.ts:167-173). Its roots are built the same way (src/lint-resource-graph.ts:177-181), and its existence test is at src/lint-resource-graph.ts:186-192.

**Not verified.** The contents of the data-home partition and the user mirror. The body of `learningsBranch.checkOwner` and `isForeignByFiles`, which decide the `ForeignCheckoutError` path.

## 3. Answer step workspace values

**Rule.** An answer step (a step with `answer:` or `answer_file:`, src/workflow/parse.ts:554-559) takes `workspace` only as `new`. The parser refuses every other explicit value except the one carve-out below, and the default when the key is absent is read-only in the checkout.

**Allowed values.**

| Value | Allowed on an answer step | Meaning at run time | Citation |
|---|---|---|---|
| (key absent) | yes | The answer reads the checkout, read-only. It does not inherit a surrounding copy. | src/workflow/workspace.ts:137-138; parse comment at src/workflow/parse.ts:65-66 |
| `new` | yes, the only explicit value | A worktree of its own at the run's base commit, which the answer leaves as it found it. If the run has no base commit, the answer reads the checkout instead. | src/workflow/parse.ts:831 (passes); src/workflow/workspace.ts:125-126; src/workflow/workspace.ts:909; src/workflow/workspace.ts:1020-1028 |
| `read-only` (explicit) | no | Refused. The explicit value equals the default, but the parser rejects it. | src/workflow/parse.ts:831-835 |
| `continue` | no | Refused by the same check. | src/workflow/parse.ts:831-835 |
| `{ team: { branch? } }` | no | Refused. | src/workflow/parse.ts:831-835 |
| `{ clone: { ... } }` | no | Refused. | src/workflow/parse.ts:831-835 |
| `{ confined: <dir> }` | no, despite the exemption | Not refused by line 831, which exempts confined. Refused by the confined rule, because an answer step has no `prompt` or `prompt_file`. | src/workflow/parse.ts:829, 831, 838-843 |
| any other string or mapping | no | `parseStepWorkspace` returns undefined, so the generic `bad_workspace` diagnostic fires and the answer check at line 831 is skipped. | src/workflow/parse.ts:815-820; src/workflow/parse.ts:1899-1914 |

**Value set.** The workspace modes are `read-only`, `new`, `continue`, `clone`, `team` (packages/runtime-protocol/src/protocol.ts:316). A step's `StepWorkspace` type excludes `clone` and `team` as bare strings and adds the mapping forms and the confined place (src/workflow/types.ts:238). The string forms a step may write are `read-only`, `new` and `continue` (src/workflow/parse.ts:1903).

**Where it is parsed.** `parseStepWorkspace` (src/workflow/parse.ts:1900-1914) reads the scalar first. A mapping goes through a zod union of clone, team and confined schemas (src/workflow/parse.ts:1906). The step's `workspace` is set only when parsed (src/workflow/parse.ts:1140).

**Contrast with the workflow header.** The header-level `workspace` accepts only `new` (src/workflow/parse.ts:345, 348), so a workflow header never takes `read-only`, `continue` or a mapping.

**Keys.** `workspace` is in the answer step's allowed key set (src/workflow/parse.ts:68). A key outside that set on an answer step is refused (src/workflow/parse.ts:660-661).

**Not verified.** How the local driver places a leased answer step's cwd. The grep for `lease.answer` in src/workflow/drivers/local/local-driver.ts matched lines 832, 855, 1045, 1198, 1216, 1584 and 1589, but those lines were not Read, so this claim is left open (see the marker below).

Open: driver-side answer placement: searched `grep -n "lease.answer" src/workflow/drivers/local/local-driver.ts` and `grep -rn "answer" src/workflow/steps/prompt.ts`; the hits were seen only in grep output, not Read. The claim that the answer runs in the checkout or a `new` worktree at the driver level is not confirmed here.
