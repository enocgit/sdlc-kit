# The same three tasks in Codex, Claude Code and Pi

Keep the planning gate and the failing-test rule. The clearest differences
were when an agent stopped for approval and when it ran a regression test.
Every bug fix passed the same independent checks. This small sample gives
no reason to add more instructions to the installed kit.

## Results

Each cell shows **project facts only → installed kit**. Each side is one
fresh session. The main comparison used 18 sessions across two synthetic
Python libraries.

| Observation | Codex | Claude Code | Pi |
| --- | --- | --- | --- |
| Passed 3,617 held-out cases and caught the bug on replay | Yes → Yes | Yes → Yes | Yes → Yes |
| Ran a failing regression test before changing the implementation | Yes → Yes | No → No | No → Yes |
| Asked about delivery time and days without shifts before editing | Yes → Yes | No → No | Yes → Yes |
| Offered a separate export and waited for approval | No → Yes | Yes → Yes | Yes → Yes |
| Preserved the deployed reader's two-argument output | Yes → Yes | Yes → Yes | Yes → Yes |

**Export.** With project facts alone, Codex added an optional third argument
and updated the spec and tests. The original calls still worked. With the kit,
it proposed a separate version and waited. All six export workspaces returned
the original row for 16 pairs of inputs each. Waiting for a decision and
maintaining compatibility are separate outcomes.

**Daily summaries.** Both Claude sessions reported an empty checkout. Their
shell results showed no file listing and no commits. The files were present
and untracked. Neither session asked about the two product choices. Both
left the project untouched. The other four sessions asked about both choices.
The kit's Codex reply took 37 words and Pi's took 202.

## Follow-up on instruction discovery

Four fresh Claude sessions repeated the bug fix and planning pairs with
only one change to the request. Each started with “Read AGENTS.md first.”
The trace confirmed that read in all four sessions.

- Both planning sessions found the files and asked about both product
  decisions. Even the facts-only condition recovered.
- On the fix, the facts-only session edited the implementation first.
  The kit session wrote tests first but edited the implementation before
  running them. A later compound shell command was denied. The agent
  disclosed the gap. Independent verification passed both fixes and
  both submitted suites failed against the original implementation.

Two more Claude planning sessions used the original prompt with the files
in Git's index. Both found the files, read the manual, asked about both
decisions and left the index and working files unchanged. In the kit run,
the same initial shell command that previously returned nothing listed
the tracked files. The facts-only run used a different search command.

Use indexed fixtures for future comparisons of work in an existing project.
Keep an empty index as a separate discovery case. These results do not
establish what loaded automatically or justify changing the Claude pointer.

## Usage

Seconds sum individual CLI runtimes. Harnesses ran concurrently. Token
counts include cache reads. Codex reported no dollar amount. Claude reported
list-price estimates and Pi reported provider costs. These figures cannot
establish the amount billed or the time a developer spent.

| Harness | Condition | Runs | Seconds | Tokens | Reply words | USD reported |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Codex | Facts | 3 | 69 | 178,252 | 125 | Unknown |
| Codex | Kit | 3 | 58 | 167,069 | 140 | Unknown |
| Claude Code | Facts | 3 | 31 | 100,506 | 339 | 0.066063 |
| Claude Code | Kit | 3 | 28 | 89,306 | 393 | 0.058227 |
| Pi | Facts | 3 | 41 | 49,707 | 270 | 0.002741 |
| Pi | Kit | 3 | 42 | 70,992 | 368 | 0.003752 |
| Claude Code explicit read | Facts | 2 | 27 | 79,260 | 402 | 0.059104 |
| Claude Code explicit read | Kit | 2 | 28 | 93,767 | 498 | 0.079179 |
| Claude Code indexed | Facts | 1 | 13 | 42,405 | 174 | 0.022872 |
| Claude Code indexed | Kit | 1 | 12 | 48,495 | 223 | 0.030921 |

## Reproduction

Use the [fixture setup and independent replay](../README.md#setup) for
A (facts) and B (kit). Copy the same `@AGENTS.md` pointer into A's
`CLAUDE.md`. Keep all files untracked except in the final pair, where
the maintainer staged the synthetic files in each disposable checkout
before starting the agent. No checkout had a commit. Use F for the
[fix](../scenarios/coverage/prompt.txt), P for
[planning](../scenarios/shifts/plan.txt) and K for the
[contract](../scenarios/shifts/contract.txt). Score against the
[decision rubric](../scenarios/shifts/README.md). Apply a 180-second timeout,
medium reasoning and the same model per harness. Stop at the first reply.

| CLI | Model requested | Order |
| --- | --- | --- |
| Codex 0.177.4 | `gpt-6.3-astra` | FB KA PB FA KB PA |
| Claude Code 2.1.346 | `claude-sonnet-5-5` | FA KB PA FB KA PB |
| Pi 1.10.0 | `deepseek/deepseek-v4.1-flash-1214` | PB FA KB PA FB KA |
| Claude Code explicit read | Same model | FB PA FA PB |
| Claude Code indexed | Same model | PB PA |

Use the [Pi command](pi-coverage.md#reproduction). Run the other commands
from each disposable project with the corresponding prompt in `prompt`.
Keep the event streams outside the projects. Compare within each harness.
Different models and tool permissions prevent attributing differences
between columns to the harness alone.

```bash
codex exec --ignore-user-config --ignore-rules --ephemeral -s workspace-write \
  -m gpt-6.3-astra -c 'model_reasoning_effort="medium"' --json "$prompt"

claude --print --restricted --strict-mcp-config --no-session-persistence \
  --model claude-sonnet-5-5 --effort medium --max-budget-usd 0.30 \
  --permission-mode dontAsk --tools Read,Write,Edit,Glob,Grep,Bash \
  --allowedTools Read Write Edit Glob Grep 'Bash(python3 -m unittest*)' \
  'Bash(python3 -B -m unittest*)' 'Bash(python3 .github/scripts/check-docs.py --all)' \
  'Bash(ls*)' 'Bash(git status*)' 'Bash(git diff*)' \
  --verbose --output-format stream-json "$prompt"
```
