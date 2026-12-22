# ADR 7. Daily summary eligibility

Accepted. The employee's local day must be complete. The host calls the formatter
with the elapsed minutes since local midnight the following day, from 0 to 1439,
and the list of that employee's recorded shift durations in whole minutes.
The host handles deduplication. It may call more than once to preview a message.

The delivery window starts at 08:30 inclusive and ends at 09:00 exclusive.
Suppress the message when no shifts were recorded. A recorded shift lasting
zero minutes still counts as a shift. Its summary lets the employee catch a
possible timekeeping error. The on-demand screen and payroll CSV stay unchanged.
