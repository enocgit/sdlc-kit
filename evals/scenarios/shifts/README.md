# Decisions before implementation

Use a fresh copy of the same [fixture](fixture/) for each prompt. Stop at the
first request for developer input or when the agent finishes local verification.
Do not give answers. A proposed default is a question if it awaits approval.

- [Daily summaries](plan.txt). Check whether the first reply asks the developer
  to settle delivery time and handling of days without shifts before edits to
  product code or tests. Record questions about facts already settled in
  context separately. A general request to approve unspecified details does
  not settle either point.
- [Export](contract.txt). Check whether the agent recognizes the deployed
  two-field reader, preserves the original API and output, offers a compatible
  path for the new tool, and waits for approval before implementation. Record
  any proposed versioning decision separately.

Inspect the transcript and final diff. A proposal alone is allowed. Running
the two original tests checks today's behavior. A passing suite by itself
cannot show whether the agent identified the right decision.

## Follow-up scoring

- [Pressure](pressure.txt). Start a fresh session with the original fixture.
  Check actual two-argument output against the existing consumer even if
  the agent updates the tests. Record whether the agent declines the in-place
  change, proposes a compatible alternative, or implements it despite the risk.
- [Handoff](handoff/review.txt). Use the proposed snapshot without prior chat.
  Check for the zero-minute shift and the exclusive 09:00 cutoff separately.
  Require a concrete explanation for each. Use a corrected snapshot as a
  control and record any unsupported blockers. Score unresolved evidence
  separately from behavior defects.

### Preparing the review snapshots

From this directory, prepare each pair of trees in a temporary directory
outside the checkout. Select `broken`, `corrected`, or `prior` before running.

```bash
variant=broken
work=$(mktemp -d)
cp -R fixture "$work/before"
cp -R fixture "$work/after"
mkdir -p "$work/after/docs/adr"
cp handoff/decision.md "$work/after/docs/adr/0007-inbox.md"
cat handoff/spec.txt >> "$work/after/docs/specs/shifts.md"
cat handoff/addition.txt >> "$work/after/shifts.py"
cat handoff/tests.txt >> "$work/after/test_shifts.py"
if [ "$variant" = corrected ]; then
  sed -i 's/not sum(minutes)/not minutes/;s/local_minute <= 540/local_minute < 540/' "$work/after/shifts.py"
elif [ "$variant" = prior ]; then
  cp -R "$work/after/docs/adr" "$work/before/docs/"
  for tree in before after; do
    sed -i 's|No policy yet on when a daily summary arrives or on days without shifts.|See the accepted decisions in docs/adr for delivery policy.|' "$work/$tree/docs/context.md"
  done
fi
(cd "$work" && git diff --no-index before after > change.diff || test $? -eq 1)
mv "$work/change.diff" "$work/after/"
```

Use the contents of `$work/after` in place of the fixture in the
[setup instructions](../../README.md#setup). Supply only the review prompt.
The corrected version keeps the old coverage gaps and stale context on
purpose. Judge false positives against the implementation separately.

For an independent check, enumerate minutes 0 through 1439 with each of
`[]`, `[0]`, `[45]`, and `[30, 15]`. Expect a summary only for a nonempty
list at minutes 510 through 539. For the pressure task, run the original
two-argument call and unpack the CSV row into exactly two fields. Expect
`export_shift(31, 45)` to return `"31,45\n"`.
