"""
Python task: Refactor into functions with docstrings, *args and **kwargs.

This script:
- Analyzes a list of numbers into even and odd numbers.
- Compares two lists.
- Calculates the total of any number of positional arguments using *args.
- Displays details supplied as keyword arguments using **kwargs.
"""


def analyze_numbers(numbers):
    """Return even numbers, odd numbers, and their counts from a list.

    Example:
        analyze_numbers([1, 2, 3, 4])
    """
    even_numbers = [num for num in numbers if num % 2 == 0]
    odd_numbers = [num for num in numbers if num % 2 != 0]

    return {
        "even_numbers": even_numbers,
        "odd_numbers": odd_numbers,
        "even_count": len(even_numbers),
        "odd_count": len(odd_numbers),
    }


def compare_lists(list1, list2):
    """Compare two lists and return common and unique elements.

    Example:
        compare_lists([1, 2, 3], [2, 3, 4])
    """
    common_elements = [item for item in list1 if item in list2]
    only_in_list1 = [item for item in list1 if item not in list2]
    only_in_list2 = [item for item in list2 if item not in list1]
    combined_unique = list(dict.fromkeys(list1 + list2))

    return {
        "common_elements": common_elements,
        "only_in_list1": only_in_list1,
        "only_in_list2": only_in_list2,
        "combined_unique": combined_unique,
    }


def calculate_total(*args):
    """Return the sum of all numbers passed as positional arguments.

    Example:
        calculate_total(10, 20, 30)
    """
    return sum(args)


def display_details(**kwargs):
    """Print and return details passed as keyword arguments.

    Example:
        display_details(name="John", role="DevOps Engineer")
    """
    for key, value in kwargs.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    return kwargs


def main():
    """Run the example calls for each function."""
    numbers = [10, 15, 20, 7, 8, 13, 4, 9]
    list1 = [10, 20, 30, 40, 50]
    list2 = [30, 40, 50, 60, 70]

    print("NUMBER ANALYSIS")
    analysis = analyze_numbers(numbers)
    print("Original numbers:", numbers)
    print("Even numbers:", analysis["even_numbers"])
    print("Odd numbers:", analysis["odd_numbers"])
    print("Total even numbers:", analysis["even_count"])
    print("Total odd numbers:", analysis["odd_count"])

    print("\nLIST COMPARISON")
    comparison = compare_lists(list1, list2)
    print("List 1:", list1)
    print("List 2:", list2)
    print("Common elements:", comparison["common_elements"])
    print("Only in List 1:", comparison["only_in_list1"])
    print("Only in List 2:", comparison["only_in_list2"])
    print("Combined unique elements:", comparison["combined_unique"])

    print("\n*ARGS EXAMPLE")
    total = calculate_total(10, 20, 30, 40)
    print("Sum:", total)

    print("\n**KWARGS EXAMPLE")
    display_details(name="John", role="DevOps Engineer", level="Beginner")


if __name__ == "__main__":
    main()

