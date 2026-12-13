# K4 end-to-end validation, run 353 (2026-12-11)

**Result: 33.3% strict (4 of 12: CORRECT 3, BOUNDARY_OK 1).** Sensitivity: 41.7% if Q8 counts as correct; 50.0% if Q3 also does; 58.3% if Q4 also does.

## Set

- Sample: `random.Random(353)`, k=8, over the 216 top-level `src/*.ts` files (non-test, non-`.d.ts`): `codebase-cmd.ts`, `coauthor-reconcile.ts`, `index.ts`, `usage-tracker.ts`, `skill-use.ts`, `remove.ts`, `opencode-hooks.ts`, `known-agents.ts`.
- Writer: fresh `claude -p` process that had not read the KB. Its prompt is the run 352 template with only the file list changed (checked with `diff`).
- Answerer: fresh `claude -p` process in a copy of the KB without `_review/`, limited to Read, Grep and Glob.
- Pipeline: done 21:51:22; `writer.exit` 0, `answers.exit` 0, `split ok 12 12`.
- Grading: against the code, with the cited KB lines checked. The writer key was not used as the answer.

## Grades

| Q | Symbol | Grade | Reason |
|---|---|---|---|
| 1 | `codebaseCmd` (`codebase-cmd.ts:114`) | PARTIAL | The module, `--upgrade-wiki`, `--status`, the usage message and the deep-enrich start are right. Omits the reconcile and lint dispatch and the exit code: lint sets exit 1 on high-severity issues (`codebase-cmd.ts:314`). The KB had no dispatch detail (fixed in `32_`). |
| 2 | `reconcileCoAuthorForConfig` (`coauthor-reconcile.ts:535`) | PARTIAL | The module, signature, return value and caller (`pull.ts:5184-5186`) are right. Omits the write-pass rules: pre-fix shared files settled first (:553-583), the early return when neither user nor team sets an intent (:586-588), the `already applied` skip (:594-597), and the `failed: true` record (:614-616). The KB gave none of them (fixed in `32_`). |
| 3 | `capUsageEvents` (`usage-tracker.ts:273`) | PARTIAL | The 5,000 cap (`USAGE_EVENT_CAP`, :263) and the keep-newest rule are right. Omits the no-op for a file at or below the cap (:278), and that ENOENT is ignored while other errors are logged (:285-288). The index row did not name the function, so the answer could not confirm the export (fixed in `23_:89` and `34_`). |
| 4 | `normalizeAgentList` (`known-agents.ts:38`) | PARTIAL | The `[]` for undefined or empty input and the removal of duplicates are right. Omits comma splitting, trimming and blank removal (:44-53). The KB had none of these (fixed in `33_:595`). |
| 5 | callers of `injectOpencodeHooks` | CORRECT | `hooks.ts:3868` is the call, and the answer names no other caller, which matches the code. |
| 6 | callers of `updateKnownSkills` | NOT_IN_KB | The answer says the KB names no caller. The code settles it: `skill-use.ts:592` is the only non-test caller (`usage-tracker.ts:340` defines it). The KB's usage-tracker section had no caller line (fixed in `34_:801`). |
| 7 | `assertSafeSlug` (`opencode-hooks.ts:548`) | CORRECT | The refused inputs (empty, `/`, `\`, `..`, absolute path), the message, the undefined return for an allowed slug, and the caller `removeOpencodeAgentHook` (:560) are right. |
| 8 | `KNOWN_AGENTS` (`known-agents.ts:87`) | PARTIAL | The location, the registry role and `getEffectiveAgents` are right. Omits the record fields (`id`, `displayName`, `category`, `skillsPath`) and the first and last entries (:89, :138). The KB gave the location only (fixed in `33_:596`). |
| 9 | `extractSkillName` (`usage-tracker.ts:76`) | CORRECT | Returns null when none of `skill`, `name`, `id`, `skill_name` or `command` holds a value (:85-88). |
| 10 | `removeTopLevelJsonMember` (`coauthor-reconcile.ts:284`) | NOT_IN_KB | The answer says the KB does not have the function. The code settles the absent-key case: it returns null unless the key is held exactly once (:345-347). The KB had no entry (fixed in `32_`). |
| 11 | `appendUsageEvent` timing | BOUNDARY_OK | The answer gives no number and says the KB has no timing. The code states no timing, and the append path has no cap call (`usage-tracker.ts:214-222`). |
| 12 | `opencodeDeliversThroughPlugin` (`opencode-hooks.ts:519`) | NOT_IN_KB | The answer says the KB does not define it. The code settles part of the question: at OpenCode major version 2 or more it returns true when the scope is project, the install is not HTTP, git exclude is enabled and the plugin is ready (:519-525). The KB had no entry (fixed in `33_`). |

Totals: CORRECT 3 (Q5, Q7, Q9); BOUNDARY_OK 1 (Q11); PARTIAL 5 (Q1, Q2, Q3, Q4, Q8); NOT_IN_KB 3 (Q6, Q10, Q12); INCORRECT 0.

## Judgement calls

- Q8 is PARTIAL: the answer gave the location and the purpose, but not the record fields or the first and last entries. Read leniently, 41.7%.
- Q3 and Q4 are PARTIAL: each omits a material rule (Q3: the at-or-under-cap no-op and the ENOENT and log rule; Q4: comma splitting and trimming). Read leniently, 50.0% and 58.3%.
- Q12 is NOT_IN_KB, not BOUNDARY_OK. The writer key says the code does not settle it, but the code settles the version-2 condition, so the answer's "no KB entry" is a real gap.
- Q11 is BOUNDARY_OK: no number is given, and the code states no timing.

## KB fixes (this round)

- `32_Module_Detail_Root_A.md`: the codebase-cmd "After the target" bullet (target resolution; `--deep-enrich`, `--reconcile` and `--lint` at :153-315; `--status` at :131-135; usage at :137-151; lint exit 1 at :314). The coauthor-reconcile "Write pass" bullet (:553-588, :594-597, :614-616) and "Text removal helper" bullet (`removeTopLevelJsonMember`, :284, with :280-283 and :345-347).
- `33_Module_Detail_Root_B.md`: known-agents: the `normalizeAgentList` input forms and blank and repeated ids (:38-56); the `KNOWN_AGENTS` fields and first and last entries (:89, :138); `AgentCategory` (:69); `detectInstalledAgents` (:400) and `ResolvedAgent` (:141). opencode-hooks: `opencodeDeliversThroughPlugin` (:519-525).
- `34_Module_Detail_Root_C.md:801-802`: usage-tracker: the `updateKnownSkills` caller at `skill-use.ts:592`; `capUsageEvents` leaves a file at or below the cap unchanged (:273-283); ENOENT is ignored silently and other errors are logged (:285-288).
- `23_Module_Index_Root_C.md:89`: the usage-tracker row now names `capUsageEvents`.

## Name check

- 59 distinct exported names in the eight files. First check: 3 unnamed (known-agents: `AgentCategory`, `ResolvedAgent`, `detectInstalledAgents`). After the fixes in `33_`: 0 unnamed.

## Validation

- `validate_kb.py`: All links valid (895 files checked). Bidirectional link check: 81/81. Overall score 60/100 (not a gate).

## Stop rule

- Runs 352 (41.7%) and 353 (33.3%) are not a pair. The next pair candidates are runs 354 and 355.
