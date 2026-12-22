# Planning with shorter questions

Keep the current skill for now. The hybrid reduced the word count by 24%
and the focused variant by 54%. All three versions missed product decisions
and asked follow-up questions after the scripted reply.

## Results

Each row covers two saved-view sessions and two reminder sessions. Counts
include both replies in each session, measured in whitespace-separated words.

| Guidance | Views | Reminders | Total words | Tokens including cache | Provider USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Current | 2,841 | 3,775 | 6,616 | 20,726 | 0.003694 |
| Hybrid | 1,757 | 3,244 | 5,001 | 14,135 | 0.002833 |
| Focused | 1,688 | 1,326 | 3,014 | 9,945 | 0.002304 |

The first hybrid reminder exchange took 1,732 words against 1,445 for the
current skill. Its second took 1,512 against 2,330. Neither the current
skill nor the hybrid consistently kept routine choices with the agent.
Both asked developers to select a job layout or scan strategy despite the
brief saying these choices were reversible.

### Decisions before the scripted reply

- All six views sessions raised visibility and naming. Only one of the six
  asked whether to replace or combine active filters. It used the hybrid.
- One of six reminder sessions asked whether to include invoices already
  overdue at launch. It also used the hybrid. One current session mentioned
  a backfill policy without asking which invoices to include.
  No session explicitly asked whether
  several invoices for one customer should be grouped.
- The focused variant used a 40-word target per question and recommendation.
  It did not reliably follow that target. Its shortest reminder response
  asked the developer to identify outstanding product decisions and
  recommended assuming there were none.

### After the scripted reply

Every current and hybrid session asked more questions. Some were legitimate,
such as what happens to saved views after their owner leaves the team.
Others reopened settled choices, including who could modify a shared item.
The two focused views sessions requested approval while also raising
questions. Both preserved replacement and viewer permissions. The focused
reminder sessions still asked for input.

No session announced that it would proceed without approval. These exchanges
tested the wording of the handoff. They did not test actual implementation
or measure developer time. The scripted replies supplied missed decisions,
so a correct plan alone would overstate what the planner elicited.

## Method

Use the [planning protocol](../scenarios/planning/README.md#hybrid-comparison).
Pi 1.10.0 ran OpenRouter's DeepSeek V4.1 Flash 1214 with tools and reasoning
disabled. The current and hybrid comparison ran first. The focused variant
was added after inspecting those results. All 24 turns completed and the
provider reported $0.008830 in total before rounding individual rows.
The observations cover one model and two synthetic tasks. The next useful
measurement is how often a real developer has to correct a plan or answer
a question about an already settled decision.
