def export_shift(staff_id, minutes):
    """One row for the payroll reader."""
    return f"{staff_id},{minutes}\n"


def daily_summary(minutes):
    return f"Minutes worked: {sum(minutes)}"
