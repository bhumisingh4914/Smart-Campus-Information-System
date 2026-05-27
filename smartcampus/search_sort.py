students=[
    {
        "id":"101",
        "name":"bhumi singh",
        "branch":"cse",
        "semester":"2nd semester"
    }
]

def search_student():

    sid=input("Enter ID: ")

    for s in students:

        if s["id"]==sid:

            print(s)

def sort_name():

    sorted_students=sorted(
        students,
        key=lambda x:x["name"]
    )

    print(sorted_students)

search_student()
sort_name()