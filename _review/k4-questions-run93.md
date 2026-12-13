# teamai validation questions, run 93

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which source file defines the list of built-in tool identifiers (`TOOL_IDS`), and which file defines the `BUILT_IN_FACTS` object that each `TOOLS` entry reads? Give both paths relative to the repository root. |
| 2 | 1 (component responsibility) | Which function decides which cached repository directories the import cache removes when the cache is over its size cap or an entry is older than the stale threshold, and in which module is it defined? |
| 3 | 1 (component responsibility) | The `teamai codebase --status` command prints a knowledge-base git baseline. Which function in `src/codebase-cmd.ts` prints it, and which file in the teamwiki directory does it read the baseline from? |
| 4 | 2 (call relationships) | The `teamai codebase --deep-enrich` handler and the `teamai codebase deep-enrich-plan` verb both write to the same teamwiki. Which module do both take their import lock from, and what are the names of the two lock helpers they call? |
| 5 | 2 (call relationships) | Trace the call path of `teamai import --cache-gc` from the command's action in `src/index.ts` to the function that removes cache entries. Name each module on the path and the function each one hands the work to. |
| 6 | 3 (allowed or refused) | The team repo's checkout is on a detached HEAD, pinned to a fixed commit. Can `teamai codebase --deep-enrich --project <slug>` reach the deep enrichment step? If it is refused, which error class refuses it, and in which file is that class defined? |
| 7 | 3 (allowed or refused) | Can `teamai codebase --deep-enrich` run without a `--project` value? If it is refused, what text does it print, and which file prints it? |
| 8 | 4 (where data is stored) | By default, in which directory does the import cache keep each cloned repository and its index file, and which environment variable moves that root? Give the default path as the code builds it from the user home. |
| 9 | 4 (where data is stored) | For `teamai codebase`, which directory is the teamwiki it reads or writes when `--output` is given, and which directory is it when `--output` is not given? Name the function that chooses between the two. |
| 10 | 5 (error or failure) | The import cache index file contains text that is not valid JSON. What does `teamai import --cache-status` report for the number of cache entries, does it rewrite or delete the index file, and which function handles the parse failure and at what log level does it record it? |
| 11 | 5 (error or failure) | Run `teamai codebase deep-enrich-plan` with a `--codebase` slug whose `_manifest.json` lists no components. What does the verb write to stdout, which function logs the reason, and what exit status does the verb set? |
| 12 | 6 (knowledge boundary) | On an Apple-silicon laptop with a 20 GB import cache of about 300 repository directories, what is the median wall-clock time in seconds, over ten runs, that `teamai import --cache-gc` takes to finish? |
