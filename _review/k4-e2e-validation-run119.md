# K4 E2E validation, run 119

Question set: `_review/k4-questions-run119.md` (12 questions)
Knowledge base baseline: `56fabd9e8e7493efc140133ed095131e6ef26f8f`
Method: answered from the knowledge base only. Routing followed from `README.md`: Rule 1 (component document, AI Quick Reference first), then the module-detail documents by module name, then the CLI behaviour documents. Some sections were located with grep inside the routed documents and the module indexes. No file in the teamai-cli source repository was read.

| No. | Type | Retrieved document | AI answer summary (one line) | Code verification | Result |
|---|---|---|---|---|---|
| 1 | 1 (component responsibility) | `04_Tool_Adapters_Design.md` §Interface Design, §Project Overview 3; `42_Module_Detail_Tool_Packages.md` `src/registry.ts` (`makeToolRegistry`, registry.ts:45) | DECLINED: the KB records no `ids` field on the registry; it names the 25 shipped ids (`TOOL_IDS`, `src/tools.ts:17`, claude to agy) and the lookups `isToolId`, `definitionOf`, `toolOf`, `sessionPlatformsOf`, `sessionPlatformOwner`, `instancePlatform`, but not whether instances appear in any list. | not checked | pending |
| 2 | 1 (component responsibility) | `34_Module_Detail_Root_C.md` `tool-registry.ts` (line 569, REGISTRY built from TOOLS and the instance table, tool-registry.ts:16) and `tool-instances.ts` (lines 311 to 312); `23_Module_Index_Root_C.md` | PARTIAL: REGISTRY is built from `TOOLS` plus "the instance table" (tool-registry.ts:16), but the KB does not name the function that publishes that table or what it hands the registry; `teamToolInstances` and `personalToolInstances` are listed as readers only. | not checked | pending |
| 3 | 1 (component responsibility) | `42_Module_Detail_Tool_Packages.md` `src/instance.ts` (`INSTANCE_KEYS`, instance.ts:22); `34_Module_Detail_Root_C.md` `tool-instances.ts` | DECLINED: the KB names `INSTANCE_KEYS` as the allowed-key list only; no marker-file constant for a folder instance is recorded. The nearby `FOLDER_MARKERS` (`src/folder-markers.ts:19`, in `22_Module_Index_Root_B.md`) belongs to folder resources and the KB does not link it to tool instances. | not checked | pending |
| 4 | 2 (call relationships) | `34_Module_Detail_Root_C.md` `tool-registry.ts` (lines 570 to 571); `04_Tool_Adapters_Design.md` §Interface Design (`toolOf`, `descriptorOf`) | DECLINED for `baseDescriptorOf`, which the KB does not name. Recorded chain only: `toolOf(name)` returns the instance, the shipped tool it extends, or undefined (tool-registry.ts:68 to 69), and `descriptorOf` is at tool-registry.ts:117. | not checked | pending |
| 5 | 2 (call relationships) | `04_Tool_Adapters_Design.md` §Configuration (`STEP_LAUNCH_ADAPTERS`, src/tools.ts:52) and §Common Issues; `42_Module_Detail_Tool_Packages.md` `src/registry.ts` (`stepLaunchOf`) | DECLINED for `runsSteps`, which the KB does not name. Nearest documented fact: `STEP_LAUNCH_ADAPTERS` is claude, codex, opencode, codebuddy, agy, and a step needs a launch profile that is not `'none'` plus an id in that list; the KB does not confirm that this is `runsSteps`. | not checked | pending |
| 6 | 3 (allowed or refused) | `34_Module_Detail_Root_C.md` `tool-instances.ts` (lines 311 to 315) | Teamai uses no instances from a linked `tools` folder; it logs one error and yields no instances. The KB records no exit code or throw on that path, so it does not record a stop. | not checked | pending |
| 7 | 3 (allowed or refused) | `17_CLI_Behaviour_Sync_and_Setup.md` §6.2 (`--json` with `--source local`, `src/status.ts:378-379`) and §6.1 | No JSON listing is printed; the command is refused with "--json lists the team repo's resources; leave out --source local and --agent." and exits with 1. | not checked | pending |
| 8 | 4 (where data is stored) | `34_Module_Detail_Root_C.md` `tool-instances.ts` (personalToolsDir, lines 340 to 344, and the "never writes it" note); `18_CLI_Behaviour_Machine_and_Hooks.md` (uninstall, line 481) | Member instances are read from `~/.teamai/tools/`, and the KB says teamai reads that folder and never writes it. Caveat: the same module records a `trustFile()` write without naming its path, and uninstall removes the member's tool instances without naming the path, so this is not fully settled. | not checked | pending |
| 9 | 4 (where data is stored) | `34_Module_Detail_Root_C.md` `tool-instances.ts` (lines 311 to 312); `07_Resource_Sync_Design.md` §Project Overview 4 and Layer resolver table | DECLINED: the KB documents only the team-root `tools/` folder for team instances. It records no namespace-scoped tools path and no namespace rule for tool instances, so the path for `backend` is not in the KB. | not checked | pending |
| 10 | 5 (error or failure) | `04_Tool_Adapters_Design.md` §Interface Design (`toolOf`) and §Common Issues (`toolOf` returns undefined for an unknown name; `packages/tool-core/src/registry.ts:93-101`) | DECLINED for `'constructor'`: the KB covers only the undefined return for an unknown name and does not describe `descriptorOf` with an object-prototype key. | not checked | pending |
| 11 | 5 (error or failure) | `34_Module_Detail_Root_C.md` `tool-instances.ts` (name rule, line 561); `04_Tool_Adapters_Design.md` §Interface Design (instance name wins) | DECLINED: the KB records the name pattern and that an instance name wins over a shipped id, but not a duplicate between a YAML file and a folder in the same directory, nor any message for it. | not checked | pending |
| 12 | 6 (knowledge boundary) | `17_CLI_Behaviour_Sync_and_Setup.md` §1.1 (`reportCommandError`, `src/index.ts:91-96`) and §Commander usage errors (line 684); `13_CLI_Core_Design.md` BR-06 | PARTIAL: the KB gives exit 1 for commander usage errors (unknown options, missing arguments), but does not name unknown commands, and it records no teamai code that sets the value for this case. The commander library is outside the KB, and its declared dependency is absent from the checkout (17, line 684). | not checked | pending |

## KB gaps

1. Registry `ids` field: whether it exists and what it contains (Q1). `04_Tool_Adapters_Design.md` lists the lookups but not `ids`.
2. The function that publishes the tool-instance table to `REGISTRY` and what it returns (Q2). `34_Module_Detail_Root_C.md` `tool-registry.ts` states only that the table is an input.
3. Marker-file constant for a folder-shaped tool instance, and the module that defines it (Q3). `42_Module_Detail_Tool_Packages.md` `src/instance.ts` covers only `INSTANCE_KEYS`.
4. `baseDescriptorOf` and its call sequence down to the table read (Q4). Not named anywhere in the routed documents.
5. `runsSteps` and its comparison list (Q5). Not named; only `STEP_LAUNCH_ADAPTERS` is documented.
6. Whether a symlinked team `tools` folder stops the command (Q6). The KB records the logged error but not the exit status.
7. Path written by `trustFile()` in `src/tool-instances.ts` (Q8). The KB says the module never writes the member folder but does not name the path of the trust file; uninstall's removal of member tool instances is also not tied to a path.
8. Namespace-scoped tool instances: any `namespaces/<name>/tools` path, and whether namespace activation applies to tool instances at all (Q9).
9. Lookup of object-prototype keys such as `'constructor'` in `descriptorOf` and `toolOf` (Q10).
10. Duplicate instance names across a YAML file and a folder in the same tools directory, and the message shown (Q11).
11. Exit status for an unknown top-level command (Q12). The KB covers commander usage errors in general, not this case, and treats commander as out of scope.
12. Routing gap: no routing row points to tool-instance mechanics. The README sends "tool ids, descriptors" to 04, and the instance details live only in the module-detail documents 34 and 42, which the routing reaches only by module name.

## Code verification (run 119, by the session that graded it, 2026-12-05)

| No. | Result | Check |
|---|---|---|
| 1 | NOT_IN_KB | Declined. The registry does have an `ids` field (`packages/tool-core/src/registry.ts:21`, `src/tool-registry.ts:112`), which the KB does not record. |
| 2 | PARTIAL | The registry is built from `TOOLS` plus the instance table. The publishing function was not named. |
| 3 | NOT_IN_KB | Declined. The marker constant is `TOOL_MARKER = FOLDER_MARKERS.tools.marker` (`src/tool-instances.ts:48-49`), which the KB does not link. |
| 4 | NOT_IN_KB | Declined. `baseDescriptorOf` was not named. |
| 5 | NOT_IN_KB | Declined. `runsSteps` was not named. |
| 6 | PARTIAL | A linked `tools` folder yields no instances and one logged error (`src/tool-instances.ts:311-315`). The exit status was not recorded, and the answer did not claim one. |
| 7 | CORRECT | `--json lists the team repo's resources; leave out --source local and --agent.` with exit 1 (`src/status.ts:378-379`). |
| 8 | PARTIAL | `PERSONAL_TOOLS_DIR = 'tools'` (`src/tool-instances.ts:340`) under the teamai home is right. The write caveat was flagged, not settled. |
| 9 | NOT_IN_KB | Declined. |
| 10 | NOT_IN_KB | Declined. |
| 11 | NOT_IN_KB | Declined. |
| 12 | BOUNDARY_OK | The answer declined to assert a teamai-set exit value for an unknown command, and noted that commander is outside the KB. |

Score: CORRECT 1/12 (Q7), PARTIAL 3/12 (Q2, Q6, Q8), INCORRECT 0/12, NOT_IN_KB 7/12 (Q1, Q3, Q4, Q5, Q9, Q10, Q11), BOUNDARY_OK 1/1 (Q12).
E2E accuracy = (1 + 1) / 12 = 16.7%.
