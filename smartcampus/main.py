from registration import *
from enrollment import *
from records import *
from fees import *
from filemanager import *
from scanner import *

while True:

    print("\n SMART CAMPUS SYSTEM")

    print("1 Register Student")
    print("2 View Students")
    print("3 Enroll Course")
    print("4 View Courses")
    print("5 Add Record")
    print("6 View Records")
    print("7 Calculate Fee")
    print("8 Save Data")
    print("9 Load Data")
    print("10 Scan Files")
    print("11 Exit")

    choice=input("Enter Choice: ")

    if choice=="1":
        register_student()

    elif choice=="2":
        display_students()

    elif choice=="3":
        enroll_course()

    elif choice=="4":
        show_courses()

    elif choice=="5":
        add_record()

    elif choice=="6":
        view_records()

    elif choice=="7":
        calculate_fee()

    elif choice=="8":
        save_data()

    elif choice=="9":
        load_data()

    elif choice=="10":
        scan_files()

    elif choice=="11":
        break