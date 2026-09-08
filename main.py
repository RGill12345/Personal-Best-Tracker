from datetime import datetime
import json

while True:
    results = []
    dates = []

    # Load previously entered comps before asking for new ones.
    try:
        with open("comps.json", "r") as file:
            saved_comps = json.load(file)
            # Keep previous iterations so new inputs are added to the full history.
            dates = list(saved_comps.get("dates", []))
            results = list(saved_comps.get("results", []))
    except FileNotFoundError:
        pass

    print("Pole Vault PB Predictor")
    print()

    number = int(input("How many comps do you want to enter? "))

    for i in range(number):
        date = input("Enter the date of comp: dd/mm/yyyy   ")
        height = float(input("Enter your height in metres: "))

        dates.append(date)
        results.append(height)

    # Keep the stored dates and heights in chronological order for easy reading.
    ordered_entries = sorted(
        zip(dates, results),
        key=lambda entry: datetime.strptime(entry[0], "%d/%m/%Y")
    )
    dates = [date for date, _ in ordered_entries]
    results = [height for _, height in ordered_entries]

    # Store all comps so they are available next time.
    with open("comps.json", "w") as file:
        json.dump({"dates": dates, "results": results}, file)

    print()
    print("Your results are:")

    for i in range(len(dates)):
        print(dates[i], "-", results[i], "m")

    if not results:
        print("You need at least one result to make a prediction.")
    else:
        pb = max(results)

        print()
        print("Your current PB is", pb, "m")

        next_comp = input("Enter the date of your next comp: dd/mm/yyyy   ")

        # change dates use them for calculation
        first_date = datetime.strptime(dates[0], "%d/%m/%Y")
        last_date = datetime.strptime(dates[-1], "%d/%m/%Y")
        next_date = datetime.strptime(next_comp, "%d/%m/%Y")

        # find out how many days between comps
        days_between = (last_date - first_date).days
        days_until_next = (next_date - last_date).days

        # how athlete improved
        first_result = results[0]
        last_result = results[-1]

        improvement = last_result - first_result

        # improvement/day
        improvement_per_day = improvement / days_between

        # improve by the next comp
        predicted_improvement = improvement_per_day * days_until_next

        prediction = pb + predicted_improvement

        print()
        print("Next comp:", next_comp)
        print("Days until next comp:", days_until_next)
        print("Current PB:", pb, "m")
        print("Predicted next PB:", round(prediction, 2), "m")

    repeat = input("Do you want to repeat? (y/n): ").strip().lower()
    if repeat != "y":
        break

