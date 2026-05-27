import pandas as pd
import matplotlib.pyplot as plt

data={

    "students":[
        "Bhumi",
        "Rahul",
        "Aman",
        "Priya"
    ],

    "marks":[
        100,
        85,
        90,
        95
    ]
}

df=pd.DataFrame(data)

print(df)

print(
    "Average Marks:",
    df["marks"].mean()
)

plt.bar(
    df["students"],
    df["marks"]
)

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Performance")

plt.show()