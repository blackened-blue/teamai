# teamai knowledge base validation questions, run 58

| No. | Type | Question |
|---|---|---|
| 1 | Type 1 (component responsibility) | Which module turns a workflow step's `hitl` declaration into a single HITL request, and which module supplies the YAML-key diagnostics it reports against? |
| 2 | Type 1 (component responsibility) | What does `src/default-scorers.ts` own for the default scorers `teamai-routing`, `teamai-adoption` and `teamai-correctness`, and what is left to a team's replacement file? |
| 3 | Type 1 (component responsibility) | What does `src/codebase-wiki-lint.ts` own, and which `teamai codebase` option reaches it? |
| 4 | Type 2 (call relationships) | How does `teamai members list` reach the code that prints the member listing? |
| 5 | Type 2 (call relationships) | Which function starts a feature command's default workflow through the shortcut path, and in which module is it defined? |
| 6 | Type 2 (call relationships) | How does the code-graph view in `src/viz.ts` stay consistent with the resource graph that `teamai codebase --lint` reports? |
| 7 | Type 3 (allowed or refused in a state) | What does teamai do with an existing `post-merge` hook in `.git/hooks` that is a symlink, and what does it do when `core.hooksPath` is set? |
| 8 | Type 3 (allowed or refused in a state) | What happens to cursor user-rules context when its text is longer than Cursor's hook context limit? |
| 9 | Type 4 (where data is stored) | Where does pull keep the last pulled revision that its unchanged-revision fast path reads? |
| 10 | Type 4 (where data is stored) | Where does teamai's git hook store its `post-checkout`, `post-merge` and `post-rewrite` entries, and does it write script files into `.git/hooks`? |
| 11 | Type 5 (error or failure case) | When recall cannot retrieve the code graph, what does it log, and what remedy does that message name? |
| 12 | Type 6 (knowledge boundary) | How does the `web-tree-sitter` WASM runtime allocate and free memory internally? |
