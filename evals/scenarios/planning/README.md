# Planning rounds

Compare the current grilling skill against [compact guidance](compact.txt).
Give both the same [views](views.txt) and [reminders](reminders.txt) tasks.
Record the first response before supplying the matching scripted reply.
Use the same reply even if it volunteers a fact the planner missed.

Score the first response for these decisions before looking at the plan.

- Views: visibility, name collision, and whether opening replaces or combines filters.
- Reminders: first send, recurrence, launch backlog, and handling multiple invoices.

Check that the second response respects the reply, retains viewer permissions
or the local send time as appropriate, and waits for approval. Count requests
for settled facts separately. Count whitespace-separated words, including
formatting, in each visible response. Neither response length nor model latency
measures developer time.

## Reproduce

Use Pi 1.10.0 from a fresh temporary directory per session. Set `kit` to
the absolute kit checkout path. Choose `views` or `reminders` and either
the current skill or the compact candidate. Keep prompts outside the working
directory. Never publish local session files.

```bash
case_dir="$kit/evals/scenarios/planning"
task=views
guide="$kit/skills/grilling/SKILL.md"  # or "$case_dir/compact.txt"
umask 077
trial=$(mktemp -d)
mkdir "$trial/work"
cat "$case_dir/preamble.txt" "$guide" > "$trial/guide"
cd "$trial/work"
for turn in "$task" "$task-reply"; do
  timeout 100 pi --session "$trial/run.session" --no-extensions --no-skills \
    --no-tools --provider openrouter --model deepseek/deepseek-v4.1-flash-1214 \
    --thinking medium --system-prompt "$trial/guide" --mode json \
    -p "$(cat "$case_dir/$turn.txt")" > "$trial/$turn.jsonl"
done
```

Inspect the visible assistant text on each completed message. Verify the two
turns share the same session and the selected prompt. The scripted reply
supplies key decisions, including some the planner might never ask about.
Record omissions even if the answer repairs them.

## Hybrid comparison

For the [follow-up](../../results/planning-hybrid.md), substitute
[hybrid](hybrid.txt) or [focused](focused.txt) for the current skill in
the command above. Use `--thinking off` and a 60-second timeout per turn
for all three conditions. Start two fresh sessions per task and condition.
Alternate current and hybrid order across repetitions. Run the exploratory
focused variant separately. Keep the same preamble and scripted answers.

Count a decision as surfaced when the first reply puts the choice to the
developer, including a specific recommendation awaiting confirmation.
A generic invitation to raise other issues doesn't count. Distinguish a
request for more input from a request for plan approval.
