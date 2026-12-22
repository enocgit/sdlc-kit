# Change: {title}

> Copy to `{slug}.md`. Delete unused sections and this note. The PR that completes the change
> applies its spec delta and deletes this file.

- **Specs touched:** {`docs/specs/{area}.md`}

## Why

{Who has the problem, and what should improve for them? If the benefit depends on
real use, what observation after release would show whether it helped? Keep to
two or three sentences.}

## Spec delta

<!-- The requirements as they will read once shipped. -->

- **Added** {AREA}-N: {behavior}
- **Changed** {AREA}-N: {old} → {new}
- **Removed** {AREA}-N: {behavior and why}

## Acceptance criteria

<!-- At least one per added or changed requirement. -->

- [ ] {ID}: {observable outcome} ({unit | integration | end-to-end})

## Approach

{The shape of the solution in a few lines. Link ADRs for hard-to-reverse choices.}

- **Contract:** {frozen artifact path, or none}
- **Trust boundaries:** {what changes and the threat it opens, or none}

## Out of scope

- {What this change deliberately does not do}

## Slices

<!-- One per reviewable PR; one slice needs no list. Tick each in the PR that completes it. -->

- [ ] {slice: acceptance criteria IDs, test layer}
