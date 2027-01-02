Review the combined work against the success criteria. In this step you only check: change no files, start no workers, and do not write CONTEXT.md.

Goal: {{ steps.agree.outputs.goal }}
Out of scope: {{ steps.agree.outputs.out_of_scope }}
Constraints: {{ steps.agree.outputs.constraints }}
Success criteria: {{ steps.agree.outputs.criteria }}
Real results of the check commands: {{ steps.check.outputs.results }}

1. A criterion that failed is unmet. The exception: when you prove, by running it yourself, that the result matches the text and the check command is wrong, mark it unverified with evidence of both.
2. For a criterion that passed, read the diff and the tests. Confirm that it passed because the work was done, not because a test was deleted, weakened, or written for special cases only.
3. For a manual criterion, find evidence in the source or run it yourself. If you find none, it is unverified.
4. Look for changes that are out of scope or break a constraint.

evidence is a command with its result, or path:line. criteria must list every criterion. The verdict is met only when every criterion is met and point 4 found nothing. It is bad_check when the only thing left is a check you proved wrong, and problems then says which check is wrong and how. In every other case it is not_met, and problems must say what the worker has to fix, clearly enough to start at once. Write in the language of the goal.
