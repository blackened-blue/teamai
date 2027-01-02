Split the work into tasks for code-worker. In this step you only plan: start no workers and write no files.

Goal: {{ steps.agree.outputs.goal }}
Out of scope: {{ steps.agree.outputs.out_of_scope }}
Constraints: {{ steps.agree.outputs.constraints }}
Agreed approach: {{ steps.agree.outputs.approach }}
Success criteria: {{ steps.agree.outputs.criteria }}

- Use the fewest tasks that can each be checked alone. Work on one set of files can be a single task.
- The ids are T1, T2, …, and after lists the ids of the tasks that must finish first. Order tasks that change the same file with after.
- files lists the files you expect to be changed or created.
- A task's goal must make sense without the other tasks or the conversation.
- acceptance belongs to that task alone. Do not copy criteria that measure the combined work: the deliver step checks those.
- Each acceptance item has a check like the ones in the criteria. It must be able to pass with only this task and the tasks in its after.
- Every success criterion needs a task that achieves it.
- Write goals and acceptance in the language of the goal.
