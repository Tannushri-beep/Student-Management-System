# Student Management System

A simple **Student Management System built with Python** that allows users to add, view, check results, and delete student records using a dictionary.

## Features

* Add a new student with their marks
* View all registered students
* Check a student's result
* Delete a student record
* Handles invalid input using `try-except`
* Menu runs continuously until the user chooses Exit

## Technologies Used

* Python
* Dictionary
* `while` loop
* `if-elif-else`
* `try-except`
* User input and output

## How It Works

When the program starts, it displays a menu:

```text
Student Management System
1. Add Student
2. View Students
3. Check Results
4. Delete Student
5. Exit
```

### 1. Add Student

Enter the student's name and marks.

```text
Enter your choice: 1
Enter student name: Tannu
Enter student marks: 85
Tannu added successfully!
```

### 2. View Students

Displays all students and their marks.

```text
Student List:
Name: Tannu, Marks: 85
```

### 3. Check Results

Checks whether the student's marks are **40 or above**.

* `40 or above` → PASS
* Below `40` → FAIL

### 4. Delete Student

Removes a student's record from the dictionary.

### 5. Exit

Stops the program using the `break` statement.

## Data Storage

Student information is temporarily stored in a Python dictionary:

```python
student = {
    "Tannu": 85,
    "Rahul": 72
}
```

The student's name is used as the **key**, while their marks are stored as the **value**.

## How to Run

1. Clone the repository:

```bash
git clone <your-repository-url>
```

2. Open the project folder:

```bash
cd Student-Management-System
```

3. Run the Python file:

```bash
python main.py
```

## Project Structure

```text
Student-Management-System/
│
├── main.py
├── README.md
└── .gitignore
```

## Future Improvements

* Add student IDs
* Update existing student records
* Store data permanently using files or a database
* Add grades such as A, B, C, etc.
* Create a graphical user interface
* Add search functionality

## Author

**Tannu Shri**
