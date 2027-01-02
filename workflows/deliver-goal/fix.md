Fix the problems that the review found, in this folder.

Goal: {{ steps.agree.outputs.goal }}
Out of scope: {{ steps.agree.outputs.out_of_scope }}
Constraints: {{ steps.agree.outputs.constraints }}
Success criteria: {{ steps.agree.outputs.criteria }}
Review results: {{ steps.verify.outputs.criteria }}
Problems: {{ steps.verify.outputs.problems }}

Always give file tools an absolute path inside the folder you were given. Find the cause before you change anything, fix it there, and keep the tests and criteria as strict as they are. TeamAI commits when you report, so create no worktree, stay on this branch, and do not commit. Put anything you cannot fix in unresolved.
