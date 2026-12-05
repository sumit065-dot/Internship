import pandas as pd

data = { 'Math': [70, 80, 90, 80, 100],'Science': [60, 70, 80, 90, 100] }

df = pd.DataFrame(data)

print("Mean:")
print(df.mean())

print("\nMedian:")
print(df.median())

print("\nMode:")
print(df.mode().iloc[0])