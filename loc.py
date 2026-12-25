import pandas as pd
students={"Name":["Ali", "Sara", "Omar"], "Age":[21, 19,20], "Marks":[99, 69,76]}
students=pd.DataFrame(students)
print("\n")
print(students.loc[students["Marks"]>80])
print("\n")
print(students.loc[2])