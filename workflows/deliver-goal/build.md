Finish this task.

taskId: {{ item.id }}
goal: {{ item.goal }}
Files expected to change: {{ item.files }}
acceptance: {{ item.acceptance }}

Overall goal (for context, not extra work): {{ steps.agree.outputs.goal }}
Out of scope: {{ steps.agree.outputs.out_of_scope }}
Constraints: {{ steps.agree.outputs.constraints }}

Always give file tools an absolute path inside the folder you were given. A relative path could overwrite work in the user's checkout.

TeamAI has already prepared the worktree and branch, and it commits when you report. So work in the folder you were given, create no worktree, stay on its branch, and do not commit. baseCommit is the HEAD of this folder.

evidence has one entry for each acceptance item. If any item is unmet, report this step as failed with the reason instead of reporting success. If the behavior matches the text but the check command itself is wrong, mark the item unverified with evidence of what is wrong with the check, add it to unresolved, and report success. Do not bend the code or the tests to fit a wrong check.
