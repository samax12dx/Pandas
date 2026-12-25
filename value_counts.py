import pandas as pd
import numpy as np
students={"Name":["Ali", "Sara", "Omar"], "Age":[21, 19,20], "Marks":[99, 99,88]}
students=pd.DataFrame(students)
print("\n")
print(students)
print(students["Marks"].value_counts()) 

