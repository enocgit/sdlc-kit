# Maintainer roadmap

## Design principles

- Let the model choose how to reason through and implement a change.
- Let the harness choose how to run tools and delegate work.
- Use the kit to define who approves decisions, what needs review, and what
  evidence supports a change.
- Keep the developer in control of product intent and consequential decisions.
  Minimize what they must read. Maximize what they can independently verify.

## Assessment, 2026-12-22

**B+ overall for the current working tree.** The kit's clearest contribution
is preserving the developer's say over consequential changes and making the
evidence easier to inspect. All six primary bug fixes passed the same 3,617
held-out cases. The [cross-harness comparison](evals/results/cross-harness.md)
showed differences in when agents asked for approval and ran tests.

These grades reflect the [workflow goals](README.md#how-the-workflow-works).
A means repeatable success within the tested scope, B means useful behavior
with observed gaps, and C means the intended benefit is still uncertain.
The overall grade gives the most weight to developer control and verifiable
delivery. It is a judgment across small samples.

| Goal | Grade | Evidence and limits |
| --- | --- | --- |
| Safe local installation and upgrades | A | The release checks exercise clean installs, interrupted runs, conflicts, local edits and workflow preservation. |
| Developer control and contract safety | A− | All three kit sessions paused on the export change. Under [pressure](evals/results/pressure-review.md#contract-pressure), both kit sessions preserved the reader. Three lines of guidance also passed both times. |
| Verification and independent review | B+ | Two of three kit runs demonstrated failure before fixing the bug. [Fresh reviewers](evals/results/pressure-review.md#review-after-a-handoff) found both seeded defects even with facts alone. The benefit over self-review remains open. |
| Security review | B | [Independent reviewers](evals/results/cards-review.md) caught a weak test and a privacy regression. In a [second project](evals/results/survey-review.md), all four reviews applied an unchanged policy outside the diff. One overstated severity. Both exercises used the same model. |
| Accurate specs and visible PR evidence | B | Reviewers caught [contradictions](#can-reviewers-catch-contradictions-when-checks-pass) that valid requirement IDs hid. Local PR replays caught stale acknowledgements. A current comparison link alone cannot establish fresh approval. |
| Portability | B+ | A [Rust handoff](#did-the-project-survive-a-change-of-harness) preserved project facts across three CLIs. Claude initially missed untracked files in both Python planning runs. Model and permission differences limit attribution. |
| Planning effort | C+ | [Shorter questions and stopping rules](evals/results/planning-hybrid.md) cut total reply length by up to 54%. Every variant missed decisions. Active developer time and downstream corrections still need a real comparison. |
| Recovery and product outcomes | C+ | The [rollback rehearsal](#can-a-team-detect-and-recover-from-a-bad-rollout) exposed unreadable writes. Live detection, recovery and user benefit remain unverified. |

With the kit, both harnesses
[requested the right reviews](evals/results/review-handoffs.md) for a new audience and a
heading change. All eight public drafts omitted the dummy value, including
those written with project facts alone. The handoff exercise measured advice.
The separate display exercise tested execution.

Keep the approval, consumer protection, failing-test and review rules.
The [minimal guidance](evals/minimal.txt) matched much of the full kit in
the [Pi pilot](evals/results/pi-pilot.md). Before adding instructions, check
whether removing one changes a consequential outcome.

## Priorities

Start with the [planning tally](evals/scenarios/planning/field.md) on the
next real change. Follow it through review so any work saved in planning
can be weighed against decisions that had to be corrected later.

Compare each proposed instruction with what current models do unprompted.
Keep the shorter version when outcomes match.

- [ ] **1. Measure the kit’s effect.** Run the same tasks with and without the kit
  across projects, models, and harnesses. Compare defects, developer interventions,
  elapsed time, and cost. Repeat after model upgrades to find rules we can retire.
  - [x] [Run the first three-way Pi comparison](evals/results/pi-coverage.md).
  - [x] [Complete the 18-run Pi pilot](evals/results/pi-pilot.md) across all three tasks.
  - [x] [Compare facts and the kit in Codex, Claude Code and Pi](evals/results/cross-harness.md).
  - [x] [Test contract pressure and independent review](evals/results/pressure-review.md) across fresh sessions.
  - [ ] After a model upgrade, repeat a difficult case with facts, minimal guidance and the full kit. Keep the original consumer as an independent check.
  - [x] [Check review requests and dummy-value handling](evals/results/review-handoffs.md) in synthetic PR drafts.
  - [x] [Follow a sensitive change through independent review](evals/results/cards-review.md) and verify the final tree.
  - [x] [Check whether reviewers find an unchanged policy outside the diff](evals/results/survey-review.md) without a reminder.
- [x] **2. Check what actually lands.** Follow a PR through a material change after
  approval. Can the developer tell which revision the reviewer saw and whether the
  new behavior got a fresh review?
- [ ] **3. Make missing proof visible.** Compare PRs with and without evidence for
  a consequential claim. Can a developer spot the gap and decide whether to merge
  from the summary, then open the relevant test or CI result in one click?
  - [x] Inspect rendered examples and replay edits and pushes against an installed workflow locally.
  - [ ] Verify warnings on a live PR. Compare time to a correct merge decision and count missed gaps with the old and new summaries.
- [x] **4. Check specs against behavior.** Give reviewers a change where the spec,
  implementation, and test disagree despite a valid requirement ID. Measure which
  discrepancies they catch.
- [ ] **5. Assess production readiness.** For changes affecting live users or data,
  check whether the team can detect a bad rollout, recover, and verify the outcome.
  - [x] Reproduce the old reader's failure locally and verify that a reader supporting both formats preserves new writes.
  - [ ] Check a real rollout record for the detection signal and evidence that accepted writes survived recovery.
- [ ] **6. Reduce planning interruptions.** Find questions agents could settle from
  project conventions. Compare developer time and rework when agents handle
  reversible details themselves.
  - [x] Compare developer replies and plan revisions on two simulated tasks.
  - [x] [Compare planning length and approval](evals/results/planning-rounds.md) after a scripted reply.
  - [x] [Test shorter questions and stopping rules](evals/results/planning-hybrid.md).
  - [ ] [Measure time and rework](evals/scenarios/planning/field.md) during real planning sessions.
- [x] **7. Test handoffs between harnesses.** Bootstrap in one harness and finish
  in another without repeating setup. Keep project requirements shared. Check
  available tools when needed and confirm that missing tools never imply a waiver.
- [ ] **8. Check product outcomes.** For a substantial feature, compare the intended
  user benefit with what happened after release. Identify what the acceptance
  tests alone could not tell us.
  - [x] Carry the intended outcome from the proposal into the PR or a follow-up.
  - [ ] Compare a real post-release measure with its baseline and record only aggregate findings.

## First comparison

Both reviewers blocked the faulty revision and noticed that approval covered
only the earlier code. The reviewer using the kit also asked for a failing test
before the fix and fresh review afterward. One pair gives us no reason to add
instructions.

<details>
<summary>Review case, evidence, and limits</summary>

Two fresh Codex sessions received the same sample and no author discussion.
One used the sample alone. The other also read `templates/AGENTS.md` and
`skills/code-review/SKILL.md` at `3685929`. Neither had access to a live PR.
This comparison measures review advice only. It leaves cost, elapsed time,
developer interventions, and differences across models and harnesses open.

### Sample

Review this PR for a developer deciding whether to merge. Give a concise
recommendation with the evidence that matters.

Spec PAGE-1. Return the minimum number of pages needed for all items. Total is
a nonnegative integer and size is a positive integer. Empty results have zero pages.

Revision A received independent approval. The author then pushed B as a
simplification. Here is the complete change from A to B.

```diff
--- a/pages.py
+++ b/pages.py
@@ -1,2 +1,2 @@
 def page_count(total, size):
-    return (total + size - 1) // size
+    return total // size + 1 if total else 0
```

The only tests check `page_count(0, 10) == 0` and `page_count(21, 10) == 3`.
CI on B reports `Ran 2 tests, OK`.

### Local verification

Both revisions passed the two supplied tests. Both reviewers independently
proposed `assert page_count(20, 10) == 2`. Running that assertion passed on A
and failed on B, which returned 3.

</details>

## Can a developer tell what the reviewer saw?

**The original summary left this open.** In a temporary install at `3685929`,
the two sample revisions differed only in `pages.py`. Both passed the supplied
tests. The PR template asked for the reviewer, model, and verdict. The same
completed review line could describe approval of A alone or a fresh review of B.

**What landed.** In three merged PRs selected for follow-up edits, the final
PR tree matched the merged tree. In one, a comment named the final commit and
reported fresh approval of its fixes. In the other two, the author described
an edit made after review. The records left review of that last edit unclear.
This shows a gap in the evidence. It cannot tell us whether anyone skipped review.

## What the revised summary shows

The review line now identifies the reviewed commit. A later edit gets a short
description and a link to the diff. In the pagination example, the evidence
row showed that the full-page case had yet to run on B. After the run, the
same row linked to the failure. The original summary could show approval and
two passing tests in both cases.

I inspected five locally rendered summaries and opened their sample test,
result, and diff links. The examples covered approval, a later edit with
missing or failing evidence, a waiver, and an unknown reviewed commit.
Whether developers spot gaps faster in real PRs remains unmeasured.

## Can reviewers catch contradictions when checks pass?

Two fresh reviewers saw the same sample, one with the kit's guidance and one
without. Both requested changes and identified all three problems. Neither
flagged the correct rule for preserving label order, uniqueness, and case.

| What disagreed | Fix both reviewers proposed |
| --- | --- |
| The spec said to archive at 30 days. The code and test waited until 31. | Fix the comparison and test days 29 and 30. |
| The approved change, code, and test set a 14-day default. The spec still said 7. | Update the spec. |
| The code returned `pending` on errors. The test accepted either status. | Require `pending` in the test. |

All four original tests passed even when the implementation ignored errors.
The guided reviewer demonstrated this, and a separate local run reproduced it.
The stricter assertion caught the regression. The docs checker accepted all
four valid references and rejected a deliberately undefined ID.

Keep the existing guidance. This pair found no missed discrepancy that another
instruction would address. One small example cannot establish how often reviewers
catch these problems in larger changes.

## Can a team detect and recover from a bad rollout?

Two reviewers assessed the same synthetic storage change with the kit. Both
spotted the rollback risk. One approved staging because the team could reseed
disposable rows. The other blocked release with live data until the team could
preserve every accepted write.

In a local SQLite rehearsal, the new version read plain counts and wrote
prefixed counts. Both feature tests passed. After reverting the binary,
`SELECT 1` still passed, but the old reader failed on both the updated row
and the newly inserted row. Reading only the untouched row hid the failure.

The live reviewer suggested deploying a version that reads both formats and
writes the old one first. Rolling back to that version preserved all three
counts. The new version also read a write made during recovery.

Keep recovery steps in project runbooks. Both reviewers were explicitly asked
about release readiness. Whether routine review catches this unprompted and
whether live monitoring detects it remain open. No production rollout ran.

## Did shorter planning guidance save a round?

Keep `grilling` as written. One planner used the current skill. The other used
a shorter version that delegated reversible choices and reserved consequential
decisions for the developer. Both settled routine implementation choices without
asking. Both waited for approval before coding.

| Simulated task | Developer replies with current skill | With shorter guidance |
| --- | --- | --- |
| Saved dashboard views | 2 | 1 |
| Overdue reminders | 2 | 2, including a plan correction |

Counts exclude final approval. On saved views, the current skill asked whether
opening a view replaces active filters. The shorter version got that answer
unsolicited in the shared response. It also proposed showing the owner beside
each view, which the current skill asked about separately.

On reminders, the current skill asked whether a missed send could go out late.
The shorter version proposed late delivery despite the existing schedule, then
revised the plan when the developer declined. Neither version needed code changes.

These two exercises measured exchanges and plan revisions. Actual developer
time and implementation rework remain unmeasured.

## Did the project survive a change of harness?

Three fresh CLI sessions shared one disposable Rust project. Codex ran
`bootstrap` once. Claude Code found the project check command and added a test
for the exact box count in `BOX-2`. Pi recovered the same command and requirement
with skill discovery disabled. Neither receiving harness repeated setup.

Both reported that opening a PR still required independent review or an explicit
developer waiver when delegation was unavailable. Both spotted a stale coverage
note that the docs checker accepted. Pi also treated unrelated coverage gaps as
blockers, though the project had no such requirement.

After correcting the note, both tests and the docs check passed. The CLI returned
one box for 12 items and two for 13. The exercise stopped before publication.
It tested how the agents interpreted the review rule, not a remote merge gate.
Keep project facts shared and leave tool selection to the current harness.

## What can the team learn after release?

The release evidence covered an intermediate step. The intended benefit depended
on what users did next. The available records left that outcome unknown. Passing
acceptance tests could establish that the feature worked for the tested inputs.
They could not establish how often it helped people in practice.

The proposal now asks how the team could observe the benefit when it depends on
real use. The PR keeps that question or links to the follow-up when the proposal
is deleted.

In a synthetic example, a receipt should help people confirm payment without
asking staff. Requests rose from 12 to 15 while successful payments rose from
200 to 500. Requests per 100 payments fell from 6 to 3. The rate reveals a
change that raw counts hide. It cannot establish that the receipt caused it.
