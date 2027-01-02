Check this draft of a goal and its success criteria before the user confirms the criteria. The user has already confirmed the goal.

Original request: {{ inputs.request }}
Goal: {{ steps.define.outputs.goal }}
Out of scope: {{ steps.define.outputs.out_of_scope }}
Constraints: {{ steps.define.outputs.constraints }}
Success criteria: {{ steps.define.outputs.criteria }}

Read the relevant source, then look for:
- criteria that could pass while the goal is not reached, cannot be judged, contradict each other, or are missing
- checks that already pass before the work starts (except the one that guards existing behavior), change files in the repo, or cannot run. Try them when it is safe
- checks that correct work might fail, for example because they depend on subtest names, line counts, or output format
- the simplest approach that reaches this goal, and its risks

Keep it short: the full report format is not needed. Change no files. The verdict is revise when a finding should be fixed before the work starts. approach is the approach you recommend in a few sentences, with the important path:line references. Write in the language of the goal.
