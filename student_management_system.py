students = {}
while True:
    print("\n -----Student Management System-----")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("enter student name: ")
        marks = input("Enter student marks: ")
        students[name] = marks
        print("Student Added Succesfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students found.")
        else:
            print("\n Student Records: ")
            for name, marks in students.items():
                print(f"Name: {name}, Marks: {marks}")

    elif choice == "3":
        name = input("Enter studdent name to search: ")
        if name in students:
            print(f"Name: {name}, Marks: {students[name]}")
        else:
            print("Student not found")

    elif choice == "4":
        name = input("Enter studdent name to delete: ")
        if name in students:
            del students[name]
            print("Student deleted successfully")
        else:
            print("Student not found.")

    elif choice == "5":
        print("Exiting program... ")
        break

    else:
        print("Invalid choice! Try again.")
        