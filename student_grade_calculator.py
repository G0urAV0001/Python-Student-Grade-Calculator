def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"
def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Invalid marks. Please enter a value between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")
print("===== STUDENT GRADE CALCULATOR =====")

name = input("Enter student name: ")

python = get_marks("Python")
maths = get_marks("Mathematics")
physics = get_marks("Physics")
engineering = get_marks("Engineering")
english = get_marks("English")

total = python + maths + physics + engineering + english
percentage = total / 5
grade = calculate_grade(percentage)

print("\n===== RESULT =====")
print("Student:", name)
print("Total:", total, "/ 500")
print("Percentage:", percentage, "%")
print("Grade:", grade)
if percentage >= 40:
    result = "PASS"
else:
    result = "FAIL"

print("Result:", result)