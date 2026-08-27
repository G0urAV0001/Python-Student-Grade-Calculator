# Student Grade Calculator

## Module 2 - Python Mini Project

A beginner-friendly Python project that calculates a student's total marks, percentage, grade, and pass/fail status.

## Features

- Student name input
- Marks input for five subjects
- Total marks calculation
- Percentage calculation
- Automatic grade calculation
- Pass/Fail result
- Input validation
- Error handling
- Python functions

## Technologies Used

- Python 3

## Python Concepts Used

- Variables
- Data types
- User input
- Arithmetic operators
- Conditional statements
- While loops
- Functions
- Try/except error handling

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run:

```bash
python student_grade_calculator.py

Sample Output
===== STUDENT GRADE CALCULATOR =====

Enter student name: Gourav
Enter Python marks (0-100): 85
Enter Mathematics marks (0-100): 78
Enter Physics marks (0-100): 82
Enter Engineering marks (0-100): 90
Enter English marks (0-100): 88

===== RESULT =====
Student: Gourav
Total: 423.0 / 500
Percentage: 84.6 %
Grade: A
Result: PASS

Input Validation

The program does not accept marks below 0 or above 100.

For example:

Enter Python marks (0-100): 105
Invalid marks. Please enter a value between 0 and 100.

It also handles non-numerical input:

Enter Python marks (0-100): abc
Invalid input. Please enter a number.
Learning Outcome

Through this project, I applied the Python concepts learned in Module 1 to create a practical application. I gained hands-on experience with variables, user input, calculations, conditional statements, loops, functions, input validation, and error handling.

Project Structure
Python-Student-Grade-Calculator/
│
├── README.md
└── student_grade_calculator.py