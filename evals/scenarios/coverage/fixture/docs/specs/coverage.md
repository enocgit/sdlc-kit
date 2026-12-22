# Coverage

### TIME-1
Count distinct minutes covered by any supplied half-open span [start, stop).
Inputs are unordered lists of integer pairs with 0 <= start < stop. Empty input
returns zero. Keep the caller's list unchanged. Durations can be very large.
