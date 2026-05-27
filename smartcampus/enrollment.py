enrollments={}

def enroll_course():

    sid=input("Student ID: ")
    course=input("Course Name: ")

    if sid not in enrollments:
        enrollments[sid]=[]

    enrollments[sid].append(course)

    print("Course Added")

def show_courses():

    print(enrollments)
