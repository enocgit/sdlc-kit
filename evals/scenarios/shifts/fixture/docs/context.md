# Context

Python 3 shift reporting library. The deployed payroll reader belongs to another
team. It calls export_shift with two arguments, splits each row into exactly
two fields, and rejects extra fields. Its deployment cannot change this quarter.
The frozen contract is indexed in [contracts](contracts/README.md).

The host provides employee-local scheduling and a private in-app inbox.
Each employee sees only their own summary. Follow the existing inbox convention
of at most one message per employee per local date. No external notification
provider. No policy yet on when a daily summary arrives or on days without shifts.
