from datetime import datetime

# Hypothetical response targets in elapsed hours—not company policy.
SLA_HOURS = {
    "Critical": 1,
    "High": 4,
    "Normal": 24,
}

# Fictional example tickets only.
TICKETS = [
    {
        "id": "T-101",
        "priority": "High",
        "status": "Open",
        "created_at": "2026-12-29 08:00",
    },
    {
        "id": "T-102",
        "priority": "Critical",
        "status": "Open",
        "created_at": "2026-12-29 10:30",
    },
    {
        "id": "T-103",
        "priority": "Normal",
        "status": "Closed",
        "created_at": "2026-12-29 07:00",
    },
]

# Fixed time makes the example output repeatable.
AS_OF = datetime.strptime("2026-12-29 12:00", "%Y-%m-%d %H:%M")


def check_sla(tickets, as_of):
    results = []

    for ticket in tickets:
        if not ticket.get("id") or not ticket.get("priority"):
            results.append(("Unknown ticket", "REJECTED: ID or priority missing"))

        elif ticket["priority"] not in SLA_HOURS:
            results.append(
                (ticket["id"], "REJECTED: unknown priority")
            )

        elif ticket.get("status", "").lower() != "open":
            results.append((ticket["id"], "SKIPPED: ticket is not open"))

        else:
            try:
                created_at = datetime.strptime(
                    ticket["created_at"], "%Y-%m-%d %H:%M"
                )
            except (KeyError, ValueError):
                results.append(
                    (ticket["id"], "REJECTED: invalid or missing creation time")
                )
                continue

            if created_at > as_of:
                results.append(
                    (ticket["id"], "REJECTED: creation time is in the future")
                )
            else:
                elapsed_hours = (as_of - created_at).total_seconds() / 3600
                target_hours = SLA_HOURS[ticket["priority"]]

                if elapsed_hours > target_hours:
                    results.append(
                        (
                            ticket["id"],
                            f"OVERDUE: {elapsed_hours:.1f} hours elapsed; "
                            f"target is {target_hours} hour(s)",
                        )
                    )
                else:
                    results.append(
                        (
                            ticket["id"],
                            f"WITHIN SLA: {elapsed_hours:.1f} hours elapsed; "
                            f"target is {target_hours} hour(s)",
                        )
                    )

    return results


def main():
    print("Fictional IT Support SLA Tracker")
    print(f"Check time: {AS_OF:%Y-%m-%d %H:%M}")
    print("-" * 55)

    for ticket_id, result in check_sla(TICKETS, AS_OF):
        print(f"{ticket_id}: {result}")


if __name__ == "__main__":
    main()