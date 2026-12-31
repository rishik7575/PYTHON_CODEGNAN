


import pandas as pd

df = pd.read_csv(r"C:\Users\Rishik\Downloads\Titanic-Dataset.csv")


print(df.head())

print(df.head(10))

print(df.tail())

print(df.tail(10))

print(df.shape) #no of rows and columns
print(df.shape[0]) #no of rows
print(df.shape[1]) #no of columns

print(df.columns) #no of columns
print(df.dtypes) #data types

#dataset info
print(df.info())

#statistical info about numerical columns
print(df.describe())

#statistical data about all columns
print(df.describe(include='all'))

"""Understanding unique values

Unique() - it returns actual unique values

nunique() - it returns count

value_counts() - it tells how frequently each value occurs
"""

#Unique passenger classes
print(df['Pclass'].unique())
print("------------")
#No. of union Passenger classes
print(df['Pclass'].nunique())
print("------------")
#Unique genders
print(df['Sex'].unique())
print("------------")
#count passenger by genders
print(df['Sex'].value_counts())
print("------------")
#count survived passengers- surviver rate
print(df['Survived'].value_counts())
print("------------")
#Percentage distribution
print(df["Sex"].value_counts(normalize = True) * 100)

#selecting multiple columns

print(df[['Name', 'Survived', 'Age', 'Sex']])

"""Filtering data-extracting rows based on conditions"""

#passengers older than 30
print(df[df['Age'] > 30])

print(df["Age"] > 30)

#passengers older than 10
print(df[df['Age'] > 10])

#Passneger who survived
print(df[df['Survived'] == 1])

#Find male passengers
print(df[df['Sex'] == 'male'])

#multiple conditions

#female passengers who survived

print(df[(df['Sex'] == 'female') & (df['Survived'] == 1)])

#male passengers older than 40

print(df[(df['Sex'] == 'male') & (df['Age'] > 40)])

# passengers who survived or were younger than 18
print(df[
    (df['Age'] < 18) |
    (df['Survived'] == 1)
])

#passengers belong to first or second class
print(df["Pclass"].isin([1, 2]))

"""#loc and iloc - imp for data selection

loc- lable based selection

iloc- position based selection
"""

#select rows with index 0
print(df.loc[0])

#select multiple rows
print(df.loc[0:5])

#select multiple rows
print(df.loc[0:5, ["Name", "Age", "Pclass"]])

#SELecting female passengers dismplaying thir names, ages

print(df.loc[df['Sex'] == 'female', ['Name', 'Age']])

"""#Working on iloc"""

print(df.iloc[0:5])

print(df.iloc[1:5])

#first 5 rows and first 3 columns
print(df.iloc[0:5, 0:3])

#print all rows, first 5 columns
print(df.iloc[:, 0:5])

#method 1: Exact name matching
result = df[df["Name"] == "Braund, Mr. Owen Harris"]
print(result)

"""#Adding new column"""

#Add a new column
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
print(df[["Name", "SibSp", "Parch", "FamilySize"]])

#Add a column indicating whether passenger is adult
df["isAdult"] = df["Age"] >= 18
print(df[["Name", "Age", "isAdult"]])

"""#Deleting and renaming columns"""

#delete one column
df.drop(columns = ["Ticket"],inplace = True)

#delete multiple columns
df.drop(columns = ["Cabin", "Embarked"], inplace = True)

df.rename(
    columns = {
        "Pclass": "PassengerClass"
        },
    inplace = True
  )

print(df.head())
print(df.shape)

"""#Sorting Data"""

#sort by age in ascending order
print(df.sort_values(by = "Age"))

#Sort by age in ascending order
print(df.sort_values(by = "Age", ascending = False))

#Sort by multiple values
print(
    df.sort_values(
        by = ["PassengerClass", "Fare"],
        ascending = [True, False]
        )
    )

"""#Missing Values"""

#check missing values
print(df.isnull())

#Check missing values in each column
print(df.isnull().sum())

#check missing values in age
print(df["Age"].isnull().sum())

#check rows where age is missing
print(df[df["Age"].isnull()])

"""#Remove missing values"""

#remove rows where any column has missing values
df_drop_all = df.dropna()

#remove rows where age is missing
df_drop_age = df.dropna(subset = ["Age"])

#Remove columns containing missing values
df_drop_columns = df.dropna(axis = 1)

print(df_drop_all.shape)

"""#Fill missing values"""

#fill missing values of age with mean
df["Age"] = df["Age"].fillna(df["Age"].mean(), inplace = True)

# Restore 'Cabin' from the original CSV by reading it again, and fill missing values with a label
import pandas as pd

original_df = pd.read_csv(r"C:\Users\Rishik\Downloads\Titanic-Dataset.csv")
df['Cabin'] = original_df['Cabin'].fillna('Unknown')

# Display the unique Cabin values to confirm the fill
print(df['Cabin'].value_counts().head())

df["SibSp"] = df["SibSp"].fillna("Unknown")

print(df.isnull().sum())

"""#Duplicate Values"""

#check duplicate rows
print(df.duplicated())

#Count duplicate values
print(df.duplicated().sum())

"""#Replacing Values"""

#replacing male as M and female with F
df["Sex"] = df["Sex"].replace({"male": "M", "female": "F"})
print(df["Sex"].value_counts())

df['Survived'] = df['Survived'].replace({0: 'No', 1: 'Yes'})
print(df['Survived'].value_counts())

"""#map() and apply() (Used to transform data)"""

#using map()
#converting survival values into labels
SibSp_map = {0: "No", 1: "Yes"}
df["SibSpStatus"] = df["SibSp"].map(SibSp_map)
print(df[["SibSp", "SibSpStatus"]].head())

print(df)

"""#Using Apply"""

# Restore 'Age' from the original DataFrame to fix the 'None' issue
df["Age"] = original_df["Age"]

# Correctly fill missing Age values with the mean without using inplace=True on assignment
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Categorize passengers by Age safely
def age_category(age):
    import pandas as pd
    if pd.isna(age):
        return "Unknown"
    elif age < 18:
        return "Minor"
    elif age < 60:
        return "Adult"
    else:
        return "Senior"

df["AgeCategory"] = df["Age"].apply(age_category)

# Display results
print(df[["Name", "Age", "AgeCategory"]].head(10))

"""#String Operations"""

#Converting names to upper case
df["Name"] = df["Name"].str.upper()
print(df["Name"].head)

#Converting names to lower case
df["Name"] = df["Name"].str.lower()
print(df["Name"].head)

#For first name capital
df["Name"] = df["Name"].str.title()
print(df["Name"].head)

#Removing spaces befor names
df["Name"] = df["Name"].str.strip()
print(df["Name"].head)

print(df["Name"].str.contains("mr", na=False))

"""#GroupBY and aggregation"""

#Average age by gender
print(df.groupby("Sex")["Age"].mean())

#Average fare by Passenger class
print(df.groupby("PassengerClass")["Fare"].mean())

#Total passengers by gender
print(df.groupby("Sex")["Name"].count())

"""Statistical operations"""

##Average age
print(df["Age"].mean())

#MIn age
print(df["Age"].min())

#min fare
print(df["Fare"].min())

#total fare
print(df["Fare"].sum())

"""#Creating a new database"""

data = {
    "Name": ["S", "R", "A"],
    "Age":[20,22,21],
    "Salary":[30000, 25000, 20000]
}
new_df = pd.DataFrame(data)
print(new_df)

#Save as CSV
df.to_csv("cleaned_titanic.csv", index = False)

#Save as excel
df.to_excel("cleaned_titanic.xlsx", index = False)

#Save as JSON
df.to_json("cleaned_titanic.json", orient = "records", indent = 4)

"""#Introduction to Matplotlib
Matplotlib is a library used for data visualization. It helps to convert raw data into visual representation such as bar charts, line graphs, histograms, scatter plots, pie charts and doun charts

#Why do we use this??
1. Data analysis
2. Comparing diff categories
3. understanding trends over time
4. Identifying patterns in dataset
5. Finding data distributions
6. Presenting business Reports
"""


