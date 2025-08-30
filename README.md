#  🧮 Factorial Calculator Function

A non-interactive script that demonstrates a well-documented Python function for calculating the factorial of a number.

## Features

* **Factorial Calculation**: Computes the factorial of any given positive integer `n`.
* **Optional Calculation View**: A boolean parameter `show` (which defaults to `True`) controls whether the step-by-step multiplication is printed to the console.
* **Well-Documented**: Includes a detailed docstring that explains the function's parameters and return value, accessible via Python's `help()` function.

## How to Use

The script can be run directly to see the predefined example. To use the function in your own code, you can import it or modify the script to call the function with different parameters.

### 1. Run the Default Script

```sh
python factorial_function.py
```
This will run the example `factorial(10, True)` and also display the help documentation for the function.

**Output:**
```
10 x 9 x 8 x 7 x 6 x 5 x 4 x 3 x 2 x 1 = 3628800
Help on function factorial in module __main__:

factorial(n, show=True)
    -> Calculates the factorial of a number. :param n: The number to be calculated. :param show: (optional) Show the calculation or not. :return: The factorial value of a number n.
```

### 2. Using the function

You can call the function in different ways:

```python
# Show the calculation (default)
factorial(5) 
# Output: 5 x 4 x 3 x 2 x 1 = 120

# Hide the calculation and only get the return value
result = factorial(5, show=False)
print(result)
# Output: 120
```
