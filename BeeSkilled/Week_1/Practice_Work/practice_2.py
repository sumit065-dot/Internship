import pandas as pd

data = { 'Name': ['A', 'R', 'S', 'T'], 'Math': [85, None, 78, 95],'Science': [80, 88, None, 92] }

df = pd.DataFrame(data)

print("Before handling missing values:")
print(df)

df['Math'] = df['Math'].fillna(df['Math'].mean())
df['Science'] = df['Science'].fillna(df['Science'].mean())

print("\nAfter handling missing values:")
print(df)