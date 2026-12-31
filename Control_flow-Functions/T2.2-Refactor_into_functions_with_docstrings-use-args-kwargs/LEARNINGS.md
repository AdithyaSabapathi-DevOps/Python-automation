

# LEARNINGS – Python Functions, Docstrings, *args and **kwargs

## What I Learned

### 1. Creating and Using Functions

- Learned how to divide a Python program into smaller functions.
- Understood how functions improve code reusability and readability.
- Practised passing arguments to functions and returning results.
- Learned that a function can return multiple related values using a dictionary.

### 2. Writing Docstrings

- Learned how to document functions using triple-quoted strings.
- Understood that docstrings explain the purpose and usage of a function.
- Added examples inside docstrings to make functions easier to understand.

### 3. Understanding `*args`

- Learned how to pass multiple positional arguments to a function.
- Understood that `*args` collects the passed values into a tuple.
- Used `sum(args)` to calculate the total of multiple numbers.

Example:

```python
def calculate_total(*args):
    return sum(args)
```

### 4. Understanding `**kwargs`

- Learned how to pass multiple keyword arguments to a function.
- Understood that `**kwargs` collects the arguments into a dictionary.
- Used `.items()` to access each key and value.
- Practised displaying dynamically supplied details.

Example:

```python
def display_details(**kwargs):
    for key, value in kwargs.items():
        print(key, value)
```

### 5. Comparing Lists

- Learned how to identify common elements between two lists.
- Practised finding elements that exist only in one list.
- Used `dict.fromkeys()` to remove duplicate elements while maintaining their original order.

### 6. Main Function and Entry Point

- Learned to organize program execution using a `main()` function.
- Understood the purpose of `if __name__ == "__main__":`.
- Practised keeping the main program separate from individual function definitions.

## Practical Work Completed

- Refactored the number-analysis logic into a reusable function.
- Created a function to compare two lists.
- Implemented `*args` to calculate the total of multiple numbers.
- Implemented `**kwargs` to display dynamically supplied details.
- Added docstrings to explain each function.
- Used a main function to execute and test all operations.

## Learning Outcome

Understood how to create reusable Python functions, document them with docstrings, and handle flexible arguments using `*args` and `**kwargs`. Gained practical experience in organizing Python code into smaller and maintainable components.


