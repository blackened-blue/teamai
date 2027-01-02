## Question 2: the success criteria

The user has confirmed the goal. Now have them confirm the success criteria. Talk to the user in the language they use.

Confirmed goal: {{ steps.define.outputs.goal }}
Out of scope: {{ steps.define.outputs.out_of_scope }}
Constraints: {{ steps.define.outputs.constraints }}
Draft success criteria: {{ steps.define.outputs.criteria }}

From technical-advisor:
Verdict: {{ steps.advise.outputs.verdict }}
Findings: {{ steps.advise.outputs.findings }}
Recommended approach: {{ steps.advise.outputs.approach }}
Risks: {{ steps.advise.outputs.risks }}

1. Adjust the criteria for every finding that is justified. Keep the goal as the user confirmed it. If a finding means that the goal, the scope, or a constraint should change, show the old and the new version and ask about that explicitly.
2. Show the user every criterion with the check command that will run on this machine, the approach, the risks, and any finding you did not accept, with the reason.
3. Ask with the question tool whether to start with these criteria, change them, or stop. If the user wants a change, adjust them, show them, and ask again. Wait for the answer before you go on.
4. If you are session-coordinator, write `context-notes/<work>/CONTEXT.md` before you report this step, with the run `{{ run.id }}`, the goal, the criteria, and the user's decisions. Update it with the outcome when the run ends.

Confirming the goal earlier did not confirm the criteria. Return the decision go only when the user has confirmed the criteria you return. If the user stops, return stop.
