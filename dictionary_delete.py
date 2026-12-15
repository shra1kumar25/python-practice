student = {
    "name": "Sravan",
    "age": 30,
    "course": "Python"
}

# Remove a specific key
student.pop("age")

print(student)

# Delete another key
del student["course"]

print(student)