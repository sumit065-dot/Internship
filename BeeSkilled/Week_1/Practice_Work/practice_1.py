import pandas as pd

data = { 'Name': ['Amit', 'Rahul', 'Sunil', 'Priya'], 'Age': [20, 21, 19, 20], 'Math': [85, 90, 78, 95], 'Science': [80, 88, 75, 92] }

df = pd.DataFrame(data)

print(df)