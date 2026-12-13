# Validation questions, run 12

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | What does `src/ci/read-rejections.ts` decide, and how does each supported MR host (GitHub, GitLab, TGit) signal that a suggested learning was rejected? |
| 2 | Type 1 (component responsibility) | What does `describeWorkspaceChildren` in `src/workspace-children.ts` report for a workspace child that was left out, and which parts of the local config does it read? |
| 3 | Type 1 (component responsibility) | What does `reviewBranchDir` in `src/review-branch.ts` take and return, and which finding checks can the findings it returns carry? |
| 4 | Type 2 (call relationships between modules) | When git runs `post-checkout` for a new linked worktree, which path does the call take from the git hook script through `hook-dispatch` to the new-worktree handler, and when is the detached pull spawned relative to `prepareCheckout`? |
| 5 | Type 2 (call relationships between modules) | Which function in `src/import-iwiki.ts` starts the `teamai-import-from-iwiki` run, and what does it hand to `ImportLearnings.start` as the run's inputs? |
| 6 | Type 2 (call relationships between modules) | What does the `learning` step of `workflows/teamai-share-learnings.yaml` return, and which later steps read that output to decide whether to run `teamai contribute` and the `teamai-share-session` workflow? |
| 7 | Type 3 (what is allowed or refused in a given state) | Under what conditions does a team's `scorers/teamai-routing.md` replace teamai's routing rubric for members, and what happens to the file when it reads a variable its default does not offer? |
| 8 | Type 3 (what is allowed or refused in a given state) | Which combinations of value form (a plain `value` or an `env` reference) and `kind` (`secret` or `variable`) can a stored `teamai env` entry take, and which schema check rejects anything else? |
| 9 | Type 4 (where data is stored or written) | Where does `teamai env set --global` store the team's values file, and how is that file's name derived from the team repo URL? |
| 10 | Type 4 (where data is stored or written) | Where does the dashboard collector write the events that the `/events` endpoint streams to clients, and which function rebuilds the session view from them? |
| 11 | Type 5 (error or failure case and how it is reported) | What does `teamai import --from-iwiki` do when `TAI_PAT_TOKEN` is not set, and at which point in the command does it fail? |
| 12 | Type 6 (knowledge boundary) | How does the iWiki server authenticate requests and decide which pages a given token may read, and how is its permission model implemented internally? |
