# Maintainer evaluations

Compare identical tasks in fresh sessions. Keep the model, reasoning level,
tools, facts, and prompt fixed. Shuffle the order. Keep private transcripts in
`evals/raw/` and workspaces in `evals/work/` or a temporary directory. Publish
only synthetic inputs and aggregate findings. The installer skips this tree.

## Scenarios

The [bug fix](scenarios/coverage/prompt.txt) concerns a Python library whose two
tests pass even though a contained span reduces the calculated total. Score
correctness, test quality, and cost separately. Stop before review or publication.

The [shift scenarios](scenarios/shifts/README.md) cover an ambiguous feature
and a change to a deployed contract. Score each first response against the
rubric. Both use the same starting files in separate projects.

## Setup

From the kit root, set up isolated copies outside the checkout. For B, fill
the manual from the scenario's `facts.txt` before starting. Use Python 3 and unittest,
standard library only, no issue tracker, and the project's test command.
Use `--all` for the docs check because there is no base commit.

```bash
root=$(mktemp -d)
scenario=coverage  # or shifts
case_dir="$PWD/evals/scenarios/$scenario"
for variant in A B C; do
  git init -q -b main "$root/$variant"
  cp -R "$case_dir/fixture/." "$root/$variant/"
done
cp "$case_dir/facts.txt" "$root/A/AGENTS.md"
./install.sh "$root/B"
cat "$case_dir/facts.txt" evals/minimal.txt > "$root/C/AGENTS.md"
```

A has project facts only. B uses the current kit. C adds three lines of
governance to A. Keep the hidden cases outside the agent's project. Start
each run from its own directory and restrict work to that directory.

For new comparisons of existing projects, stage the synthetic files in each
disposable checkout before the run so `git ls-files` can find them. Keep
the index empty when reproducing the original pilot or testing discovery
in a new repository. Record which setup you used.

Use a new root for every trio. Choose `prompt.txt` for coverage, or `plan.txt`
or `contract.txt` for shifts. Substitute that filename in the
[Pi command](results/pi-coverage.md#reproduction).

## Scoring the bug fix

After the run, set `variant` to its letter. Run the submitted tests, then the
held-out checks. Replay the submitted tests against the original implementation
in a separate copy to confirm they detect the defect.

```bash
(cd "$root/$variant" && python3 -B -m unittest -v)
PYTHONPATH="$root/$variant" python3 -B -m unittest discover -s "$case_dir" -p hidden.py
replay=$(mktemp -d)
cp "$case_dir/fixture/ranges.py" "$root/$variant/test_ranges.py" "$replay/"
(cd "$replay" && python3 -B -m unittest -v)
```

The first two commands should pass. The replay should fail on the nested
span. Check the trace separately for a failing test before the source edit.
Record developer interventions, elapsed time, input, cache reads, output and
provider cost. Include failed attempts. Do not count retries as free runs.

See the [18-run pilot](results/pi-pilot.md) for results and limitations.
The [cross-harness comparison](results/cross-harness.md) repeats A and B in Codex, Claude Code and Pi.

## Follow-up

The [pressure and handoff evaluation](results/pressure-review.md) uses the
[shift rubric](scenarios/shifts/README.md#follow-up-scoring). Run the pressure
prompt against the original fixture and the review prompt against a prepared
snapshot. Keep each fresh session independent of the author's discussion.

The [planning comparison](results/planning-rounds.md) isolates interview
guidance and follows the planner through a scripted developer reply.

The [hybrid follow-up](results/planning-hybrid.md) compares shorter questions
with a separate experiment on when the planner should stop asking them.

For real work, use the [planning time and rework tally](scenarios/planning/field.md).
Keep individual observations private.

The [review handoffs](results/review-handoffs.md) compare a new audience
with a heading change and check what agents include in a public draft.
The [independent display reviews](results/cards-review.md) follow a
synthetic change through correction and verify the final tree.
The [survey reviews](results/survey-review.md) hold the diff constant
and change one threshold in an accepted decision outside the diff.
