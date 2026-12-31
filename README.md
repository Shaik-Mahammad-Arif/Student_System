# Student Management System

A Python-based Student Management System that uses Object-Oriented Programming (OOP), JSON file handling, and CRUD operations to manage student records.

## Features

- Add new student records
- Search students using roll numbers
- Update student marks
- Delete student records
- Prevent duplicate roll numbers
- Validate student information
- Store records using JSON
- Handle file-saving errors safely

## Technologies Used

- Python 3.10+
- Object-Oriented Programming (OOP)
- JSON
- File Handling
- Git and GitHub
- Unit Testing (`unittest`)

## Project Structure

```text
Student_System/
│
├── students/
│   ├── __init__.py
│   ├── file_handling.py
│   ├── student_crud.py
│   └── Student_Records.json
│
├── tests/
│   └── test_student_crud.py
│
├── menu.py
├── studentmanage.py
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Shaik-Mahammad-Arif/Student_System.git
```

2. Navigate to the project directory:

```bash
cd Student_System
```

3. Run the application:

```bash
python menu.py
```

No external Python packages are required.

## Running Tests

Run the automated tests from the project root directory:

```bash
python -m unittest discover -s tests -v
```

## What I Learned

- Classes and Objects
- Encapsulation
- CRUD Operations
- JSON Data Management
- File Handling and Exception Handling
- Deep Copy and Data Integrity
- Type Hints and TypedDict
- Unit Testing with unittest
- Git and GitHub

## Future Improvements

- SQLite database integration
- Graphical User Interface (GUI)
- Automated testing with GitHub Actions
- Improved application architecture
