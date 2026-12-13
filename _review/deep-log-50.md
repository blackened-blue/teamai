# Deep log 50 (Round 6 deep branches)

- Source document: `/Users/blackened-blue/Desktop/codespaces/knowledge/50_Deep_Branches_Round6.md`
- Code base: teamai-cli at `56fabd9e8e7493efc140133ed095131e6ef26f8f`, read-only
- Items covered: 5 (doctor report builder, stats and status handler chains, release.yml refusals, self-improvement file scope, deliver: pr chain)
- Unique path citations (`file:line`): 218 (256 tokens counting ranges)
- `[not verified]` tags: 10 (the legend in the document's intro line is not counted)
- Main findings:
  - `teamai learnings` is not a command. The nearest, `teamai recall`, has no `NotInitializedError` wrapper. `teamai stats` also does not catch it: an uninitialized directory prints "No usage data yet." through silent sinks at `src/config.ts:1144-1149`, `src/config.ts:1368-1371` and `src/stats.ts:82-83`. The handler that catches it is `teamai status` (`src/index.ts:66-75`).
  - The self-improvement file-scope rule ("a file anywhere else fails the whole proposal") is enforced in `finishTeamClone` (`src/workflow/place/team.ts:272-279`), not by the delivery code, which checks only protected paths (`src/workflow/pr-delivery.ts:113-127`).
  - A possible gap: the regression suite default `benchmarks/regressions` needs a `SUITE.yaml` marker to be accepted (`src/workflow/place/team.ts:195-197`), and the workflow prompt does not mention creating one. This is [not verified] because it depends on team repo state.
