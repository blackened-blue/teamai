# teamai validation questions, run 311

Method: the candidate files were chosen with `random.Random(311).sample` over the 216 non-test files in `src/*.ts`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/webhook.ts`, `src/env-resolution.ts`, `src/env-listing.ts`, `src/skill-use.ts`, `src/cli-int.ts`, `src/manifest-schema.ts`, `src/mr-hint.ts`, `src/cursor-user-rules.ts`.

Run 310 scored 58.3%. Runs 310 and 311 are not a pair, because run 310 is below 80%.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `sendWebhook`, and what does it send? |
| 2 | 1 (component responsibility) | Which module exports `envListing`, and what does it list? |
| 3 | 1 (component responsibility) | Which module exports `parseIntOption`, and what does it return for a value below `min`? |
| 4 | 1 (component responsibility) | Which module exports `cursorUserRulesDir`, and what path does it resolve? |
| 5 | 2 (call relationships) | Which module calls `isSafeNamespaceSegment`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `buildHintMessage`, other than its own file? |
| 7 | 3 (allowed or refused) | Does `NamespaceSegmentSchema` accept the segment `CON`? |
| 8 | 4 (where data is stored) | Where is `HAND_DECLARED_RESOURCE_TYPES` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `loadWebhookConfig` return when no webhook config exists? |
| 10 | 5 (error or failure) | What does `deliveredTeamSkills` return when no team skill was delivered? |
| 11 | 6 (knowledge boundary) | How many webhooks can `sendWebhook` send per second for a team with one million webhooks? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that `cursorUserRulesText` returns the same text on Windows and macOS for the same config? |
