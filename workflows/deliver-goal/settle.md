The work meets the criteria, but some check commands are wrong. Let the user decide. Talk to the user in the language they use.

Goal: {{ steps.agree.outputs.goal }}
Confirmed success criteria: {{ steps.agree.outputs.criteria }}
Review results: {{ steps.deliver.outputs.criteria }}
Wrong checks: {{ steps.deliver.outputs.problems }}

The work is on the branch `teamai/{{ run.id }}/deliver/p1`.

Show the user which check is wrong, how it is wrong, and the evidence that the real result meets the criterion. Then ask whether they accept the work. Return accept only when the user says yes.
