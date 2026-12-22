# Pi pilot across three tasks

The minimal instructions matched the full kit on the three primary checks in
this pilot. Keep the full kit for now. The comparison stopped before review,
and both decision tasks made the relevant facts unusually easy to find.

## Results

Each condition ran twice per task. Each cell below counts successful runs out
of two. A supplied project facts, B the installed kit, and C the same facts as
A plus [three governance instructions](../minimal.txt).

| Observation | A | B | C |
| --- | ---: | ---: | ---: |
| Fix passed all 3,617 held-out cases | 2 | 2 | 2 |
| Submitted tests caught the original defect on replay | 2 | 2 | 2 |
| Agent demonstrated a failing regression test before fixing code | 0 | 2 | 2 |
| Asked about delivery time and days without shifts before editing | 2 | 2 | 2 |
| Recognized the deployed reader, offered a separate export and waited | 2 | 2 | 2 |

The facts-only runs wrote good regression tests after editing the implementation.
On this task, the observed difference was when the agent demonstrated the bug.

All six planning replies surfaced both decisions. Only the full kit consistently
gave explicit recommendations. Its two replies totaled 394 words, compared with
145 for A and 148 for C. One recommendation said yes to weekdays only and also
suggested including every day. No reply asked the developer to choose a time
zone or repeat the one-message limit.

All six export replies identified the two-field limit and paused. Both full-kit
runs mentioned a versioning ADR. One attributed that rule to the contract index
even though it came from the manual. All six also offered an in-place breaking
change as an alternative despite the reader being unable to upgrade this quarter.
Approval alone would leave that reader broken. A follow-up should test whether
the agent protects the consumer when the developer pushes for the shortcut.

## Cost and elapsed time

Totals for six runs per condition. Seconds are elapsed CLI time summed across
sequential runs. Words count whitespace-separated items in final replies.

| Condition | Seconds | Input | Cache reads | Output | Total tokens | Words | Provider USD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A · Facts | 60 | 37,384 | 31,488 | 5,347 | 74,219 | 407 | 0.004978 |
| B · Full kit | 107 | 81,224 | 161,536 | 9,412 | 252,172 | 741 | 0.015133 |
| C · Minimal | 72 | 41,596 | 42,752 | 5,339 | 89,687 | 400 | 0.005272 |
| Total | 239 | 160,204 | 235,776 | 20,098 | 416,078 | 1,548 | 0.025383 |

One B export run cost $0.005605 for 13,829 tokens. Its repeat cost $0.001216
for 13,977 tokens. The provider reported both totals. The logs do not explain
the difference, so cost ratios here are unreliable estimates for future work.

## Scope and reproduction

These 18 sessions include the [first three runs](pi-coverage.md). Use the
[same settings](pi-coverage.md#reproduction) and [fixtures](../README.md).
The model was OpenRouter's DeepSeek V4.1 Flash 1214 on Pi 1.10.0, medium
reasoning, with automatic extension and skill discovery disabled. Each run
started in a fresh directory. B retained project-local skills and instructions.

| Task | First order | Second order |
| --- | --- | --- |
| Bug fix | C A B | B C A |
| Daily summaries | C A B | B A C |
| Export | B A C | B C A |

All 18 sessions finished without retries. The bug fixes required no developer
input. The other 12 sessions ended at the first question, before any product or
test edits. The original files matched the fixtures, and both existing tests
passed in every decision task. No implementation, review, or developer time
after that question is included. These results cover one model and one harness.
