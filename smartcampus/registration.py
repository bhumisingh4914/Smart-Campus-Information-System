students=[]

def register_student():

    sid=input("Enter ID: ")
    name=input("Enter Name: ")
    branch=input("Branch: ")
    semester=input("Semester: ")

    student={
        "id":sid,
        "name":name,
        "branch":branch,
        "semester":semester
    }

    students.append(student)

    print("Student Added")

def display_students():

    for s in students:
        print(s)
