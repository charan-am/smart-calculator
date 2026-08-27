# Smart Calculator

## Description
A simple, fast, and accurate command-line calculator built in Python. It handles all basic arithmetic plus modulus and power operations, validates user input and handles common input errors gracefully, and lets the user run multiple calculations in one session.

## Features
- Supports six operators: `+`, `-`, `*`, `/`, `%`, `**`
- Input validation — invalid entries (letters, symbols, etc.) are caught and re-asked instead of crashing the program
- Safe division/modulus — dividing or taking modulus by zero shows a clear error instead of crashing
- Quit anytime by typing `q` at the first number or operator prompt
- Continuous calculation — asks "Calculate again?" after every result

## Technologies Used
- Python 3

## How to Run
1. Make sure Python 3 is installed on your system.
2. Save `calculator.py` to a folder.
3. Open a terminal in that folder.
4. Run:
```bash
   python3 calculator.py
```
   (On Windows, use `python calculator.py` if `python3` isn't recognized.)

## Example
=== Smart Calculator ===
Operators supported: + - * / % **
Type 'q' at any time to quit.

Enter first number (or 'q' to quit): 10
Enter operator (+, -, *, /, %, **): %
Enter second number: 3
Result: 1.0

Calculate again? (y/n): n
Goodbye!

## Future Improvements
- Support full expressions with order of operations (e.g., `3 + 4 * 2`)
- Add calculation history within a session
- Add a simple GUI
- Add square root and other advanced math functions