import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Create Dataset
data = {
    'Student': ['A','B','C','D','E','F','G','H','I','J'],
    'Math': [85,70,90,60,75,95,55,80,88,65],
    'Science': [80,75,95,65,70,90,60,85,92,68],
    'English': [78,80,85,70,75,95,65,82,88,72],
    'Study_Hours': [5,3,7,2,4,8,1,5,6,3]
}

df = pd.DataFrame(data)

# 2. Display Dataset
print("STUDENT DATASET")
print(df)

# 3. Dataset Information
print("\nDataset Information")
print(df.info())

# 4. Statistical Analysis
print("\nStatistical Summary")
print(df.describe())

# 5. Check Missing Values
print("\nMissing Values")
print(df.isnull().sum())

# 6. Calculate Average Marks
df['Average'] = df[['Math','Science','English']].mean(axis=1)

print("\nStudent Average Marks")
print(df[['Student','Average']])

# 7. Find Topper
topper = df.loc[df['Average'].idxmax()]
print("\nTopper Details")
print(topper)

# 8. Subject Average
print("\nSubject Averages")
print(df[['Math','Science','English']].mean())

# 9. Bar Chart
df[['Math','Science','English']].mean().plot(kind='bar')
plt.title("Average Marks by Subject")
plt.ylabel("Average Marks")
plt.show()

# 10. Histogram
plt.hist(df['Average'], bins=5)
plt.title("Student Average Marks Distribution")
plt.xlabel("Average Marks")
plt.ylabel("Number of Students")
plt.show()

# 11. Scatter Plot
plt.scatter(df['Study_Hours'], df['Average'])
plt.title("Study Hours vs Average Marks")
plt.xlabel("Study Hours")
plt.ylabel("Average Marks")
plt.show()

# 12. Correlation Heatmap
sns.heatmap(df.select_dtypes(include='number').corr(),
            annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()

# 13. Final Result
print("\nFINAL ANALYSIS")
print("Highest Average:", df['Average'].max())
print("Lowest Average:", df['Average'].min())
print("Overall Average:", df['Average'].mean())
