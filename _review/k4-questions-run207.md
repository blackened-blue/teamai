# teamai validation questions, run 207

Written from the source file and export names in the repository, before any knowledge-base text was read.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `cursorUserRulesText`, and what does it join? |
| 2 | 1 (component responsibility) | Which module exports `cursorUserRulesContext`, and what does it return when Cursor is excluded for the member? |
| 3 | 1 (component responsibility) | Which module exports `resolveMonitorPid`, and what pid does it return? |
| 4 | 1 (component responsibility) | Which module exports `injectPiHooks`, and what does it do when the existing Pi extension file has no teamai marker? |
| 5 | 2 (call relationships) | Which module exports `isProcessAlive`, and which modules call it? |
| 6 | 2 (call relationships) | Which module exports `injectPiHooks`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can a key saved in `~/.teamai/apikey` override a key set in `TEAMAI_API_TOKEN`? |
| 8 | 4 (where data is stored) | Where does `getApiKeyPath` point? |
| 9 | 4 (where data is stored) | Where does `injectPiHooks` write the Pi extension? |
| 10 | 5 (error or failure) | What does `buildPiExtensionSource` do when the teamai CLI entry cannot be resolved? |
| 11 | 6 (knowledge boundary) | How quickly does `teamai dashboard` respond with 1,000 monitored sessions? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Pi loads the extension that `injectPiHooks` writes? |
