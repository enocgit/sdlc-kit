# Workflow example

TenantPay lets tenants pay rent online through verified property listings. This follows it from an
empty repository to its first shipped feature. Backticks mark skills, paths, and commands.

## Bootstrap

`bootstrap` fills `docs/context.md`: product, Lifecycle (`team`, no deployed consumers, no real
data, no traffic), the mobile client as an outside consumer, and two hard constraints. It lists the
areas `auth` and `payments` in `docs/specs/README.md`, writes ADRs for the stack, the datastore, and
the auth model, and sketches `docs/architecture.md`, `docs/threat-model.md`, and
`docs/test-strategy.md`.

It sets `pnpm check` as the check command, failing on deprecated APIs too, and wires it into CI.
Library docs lists the skills the dependencies ship and the auth library's `llms.txt`. Then it
plants a type error, a failing test, a lint violation, and a deprecated call one at a time, sees
`pnpm check` fail at each, and reverts each. **Gate:** the developer approves the foundation; with a
protected `main`, it lands through a PR.

## Plan

The user says, "Tenants should pay rent online." `grilling` asks in rounds, each question with a
recommended answer, and settles partial payments, failed callbacks, and refunds.

Tenants currently ask staff to confirm that their rent arrived. The team wants tenants to
confirm payment themselves. After the first full billing cycle, staff will compare the number
of confirmation requests per 100 successful payments with the previous cycle.

The agent writes `docs/changes/rent-payment.md`: the spec delta adds `PAY-1` to `PAY-4`, five
acceptance criteria, the provider ADR, and the frozen `api/openapi.yaml` slice the mobile client
needs. Payments move a trust boundary, so the proposal names the threat it opens. The proposal
lists three slices: the payment record and provider client, the webhook handler, and the payment
screen.

**Gate:** the developer approves the plan.

## Build

For the webhook slice the agent branches `feat/payment-webhook`. It writes `PAY-3 rejects an
unsigned webhook` as an integration test against the test database, sees it fail, and implements the
handler. It moves `PAY-3` into `docs/specs/payments.md` and updates the webhook row in
`docs/threat-model.md` on the same branch. The payment-screen slice later opens the app on the
provider's sandbox, pays a partial month's rent, and checks that the remaining balance shows.

## Review

The harness has no other model, but `codex exec` is installed, so the agent runs it with
`code-review` and `security-review`, the diff, the proposal, the payments spec, the contract, and the
raw check output. It asks for one change: the handler retries on every error, including a bad
signature. The security report, which goes in the PR, has two findings: one fixed, and rate
limiting the webhook goes to the production register until there is production traffic. A second
round on the new diff approves.

## PR and merge

The agent pushes and opens the PR. "Where to look" points at the signature check and the idempotency
key. The proof table links each criterion to its test. The review line names the reviewer,
model, verdict, and reviewed commit. The agent reports the PR link. The team's protected
`main` needs a person to merge after CI passes. The payment-screen PR completes the change,
reports what the sandbox payment showed, and deletes the proposal. Its summary keeps the
billing-cycle comparison so the team can check the outcome after release.
