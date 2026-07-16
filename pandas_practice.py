import pandas as pd
import numpy as np

df=pd.read_csv('sales_data.csv',index_col="OrderID")
print(df.head())

print("\nDataset Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
print("\nData Types:")
print(df.dtypes)
print("\nFirst Five Rows:")
print(df.head())
print("\nDataset Information:")
df.info()
print("\nStatistical Summary:")
print(df.describe(include="all"))


print(df[['Product']])
#count missing values in each column
print(df.isnull().sum())
# Replace missing discount with 0
median_discount = df["Discount"].median()
df["Discount"].fillna(median_discount, inplace=True)
print("\nDataset After Handling Missing Values:")
print(df)
df["Discount"] = df["Discount"].fillna(0)
print("\nDataset After Handling Missing Values:")
print(df)

print("#------------------------------------------------#")
print("Add a new transaction to the CSV file.")
print("#------------------------------------------------#")
#Add a new row to the DataFrame (temporarily in memory)
new_transaction = {
    "OrderID": 1009,
    "Product": "Keyboard",
    "Category": "Electronics",
    "Region": "South",
    "Quantity": 3,
    "UnitPrice": 1200,
    "Discount": 0.05
}
df.loc[1009] = new_transaction
""
print(df)
#Save that new row back into the CSV file (permanently).
new_df = pd.DataFrame([new_transaction])
df=pd.concat([df,new_df],ignore_index=True)
print(df)

print("#------------------------------------------------#")
print("Renaming unit_price to Sales.")
print("#------------------------------------------------#")

df=df.rename(columns={"UnitPrice": "Sales"})
print(df.head())


print("#------------------------------------------------#")
print("Find all products with sales above ₹10,000. sql:select Product,Category from sales_data where Sales>10000;")
print("#------------------------------------------------#")
print(df.loc[df["Sales"]>10000,['Product','Category']])

print("#------------------------------------------------#")
print("WORKING WITH ORDER BY ==>sql:select Product,Category from sales_data order by Sales desc;")
print("Here we used sort_values() it is dataframe we cant use loc before it because loc accepts rows or cols")
print("#------------------------------------------------#")
print(df.sort_values(by='Sales', ascending=False).loc[:, ['Product','Category']])

print("#------------------------------------------------#")
print("FOR &(and) |(or) operation in pandas () is imp to use for each condition")
print("#------------------------------------------------#")
print(df.loc[(df["Sales"]>10000) & (df["Category"]=="Electronics"),['Product','Category']])

print("#------------------------------------------------#")
print("GROUP BY OPERATION IN PANDAS")
print("#------------------------------------------------#")
print(df.groupby("Category").size())
print(df.groupby("Category")["Sales"].sum())#using sum() to get total sales for each category
print(df.groupby("Category")["Sales"].mean())#using mean() for avg()
print(df.groupby(["Category","Region"])["Sales"].sum())
print("USING agg() to get multiple aggregations at once")
print(
    df.groupby("Category").agg({
        "Quantity": "sum",
        "Sales": ["mean", "max", "min"]
    })
)
print("Using having clause in pandas")
grp=df.groupby(["Category","Region"])["Quantity"].sum()
print(grp[grp>10])

print("#------------------------------------------------#")
print("Using GROUPBY+WHERE")
print("#------------------------------------------------#")
#SELECT Category,SUM(Quantity)FROM salesWHERE Region='South' GROUP BY Category;
print(
    df[df["Region"]=="South"].groupby("Category")["Quantity"].sum()
)

print("Calculate average sales by region.")
print(df.groupby("Region")['Sales'].mean())

print(df.head())
print("#------------------------------------------------#")
print("PIVOT TABLE IN PANDAS")
print("Build a pivot table for region and category.")
print("#------------------------------------------------#")
print(
    pd.pivot_table(df,
                   index="Region",
                   columns="Category",
                   values="Sales",
                   aggfunc="sum"
                   )
)

print("#------------------------------------------------#")
print("REMOVING OUTLIERS WITH QUANTILE METHOD")
print("#------------------------------------------------#")
Q1 = df["Sales"].quantile(0.25)

Q3 = df["Sales"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR

upper = Q3 + 1.5 * IQR

outliers = df[
    (df["Sales"] < lower) |
    (df["Sales"] > upper)
]
#print(outliers)

quantity_array = np.array(df["Quantity"])
price_array = np.array(df["Sales"])
discount_array = np.array(df["Discount"])
print("\nQuantity NumPy Array:")
print(quantity_array)

gross_sales_array = quantity_array * price_array
discount_amount_array = gross_sales_array * discount_array
net_sales_array = gross_sales_array - discount_amount_array

df["GrossSales"] = gross_sales_array
df["DiscountAmount"] = discount_amount_array
df["NetSales"] = net_sales_array


increased_price_array = price_array * 1.05
print("\nUnit Prices After 5 Percent Increase:")
print(increased_price_array)

print("\nNumPy Sales Statistics")
print("Total Net Sales:", np.sum(net_sales_array))
print("Average Net Sales:", np.mean(net_sales_array))
print("Median Net Sales:", np.median(net_sales_array))
print("Maximum Net Sales:", np.max(net_sales_array))
print("Minimum Net Sales:", np.min(net_sales_array))
print("Standard Deviation:", np.std(net_sales_array))


print("#------------------------------------------------#")
print("np.where() as the NumPy equivalent of an if-else statement.")
print("#------------------------------------------------#")
# np.where
sales_category_array = np.where(
    net_sales_array >= 50000,
    "High Value",
    "Regular Value"
)
df["SalesCategory"] = sales_category_array
print("\nDataset with Calculated Columns:")
#print(df)

total = df["Sales"].sum()

df["Contribution %"] = (
    df["Sales"] / total
) * 100
print(df)


print("Export the final processed dataset to CSV.")
df.to_csv("final_sales_report.csv", index=False)