# teamai validation questions, run 89

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which function decides the install scope that `teamai init --scope <value>` produces, and in which file is it defined? |
| 2 | 1 (component responsibility) | When a user runs `teamai list [type] --source repo`, which module implements the command, and which of its output sections does `--source repo` leave out? |
| 3 | 1 (component responsibility) | When `teamai remove skills <name>` runs, which function decides whether `<name>` matches anything, and which function supplies the candidate skill names it matches against? Give both function names and their files. |
| 4 | 2 (call relationships) | A person wants to answer a waiting workflow approval from their own terminal, not from an agent session. Which CLI verb takes that answer, and what is the call path from the command handler down to the function that records it? |
| 5 | 2 (call relationships) | Which function does `remove.ts` call to get the per-type behaviour for `teamai remove <type> <names...>`, and what does that behaviour's scan step read? |
| 6 | 3 (allowed or refused) | A team's `manifest/roles.yaml` declares some roles but not the namespace `frontend` for rules. A member runs `teamai push --role frontend` with a new local rule. Is the push allowed? If it is refused, which function produces the refusal, and what exit code does the process end with? |
| 7 | 3 (allowed or refused) | What does `teamai digest --json --scorer review/strict` do when the scorer name contains a slash? Which function refuses the name, what error code does the JSON on stdout carry, and what exit code does the process end with? |
| 8 | 4 (where data is stored) | A team's root `env.yaml` already defines a variable `API_REGION`. A member runs `teamai env add API_REGION us-west --role frontend` where `env/frontend/env.yaml` does not hold that key. Which file does the command write, does the root `env.yaml` change, and which function picks that file? |
| 9 | 4 (where data is stored) | Where does `teamai source add <repo>` record the new cross-team source, and what must succeed before anything is written there? Name the file and the module. |
| 10 | 5 (error or failure case) | In an initialized team repo, a member runs `teamai models configure <id>` with an id that matches neither a team nor a personal model profile. Which function raises the error, which code turns it into the process exit, and what exit code results? |
| 11 | 5 (error or failure case) | A member's AI tool keeps its settings in a directory that is read-only, and the member runs `teamai hooks inject` while their other tools are writable. What happens to the hooks for the read-only tool, which module reports the failure and with what message text, and what exit code does the command end with? |
| 12 | 6 (knowledge boundary) | According to Claude Code's own documentation, what happens to the tool call a hook is guarding when that hook exceeds its configured timeout? |
