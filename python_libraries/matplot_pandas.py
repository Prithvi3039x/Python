import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("python_libraries/sales.csv")

# print(df.head())
df["Revenue"] = df["Quantity"] * df["Price"]
# print(df["Revenue"])

cat_revenue = df.groupby("Category")["Revenue"].sum()
# print(cat_revenue)

# cat_revenue.plot(
#     kind="bar",
#     color="skyblue",
#     edgecolor="black"
# )
# plt.title("Category wise revenue")
# plt.xlabel("Category")
# plt.ylabel("Revenue")
# plt.xticks(rotation=30)
# plt.show()

cat_qty = df.groupby("Category")["Quantity"].sum()
# plt.pie(
#     cat_qty,
#     labels=cat_qty.index,
#     autopct="%1.3f%%",
#     startangle=30,
#     # explode=2
# )
# plt.title("Category wise quantity sold")
# plt.show()

# plt.hist(
#     df["Price"],
#     bins=6,
#     color="black",
#     edgecolor="gold"
# )

# plt.title("Distribution of product pirce")
# plt.xlabel("Product price")
# plt.ylabel("no. of Product")
# plt.show()

# plt.scatter(
#     df["Quantity"],
#     df["Revenue"],
#     color="orange",
#     s=100
# )
# plt.title("Quantity vs Revenue")
# plt.xlabel("Quantity")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()

plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="#0062FF",
    marker="*"
)
plt.title("Revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
# plt.grid(True)
plt.show()
