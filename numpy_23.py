## custom index
import pandas as pd

marks = pd.Series(
    [85,90,75],
    index=["rahul","shankar","srivalli"]
)
print(marks)
print(marks["rahul"])

