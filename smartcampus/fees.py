def calculate_fee():

    tuition=50000

    lab=3000

    library=2000

    total=tuition+lab+library

    scholarship=int(
        input("Scholarship amount: ")
    )

    final=total-scholarship

    print("Total Fee:",total)

    print("Final Fee:",final)
