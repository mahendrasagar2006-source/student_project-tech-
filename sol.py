import pandas as pd
df = pd.read_csv("C:/Users/U Mahendra/OneDrive/Documents/student_project(tech)/student_records.csv")
assert df["RollNo"].is_unique, "Duplicate student identifiers"
c1=df[(df["Attendance"] < 75 ) & (df["Backlogs"] ==0 ) & df["Marks"] >=60]
print(c1)
