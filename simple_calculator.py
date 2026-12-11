def add(first, second):
    return first + second


def subtract(first, second):
    return first - second


def multiply(first, second):
    return first * second


def divide(first, second):
    if second == 0:
        return "Cannot divide by zero"
    return first / second


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    while True:
        print("\nSimple Calculator")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid option. Please choose 1 to 5.")
            continue

        first = get_number("Enter the first number: ")
        second = get_number("Enter the second number: ")

        if choice == "1":
            print("Result:", add(first, second))
        elif choice == "2":
            print("Result:", subtract(first, second))
        elif choice == "3":
            print("Result:", multiply(first, second))
        elif choice == "4":
            print("Result:", divide(first, second))


if __name__ == "__main__":
    main()
