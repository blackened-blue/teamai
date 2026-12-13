# teamai validation questions, run 177

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `packages/shared/src/home.ts`, `useInstallHome()` has been called earlier in the same process. What does `memberHome()` return in that case? Name the environment variables it reads and the order in which it reads them. |
| 2 | 1 (component responsibility) | In `src/dry-run-guard.ts`, does `dryRunRefusal` read `NO_DRY_RUN_PREVIEW` when it decides a refusal? What decides whether a command path that is not listed in `DRY_RUN_PREVIEW` is refused, and what does the guard return for it? |
| 3 | 1 (component responsibility) | In `src/tool-home.ts`, what does `realHost()` pass as `env` when teamai's home has been moved with `useInstallHome`, and what does it pass when it has not? Name the function that removes variables in the first case. |
| 4 | 2 (call relationships) | Trace the call chain that sets the install home in the `preAction` hook of `src/index.ts`. What condition gates the call, which function produces the home path, and in which file is that function defined? (The file that re-exports it does not count.) |
| 5 | 2 (call relationships) | In `packages/tool-definitions/src/registry.ts`, `stepLaunchOf(id)` returns a launch step. Which collection does it iterate, in what order, and what must a family have for a match? What does it return when no built-in family declares the id? |
| 6 | 3 (allowed or refused) | A member runs `teamai import --from-tools --dry-run`. Does the dry-run guard let the command run? If it refuses, what exit code and message does the member see? Then, does `teamai import --from-org acme --dry-run` get refused by the same guard? |
| 7 | 3 (allowed or refused) | A member runs `teamai hooks remove --dry-run`. Does the command run? Does the refusal text include the reason string that `NO_DRY_RUN_PREVIEW` holds for that command path? |
| 8 | 4 (where data is stored) | On a Unix-like system, where does the git-answers cache in `src/utils/git-answers.ts` keep its file? Give the file name pattern, and list the checks on that directory that must pass before the cache uses it. |
| 9 | 4 (where data is stored) | The TGit OAuth reader `gfGetOAuthToken` in `src/providers/tgit/oauth-token.ts` searches for a token in `.netrc` files. List the paths it checks, in order, and state the condition under which the second path is not checked. |
| 10 | 5 (error or failure) | If `getUserHome()` throws because no home directory can be resolved, does `gfGetOAuthToken()` in `src/providers/tgit/oauth-token.ts` let that error reach the caller? What value does it return? |
| 11 | 5 (error or failure) | If the `codex --version` probe in `src/codex-trust.ts` fails, either because the process exits non-zero or because it cannot start, what does `probeCodexVersion` resolve to? Is its throwaway `CODEX_HOME` directory still on disk afterwards? |
| 12 | 6 (knowledge boundary) | Inside Node.js itself, not in the teamai repository, which environment variable does `os.homedir()` read first on Windows, and in which native libuv function is that lookup implemented? |
