import numpy as np
sales = np.array([
    [100, 120, 340, 160, 135],
    [142, 150, 153, 163, 115],
    [104, 140, 330, 190, 215],
    [100, 120, 340, 160, 135]
])
print(sales)

products = np.array(["Laptop","mouse","keyboard","CPU"])
print(products)

#total sales per product
total_sales = sales.sum(axis=1)
print(total_sales)

#average sales
daily_avg = sales.mean(axis=1)
print(daily_avg)

#best selling product
print(products[np.argmax(total_sales)])

