import json

students=[
    {
        "id":"101",
        "name":"bhumi singh",
        "branch":"cse",
        "semester":"2nd semester"
    }
]

def save_data():

    file=open(
        "students.json",
        "w"
    )

    json.dump(
        students,
        file
    )

    file.close()

    print("Data Saved")

def load_data():

    file=open(
        "students.json",
        "r"
    )

    data=json.load(file)

    print(data)

    file.close()

save_data()

load_data()