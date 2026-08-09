student = {}

while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Results")
    print("4. Delete Student")
    print("5. Exit")

    # Taking menu choice safely
    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input. Please enter a number from 1 to 5.")
        continue

    # Add student
    if choice == 1:
        name = input("Enter student name: ")

        try:
            marks = int(input("Enter student marks: "))

            student[name] = marks
            print(f"{name} added successfully!")

        except ValueError:
            print("Invalid input. Please enter a valid number for marks.")

    # View students
    elif choice == 2:
        if not student:
            print("No students found.")

        else:
            print("\nStudent List:")

            for name, marks in student.items():
                print(f"Name: {name}, Marks: {marks}")

    # Check results
    elif choice == 3:
        name = input("Enter student name to check results: ")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print(f"{name} scored {marks} marks. Result: PASS")
            else:
                print(f"{name} scored {marks} marks. Result: FAIL")

        else:
            print(f"No records found for {name}.")

    # Delete student
    elif choice == 4:
        name = input("Enter student name to delete: ")

        if name in student:
            del student[name]
            print(f"{name} deleted successfully!")

        else:
            print(f"No records found for {name}.")

    # Exit
    elif choice == 5:
        print("Exiting the program.")
        break

    # Invalid menu choice
    else:
        print("Invalid choice. Please choose between 1 and 5.")
