# Python Hands-on Practice

This repository contains my small Python projects. I use it to practise basic and intermediate Python: variables and data types, loops, functions, comprehensions, error handling, file handling, and modules.

## Features

- `fare_calculations.py` has two functions. `read_age()` accepts only a whole number, or `q` to quit. `calculate_fare()` raises a `ValueError` for a negative age and returns the fare for a valid age. I used error handling so the program does not crash on bad input.
- `flight_tools.py` has two functions. `cheapest_flight()` returns the cheapest flight from a list of dictionaries, or `None` if the list is empty. `total_seats()` returns the total number of seats in all flights, using a generator expression.
- `main.py` imports both files as modules. `fare_calculations.py` has an age loop at the bottom, so I put it under `if __name__ == "__main__":`. This way the loop runs only when I start that file directly, not when another file imports it.

## Project structure

- `fare_calculations.py`: reads an age and calculates the ticket fare
- `flight_tools.py`: finds the cheapest flight and counts total seats
- `main.py`: imports the two modules and shows them working
- `practice/`: my early practice exercises
- `requirements.txt`: the packages used in the project
- `.gitignore`: files that Git should ignore

## How to run

These steps are for Windows PowerShell.

```
git clone https://github.com/saniyanoori/hello-python.git
cd hello-python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

To try the age and fare calculator, run `python fare_calculations.py`. Type `q` to quit.

## What I learned

- Variables, data types, and the difference between mutable and immutable types
- Conditional statements and loops
- Strings, lists, tuples, sets, and dictionaries, with their common methods
- Local and global variables, how to write a function, and why `return` is different from `print`
- Comprehensions for lists, dictionaries, and sets
- File handling, error handling, modules, and packages
- A function should raise an error when it finds a problem, and the code that calls it should decide what to do about it