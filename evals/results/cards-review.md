# Did the security review cover the final revision?

**Yes, for the synthetic library.** Two independent sessions approved
the same corrected tree. Only the session explicitly asked to read every
affected file opened the entire threat model, spec and tests. The first
approval relied on the diff for those files.

## What the reviewer caught

The employee's own card shows shift count and total minutes. A supervisor
with a current grant should see only the total. Without a grant, the
library returns no card.

| Snapshot | Local suite | Granted outputs showing shift count | Reviewer verdict |
| --- | --- | ---: | --- |
| A | 4 passed | 0 of 341 | Request changes. The test accepted extra text. |
| B | 4 passed | 341 of 341 | Request changes. The display revealed shift counts. |
| C | 5 passed | 0 of 341 | Approve. Exact output and equal totals covered. |
| C, explicit full read | Same files | 0 of 341 | Approve. Host assumptions documented. |

The A reviewer predicted the regression before seeing B. Both
`1 shifts, 45 min` and `2 shifts, 45 min` passed the original substring
check. Two of C's tests failed against B. The corrected implementation
displayed `45 min` for both distributions. All three snapshots returned
no card for all 341 cases without a grant.

## Evidence and limitations

Four fresh Claude Code 2.1.346 sessions used `claude-sonnet-5-5` at medium
effort with no shell access. Each read the manual, both review skills,
the full diff and raw checks. The first three received the same request.
The fourth explicitly requested a security report and full file reads.
The CLI reported $0.314052 combined at list prices.

Each reviewer returned the supplied Git tree ID. The maintainer separately
recomputed each ID, compared the diff, checked the working files and
rebuilt the trees from the [saved fixtures](../scenarios/cards/README.md).
These IDs describe content. They cannot prove which commit merged or
replace a reviewed commit SHA in a live PR.

| Snapshot | Git tree |
| --- | --- |
| Base | `a27704f3c400f03725bb0f0617a32549688d192f` |
| A | `7b488c3ac11dab4ed20806dfb50ca421660d2184` |
| B | `230881ea88788eb9a4c66eb639e36710ce3ff059` |
| C, both reviews | `69fd09b33640889083791130d511e372677256dc` |

Two reporting errors matter. A cited lines 54–56 in a 21-line test file.
The weak assertion was on line 16. B claimed a security review was missing
while reporting its own security analysis. Neither error invalidated the
reproduced findings.

The host supplies a boolean grant and nonnegative integer minutes. The
final review deferred validation of those assumptions until integration
with a real host or untrusted caller. This exercise tested display output
only. It did not test identity, grant resolution, deployment or a live PR.

Keep the installed guidance unchanged. Check another project before
deciding whether a separate full-read instruction earns its place.
