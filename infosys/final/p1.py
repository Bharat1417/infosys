#Creating a Pandas Series
import pandas as pd

data = [10, 20, 30, 40, 50]
s = pd.Series(data)
#print(s,'/n')

#series custom index
marks = [85, 90, 78, 92]
students = ['Alice', 'Bob', 'Charlie', 'David']

s = pd.Series(marks, index=students)
#print(s)

#accessing
'''print(s['Alice'])      # Access by label
print(s[2])            # Access by position
print(s[['Bob', 'David']])  # Multiple values'''

#head tail
s = pd.Series(range(1, 21))

#print(s.head())   # First 5 elements
#print(s.tail())   # Last 5 elements



#DATAFRAMES
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [23, 25, 22, 24],
    'Marks': [85, 90, 78, 92]
}

df = pd.DataFrame(data)
#print(df)
'''
#accessing df
print(df['Name'])          # Single column
print(df[['Name', 'Marks']])  # Multiple columns
print(df.iloc[1])          # Row by index position
print(df.loc[2, 'Marks'])  # Specific cell
'''
'''
#min max
print(df.describe())         # Summary of numeric data
print(df['Marks'].mean())    # Average marks
print(df['Marks'].max())     # Highest marks
'''

#1d array
import numpy as np

arr1 = np.array([10, 20, 30, 40, 50])
print(arr1)

#accessing
#print(arr1[0])   # First element → 10
#print(arr1[2])   # Third element → 30
#print(arr1[-1])  # Last element → 50

#2d arrauy
import numpy as np

arr2 = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

#print(arr2)

#accessing
#print(arr2[0, 0])   # Row 0, Col 0 → 10
#print(arr2[1, 2])   # Row 1, Col 2 → 60
print(arr2[2])      # Entire third row → [70 80 90]
