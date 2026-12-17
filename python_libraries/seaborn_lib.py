import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset('tips')
# print(tips[:5])

# total_bill_np = tips["total_bill"].to_numpy()
# tip_np = tips["tip"].to_numpy()
# print("Numpy array - total bill : tips[:10])
# print(tips[:10])


missing_total_bill = tips["total_bill"].isna().sum()
missing_tip = tips["tip"].isna().sum()

print("Missing total bill values : ",missing_total_bill)
print("Missing tip values : ",missing_tip)
print()


median_tip = tips["tip"].median()
tips["tip"] = tips["tip"].fillna(median_tip)

print("Median tips :",median_tip)
print("Missing tip values after filling :",tips["tip"].isna().sum())
print()


tips["tip_percent"] = (tips["tip"] / tips["total_bill"]) * 100
tips["tip_rank"] = tips["tip_percent"].rank(ascending=False)

print("Top 5 ranked customers by tip percentage : ")
print(tips[["total_bill","tip","tip_percent","tip_rank"]].head())
print()


plt.figure(figsize=(8,6))
plt.scatter(tips["total_bill"],tips["tip"])
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.title("Scatter plot: Total bill vs Tip")
plt.grid(True)
plt.show()

