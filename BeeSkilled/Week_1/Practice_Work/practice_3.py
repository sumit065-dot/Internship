import pandas as pd

data = { 'Name': ['M', 'R', 'N', 'P'], 'Marks': [85, 90, 78, 95] }

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

print("\nAscending Order:")
print(df.sort_values(by='Marks'))

print("\nDescending Order:")
print(df.sort_values(by='Marks', ascending=False))