# teamai validation questions, run 333

Method: the candidate files were chosen with `random.Random(333).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. The sample matches the file list in the writer prompt. The questions were written by a fresh `claude -p` process with read access to `src/` (Read, Grep and Glob) and no knowledge-base access. The answer key was not given to the answering agent.

Chosen files: `src/clone.ts`, `src/doctor-sandboxes.ts`, `src/git-exclude-notices.ts`, `src/import-iwiki.ts`, `src/import-local.ts`, `src/known-agents.ts`, `src/projects-cmd.ts`, `src/push.ts`. Seven of the eight produced questions; `src/push.ts` produced none.

## Questions

1. Which module exports `shallowClone`, and what does it do?
2. Which module exports `buildSandboxProfileChecks`, and what does it do?
3. Which module exports `noticeGitExclude`, and what does it do?
4. Which module exports `projectsSet`, and what does it do?
5. Which module calls `remoteHeadSha`, other than its own file?
6. Which module calls `sayGitExcludeNotices`, other than its own file?
7. Which inputs does `parseIWikiInput` refuse or allow, and what does it return for an allowed input?
8. Where is `KNOWN_AGENTS` defined, and what does it hold?
9. What does `readGitExcludeNotices` return when the git-exclude-notices.json file holds content that is not valid JSON?
10. What does `classifyReply` return when the AI tool's reply is not the JSON asked for?
11. How long does a `shallowFetch` of a cached clone take over a real network, and does it finish within its default timeout?
12. How much memory does the `fetch` function in import-iwiki.ts hold while downloading a 200-page iWiki space?

## Answer key (writer's key; not given to the answering agent)

=== ANSWER KEY ===
Q1: clone.ts exports `shallowClone`, which clones a remote repo shallowly (depth 1 and single-branch by default) into `localPath` after removing any existing directory. It picks the auth per provider (SSH, a token passed through `http.extraHeader`, or anonymous HTTPS), and on failure it removes the directory and throws. On success it returns `{ sha, branch, cloneMethod }`. | Sources: clone.ts:271, 277, 283-284, 286, 290-302, 304-319, 322-333
Q2: doctor-sandboxes.ts exports `buildSandboxProfileChecks`, which builds doctor checks for each sandbox profile of the drivers in use. A profile that cannot be located becomes a failing check carrying its failure message. A located profile gets a check that asks whether it can start here, and its name includes the location and the first 12 characters of the revision. It runs only for `doctor`, as its comment says. | Sources: doctor-sandboxes.ts:7-13, 16-19, 20, 23-37
Q3: git-exclude-notices.ts exports `noticeGitExclude`, which handles one git exclude message for a block. In an interactive run (not silent and not a git hook) it calls `warnOnce` with the message and returns. In a background run it logs the message and appends it to the record's notices, unless an identical message is already there. | Sources: git-exclude-notices.ts:61-63, 134-145
Q4: projects-cmd.ts exports `projectsSet`, which sets the active projects for the current scope. It refuses with exit code 1 if the team repo has no manifest or an id is not in the manifest. Otherwise it overwrites the scope's `projects` with the requested ids, saves them, and prints the next step to run `teamai pull`. With `--dry-run` it only logs what would be set. | Sources: projects-cmd.ts:116-165 (notably 123-130, 132-142, 144-145, 147-152, 156, 158-164)
Q5: The only caller outside clone.ts is import-repo.ts, which imports `remoteHeadSha` at line 6 and calls it at lines 280 and 286. The definition is at clone.ts:408, and clone.ts:162 only mentions it in a doc comment. | Sources: clone.ts:408, import-repo.ts:6, import-repo.ts:280, import-repo.ts:286
Q6: The production caller is pull.ts, which imports `sayGitExcludeNotices` at line 106 and calls it at lines 4316 and 4325. The definition is at git-exclude-notices.ts:164. I did not read test files, so any test callers are not covered here. | Sources: pull.ts:106, pull.ts:4316, pull.ts:4325, git-exclude-notices.ts:164
Q7: Input that is only digits after trimming returns `{ type: 'space', id }`. Input containing `/p/<id>` or `/pages/<id>` returns `{ type: 'page', id }`, where the id stops at the next `/`, `?` or `#`. Any other input throws an Error saying the iWiki input format is unrecognized. | Sources: import-iwiki.ts:34-51 (notably 35-38, 41-45, 47-50)
Q8: `KNOWN_AGENTS` is an exported array of `KnownAgent` objects, each with an `id`, `displayName`, `category` and a `skillsPath` relative to HOME. It lists the coding agents first, then the lobster family, then the DeepSeek Harness entry, then the central `agents` entry, and the file says the order is intentional. | Sources: known-agents.ts:71-80, 82-87, 89-122, 125-129, 135, 138
Q9: It returns `{ lastFailure: null, notices: [] }` and does not throw. `parseFile` catches the `JSON.parse` error and returns an empty object, so `parse` finds neither a failure nor any notices. | Sources: git-exclude-notices.ts:65-76, 78-81, 91-94, 98-103
Q10: It returns a classified object with `type: 'learning'`, `title` set to the basename of the shown path, an empty summary, no tags, and `personal: true`. It also logs a warning instead of throwing, because the parse sits in a try block whose catch supplies this default. | Sources: import-local.ts:211-215, 225-228
Q11: The code does not settle how long `shallowFetch` takes over a real network, or whether it finishes within the timeout. It sets a default `timeoutMs` of 180_000, applies it to each git call (`rev-parse`, `fetch --depth=50 origin`, and `reset --hard`), and `runCommand` kills the child and rejects when that time expires. Network speed and remote response time are not in the source. | Sources: clone.ts:376-380, 384, 390-395, 114-117
Q12: The code does not settle how much memory `fetch` holds, because the size of each downloaded document comes from the iWiki server and is not shown here. The code caps the page tree at 200 pages, downloads in batches of 5, and keeps every successful document in one `documents` array until it writes them out. The array grows with the downloads, but no document size appears in the source. | Sources: import-iwiki.ts:54, 61-79, 97, 116, 147-160
