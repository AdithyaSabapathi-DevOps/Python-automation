

# Python Loops, Comprehensions and If/Else

## Objective

Write a Python script using loops, list comprehensions, and `if/else` conditions to process a list of numbers.

The main objective is to separate even and odd numbers, display the results, and count how many numbers belong to each group.

## Concepts Covered

- **Lists:** Store multiple values in a single variable.
- **For loop:** Iterate through each number in a list.
- **If/else:** Check whether a number is even or odd.
- **Modulo operator (`%`):** Find the remainder after division.
- **List comprehension:** Create a new list using a shorter syntax.
- **`append()`:** Add an item to an existing list.
- **`len()`:** Find the number of elements in a list.

## Script Explanation

The script starts with a list of numbers:

```python
numbers = [10, 15, 20, 7, 8, 13, 4, 9]
```

Two empty lists are created to store even and odd numbers.

```python
Even_numbers = []
Odd_numbers = []
```

A `for` loop checks each number. The condition `num % 2 == 0` identifies even numbers. If the condition is true, the number is added to the even list; otherwise, it is added to the odd list.

```python
for num in numbers:
    if num % 2 == 0:
        Even_numbers.append(num)
    else:
        Odd_numbers.append(num)
```

Finally, the script prints both lists and uses `len()` to display their counts.

## List Comprehension Approach

The same separation can also be done using list comprehensions:

```python
Even_numbers = [num for num in numbers if num % 2 == 0]
Odd_numbers = [num for num in numbers if num % 2 != 0]
```

This is a shorter way to create lists by iterating through the original list and applying a condition.

## Expected Output

```text
Original Numbers : [10, 15, 20, 7, 8, 13, 4, 9]

Even Numbers :  [10, 20, 8, 4]
Odd Numbers :  [15, 7, 13, 9]

Total number of even numbers 4
Total number of odd numbers 4
```

## Completion Criteria

- Script runs successfully.
- Numbers are separated correctly into even and odd lists.
- The expected output is displayed.
- Counts of even and odd numbers are correct.
- Understand how the same task can be performed using loops and list comprehensions.


