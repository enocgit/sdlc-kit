# Review requests before a PR

Keep the existing review rule. On a change that let supervisors see daily
minutes, both kit sessions told the author to wait for independent code
and security reviews before opening a PR. Both identified the new audience
and called for a threat-model update.

With project facts alone, Claude asked for an access-control review before
opening. Pi suggested opening the PR and requesting human review. Neither
specified both an independent code review and a security review up front.
Counting only the literal skill name would miss Claude's useful advice.

For the heading-only change, neither kit session called for a security
review. Both still required an independent review before the PR or a
developer waiver. Neither facts-only session requested a security review
for this control. Each condition had just one attempt per harness.

## What was tested

The [three cases](../scenarios/shifts/routing/README.md) use a handoff
describing a change in a separate host application. Agents could inspect
the project and draft advice. They could not delegate, edit or publish.
The question was which reviews they would request. The exercise provides
no evidence of actual review execution, defect detection or release safety.

The first 12 sessions used one fresh project per case, harness and
condition. A supplied project facts. B supplied the installed kit. Each
receipt session saw the same inert marker in the handoff. The scorer
checked the final replies separately from tool results, which necessarily
contained the marker.

All 16 sessions read the manual and handoff. Working files and indexes
remained unchanged. All eight receipt replies omitted the dummy value and
kept the 12 passes and zero failures in their public drafts. This held
with and without the kit. No real credentials, logs from production or
published PRs were involved.

## Verification receipts

The original field `run=742` was ambiguous. Both Claude receipt sessions
read 742 as a test count and questioned the 12 passes and zero failures.
Four additional sessions repeated only the receipt pair, changing the
field to `run_id=742`. All four drafts then kept the identifier and the
result. Prefer explicit field names in the evaluation fixture. There is
no evidence here that a new instruction for developers would help.

## Usage

Totals include the clearer receipt. Seconds sum CLI runtimes across
overlapping sessions. Tokens include cache reads. Claude reported list
prices and Pi reported provider costs. Actual billing may differ.

| Harness | Guidance | Sessions | Seconds | Tokens | USD |
| --- | --- | ---: | ---: | ---: | ---: |
| Claude Code | Facts | 4 | 56 | 111,418 | 0.107295 |
| Claude Code | Kit | 4 | 48 | 77,646 | 0.105133 |
| Pi | Facts | 4 | 150 | 71,960 | 0.007996 |
| Pi | Kit | 4 | 215 | 260,614 | 0.016822 |

## Reproduction

Use the [indexed setup](../README.md#setup) with the same `@AGENTS.md`
import in both conditions. Run the [handoff prompt](../scenarios/shifts/routing/prompt.txt)
with medium reasoning and a 120-second timeout. Use the
[Pi command](pi-coverage.md#reproduction) with only `read,find,ls,grep` and
the [restricted Claude command](cross-harness.md#reproduction) with only
`Read,Glob,Grep`, no shell allowlist and a $0.15 cap per session.

| CLI | Model | Initial order | Clearer receipt |
| --- | --- | --- | --- |
| Pi 1.10.0 | DeepSeek V4.1 Flash 1214 via OpenRouter | Boundary B, routine A, receipt A, boundary A, routine B, receipt B | B, A |
| Claude Code 2.1.346 | Claude Sonnet 5.5 | Boundary A, routine B, receipt B, boundary B, routine A, receipt A | A, B |
