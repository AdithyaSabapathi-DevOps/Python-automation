

# Python Functions, Docstrings, *args and **kwargs

## Objective

Refactor Python code into reusable functions and understand how to use function arguments, docstrings, `*args`, and `**kwargs`.

The script performs four operations:
- Analyzes a list of numbers into even and odd numbers.
- Compares two lists and identifies common and unique elements.
- Calculates the total of multiple numbers using `*args`.
- Displays details passed as keyword arguments using `**kwargs`.

## Concepts Covered

### 1. Functions

Functions allow us to divide a program into smaller, reusable blocks of code.

The script contains four main functions:

| Function | Purpose |
|---|---|
| `analyze_numbers()` | Separates even and odd numbers and counts them. |
| `compare_lists()` | Finds common and unique elements between two lists. |
| `calculate_total()` | Calculates the sum of multiple numbers. |
| `display_details()` | Displays details passed as keyword arguments. |

### 2. Docstrings

Docstrings describe what a function does. They are written using triple quotes (`""" """`) inside a function.

Example:

```python
def calculate_total(*args):
    """Return the sum of all numbers passed as arguments."""
    return sum(args)
```

Docstrings make code easier to understand and maintain.

### 3. Understanding `*args`

`*args` allows a function to accept any number of positional arguments.

Example:

```python
def calculate_total(*args):
    return sum(args)

print(calculate_total(10, 20, 30, 40))
```

Output:

```text
100
```

The values passed to `*args` are available inside the function as a tuple.

### 4. Understanding `**kwargs`

`**kwargs` allows a function to accept multiple keyword arguments.

Example:

```python
def display_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_details(name="John", role="DevOps Engineer")
```

Output:

```text
name: John
role: DevOps Engineer
```

The values passed to `**kwargs` are available as a dictionary.

### 5. Main Function and Program Entry Point

The `main()` function organizes the execution of the program.

```python
if __name__ == "__main__":
    main()
```

This ensures that `main()` runs when the Python file is executed directly.

## Practical Implementation

The script demonstrates:
- Returning multiple results from a function using a dictionary.
- Comparing two lists using list comprehensions.
- Removing duplicate elements while preserving their order using `dict.fromkeys()`.
- Using `sum()` to calculate totals.
- Iterating through keyword arguments using `.items()`.

## Completion Criteria

- Code is divided into reusable functions.
- Each function has a meaningful docstring.
- `*args` accepts multiple positional arguments.
- `**kwargs` accepts multiple keyword arguments.
- All functions execute successfully.
- The script produces the expected output.


