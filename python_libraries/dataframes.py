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
# print(marks.mean(axis = 0)) #columns wise approach
# print(marks.mean(axis = 1)) #row wise approach
df["Average"] = df[["Python","DSA","DBMS","NT"]].mean(axis=1)
print(df)
print(df.shape)

# rename a column
df.rename(columns={"NT":"Net Tech"},inplace=True)
print(df)

# delete a column
df.drop(columns={"Average"},inplace=True)
print(df)


#Working with csv using pandas
df = pd.read_csv("python_libraries/sales.csv")
print(df)

# exploring and understanding dataset
# display first five records
print(df.head())

# display last five records
print(df.tail())

#Check the number of rows and columns
print(df.shape)

# understand column datatype and not null values
print(df.info())

# statistical summary of the dataset
print(df.describe())

# unique category
print(df["Category"].unique())

# count the occurence of each unique category
print(df["Category"].value_counts())

# filtering and sorting
exp_prod = df[df["Price"]>100]
print(exp_prod)

# filtering and sorting based on multiple conditions
result = df[
    (df["Category"] == "Electronics") &
    (df["Price"] > 50)
]

# sort the products by price
sorted_df = df.sort_values(
    by="Price",
    ascending=False
)
print(sorted_df)

sorted_df = df.sort_values(
    by=["Price","Category"],
    ascending=[False,True]
)
print(sorted_df)

#Handling missing values and duplicate data
# data = {
#     "Name" : ["Rohan","Harshita","Chitra","Rohan","Ameya","Chitra"],
#     "Marks" : [85,75,None,85,None,74],
#     "Attendance" : [72,56,None,85,72,None]
# }

# df = pd.DataFrame(data)
# print(df)

# # identify missing values
# print(df.isnull())

# # count the missing values column wise
# print(df.isnull().sum())

# # remove records containing missing values
# clean = df.dropna()
# print(clean)

# # fill the missing values
# df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
# df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
# print(df)

# # identify duplicate records
# print(df.duplicated(subset=["Name"]))

df["Revenue"] = df["Quantity"] * df["Price"]
print(df)

# create category based on price
df["Price_Category"] = df["Price"].apply(
    lambda x: "Premium" if x > 100
    else "Medium" if x >= 30
    else "Budget"
)

print(df[["Product","Price","Price_Category"]])
print("\n")
df["Discount"] = df["Price"] * 0.10
df["Disc_Price"] = df["Price"] - df["Discount"]
print(
    df[[
        "Product",
        "Price",
        "Discount",
        "Disc_Price"
    ]]
)
print("\n")

disc_rates = {
    "Electronics" :0.10,
    "Furniture" : 0.15,
    "Office Supplies" : 0.15,
    "Stationery" : 0.08
}

df["Discount_Rate"] = df["Category"].map(disc_rates)
df["Final_Price"] = (df["Price"] * (1-df["Discount_Rate"]))

print(
    df[[
        "Product",
        "Category",
        "Price",
        "Discount_Rate",
        "Final_Price"
    ]]
)
print("\n")

# calculate the revenue categorywise
category_sales = df.groupby("Category")["Revenue"].sum()
print(category_sales)
print("\n")

# calculate total quantity sold by category
category_qty = df.groupby("Category")["Quantity"].sum()
print(category_qty)
print("\n")

# calculate multiple aggregate values
category_report = df.groupby("Category").agg(
    Total_ord = ("OrderID","count"),
    Total_qty = ("Quantity","sum"),
    Total_rev = ("Revenue","sum"),
    Avg_order_revenue = ("Revenue","mean"),
    Avg_unit_price = ("Price","mean") 
)
print(category_report.round(2))
print("\n")
#Overall summary
print("Total Revenue: ", df["Revenue"].sum())
print("Total qty sold: ", df["Quantity"].sum())
print("Average Revenue per order: ", df["Revenue"].mean())
print("Highest Order Revenue: ", df["Revenue"].max())
print("Lowest Order Revenue: ", df["Revenue"].min())
print("Total Orders: ", df["OrderID"].count())

#Concatinating Dataframes
group1 = pd.DataFrame({
    "Name" : ["Swara","Bharat"],
    "Marks" : [85,78]
})

group2 = pd.DataFrame({
    "Name" : ["Charu","Dev"],
    "Marks" : [65,95]
})

combined = pd.concat(
    [group1,group2],
    ignore_index=True
)
print(combined)


students = pd.DataFrame({
    "Rno" : [1,2,3],
    "Name" : ["Ashish","Swara","Bharat"],
})

marks = pd.DataFrame({
    "Rno" : [1,2,3],
    "Python" : [85,78,50],
    "DSA" : [84,88,95],
    "ADBMS" : [94,81,59],
    "IT" : [94,81,59]
})

result = pd.merge(
    students,marks,on="Rno"
)
result2 = pd.merge(
    students,marks,on="Rno",how="outer"
)
result3 = pd.merge(
    students,marks,on="Rno",how="inner"
)
print(result)
print()
print(result2)
print()
print(result3)

##-----------------------Date and Time ---------------##
sensor_data = pd.DataFrame({
    "Date" : [
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-01 12:00",
        "2026-12-02 09:00"
    ],
    "Temperature" : [25,30,31,29,31],
    "Humidity" : [65,60,58,63,61]
})

sensor_data["Date"] = pd.to_datetime(sensor_data["Date"])
print(sensor_data)
print()
sensor_data["Day"] = sensor_data["Date"].dt.day
sensor_data["Hour"] = sensor_data["Date"].dt.hour
sensor_data["Month"] = sensor_data["Date"].dt.month
sensor_data["Year"] = sensor_data["Date"].dt.year
print(sensor_data)

sensor_data["DateOnly"] = sensor_data["Date"].dt.date
daily_avg = sensor_data.groupby(
    "DateOnly"
)["Temperature"].mean()
print(daily_avg)

df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product wise Revenue"
)

sensor_data["Temperature"].plot(
    kind="hist",
    title="Temperature distribution",
    bins=5
)