# Student Grade Calculator

## Module 2 - Python Mini Project

A beginner-friendly Python project that calculates a student's total marks, percentage, grade, and pass/fail status based on marks entered for five subjects.

## Project Objective

The objective of this project is to apply basic Python programming concepts to create a simple and practical student grade calculation system.

## Features

* Student name input
* Marks input for five subjects
* Total marks calculation
* Percentage calculation
* Automatic grade calculation
* Pass/Fail result
* Input validation
* Error handling
* Python functions

## Subjects

The program accepts marks for:

1. Python
2. Mathematics
3. Physics
4. Engineering
5. English

## Technologies Used

* Python 3
* Visual Studio Code

## Python Concepts Used

* Variables
* Data types
* User input
* Type conversion
* Arithmetic operators
* Conditional statements
* While loops
* Functions
* Try/except error handling

## Grading System

| Percentage | Grade |
| ---------- | ----- |
| 90 - 100   | A+    |
| 80 - 89    | A     |
| 70 - 79    | B     |
| 60 - 69    | C     |
| 50 - 59    | D     |
| Below 50   | F     |

A percentage of 40 or above is considered a **PASS**.

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python student_grade_calculator.py
```

## Sample Output

```text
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
```

## Input Validation

The program does not accept marks below 0 or above 100.

Example:

```text
Enter Python marks (0-100): 105
Invalid marks. Please enter a value between 0 and 100.
```

The program also handles non-numerical input:

```text
Enter Python marks (0-100): abc
Invalid input. Please enter a number.
```

## Learning Outcome

Through this project, I applied the Python concepts learned in Module 1 to create a practical application. I gained hands-on experience with variables, user input, calculations, conditional statements, loops, functions, input validation, and error handling.

## Project Structure

```text
Python-Student-Grade-Calculator/
│
├── README.md
└── student_grade_calculator.py
```

## Project Status

**Completed**
