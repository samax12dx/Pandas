import pandas as pd
import numpy as np
students={"Name":["Ali", "Sara", "Omar"], "Age":[21, 19,20], "Marks":[99, 69,np.nan]}
students=pd.DataFrame(students)
print("\n")
students["Marks"] =students["Marks"].fillna(0)
print(students)
