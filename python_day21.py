#Day 21 - Pandas Data Analysis ( Part - 2 )
#Sorting 
import pandas as pd
data = { 
    "Name:" :["Aung", "Su", "Ma Ma", "Zarni", "Hla"],
    "Age:" :[20,19,22,21,20],
    "Major:" : ["BIS", "SE", "KE", "BIS", "SE"],
    "Marks:" : [75,90,60,85,95]
}

df = pd.DataFrame(data)

sorted_df = df.sort_values(by="Marks")
print(sorted_df)

import pandas as pd

data = {
    "Name": ["Aung", "Su", "Mg Mg", "Zarni", "Hla"],
    "Age": [20, 19, 22, 21, 20],
    "Major": ["BIS", "SE", "KE", "BIS", "SE"],
    "Marks": [75, 90, 60, 85, 95]
}

df = pd.DataFrame(data)