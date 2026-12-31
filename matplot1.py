# import matplotlib.pyplot as plt

# """matplotlib is a main library

# Pyplot provides functions to create charts

# plt is an alias used to write shorter code

# #Important matplotlib functions
# plt.plot()- it creates line chart

# plt.bar()- it creates a vertical bar chart

# plt.barh()- it creates a horizontal bar chart

# plt.hist()- creates a histogram

# plt.scatter()- creates a scatter plot

# plt.pie()- it creates a pie chart

# plt.title()- add chart title

# plt.xlabel()- adds x-axis label

# plt.ylabel()- adds y-axis label

# plt.legend()- displays legend

# plt.grid()- displays grid lines

# plt.show()- displays the chart

# plt.savefig()- saves the chart

# #Bar charts using titanic datset
# """

# import pandas as pd

# df = pd.read_csv(r"C:\Users\Rishik\Downloads\Titanic-Dataset.csv")
# print(df)

# survived_counts = df["Survived"].value_counts().sort_index()
# lables = ["Not Survived", "Survived"]
# plt.bar(
#     lables,
#     survived_counts,
#     color = ["red", "Blue"],
#     edgecolor = "Black",
#     width = 0.5)
# plt.title("TItanic Passengers Survived Count")
# plt.xlabel("Survived status")
# plt.ylabel("NO of passengers")
# plt.show()

# """#Passenger count by class"""

# class_count = df["Pclass"].value_counts().sort_index()
# plt.bar(
#     ["First Class", "Second Class", "Third Class"],
#     class_count.values,
#     color = ["gold", "skyblue", "orange"],
#     edgecolor = "black",
#     width = 0.5
# )
# plt.title("Passengers in each Class")
# plt.xlabel("Passenger Class")
# plt.ylabel("No of passengers")
# plt.show()

# """#Horizontal bar chart
# Horizontal bar chart represents categorical data using horizontal rectangual bars

# #main diff btw horizontal, bar

# bar() - creates vertical bars

# barh() - creates horizontal bars
# """

# #Male and female passengers
# gender_count = df["Sex"].value_counts()
# plt.barh(
#     gender_count.index, #represents category name
#     gender_count.values, #represents numerical value corresonding to each category
#     color = ["orange", "lightblue"],
#     edgecolor = "black",
#     height = 0.5
# )
# plt.title("Male and Female Passenger Count")
# plt.xlabel("No of passengers")
# plt.ylabel("Gender")
# plt.show()

# """#Histogram

# freq distribution of the numerical data

# it groups numerical values into intervals called bins
# """

# plt.hist(
#     df["Age"].dropna(),
#     bins = 10,
#     color = "purple",
#     edgecolor = "black",
#     alpha = 0.7
# )
# plt.title("Age Distribution of Passengers")
# plt.xlabel("Age")
# plt.ylabel("No of passengers")
# plt.show()

# """#Line PLot

# Line plot is a plot which is displays data points connected by straight lines.

# IT is used to identify trnds and changes across the data.
# """


# Load the Titanic dataset

import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('/content/Titanic-Dataset.csv')

# Calculate average fare per passenger class (using correct capitalized column names)
average_fare = df.groupby('Pclass')['Fare'].mean()

# Plot the line chart
plt.plot(
    average_fare.index,
    average_fare.values,
    color='blue',
    marker='o',
    linestyle='-',
    linewidth=2,
    markersize=8
)
plt.title('Average Fare for Each Passenger Class')
plt.xlabel('Passenger Class')
plt.ylabel('Average Fare')
plt.grid(True)
plt.show()