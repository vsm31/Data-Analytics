import pandas as pd
import numpy as np

path = "C:\\Users\\mohit\\Desktop\\vsm codes\\python\\student_data.csv"
df = pd.read_csv(path)

print(df.head())

print("shape:", df.shape)

print("columns:", df.columns)

print("missing values",df.isnull().sum())

print("datatypes",df.dtypes)

print(df.describe())

print("\n unique values:")
for col in df.columns:
    print(f'{col}: {df[col].unique()} unique')

print(df.sort_values(by="Marks",ascending=False))

print(df[df["City"] == "mumbai"])

print(df[df["Marks"]>85])

print(df[["Name","Marks"]])


print(df.isnull().sum())

df_cleaned = df.dropna()

df_cleaned.reset_index(drop=True)

print(df_cleaned.head())

print(df.groupby("City")["Marks"].mean())

