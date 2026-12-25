import pandas as pd
students={"Name":["Ali", "Sara", "Omar"], "Age":[21, 19,20], "Marks":[99, 69,76]}
students=pd.DataFrame(students)
print(students)
print("\n")
print(students[students["Marks"]>80]) 
print(students[students["Age"]>19])