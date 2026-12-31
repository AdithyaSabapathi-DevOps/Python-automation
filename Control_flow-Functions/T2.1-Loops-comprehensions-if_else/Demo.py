numbers = [10, 15, 20, 7, 8, 13, 4, 9]

print("Original Numbers :", numbers)

# List Comprehensions
Even_numbers = [num for num in numbers if num % 2 == 0]
Odd_numbers = [num for num in numbers if num % 2 != 0]

print()
print("Even Numbers :", Even_numbers)
print("Odd Numbers :", Odd_numbers)

print()
print("Total number of even numbers:", len(Even_numbers))
print("Total number of odd numbers:", len(Odd_numbers))
