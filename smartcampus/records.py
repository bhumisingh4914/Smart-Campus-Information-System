records={}

def add_record():

    sid=input("Student ID: ")

    marks=int(input("Marks: "))

    attendance=int(input("Attendance: "))

    cgpa=float(input("CGPA: "))

    records[sid]={
        "marks":marks,
        "attendance":attendance,
        "cgpa":cgpa
    }

    print("Record Added")

def view_records():

    print(records)
