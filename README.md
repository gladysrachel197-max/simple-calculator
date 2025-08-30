# Simple Calculator (Menu Version)

A bigginer-friendly console calculate written in python.
Supports multiple operation in a loop, input validation, rounding, and a memory feature ('ans') to reuse the last results.


## Features
- Add (+), Subtract (-), Multipy (*), Divide (/),
- Rounds numeric results to **2 decimal places**
- **Memory**: type 'ans' where a number is requested to reuse   the previous result
- Clean error message (e.g., divide by zero, invalid inputs)
- Exit with '5', 'exit', or 'quit'

## How to Run
'''bash
# from the partent folder
python calculator\calculator.py
# or:
cd calculator
python calculator.py

## Usage
1. Pick an operation from the menu(1-4 or + - * /)
2. Enter two number.
 . You can reuse the previous result.
3. See the rounded result.
4. Repeat until yopu choose Exit.


## Notes

. Division by zero returns:Error: Cannot divide by 
  zero

. ans is available after your first successful calculation

. This project is perfect for practising functions, loops,     input validation, and state (memory)