def covered_minutes(spans):
    """Count minutes covered by at least one span."""
    end = None
    total = 0
    for start, stop in sorted(spans):
        total += stop - max(start, end if end is not None else start)
        end = stop
    return total
