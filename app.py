import sqlite3
from flask import Flask, render_template, request, redirect, url_for, g

app = Flask(__name__)
DATABASE = 'database.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        
        # Create students table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                year INTEGER NOT NULL,
                email TEXT NOT NULL
            )
        ''')
        
        # Create academic_records table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS academic_records (
                record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                subject TEXT NOT NULL,
                semester INTEGER NOT NULL,
                marks INTEGER NOT NULL,
                grade TEXT NOT NULL,
                FOREIGN KEY (student_id) REFERENCES students (student_id)
            )
        ''')
        db.commit()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        # Student Data
        name = request.form['name']
        department = request.form['department']
        year = request.form['year']
        email = request.form['email']
        
        # Academic Data
        subject = request.form['subject']
        semester = request.form['semester']
        marks = request.form['marks']
        grade = request.form['grade']
        
        db = get_db()
        cursor = db.cursor()
        
        try:
            # Insert into students table
            cursor.execute('INSERT INTO students (name, department, year, email) VALUES (?, ?, ?, ?)',
                           (name, department, year, email))
            student_id = cursor.lastrowid
            
            # Insert into academic_records table
            cursor.execute('INSERT INTO academic_records (student_id, subject, semester, marks, grade) VALUES (?, ?, ?, ?, ?)',
                           (student_id, subject, semester, marks, grade))
            
            db.commit()
            return redirect(url_for('view_students'))
        except Exception as e:
            db.rollback()
            return f"An error occurred: {e}"
            
    return render_template('add_student.html')

@app.route('/view')
def view_students():
    db = get_db()
    cursor = db.cursor()
    
    # Join students and academic_records
    query = '''
        SELECT s.student_id, s.name, s.department, s.year, s.email, 
               a.subject, a.semester, a.marks, a.grade
        FROM students s
        LEFT JOIN academic_records a ON s.student_id = a.student_id
        ORDER BY s.student_id DESC
    '''
    cursor.execute(query)
    students = cursor.fetchall()
    return render_template('view_student.html', students=students)

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_student(id):
    db = get_db()
    cursor = db.cursor()
    
    if request.method == 'POST':
        name = request.form['name']
        department = request.form['department']
        year = request.form['year']
        email = request.form['email']
        
        subject = request.form['subject']
        semester = request.form['semester']
        marks = request.form['marks']
        grade = request.form['grade']
        
        try:
            # Update students table
            cursor.execute('''
                UPDATE students 
                SET name = ?, department = ?, year = ?, email = ?
                WHERE student_id = ?
            ''', (name, department, year, email, id))
            
            # Update academic_records table (Assuming one-to-one mapping for this simple app update, 
            # or updating all records for this student? 
            # The prompt implies a simple relationship. 
            # In a real app, we might have multiple records. 
            # For this simple exercise, I'll update the records associated with the student.
            # However, since the add_student adds one record, I will assume we update that one record or all.
            # To be safe and simple, I will update the academic record linked to this student. 
            # But wait, if there are multiple, this is ambiguous.
            # Given the constraints, I will assume a 1:1 relationship for the "Record" update context 
            # OR just update the academic record fields for the student.
            # A safer beginner approach: Update WHERE student_id = id.
            cursor.execute('''
                UPDATE academic_records
                SET subject = ?, semester = ?, marks = ?, grade = ?
                WHERE student_id = ?
            ''', (subject, semester, marks, grade, id))
            
            db.commit()
            return redirect(url_for('view_students'))
        except Exception as e:
            db.rollback()
            return f"An error occurred: {e}"

    # GET request: Fetch existing data
    cursor.execute('''
        SELECT s.student_id, s.name, s.department, s.year, s.email, 
               a.subject, a.semester, a.marks, a.grade
        FROM students s
        LEFT JOIN academic_records a ON s.student_id = a.student_id
        WHERE s.student_id = ?
    ''', (id,))
    student = cursor.fetchone()
    
    if student is None:
        return "Student not found", 404
        
    return render_template('update_student.html', student=student)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_student(id):
    db = get_db()
    cursor = db.cursor()
    try:
        # Delete from academic_records first (Foreign Key)
        cursor.execute('DELETE FROM academic_records WHERE student_id = ?', (id,))
        # Delete from students
        cursor.execute('DELETE FROM students WHERE student_id = ?', (id,))
        db.commit()
    except Exception as e:
        db.rollback()
        return f"An error occurred: {e}"
        
    return redirect(url_for('view_students'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
