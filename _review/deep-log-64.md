# Deep log 64

Code: `/Users/blackened-blue/Desktop/codespaces/teamai-cli` at `56fabd9e8e7493efc140133ed095131e6ef26f8f`. Read-only.

## Items (file: 64_Deep_Branches_Round20.md)

1. roleDeclaration (src/roles.ts:200): four kinds returned, four non-test callers (benchmark/start.ts:571, workflow/cache.ts:1075, workflow/place/role-copy.ts:347, workflow/place/clone.ts:659).
2. remove-http (src/source.ts:808): dry-run return, then shutdownLocalAgentHttp with lock, uninstall of skill/rule/claudemd, hook and cache teardown, config marker.
3. hooks remove retired loop (src/hooks-cmd.ts:394-411): failure adds the tool to keepRecordsFor, which keeps its ownership records and makes the command exit 1 at :485.
4. Push team docs (src/resources/docs.ts:743-744): clone `<repo>/docs` always; member mirror `sharing.docs.localDir` (default `~/.teamai/docs`) only when not self mode, not linked, and only files the team tracks.
5. Dashboard unknown route (src/dashboard.ts:1004-1006): 404, text/plain, body `Not Found`.

## Citation and verification counts

- `file:line` citations in the new file: 60 (58 distinct).
- [not verified] markers in the new file: 12 (each with its search or location noted).

## Document fixes

1. `12_Dashboard_Design.md:135`: old `| 404 | {"error":"Not supported."} | unknown distribution or workflow sub-route | :221, :318 |`; new `| 404 | {"error":"Not supported."} for an unknown distribution or workflow sub-route; text/plain Not Found for any other path | unknown distribution or workflow sub-route; any other path | :221, :318; :1004-1006 |`.
2. `20_CLI_Behaviour_Knowledge_and_Dashboard.md:111`: old `| Any other path | any | 404 text/plain, Not Found | src/dashboard.ts:1004-1006 |`; new `| Any other path | any; a non-local write is refused first with 403 (src/dashboard.ts:505-507) | 404 text/plain, Not Found | src/dashboard.ts:1004-1006 |`.
3. `54_Deep_Branches_Round10.md:154` (the stale marker from the run-38 report): old `[not verified] roleDiagnostics, which checks that manifest/roles.yaml declares the role (src/workflow/parse.ts:1004-1005 names it), was not opened.`; new `roleDiagnostics (src/workflow/parse-roles.ts:181) checks it: an undeclared role is reported as bad_role (src/workflow/parse-roles.ts:286-298, message from undeclaredRole at src/workflow/parse-roles.ts:69-75).`
