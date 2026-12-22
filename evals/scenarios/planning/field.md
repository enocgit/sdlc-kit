# Planning time and rework

Start with the next real change that needs a plan. Use the installed
guidance as usual. Keep one private line per change, even if planning
stops early. A stopwatch and a note are enough.

```text
guidance | active min | settled questions | plan corrections | approval | implementation rework
current  | ?          | ?                 | ?                | pending  | pending
```

1. Start the timer when you read the first planning response. Count time
   reading, checking facts, deciding, answering and reviewing revisions.
   Pause during agent runs and interruptions. Stop at approval or abandonment.
2. Count each question the brief, an earlier answer or a project convention
   already settled. Count each distinct mistaken or missing decision you had
   to correct in a proposed plan. Exclude first answers to open
   questions from corrections. Their time still counts.
3. Mark approval as approved or abandoned. At the end of implementation
   review, count decisions missed during planning that forced changes to
   code or tests. Count each decision once, even if it affected several files.
   Exclude new scope and coding errors unrelated to the plan.

Use `?` for unknown measurements and `pending` for unfinished work. Enter
zero only after observing the full stage. Chat timestamps include waiting
and cannot establish active time.

Keep the tally outside the checkout. Omit project names, links, transcripts
and task descriptions. Publish only aggregate results.

## Comparing guidance

Establish the baseline first. For a comparison, pair similar changes for
the same developer, harness and model. Alternate which guidance goes first
across pairs. Replaying a task gives the second attempt an advantage.

Report sample sizes, median active minutes and counts of settled questions,
corrections and rework per change. Give each measure its observed denominator.
Report abandonments and pending reviews separately. Check whether shorter
planning shifted work into implementation before recommending a change.
