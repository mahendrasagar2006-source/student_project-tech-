import pandas as pd
df = pd.read_csv("C:/Users/U Mahendra/OneDrive/Documents/student_project(tech)/student_records.csv")
assert df["RollNo"].is_unique, "Duplicate student identifiers"
# c1=df[(df["Attendance"] < 75 ) & (df["Backlogs"] ==0 ) & df["Marks"] >=60]
c1 = df[
    (df["Attendance"] < 75) &
    (df["Backlogs"] == 0) &
    (df["Marks"] >= 60)
]
print(c1)
print(
    "All conditions:",
    (
        (df["Attendance"] < 75) &
        (df["Marks"] >= 60) &
        (df["Backlogs"] == 0)
    ).sum()
)
df["status"] = "Normal"
df.loc[df["Marks"] < 40, "status"] = "Fail"
df.loc[(df["Marks"] >=40) & (df["Marks"] <75),"status"] = "Pass"
df.loc[df["status"] == "Normal", "status"] = "Distinction"
print(df[["RollNo", "Name", "Marks", "status"]])