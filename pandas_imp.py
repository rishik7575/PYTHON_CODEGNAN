import pandas as pd

df = pd.read_csv(r"Titanic-Dataset.csv")

# #Unique passenger classes
# print(df['Pclass'].unique())
# #No. of union Passenger classes
# print(df['Pclass'].nunique())
# #Unique genders
# print(df['Sex'].unique())
# #Count passengers by gender
# print(df['Sex'].value_counts())
# #Count surviveal rates
# print(df["Survived"].value_counts())
# #Percentage distribution
# print(df["Sex"].value_counts(normalize=True)*100)


