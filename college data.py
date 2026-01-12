import mysql.connector as a
con=a.connect(host="localhost",user="root",password="24062004",database="college_data")
cursor=con.cursor()

def add_student():
    name=input("Enter the name: ")
    dept=input("Enter Department: ")
    email=input("Enter email: ")
    sql="INSERT INTO students(name,department,email)VALUES(%s,%s,%s)"
    values=(name,dept,email)
    cursor.execute(sql,values)
    con.commit()
    print("Student Added Successfully")

def view_students():
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)
        
def delete_student():
    sid=int(input("Enter student ID to Delete: "))
    cursor.execute("DELETE FROM students WHERE student_id=%s", (sid,))
    con.commit()
    print("Student Deleted")

def add_faculty():
    name=input("Enter Faculty Name: ")
    dept=input("Enter Department: ")
    sub=input("Enter Subject: ")
    sql="INSERT INTO faculty (name,department,subject) VALUES (%s,%s,%s)"
    cursor.execute(sql,(name,dept,sub))
    con.commit()
    print("Faculty Added")
def view_faculty():
    cursor.execute("SELECT * FROM faculty")
    for row in cursor.fetchall():
        print(row)

def add_course():
    cname=input("Enter Course Name: ")
    dept=input("Enter Department: ")
    credits=int(input("Enter Credits: "))
    sql="INSERT INTO courses(course_name,department,credits)VALUES (%s,%s,%s)"
    cursor.execute(sql,(cname,dept,credits))
    con.commit()
    print("Course Added")
def view_courses():
    cursor.execute("SELECT * FROM courses")
    for row in cursor.fetchall():
         print(row)
#-----------MAIN MENU----------------

while True:
    print("\n-------College Management---------")
    print("1. Add student")
    print("2. View students")
    print("3. Delete Student")
    print("4. Add Faculty")
    print("5. View Faculty")
    print("6. Add Course")
    print("7. View Courses")
    print("8. Exit")

    choice=int(input("Enter Choice: "))
    if choice==1:
        add_student()
    if choice==2:
        view_students()
    if choice==3:
        delete_student()
    if choice==4:
        add_faculty()
    if choice==5:
        view_faculty()
    if choice==6:
        add_course()
    if choice==7:
        view_courses()
    if choice==8:
        print("Thank You")
        break
    else:
        print("Invalid Choice")
        