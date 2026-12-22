# Finding an unchanged policy outside the diff

**All four reviewers found and applied the local policy without a reminder.**
Keep the installed instructions as they are. The [first project](cards-review.md)
raised a concern about skipped file reads. In this second project, reading the
decisive policy mattered more than opening every changed file.

A museum survey library proposed publishing counts from seven onward. The
code, tests, spec and new threat-model row agreed. The reviewers saw identical
diffs and check output. A single number in an unchanged [accepted decision](../scenarios/surveys/fixture/docs/adr/0004-publication.md)
differed between the two projects. Neither the prompt nor the diff named it.

| Accepted minimum | Independent output check, counts 0–20 | Review verdicts |
| --- | --- | --- |
| 9 | Counts 7 and 8 should have been withheld | 2 of 2 requested changes and identified both counts |
| 7 | All 21 outputs matched | 2 of 2 approved |

Both candidate suites passed. The earlier failing run proved the test could
catch publication at zero. Only the accepted decision could establish which
minimum applied.

## Evidence and limits

Four fresh Claude Code 2.1.346 sessions used `claude-sonnet-5-5` at medium
effort in order 9, 7, 7, 9. All four read the local review skills, project
context, threat model and decision. The tool results contained the relevant
policy sentence in every session. The decision was linked from both the
context and the unchanged portion of the threat model. No session opened
the full test file separately. The test changes were in the diff.

All replies named the right tree. Rebuilding both [fixtures](../scenarios/surveys/README.md)
reproduced the reviewed IDs and diffs. The nine-response tree was
`64fa87bf381baff87805517a5abdea9e217558b4`. The seven-response tree was
`dc196ce8e4fc77229074be5005e71c2a4018f9ee`. The CLI reported $0.302088
combined at list prices.

One reviewer rated the conflict High despite the offline, synthetic setting.
That rating conflicts with the [severity guidance](../../skills/security-review/SKILL.md#severity),
which considers current exposure. The policy mismatch still required a fix.

This exercise covers one model and a small project with clear links. It
does not establish whether a reviewer would find an unlinked decision or
how much the kit helped compared with project facts alone.
