from datetime import date
import data
import features


def add_journey(journeys):
    print("\n--- ADD NEW JOURNEY ---")

    train = input("Enter train name or number: ").strip()

    if not train:
        print("Train name cannot be empty.")
        return

    try:
        journey_date = input(
            "Enter journey date (YYYY-MM-DD): "
        ).strip()

        journey_date = date.fromisoformat(
            journey_date
        )

        chart_date = input(
            "Enter chart preparation date (YYYY-MM-DD): "
        ).strip()

        chart_date = date.fromisoformat(
            chart_date
        )

        if chart_date > journey_date:
            print("Chart date cannot be after journey date.")
            return

        new_journey = {
            "train": train,
            "journey_date": journey_date.isoformat(),
            "chart_date": chart_date.isoformat()
        }

        journeys.append(new_journey)
        data.save_data(journeys)

        print("Journey details saved successfully!")

    except ValueError:
        print("Invalid date! Use YYYY-MM-DD format.")

    except OSError:
        print("Unable to save the journey details.")


def main():

    try:
        journeys = data.load_data()

    except (OSError, ValueError):
        print("Unable to load railway data.")
        return

    while True:

        print("\n================================")
        print(" RAILWAY DUE DATE REMINDER SYSTEM")
        print("================================")
        print("1. Add Journey Details")
        print("2. View All Journeys")
        print("3. Find Due Dates Within N Days")
        print("4. View Overdue Items")
        print("5. Sort By Nearest Date")
        print("6. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                add_journey(journeys)

            elif choice == 2:
                features.view_journeys(journeys)

            elif choice == 3:
                days = int(input("Enter number of days: "))

                if days < 0:
                    print("Enter a positive number.")
                else:
                    features.find_due_dates(journeys, days)

            elif choice == 4:
                features.view_overdue(journeys)

            elif choice == 5:
                features.sort_by_nearest_date(journeys)

            elif choice == 6:
                print("Thank you for using the Railway Reminder System!")
                break

            else:
                print("Invalid choice! Select between 1 and 6.")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

        except (OSError, KeyError) as error:
            print("Unable to complete the operation:", error)


if __name__ == "__main__":
    main()