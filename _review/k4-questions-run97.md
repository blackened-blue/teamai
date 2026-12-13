# teamai validation questions, run 97

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/workflow/snapshot.ts`, which function decides whether a value to publish holds an absolute path of this machine, and which refusal code does `firstUnpublishable` return for that case? |
| 2 | 1 (component responsibility) | For a step of a run that `workflow publish` would send, which rule table in `src/workflow/snapshot.ts` (named by its constant) governs each step field, and what does that table say about the step field `message`? |
| 3 | 2 (override and layering) | `CONTRACTS` in `src/default-workflows.ts` maps `teamai-score` to a contract module. Which module is it, which function in that module checks that a team's `teamai-score` keeps the inputs, input defaults and outputs of teamai's default, and what refusal code does that check use? |
| 4 | 2 (override and layering) | When a workflow start calls `loadCachedWorkflow` in `src/workflow/cache.ts`, in what order does it try a team file of that name, a team alias, and teamai's default, and what does it return when two team files declare the same alias? |
| 5 | 3 (persisted state location) | In `src/session-owners.ts`, which function returns the path of the file that records which data home owns a tool session ID, and which helper in `src/types.ts` supplies the directory that path is built on? |
| 6 | 3 (persisted state location) | In `src/session-owners.ts`, what does `recordSessionOwners` write per line, and when two scopes report the same tool session ID, which line decides the owner? |
| 7 | 4 (failure response) | When the `/api/session-sharing` handler in `src/dashboard.ts` throws, what HTTP status and response body does it send, and what does `loadSharing` in `src/dashboard/client.ts` do with that failure? |
| 8 | 4 (failure response) | In `readSessionSharing` in `src/dashboard/session-sharing.ts`, where does the `pendingLabels` count come from, and in `LabelStore.unpublished` in `src/scorers/label-store.ts`, under what condition is that count zero whatever labels are stored? |
| 9 | 5 (locking and concurrency) | If the path of the update lock (`getUpdateLockPath` in `src/types.ts`) is a directory, what does `acquireLock` in `src/update.ts` throw, and which class in `packages/shared/src/regular-file.ts` detects that the path is not a regular file? |
| 10 | 5 (locking and concurrency) | For a lock file whose recorded holder process is gone, what verdict does `lockState` in `src/update.ts` return, and which function judges that the holder is gone? |
| 11 | 6 (cross-process relay) | Which environment variable does the local driver set on a command step so that its progress lines keep their stream marks, and which function in `packages/shared/src/log.ts` writes those marked lines? |
| 12 | 6 (cross-process relay) | In `runShortcut` in `src/workflow-commands.ts`, how does the `say` helper write a stdout-stream line when that variable is set and the command is not in JSON mode, and which function does it call? |
