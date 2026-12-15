def student_marks(students):
    for student in students:
        yield student["name"], student["marks"]


students = [
    {"name": "Sravan", "marks": 90},
    {"name": "Rahul", "marks": 85},
    {"name": "Kiran", "marks": 95}
]

for name, marks in student_marks(students):
    print(f"{name}: {marks}")