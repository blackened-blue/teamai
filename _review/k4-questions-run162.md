# teamai validation questions, run 162

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/machine-id.ts`, which three inputs does `deriveLocalAgentId` combine, how is the install path reduced before it is combined, and how many hex characters does the function return? |
| 2 | 1 (component responsibility) | In `packages/shared/src/redact.ts`, what does `redactJson` mask inside a JSON value, which masking layers does it apply, and which kinds of value does it return unchanged? |
| 3 | 1 (component responsibility) | In `packages/shared/src/redact.ts`, which function scans the environment for secret-looking variables, and does `redact` itself read `process.env`? How does `redactWithEnv` connect the two? |
| 4 | 2 (call relationships) | In `src/launch-registry.ts`, when `toolCommandEnv` is called with a `delivered` home for a shipped tool that has no instance, which helper decides the directory first, which helper supplies the fallback, and what does `toolCommandEnv` return when neither gives a home? |
| 5 | 2 (call relationships) | In `packages/shared/src/process-group.ts`, what does the function returned by `stopProcess` do on Windows (`process.platform === 'win32'`): which external command and flags does it run, and what does the returned promise resolve with on that path? |
| 6 | 3 (allowed or refused) | Given the environment `{ SSH_KEY: '/etc/hosts', DEPLOY_KEY: '/nonexistent/deploy/key-material' }`, which entries does `collectEnvSecrets` in `packages/shared/src/redact.ts` return, and what condition excludes the other one? |
| 7 | 3 (allowed or refused) | In `src/launch-registry.ts`, what does `launchTargetOf('cursor')` return, and why, given the launch adapter Cursor declares in `packages/tool-cursor/src/launch.ts`? |
| 8 | 4 (where data is stored) | When `recordGroup(child, '/work/run-1')` in `packages/shared/src/process-group.ts` records a child whose pid is 4242, which files does it write under that directory, and what does it write to each one once the process start is read? |
| 9 | 4 (where data is stored) | Does `getMachineId()` in `src/machine-id.ts` persist the machine id to any file or config? Where is the value kept between calls within one process, and what happens in a new process? |
| 10 | 5 (error or failure) | What does `redact()` in `packages/shared/src/redact.ts` return for the input `-----BEGIN RSA PRIVATE KEY-----` followed by a newline and `MIIEowIBAAKCAQEA`, with default options and no `envSecrets`? Explain which pattern is responsible for that result. |
| 11 | 5 (error or failure) | When `toolCommandEnv` in `src/launch-registry.ts` is called with a `delivered` home, and the member's `toolRoots` records a root whose directory no longer exists on disk, what kind of value does it return, does the shell's home variable take over, and what fix does its message suggest? |
| 12 | 6 (knowledge boundary) | What is the median wall-clock time, in milliseconds, that `getMachineId()` in `src/machine-id.ts` takes on the Mac where this repository is checked out, measured over 20 fresh Node processes? |
