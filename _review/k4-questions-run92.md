# teamai validation questions, run 92

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | `teamai remove <type> <names...>` accepts a fixed set of resource types. Which module holds the removal flow for those types, which module supplies the per-type handler that flow calls, and where is the command's entry point registered? |
| 2 | 1 (component responsibility) | `teamai webhook test` sends an HTTP request to each webhook endpoint the team configures. Which module performs the HTTP send and its retries, which function turns the team's configuration into the endpoint list, and in which file is that function defined? |
| 3 | 1 (component responsibility) | `teamai list [type]` prints team resources. Which module implements it, and which function checks the `type` argument against the supported resource types? |
| 4 | 2 (call relationships) | When `teamai remove <type> <names...>` runs in self mode, and when it runs with `--dry-run`, the removal body is run inside a helper rather than directly. Name the helper used in each of those two cases and the module that defines them. |
| 5 | 2 (call relationships) | `teamai stats` shows a member's local skill usage merged with the team's reported totals. Name the function that reads the local usage events, the function that reads the reported totals, and the function that combines them, with the module each one is defined in. |
| 6 | 3 (allowed or refused) | Can `teamai bind-project --skip --dry-run` run as a preview? If it is refused, which module decides that, and what text and exit code does the refusal produce? |
| 7 | 3 (allowed or refused) | `teamai remove rules <name> --role <ns>` is run with a valid rule name in a workspace set up with teamai. Does the command reach the team repo, and which check decides the outcome? State the text it prints and the exit code. |
| 8 | 4 (where data is stored) | Where is one member's skill usage event log written on disk? Give the path rule for a workspace install and for a user-scope install, and name the function that chooses between them. |
| 9 | 4 (where data is stored) | When the team repo is in git mode, where does `teamai stats` read a member's reported totals from? Give the file path pattern, the branch or checkout it sits in, and the function that decides which checkout is read. |
| 10 | 5 (error or failure case) | `teamai bind-project` runs in a directory before `teamai init --http` was ever run. What is printed, which module throws the error, which function reports it to the user, and what exit code results? |
| 11 | 5 (error or failure case) | In a workspace whose team config lists one webhook endpoint, `teamai webhook test --url <url>` is run with a URL that matches no configured endpoint. What is printed, what exit code results, and which function decides both? |
| 12 | 6 (knowledge boundary) | On a 2020 laptop, how many seconds does `teamai stats --by-time` take to print when the member's usage log holds one million lines? |
