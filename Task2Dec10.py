'''
Q2. Separate Students Course-Wise into Different Tables
Question:

Write a Python program to fetch all student records from the students table and distribute them into separate tables based on their course names.

Requirements:
1. Connect to the MySQL database.
2. Fetch all records from the students table.
3. Check the course_name of each student.
4. Insert students into the respective tables:

Course Name	        Destination Table
Python              python_students
Data Analytics	    data_analytics_students
Data Science	    data_science_students
Power BI            power_bi_students

5. Insert the complete student record into the respective table.
6. Handle duplicate records using exception handling.
7. Commit all changes to the database.
'''

from mysql import connector

conn = connector.connect(
        user = '****',
        password = '****',
        host = '*********',
        port = '****',
        db = 'dn_student_db'
    )

cursor = conn.cursor(dictionary=True)
cursor.execute("select * from students")
all_records = cursor.fetchall()
try:
    for record in all_records:
        if record['course_name'] == 'Python':
            values = tuple(record.values())
            query = "insert into python_students values(%s,%s,%s,%s,%s)"
            cursor.execute(query,values)

        elif record['course_name'] == 'Data Analytics':
            values = tuple(record.values())
            query = "insert into data_analytics_students values(%s,%s,%s,%s,%s)"
            cursor.execute(query,values)

        elif record['course_name'] == 'Data Science':
            values = tuple(record.values())
            query = "insert into data_science_students values(%s,%s,%s,%s,%s)"
            cursor.execute(query,values)

        else:
            values = tuple(record.values())
            query = "insert into power_bi_students values(%s,%s,%s,%s,%s)"
            cursor.execute(query,values)
    conn.commit()
    print("Data added succefully !")

except connector.errors.IntegrityError:
        print("duplicate records")
