
def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def find_min_max(numbers):
    return min(numbers), max(numbers)


def count_values(numbers):
    positive = 0
    negative = 0
    zero = 0

    for number in numbers:
        if number > 0:
            positive += 1
        elif number < 0:
            negative += 1
        else:
            zero += 1

    return {
        "positive": positive,
        "negative": negative,
        "zero": zero
    }


def analyze_data(numbers):
    if not numbers:
        print("No data available.")
        return

    average = calculate_average(numbers)
    minimum, maximum = find_min_max(numbers)
    counts = count_values(numbers)

    print("\n===== DATA ANALYSIS =====")
    print("Total values:", len(numbers))
    print("Average:", round(average, 2))
    print("Minimum:", minimum)
    print("Maximum:", maximum)

    print("\nValue distribution:")
    for category, count in counts.items():
        print(f"{category}: {count}")


def main():
    numbers = []

    print("PyCore - Data Analyzer")
    print("Enter numbers one by one.")
    print("Type 'done' to finish.")

    while True:
        user_input = input("\nEnter a number: ").strip()

        if user_input.lower() == "done":
            break

        try:
            number = float(user_input)
            numbers.append(number)

        except ValueError:
            print("Invalid input. Please enter a number.")

    analyze_data(numbers)


if __name__ == "__main__":
    main()
