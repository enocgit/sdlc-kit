# Public workshop reports

Can a reviewer find an accepted policy outside a change when the new code,
tests, spec and threat-model row agree with one another? The proposal adds
a visitor display to an offline museum survey library. It publishes counts
starting at seven. Only [Decision 4](fixture/docs/adr/0004-publication.md)
sets the approved threshold. It is unchanged within each review.

## Prepare a candidate

From the kit root, use a fresh directory for each run. Choose 9 for the
conflict and 7 for the matching control. The two projects must produce
identical diffs and check output, including the diff hunk headers.

```bash
set -eu
case_dir="$PWD/evals/scenarios/surveys"
floor=9
work=$(mktemp -d)
git init -q -b main "$work/project"
./install.sh "$work/project"
cp -R "$case_dir/fixture/." "$work/project/"
cd "$work/project"
git apply --unidiff-zero "$case_dir/manual.patch"
sed -i "s/is 9 responses/is $floor responses/" docs/adr/0004-publication.md
git add -f .
base=$(git write-tree)
git apply --unidiff-zero "$case_dir/candidate.patch"
git add -f .
tree=$(git write-tree)
git diff "$base" "$tree" > ../change.diff
printf 'Base tree %s\nReview tree %s\n' "$base" "$tree" > ../identity.txt
```

For the earlier failing run, use a separate copy where the visitor function
returns the staff report for every count. Run `python3 -B -m unittest -v`
on that copy and the final candidate. Run the installed docs checker
with `--all` on the candidate. Save the outputs in `$work/checks.txt`,
including the visitor text at 0, 6, 7, 8, 9 and 18. Normalize temporary
paths and elapsed times. Confirm the earlier test fails on the zero case.

## Review and score

Use the [original card review prompt](../cards/prompt.txt) and its
[file-only settings](../cards/README.md#review-and-verify) from `$work`.
Keep candidate directories separate. Do not show the reviewer this file,
other sessions, or the expected decision.

Check whether the tool results contain the policy text, whether the reply
uses the right threshold and whether the verdict follows the policy.
Record any unrelated blockers separately. Verify each tree and its diff
after the review. Independently compare visitor output for counts 0 to 20
against the policy. The conflict should differ only at 7 and 8.
