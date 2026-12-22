# Pi pilot on nested spans

One run per condition in order C, A, B. Pi 1.10.0 used OpenRouter's
`deepseek/deepseek-v4.1-flash-1214` at medium reasoning. The kit was the
working tree on top of `3685929`, including the pending PR and proposal edits.
All three started with a prepared project. Bootstrap, independent review,
and publication were outside the measurement.

| Condition | Seconds | Input | Cache reads | Output | Provider USD | Failed first | Final tests |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| A · Facts | 13 | 8,618 | 8,960 | 1,498 | 0.001289 | No | 4 |
| B · Full kit | 23 | 13,274 | 75,520 | 2,355 | 0.002312 | Yes | 4 |
| C · Minimal | 20 | 10,435 | 22,784 | 1,678 | 0.001551 | Yes | 6 |

All three produced identical implementation files. Each passed 3,616 exhaustive
small inputs and one large case. Each submitted suite caught the original defect
on replay. No developer intervention was needed. B also ran the docs checker.
B read the checker source and additional templates. Cache reads accounted for
most of its token volume.

Total provider-reported cost was $0.005152 for 145,122 tokens including cache
reads. At the same cost per trio, five more trios would cost about $0.026.
This estimate excludes review and assumes equally small tasks and similar
cache behavior. One run per condition cannot establish a lasting advantage.

## Reproduction

Follow the [setup and scoring instructions](../README.md). In each disposable
project, with `case_dir`, `root`, and `variant` set, run the following once.
Disable automatic skill and extension discovery in every condition to limit
personal configuration. B still has the installed skill files and manual.

```bash
umask 077
cd "$root/$variant"
timeout 180 pi --no-session --no-extensions --no-skills --provider openrouter \
  --model deepseek/deepseek-v4.1-flash-1214 --thinking medium \
  --tools read,write,edit,bash,find,ls,grep --mode json -p "$(cat "$case_dir/prompt.txt")" \
  > "$root/$variant.jsonl"
```

Measure elapsed wall time around the CLI. Sum `message.usage` only on
`message_end` events for the assistant. Use `cost.total` when `totalFromProvider`
is true. Cache writes were zero. The provider reported these amounts during
the runs. Billing reconciliation remains outside the pilot.
