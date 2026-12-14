import pandas as pd
data = {
    "Name" : ["Prithvi","Vaibhav","Atharv","Shruti","Abhilasha"],
    "Python" : [15,43,44,75,72],
    "DSA" : [45,35,86,98,12],
    "DBMS" : [56,89,57,63,72],
    "NT" : [78,85,96,88,82]
}
df = pd.DataFrame(data)
# print(df.shape)
# print(df.columns)
# print(df.index)
# print(df.size)
# print(df.dtypes)

# selecting rows and columns
# selecting 1 column
print(df["Name"])

# select multiple columns at a time
print(df[["Name","Python","DSA"]])

# selecting rows
print(df.loc[0])
print(df.loc[1:3])

### Basic Operations on Dataframe
# adding a new column

df["Total"] = df["Python"] + df["DSA"] + df["DBMS"] + df["NT"]
print(df)
print(df.shape)

# calculate average
df["Average"] = df[["Python","DSA","DBMS","NT"]].mean(axis=1)
print(df)
print(df.shape)

# rename a column
df.rename(columns={"NT":"Net Tech"},inplace=True)
print(df)

# delete a column
df.drop(columns={"Average"},inplace=True)
print(df)