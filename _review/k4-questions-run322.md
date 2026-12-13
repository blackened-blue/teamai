# teamai validation questions, run 322

Method: the candidate files were chosen with `random.Random(322).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seeds 321 and 322 reproduce runs 321's and 322's eight files exactly. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/checkout-roles.ts`, `src/cursor-user-rules.ts`, `src/dsh-hooks.ts`, `src/git-exclude-notices.ts`, `src/local-agent.ts`, `src/skill-directory.ts`, `src/tool-registry.ts`, `src/votes.ts`.

| No. | Type | Question |
| --- | --- | --- |
| 1 | 1 (component responsibility) | Which module exports `recordCheckoutRole`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `cursorUserRulesContext`, and what does it do? |
| 3 | 1 (component responsibility) | Which module exports `reconcileDshHooks`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `noticeGitExclude`, and what does it do? |
| 5 | 2 (call relationships) | Which module calls `isDshHooksMounted`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `stageVotesMerge`, other than its own file? |
| 7 | 3 (allowed or refused) | Which targets does `findSkillDirectoryBlock` refuse, and what does it return for an allowed target? |
| 8 | 4 (where data is stored) | Where is `CHECKOUT_ROLES_LOCK_WAIT` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `withCheckoutRole` return and report when `checkout-roles.json` cannot be read? |
| 10 | 5 (error or failure) | What does `recallFeedback` report when a `--negative` document is in neither the local votes file nor the team votes file? |
| 11 | 6 (knowledge boundary) | Does DeepSeek Harness actually confine the hook commands that `dshSandboxNote` warns about to the directory dsh starts in, on a member's machine? |
| 12 | 6 (knowledge boundary) | How long does `liveRoles` take to run when `checkout-roles.json` holds several thousand recorded checkouts? |
