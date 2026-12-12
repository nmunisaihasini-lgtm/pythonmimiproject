from datetime import date


def get_due_items(journeys):
    items = []

    for journey in journeys:
        for field, label in [
            ("journey_date", "Journey"),
            ("chart_date", "Chart Preparation")
        ]:
            due_date = date.fromisoformat(journey[field])

            items.append({
                "train": journey["train"],
                "type": label,
                "date": due_date
            })

    return items


# Feature 1: View all journey details
def view_journeys(journeys):
    print("\n--- ALL RAILWAY JOURNEYS ---")

    if not journeys:
        print("No journey records found.")
        return

    for journey in journeys:
        print("\nTrain:", journey["train"])
        print("Journey Date:", journey["journey_date"])
        print("Chart Date:", journey["chart_date"])


# Feature 2: Find dates due within N days
def find_due_dates(journeys, days):
    today = date.today()
    items = get_due_items(journeys)

    print(f"\n--- DUE WITHIN {days} DAYS ---")

    found = False

    for item in sorted(items, key=lambda x: x["date"]):
        difference = (item["date"] - today).days

        if 0 <= difference <= days:
            print(
                item["train"],
                "|", item["type"],
                "|", item["date"],
                "| Due in", difference, "days"
            )
            found = True

    if not found:
        print("No upcoming due dates found.")


# Feature 3: Display overdue dates
def view_overdue(journeys):
    today = date.today()
    items = get_due_items(journeys)

    print("\n--- OVERDUE ITEMS ---")

    found = False

    for item in items:
        if item["date"] < today:
            print(
                item["train"],
                "|", item["type"],
                "|", item["date"],
                "| OVERDUE"
            )
            found = True

    if not found:
        print("No overdue items.")


# Feature 4: Sort dates by nearest date
def sort_by_nearest_date(journeys):
    today = date.today()
    items = get_due_items(journeys)

    items.sort(key=lambda x: x["date"])

    print("\n--- JOURNEYS SORTED BY NEAREST DATE ---")

    for item in items:
        difference = (item["date"] - today).days

        if difference < 0:
            status = "OVERDUE"
        elif difference == 0:
            status = "DUE TODAY"
        else:
            status = f"Due in {difference} days"

        print(
            item["train"],
            "|", item["type"],
            "|", item["date"],
            "|", status
        )