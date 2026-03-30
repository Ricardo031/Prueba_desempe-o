#  Student Manager System

A robust and simple console-based application for managing student records, including their age, ID, course, and enrollment status.

##  Features

This application provides a complete CRUD (Create, Read, Update, Delete) system for student management:

-   ** Add Student**: Register new students with their name, age, and course (1-4).
-   ** View Students**: Display a formatted list of all registered students.
-   ** Search Student**: Find specific students by their name.
-   ** Update Student**: Modify existing student information (age, course, and state).
-   ** Delete Student**: Remove students from the system.
-   ** CSV Support**: Load and save student data from/to CSV files for data persistence.

## 🛠️ Technologies

-   **Language**: [Python 3.x](https://www.python.org/)
-   **Modules**: `csv`, `os`, and custom services.

### Main Menu Options:
-   `1`: Add a new student.
-   `2`: View the full list of students.
-   `3`: Search for a specific student.
-   `4`: Update student details.
-   `5`: Delete a student.
-   `6`: Load data from a CSV file.
-   `0`: Exit the application.

##  Project Structure

-   [app.py]: The entry point of the application containing the main loop and user interface.
-   [services.py]: Contains the core logic for student management operations.
-   [archive.py]: Handles data persistence and CSV file operations.

##  License

This project is open-source and available under the MIT License.