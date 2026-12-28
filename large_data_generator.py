
def generate_even_numbers(start, end):
    """Generate even numbers one by one using yield."""
    for number in range(start, end + 1):
        if number % 2 == 0:
            yield number


def generate_even_numbers_expression(start, end):
    """Generate even numbers using a generator expression."""
    return (
        number
        for number in range(start, end + 1)
        if number % 2 == 0
    )


def get_integer(prompt):
    """Get and validate integer input."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def process_numbers(numbers, preview_limit=10):
    """Process generated numbers without storing them in a list."""
    total = 0
    count = 0

    print("\nFirst 10 even numbers:")

    for number in numbers:
        if count < preview_limit:
            print(number)

        total += number
        count += 1

    print("\n===== PROCESSING SUMMARY =====")
    print("Total even numbers:", count)
    print("Sum of even numbers:", total)

    if count == 0:
        print("No even numbers found.")


def main():
    print("=" * 40)
    print("       LARGE DATA GENERATOR")
    print("=" * 40)

    start = get_integer("Enter starting number: ")
    end = get_integer("Enter ending number: ")

    if start > end:
        print("\nInvalid range! Starting number must be")
        print("less than or equal to ending number.")
        return

    print("\nChoose generation method:")
    print("1. Generator Function (yield)")
    print("2. Generator Expression")

    choice = input("\nEnter your choice (1 or 2): ")

    if choice == "1":
        numbers = generate_even_numbers(start, end)

    elif choice == "2":
        numbers = generate_even_numbers_expression(start, end)

    else:
        print("\nInvalid choice! Please select 1 or 2.")
        return

    process_numbers(numbers)

    print("\nData processing completed successfully!")


if __name__ == "__main__":
    main()
