# teamai validation questions, run 158

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In the webhook code, which module builds the Feishu and WeCom message bodies, which module computes the HMAC signature and runs the retry loop, and does the body-formatting module ever receive an endpoint's `secret` value? Name the functions that answer each part. |
| 2 | 1 (component responsibility) | In the shared PATH check, which function decides the executable file names tried on Windows, and which function decides whether one candidate counts as present? On a non-Windows platform, where is the execute permission checked? |
| 3 | 1 (component responsibility) | When a folder under the directory passed to `entriesUnder` is a symbolic link, does the helper list it as a folder, enter it, or skip it? Which property of each returned entry does the helper rely on to decide whether to descend? |
| 4 | 2 (call relationships) | On the hook path, `sendWebhookEvent` in `hook-handlers.ts` calls `loadWebhookConfig` and then `sendWebhook`. Does `sendWebhook` call `autoDetectInit` on that path? If `loadWebhookConfig` throws, where is the exception caught, and does it reach the command's exit code? |
| 5 | 2 (call relationships) | `teamai webhook test` calls `testWebhook`. Does `testWebhook` send through `sendWebhook`? Does an endpoint's `events` list decide whether it receives the test event? Name the function that performs each HTTP send in this path. |
| 6 | 3 (allowed or refused) | If `teamai webhook test --url <url>` is run with a URL that is not among the configured endpoints, is a request sent to that URL, and does the command set a failing exit code? |
| 7 | 3 (allowed or refused) | Does `findOnPath` search PATH for a bin argument that contains a path separator, such as `../tool` or `bin/tool`? What does it return for such an argument, and which check decides this? |
| 8 | 4 (where data is stored) | Where is the per-session upvote ledger persisted, under which field name, and what clock decides when an entry is dropped? |
| 9 | 4 (where data is stored) | After `syncVotesToTeam` succeeds for a user, which file in the team repo holds that user's synced votes, and what happens to the local deltas that were just synced? |
| 10 | 5 (error or failure) | A webhook endpoint returns HTTP 429 on the first request and HTTP 200 on the second, with retries at the configured default. How many HTTP requests does `sendToEndpoint` send, how long does it wait between them, and what does it return? |
| 11 | 5 (error or failure) | If `incrementUpvoted` cannot acquire the votes lock, what does it return, is the doc recorded as credited in the session ledger, and what makes the credit happen later? |
| 12 | 6 (knowledge boundary) | Feishu's bot API returns its own error codes in the response body when a group bot rejects a message because of a keyword security setting. Which error code does Feishu return for that case, and does teamai's webhook code read the response body to detect it? |
