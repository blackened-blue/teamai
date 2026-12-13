# not verified resolution log: graph G1, G2, G3, G5, G7, G8, G9

Repository: `/Users/blackened-blue/Desktop/codespaces/teamai-cli`, commit `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read only; no repository file and no file under `~/.teamai` or the team repo was touched.

Counting rule: a factual marker is a `[not verified` or `not verified]` mention in a claim, table cell or gap sentence. The five legend lines that define the label (G2:10, G3:12, G7:14, G8:13, G9:13) are not counted and were left as written.

## Counts

- Markers before: 39 (G1 1, G2 7, G3 7, G5 3, G7 7, G8 8, G9 6).
- Markers resolved: 34.
- Markers still open: 5 (narrowed below; the code answered part of each).
- Confidence labels changed: 5 (G1 sandbox row, G2 `report` x Waiting cell, G7 R01, G7 R02, G9 launch-profile row). Corrected sources or defaults without a label change: 2 (G8 `scoring.sessions`, G8 `workflows.retention`), plus the rewritten G2 summary and G3 S08/S09 text.

## Still open (narrowed)

- G2:46, driver loop body between steps 4 and 5. Traced: `withDriverLock` (`src/workflow/drivers/local/local-driver.ts:504`) to `driveRun` (`:682`), lease binding (`:847`), step-turn scheduling (`:1095-1114`). The loop as a whole is not traced.
- G5:410, operations without a sequence diagram. Traced: the top-level order of `uninstall` and `hooks inject`/`remove`. Not traced: the order inside `executeRemoval` (`src/uninstall.ts:2911`) and the recall commands.
- G7:28, sandbox containment. Traced: seatbelt, bwrap, Vercel. Not traced: docker, podman and sbx containment.
- G8:203, reversal of `--repo`. Traced: the `--scope` part (`src/init.ts:874-882`). Not traced: `--repo`.
- G9:40, `teamai uninstall` ordering inside `executeRemoval`.

## Confidence labels and corrected cells

1. G1, row "Sandbox provider CLIs": `E` changed to `I:0.9`. Vercel is an SDK (`@vercel/sandbox`, `vercel.ts:5`), not a spawned CLI; its only spawn is `tar` (`vercel.ts:201`).
2. G2, operation matrix, `report` x Waiting: `⚠️ [not verified]` changed to `❌ [E]`. A report needs a leased step (`engine.ts:3431-3438`).
3. G7, R01 and R02: the label "E for leases; gap [not verified]" and "E for respond; gap [not verified]" changed to `E`. The gaps are confirmed in code.
4. G9, launch-profile row: "exact support ⚠️" changed to "❌ step, both [E]". Corrected claim: kiro does not declare an empty table (`packages/tool-kiro/src/launch.ts:4-8`).
5. G8, `scoring.sessions` row: source corrected from team `teamai.yaml` to team `scorers/scoring.yaml` (`src/scorers/settings.ts:4-10`); member key is in `config.yaml` (`src/types.ts:988`). Label stays 🟡.
6. G8, `workflows.retention`: default "unset" kept, effective default `14d` added (`src/workflow/retention.ts:13`).
7. G2 summary and G3 S08 and S09 (retention and writer) rewritten where the old text said "not documented" or "append-only" while the code shows compaction (events) and 90-day pruning (requests).

## Resolved markers (one line each)

- G1:196 Sandbox provider CLIs. Spawn sites: `providers/cli.ts:77`, `providers/native.ts:327`, `providers/bwrap.ts:105`, `providers/seatbelt.ts:203,211`. Vercel corrected (SDK plus `tar`).
- G2:53 Skill driver internals. Traced through `skill-driver.ts:460-524`, `tick.ts:149-248`, `skill-runner.ts:94-500`.
- G2:75 Hook installation from init. `init.ts:1162`, `:1196-1205` install; `init.ts:391`, `:436` remove.
- G2:124 Leased exit. `limits.ts:164-172` (deadline), `:179-200` (expire); no default step timeout (`types.ts:159`).
- G2:125 Answering exit. Unanswered question is a `waiting` step with no `expiresAt` (`step-state.ts:246-247`, `:349-351`); only the run deadline (`limits.ts:156-160`) applies.
- G2:182 `report` x Waiting cell. Refused `wrong_attempt` (`engine.ts:3431-3438`).
- G2:224 Summary of gaps. Both gaps confirmed in code; stale-lock recovery exists (`update.ts:452-466`).
- G3:45 S08 `events.jsonl` pruning. Compaction at 5,000 lines (`dashboard-collector.ts:2401`, `types.ts:2476`), 30-day outcomes (`:2448`).
- G3:46 S09 `requests.jsonl` writer. `reconcileRequestLog` (`dashboard-collector.ts:1441`, called at `:281`); 90-day retention (`:150`, `:1447`).
- G3:59 S22 `stats/<member>.yaml` readers. `digest.ts:48-56`, `pull.ts:3314-3320`, `stats.ts:56-61`, `team-push.ts:7`.
- G3:113 C7 cache key. `<provider>/<owner>/<repo>` (`src/utils/cache-index.ts:107-109`).
- G3:122 Clone cache key pattern (S26). Same source as G3:113.
- G3:155 Order of hook injection and resource writes. Resources in `pullForScope` (`pull.ts:4016-4060`), then legacy migration (`:4104`, `injectHooksToAllTools` at `:3733`), then hook reconcile (`:4118`).
- G3:157 Data home subfolders. `workflows/runs` (`store.ts:55`); `sessions/captures` (`captures.ts:98`), `sessions/published` (`session-publish.ts:38`), `scores` (`scorers/home.ts:7`).
- G5:101 Hook installation from init. `init.ts:1162`, `:1196-1205`.
- G5:391 `workflow report` on a settled attempt. `repeated_report` (`engine.ts:3421-3423`).
- G7:49 Stale-lock recovery. Dead-owner locks reclaimed (`update.ts:452-466`, `store.ts:384`).
- G7:107 Events pruning. Compaction (see G3:45).
- G7:132 R01 lease expiry. Expiry only when a deadline is set (`limits.ts:164-200`).
- G7:133 R02 `hitl` timeout. Only the run deadline applies (`step-state.ts:246-247`, `limits.ts:179-200`).
- G7:141 R10 CJK lint coverage. None; only the Han-script check in `oxlint-plugin-teamai/rules/no-low-value-comments.js:17,47` exempts comments. Example `src/utils/cache-index.ts:101`.
- G7:145 R14 write ordering. Resources first (`pull.ts:4016-4060`, `:4104`, `:4118`).
- G8:67 `tools/<name>.yaml` load time. On each `teamai.yaml` load (`src/config.ts:309-321`, `src/tool-instances.ts:601-606`).
- G8:77 `init --scope` reconfiguration. Re-run reads the resolved scope's config (`src/init.ts:874-882`).
- G8:80 `workflows.retention` effect. Effective `14d` (`src/workflow/retention.ts:13`); sweep by `retentionEnds` (`:34`).
- G8:82 `scoring.sessions` source. Corrected (see label item 5).
- G8:107 `HOME` / `USERPROFILE`. `memberHome` order (`packages/shared/src/home.ts:62-65`); install home override (`:42-44`).
- G8:198 Reversal of `tools/<name>.yaml`. Effect ends on the next `teamai.yaml` load (`src/config.ts:321`).
- G8:208 Team `scoring.sessions` default. `{ attended: off, unattended: auto }` (`src/scorers/settings.ts:189`).
- G9:11 Sandbox OS mapping (Hardware row). macOS seatbelt, Linux bwrap, Windows refused (`main.ts:104-105`), `providerOf` (`main.ts:109-127`).
- G9:25 Sandbox OS mapping (local driver row). Refers to the Hardware row.
- G9:71 Launch-profile refusal. dsh empty launch table; kiro has a launch table but is not in `STEP_LAUNCH_ADAPTERS` (`src/tools.ts:52`, `src/tool-registry.ts:101-105`).
- G9:137 Repeat publish. Skipped, not refused (`src/session-flow/session-publish.ts:221`; `src/dashboard/session-sharing.ts:70-72`).
- G9:138 Sandbox OS mapping (gap list). Refers to the Hardware row.

## Still open (one line each)

- G2:46 Driver loop body: see "Still open (narrowed)".
- G5:410 Uninstall order inside `executeRemoval` and recall commands: see "Still open (narrowed)".
- G7:28 Docker, podman and sbx containment: see "Still open (narrowed)".
- G8:203 `--repo` reversal: see "Still open (narrowed)".
- G9:40 Uninstall order inside `executeRemoval`: see "Still open (narrowed)".

## Method

Each claim was checked by grep and then by reading the cited lines in `/Users/blackened-blue/Desktop/codespaces/teamai-cli`. Before/after copies of the seven graph documents are kept outside the knowledge base. Table column counts were checked after editing: no row changed its number of columns.
