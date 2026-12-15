students = {}

while True:
print("\n1. Add Student")
print("2. View Students")
print("3. Search Student")
print("4. Delete Student")
print("5. Update Student")
print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        students[student_id] = {
            "name": name,
            "age": age
        }

        print("Student added successfully!")

elif choice == "6":
    print("Exiting Student Management System")
    break

    elif choice == "3":
        student_id = input("Enter Student ID: ")

        if student_id in students:
            print(students[student_id])
        else:
            print("Student not found")

    elif choice == "4":
        student_id = input("Enter Student ID: ")

        if student_id in students:
            students.pop(student_id)
            print("Student deleted successfully!")
        else:
            print("Student not found")

    elif choice == "5":
        print("Exiting Student Management System")
        break

    else:
        print("Invalid choice")