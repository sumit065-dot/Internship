
import pandas as pd
import numpy as np

df = pd.read_excel("StudentsPerformance.xlsx")

df = df.dropna(how='all')

print("=" * 60)
print("ENGINEERING STUDENT PERFORMANCE ANALYSIS")
print("=" * 60)

print("\n1. FIRST FIVE RECORDS")
print(df.head())

print("\n2. DATASET INFORMATION")
df.info()

print("\n3. DATASET SHAPE")
print(df.shape)

print("\n4. MISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

for col in df.select_dtypes(include='object').columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

for col in df.select_dtypes(include=np.number).columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].median())

print("\n5. MISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

numeric_cols = df.select_dtypes(include=np.number).columns

print("\n6. MEAN")
print(df[numeric_cols].mean().round(2))

print("\n7. MEDIAN")
print(df[numeric_cols].median().round(2))

print("\n8. MODE")
print(df[numeric_cols].mode().iloc[0])

print("\n9. MAXIMUM VALUES")
print(df[numeric_cols].max())

print("\n10. MINIMUM VALUES")
print(df[numeric_cols].min())

print("\n11. BRANCH-WISE STUDENT COUNT")
print(df['Branch'].value_counts())

print("\n12. GENDER DISTRIBUTION")
print(df['Gender'].value_counts())

print("\n13. CATEGORY DISTRIBUTION")
print(df['Category'].value_counts())

print("\n14. BRANCH-WISE AVERAGE CGPA")
print(df.groupby('Branch')['CGPA'].mean().round(2))

print("\n15. BRANCH-WISE AVERAGE GPA 1")
print(df.groupby('Branch')['GPA 1'].mean().round(2))

print("\n16. TOP 10 STUDENTS BY CGPA")
print(df.sort_values(by='CGPA', ascending=False)[
    ['Branch', 'Gender', 'CGPA', 'Rank']
].head(10))

print("\n17. STUDENTS WITH BACKLOGS")
print(df[df['Ever Back'] > 0][
    ['Branch', 'CGPA', 'Current Back', 'Ever Back']
].head(10))

print("\n18. AVERAGE ACADEMIC PERFORMANCE")
gpa_cols = ['GPA 1', 'GPA 2', 'GPA 3', 'GPA 4', 'GPA 5', 'GPA 6']

df['Average GPA'] = df[gpa_cols].mean(axis=1)

print(df['Average GPA'].mean().round(2))

print("\n19. TOP 10 STUDENTS BY AVERAGE GPA")
print(df.sort_values(
    by='Average GPA',
    ascending=False
)[['Branch', 'Average GPA', 'CGPA']].head(10))

print("\n20. NUMPY CALCULATIONS")
print("Average CGPA:", round(np.mean(df['CGPA']), 2))
print("Maximum CGPA:", np.max(df['CGPA']))
print("Minimum CGPA:", np.min(df['CGPA']))
print("Standard Deviation:", round(np.std(df['CGPA']), 2))

df.to_csv("cleaned_student_marks.csv", index=False)

summary = df[numeric_cols].describe().round(2)

summary.to_excel("Student_Analysis_Report.xlsx")

print("PROJECT COMPLETED SUCCESSFULLY!")
print("Cleaned dataset saved successfully.")
print("Analysis report saved successfully.")

