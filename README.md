# Student Academic Records Management System

A simple, full-stack web application built with Python (Flask) and SQLite to manage student academic records.

## Features

- **Dashboard**: Simple navigation to manage students.
- **Add Student**: Form to input student details and academic marks.
- **View Records**: Display a comprehensive list of all students with their academic performance.
- **Update Record**: Edit existing student information and marks.
- **Delete Record**: Remove student records from the database.
- **Data Persistence**: Uses SQLite database (`database.db`) to store data permanently.

## Tech Stack

- **Backend**: Python 3, Flask
- **Database**: SQLite
- **Frontend**: HTML5, CSS3

## Folder Structure

```
student-academic-records-system/
├── app.py                  # Main application entry point and logic
├── database.db             # SQLite database file (generated automatically)
├── static/
│   └── style.css           # CSS stylesheets
├── templates/
│   ├── index.html          # Dashboard page
│   ├── add_student.html    # Add student form
│   ├── view_student.html   # List of all students
│   └── update_student.html # Update student form
└── README.md               # Project documentation
```

## How to Run

1.  **Prerequisites**: Ensure you have Python 3 installed.
2.  **Install Flask**:
    ```bash
    pip install flask
    ```
3.  **Run the Application**:
    ```bash
    python3 app.py
    ```
4.  **Access the App**: Open your web browser and go to `http://127.0.0.1:5000/`.

## Functional Description

- **Database Initialization**: On the first run, `app.py` automatically creates the `database.db` file and the necessary tables (`students` and `academic_records`).
- **CRUD Operations**: The app supports Create, Read, Update, and Delete operations for student records.

## License

Open Source.
