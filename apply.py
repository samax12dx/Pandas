import pandas as pd
students={"Name":["Ali", "Sara", "Omar"], "Age":[21, 19,20], "Marks":[99, 69,76]}
students=pd.DataFrame(students)
print("\n")
students["Marks"]=students["Marks"].apply(lambda x:x+5)
print(students)
