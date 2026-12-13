# teamai validation questions, run 161

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/install-prefix.ts`, `prefixFromEntryPath(entry, true)` is called with an entry path `<root>/node_modules/teamai-cli/...` where `<root>` does not end in a `lib` directory. What does it return, and which check decides between returning an object and `null`? |
| 2 | 1 (component responsibility) | In `src/installations.ts`, what `method` and `autoUpdateSupported` value does `describeInstallation` return for an entry path inside a Volta package image, and which check sets the method first? |
| 3 | 1 (component responsibility) | In `packages/runtime-t3/src/within.ts`, what does `within(promise, ms)` return when the promise settles after `ms` has elapsed, and what happens to the promise's value when it settles later? |
| 4 | 2 (call relationships) | In `src/installations.ts`, when `registerRunningInstallation` finds a row with the same `id` and `version` as the running copy, whose `lastSeenAt` is 30 minutes old, which of these does it call: `describeInstallation`, `readInstallations`, `writeInstallations`? |
| 5 | 2 (call relationships) | In `src/index.ts`, where is `registerRunningInstallation()` called relative to `program.parseAsync()`, and which function's result must be true for that call to happen? |
| 6 | 3 (allowed or refused) | With `voltaHome` passed as an empty string, does `isVoltaPackageImage('/opt/volta/tools/image/packages/teamai-cli/bin/teamai.js', '')` in `src/install-prefix.ts` return true, and which part of the function makes that decision? |
| 7 | 3 (allowed or refused) | In `src/installations.ts`, for which of these argument vectors does `registersRunningInstallation` return true: `['pull']`, `['uninstall']`, `['--help']`, `['--dry-run', 'pull']`, `['status', '--version']`? |
| 8 | 4 (where data is stored) | In `src/installations.ts`, where is the local installation inventory kept (give the path relative to the TeamAI home directory), and what two top-level keys does the JSON file it writes contain? |
| 9 | 4 (where data is stored) | In `src/hermes-config.ts`, `getHermesConfigPath` and `getHermesAllowlistPath` both default their `home` argument to `toolHome('hermes')`. Which two file names do they append to that home directory? |
| 10 | 5 (error or failure) | In `src/installations.ts`, `setInstallationUpdate(id, 'failed', message)` is called with an `id` that has no row in the inventory file. Does it throw, add a row, or leave the file unchanged, and which lines decide this? |
| 11 | 5 (error or failure) | The inventory file holds valid JSON with a `version` key and an `installations` array of two rows, and one row lacks the `entry` field. What does `readInstallations` in `src/installations.ts` return, and why? |
| 12 | 6 (knowledge boundary) | In the Volta project's own source code (not in this repository), which crate and function lay out the `tools/image/packages/<name>` directory that teamai's `VOLTA_PACKAGE_IMAGE` pattern matches? |
