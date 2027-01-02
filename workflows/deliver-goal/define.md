Have the user confirm the goal first, then draft success criteria, from this request:

{{ inputs.request }}

Talk to the user in the language they use, and write the goal and the criteria in it.

## Question 1: the goal

1. Read the relevant code, documents, and repo rules before you ask.
2. Look at git status. If the work needs code that is not committed yet, tell the user now: workers start from the commit the run started at, so the user has to commit and start the workflow again.
3. Write the goal in one or two sentences. Say what the user will see, not how it is done. Add out_of_scope and constraints only where the user said so or the repo requires it.
4. Show all three parts, then ask with the question tool whether the goal is right, needs a change, or the work should stop. Include in the same question anything you could not find out yourself that would change the goal. If the user wants a change, adjust it and ask again.

This question is about the goal only. Tell the user that you will ask about the success criteria separately, after technical-advisor has checked them. Wait for the answer before you go on. The original request and the agreement to start the run do not confirm the goal. Return the decision go only when the user has confirmed the goal you return. If the user stops, return stop with criteria as [].

## Draft the success criteria

Once the user has confirmed the goal, draft 2 to 7 criteria without asking. Their ids are SC1, SC2, … For each one:

- text is an observable result that can be judged as passed or not. Cover the important failure cases too.
- check is a shell command run from the repo root. It exits 0 on success and must fail while the work is not done. It must not change files in the repo, need interaction, or use a secret. Let the exit code of a test or tool decide: do not count lines or match the format of a tool's output, because correct work might then fail. When no command can check it, use "", and the reviewer will judge it from evidence.
- One criterion runs the repo's existing checks, to catch anything that breaks.
