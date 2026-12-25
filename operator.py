import pandas as pd
students={"Name":["Ali", "Sara", "Omar"], "Age":[21, 19,20], "Marks":[99, 69,76]}
students=pd.DataFrame(students)
students["Marks"]=students["Marks"]+5
print(students)
print("\n")
