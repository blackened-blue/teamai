# Deep branches round 37 log

- Output: /Users/blackened-blue/Desktop/codespaces/knowledge/81_Deep_Branches_Round37.md
- Code commit: 56fabd9e8e7493efc140133ed095131e6ef26f8f (read and grep only; no repo writes, no hooks, no git write commands)
- Items: 3 (hook fallback, refusal texts, review-store citation); item 2 has sub-items 2a to 2h
- Citations: 70 (66 `src/*.ts:line` and 4 knowledge-base `*.md:line`)
- [not verified]: 6
  - Item 1: `channelsOf(tool).hooks.shell` tool list (not traced); host reaction to non-zero exit (outside repo); `runLoginDeferredHook` in `src/hook-fast-path.ts` (not read)
  - Item 2: push caller after the placement refusal at `src/push.ts:2307` (not traced); review batch loop at `src/review-cmd.ts:212-217` (grep only)
  - Item 3: `src/review-store.ts:218-221` cited by doc 20 (not read as a block)
- Premise correction: `src/review-store.ts` has no refusal text. Line 51 is the `PENDING_REVIEW_PATH` constant, not a function. The path function is `getPendingReviewPath` at lines 68-70. The "second sentence and suggested fixes" text is a warning at `src/push.ts:419-422` that does not refuse.
