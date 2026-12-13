# teamai validation questions, run 306

Method: the candidate files were chosen with `random.Random(306).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/manifest-edit.ts`, `src/plugin-lifecycle.ts`, `src/uninstall.ts`, `src/default-scorers.ts`, `src/git-exclude-delivered.ts`, `src/tool-home-record.ts`, `src/roles-cmd.ts`, `src/doctor-delivery.ts`.

Run 305 scored 41.7%. Runs 305 and 306 are not a pair, because run 305 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `pullLatest`, and what does it update? |
| 2 | 1 (component responsibility) | Which module exports `commandFingerprint`, and what does it hash? |
| 3 | 1 (component responsibility) | Which module exports `createDeliveryRecorder`, and what does the recorder hold? |
| 4 | 1 (component responsibility) | Which module exports `describeToolHomeChange`, and what text does it return? |
| 5 | 2 (call relationships) | Which module calls `teardownAllPlugins`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `nextToolHomes`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `DefaultScorers.isName` accept a name that is not in `NAMES`? |
| 8 | 4 (where data is stored) | Where is `DELIVERED_OWNER` defined, and what value does it hold? |
| 9 | 5 (error or failure) | What does `reconcilePlugins` do when a plugin's install command fails? |
| 10 | 5 (error or failure) | What does `recordToolHomes` return when no tool home changed? |
| 11 | 6 (knowledge boundary) | How many plugins can `reconcilePlugins` reconcile per second for a team with one million plugins? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `uninstall` removes every file that `roles-cmd.ts` wrote on a Windows machine? |
