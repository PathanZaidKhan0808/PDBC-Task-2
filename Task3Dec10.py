'''
Q3. Calculate Remaining Fees and Store in a Separate Table
Question:

Write a Python program to fetch all student records from the students table, calculate their remaining fees, and insert students who have pending fees into a separate table named r_fees.

Requirements:
1. Connect to the MySQL database.
2. Fetch all records from the students table.
3. Calculate remaining fees using:
Remaining Fees = Total Fees - Paid Fees
4. Check whether remaining fees are greater than zero.
5. If remaining fees are greater than zero, insert the following details into the r_fees table:
   - Registration Number
   - Student Name
   - Course Name
   - Remaining Fees
6. Ignore students whose remaining fees are zero.
7. Handle duplicate records using exception handling.
8. Commit the changes to the database.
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
        rfees = record['total_fees'] - record['paid_fees']
        # print(rfees)
        if rfees > 0:
            values = (record['reg_no'],record['student_name'],record['course_name'],rfees)
            query = "insert into r_fees values(%s,%s,%s,%s)"
            cursor.execute(query,values)

    conn.commit()
    print("Data added Successfully!")

except connector.errors.IntegrityError:
        print("duplicate records")
