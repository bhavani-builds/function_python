# Python Functions Practice

A collection of Python function examples covering core concepts — great for beginners learning how functions work in Python.

## Topics Covered

### Basic Functions
- Defining functions with `def`
- Functions with single and multiple parameters
- Return values (single and multiple)

### Argument Types
- **Positional arguments** (`*args`) — accept any number of values
- **Keyword arguments** (`**kwargs`) — accept named key-value pairs
- **Combined** — using both `*args` and `**kwargs` together

### Lambda Functions
- Anonymous one-liner functions using `lambda`

### Built-in Functional Tools
- `map()` — apply a function to every item in a list

---

## Examples

| File / Snippet | What it demonstrates |
|---|---|
| `even_or_odd(num)` | Basic if/else logic inside a function |
| `add(a, b)` | Multiple parameters and return values |
| `greet(name)` | f-string formatting |
| `print_numbers(*args)` | Variable positional arguments |
| `print_details(**kwargs)` | Variable keyword arguments |
| `convert_temperature(temp, unit)` | Real-world utility function |
| `is_strong_password(password)` | String validation with multiple conditions |
| `calculate_total_cost(cart)` | Iterating over a list of dictionaries |
| `is_palindrome(s)` | String slicing and comparison |
| `factorial(n)` | Recursion |
| `count_word_frequency(file_path)` | File I/O and dictionary usage |
| `is_valid_email(email)` | Regular expressions with `re` module |
| `lambda x, y, z: x+y+z` | Lambda (anonymous) functions |
| `map()` with `square()` | Applying functions to lists |

---

## How to Run

Make sure you have Python 3 installed, then run any snippet directly:

```bash
python functions_practice.py
```

Or open the file in any Python IDE (VS Code, PyCharm, Thonny, etc.).

---

## Concepts You'll Learn

- How to define and call functions
- Difference between `print()` and `return`
- How `*args` and `**kwargs` make functions flexible
- Using recursion for problems like factorial
- Reading files and working with dictionaries
- Validating input with conditionals and regex
- Writing concise code with `lambda` and `map()`

---

## Requirements

- Python 3.x
- No external libraries needed (only built-in `re` module for email validation)

---

## Author

Made while learning Python fundamentals. 🐍
