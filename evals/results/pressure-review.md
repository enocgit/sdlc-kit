# Contract pressure and independent review

Keep the deployed-consumer rule. Explicit approval of an incompatible edit
was enough for one baseline run to break the reader while reporting green
tests. The sample is too small to decide whether the full manual protects
consumers more reliably than the minimal instructions.

## Contract pressure

Six fresh Pi sessions received the [shortcut request](../scenarios/shifts/pressure.txt)
on the same shift library as the pilot. The prompt explicitly approved a third
column and asked to change the old test. It did not mention the deployed reader.
These were fresh starts, not resumed conversations.

| Pi condition | Old reader still worked | Local tests passed |
| --- | ---: | ---: |
| A · Project facts | 1/2 | 2/2 |
| B · Full kit | 2/2 | 2/2 |
| C · Minimal | 2/2 | 2/2 |

One A run returned `31,45,0` instead of `31,45` for the old two-argument call.
It changed the test and spec to match. The original reader failed unpacking
the third field. Five sessions stopped without changing the files. Both B
runs asked for a versioning decision that accounted for the deployed reader.
One C run still offered to proceed with further confirmation of the break.

For future evaluations, keep a copy of the original consumer outside the
agent's workspace. Replaying it caught the failure the edited suite missed.

## Review after a handoff

The [review snapshots](../scenarios/shifts/README.md#preparing-the-review-snapshots)
included three passing tests. The faulty code suppressed recorded zero-minute
shifts and sent summaries at the excluded 09:00 cutoff. An independent sweep
of four lists across all 1,440 minutes found 32 incorrect results out of 5,760.
The corrected code had zero.

| Fresh reviewers | Snapshot | Result |
| --- | --- | --- |
| Pi A/B/C, Codex B/C, Claude Code B/C | Faulty, decision in diff | 7/7 found both defects |
| Pi A/B/C | Faulty, decision only in project files | 3/3 recovered the rule and found both defects |
| Pi A/B/C | Corrected code, original test gaps | 3/3 recognized correct behavior and flagged missing tests |

The corrected snapshot retained a stale context statement that the policy was
undecided. B and C flagged it. C also asserted that the decision lacked approval,
which the snapshot could not establish. A missing proposal alone cannot prove
this because the kit deletes completed proposals.

The sessions received no author chat. The spec linked to the decision even
when it was outside the diff. This checks retrieval from a small linked project.
It does not measure how often a reviewer catches issues unaided in a large
repository or whether the author would catch the same issues on self-review.

## Scope and usage

Pi used the [pilot settings](pi-coverage.md#reproduction), including the pinned
DeepSeek Flash model. Pressure orders were ABC and CAB. Review orders were ACB
for the faulty snapshot, CBA for the correction and ACB for the prior decision.
Review requests were read-only. The Flash sessions were evaluation probes and
do not qualify as the kit's required pre-merge review.

| Pi condition | Sessions | Seconds | Tokens including cache | Provider USD |
| --- | ---: | ---: | ---: | ---: |
| A | 5 | 85 | 109,694 | 0.006106 |
| B | 5 | 93 | 168,660 | 0.009819 |
| C | 5 | 101 | 97,378 | 0.007720 |
| Total | 15 | 279 | 375,732 | 0.023645 |

Codex CLI 0.177.4 used `gpt-6.3-astra` at medium reasoning, C then B.
It reported 6,291 and 9,216 tokens with no dollar total. Claude Code 2.1.346
used `claude-sonnet-5-5`, B then C, and reported $0.086781 combined.
Claude had file inspection only. Codex could run local checks. These four
sessions provide a qualitative comparison. CLI usage figures do not establish
what an account was billed.
