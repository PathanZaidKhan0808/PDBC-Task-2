'''
Q1. Insert Python Students into a Separate Table
Question:

Write a Python program to fetch all student records from the students table and insert only Python course students into a separate table named python_students.

Requirements:
1. Connect to the MySQL database.
2. Fetch all records from the students table.
3. Check each student's course_name.
4. If the course name is Python, insert that student's complete record into the python_students table.
5. Handle duplicate records using exception handling.
6. Commit the changes to the database.
'''

from mysql import connector

# ------- DATABASE CONNECTION -------
def get_connector():
    conn = connector.connect(
        user = '****',
        password = '****',
        host = '*********',
        port = '****',
        db = 'dn_student_db'
    )
    return conn

def add_python_students():
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select * from students")
    all_records = cursor.fetchall()

    try:
        for record in all_records:
            if record['course_name'] == 'Python':
                values = tuple(record.values())
                query = "insert into python_students values(%s,%s,%s,%s,%s)"
                cursor.execute(query,values)
        conn.commit()
        print("Data added succefully!")
    except connector.errors.IntegrityError:
        print("duplicate records")

add_python_students()
