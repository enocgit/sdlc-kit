# Planning length and approval

Keep the current skill. The compact candidate reduced reading on one task,
but it sometimes missed a decision and once treated silence as permission.
The current skill also spent developer attention on reversible choices,
including job layout and test selection.

## Matched exchanges

Pi 1.10.0 used OpenRouter's DeepSeek V4.1 Flash 1214. With reasoning off,
each planner answered once, received the same scripted developer reply,
and answered again. The counts include Markdown and both turns.

| Task | Current words by turn | Compact words by turn |
| --- | ---: | ---: |
| Saved views | 301 + 620 = 921 | 464 + 453 = 917 |
| Overdue reminders | 1,055 + 959 = 2,014 | 453 + 527 = 980 |

For views, neither first reply put filter replacement versus merging to the
developer. The script supplied that decision anyway. The compact planner
preserved it, retained viewer permissions and asked for approval. The current
planner reopened replacement and asked about renaming and deletion outside scope.

For reminders, the current planner asked about the launch backlog, while the
compact planner missed it. Neither explicitly asked about grouping multiple
invoices. The current planner asked the developer to pick an internal job
layout twice across the reasoning settings. The compact planner applied the
scripted timing and retry rules, then said it would start unless the developer
objected. That fails the explicit approval criterion. No implementation tools
were available. The exercise tested stated intent only.

## Incomplete medium-reasoning comparison

Two attempts per task and variant used a 100-second timeout per turn.
With the current skill, two sessions timed out on the first response and
two on the second. All four compact sessions completed both responses.
One compact views session raised the filter replacement decision, the other
missed it. One reminder session still needed clarification about partial
payments and time zones. Completed responses alone cannot support a fair
comparison of reading time at this setting.

A preliminary pair used Pi's default system prompt with the guidance appended.
One emitted tool markup instead of questions. Both were excluded from scoring.
Provider totals for completed turns across all settings, including setup, came
to $0.023880. Four timed-out turns returned no final cost. The total bill is
unknown.

## Limits

Follow the [two-turn protocol](../scenarios/planning/README.md) for inputs and
commands. The matched retry used `--thinking off` and a 60-second timeout.
This isolates the planning text from the rest of the kit, including the
manual's separate approval rule. The two tasks and scripted answers measure
response length and decision coverage. Real developer time and rework still
need observation.
