import pandas as pd
df = pd.read_csv("wine.data")
print(df.head())   # shows first 5 rows

 # shows columns, data types, and non-null counts
print(df.info()) 

# summary statistics for numeric columns
print(df.describe())  

 #  missing values per column
print(df.isnull().sum())

df_cleaned = df.dropna()




