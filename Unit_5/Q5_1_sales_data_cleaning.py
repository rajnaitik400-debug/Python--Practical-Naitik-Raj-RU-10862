# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 5
# Question: 5.1

import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
data = [
    [1001,"2026-01-02","North","Electronics","Mouse",3,500],
    [1002,"2026-01-03","South","Home","Lamp",2,800],
    [1003,"2026-01-04","East","Electronics","Keyboard",2,1200],
    [1004,"2026-01-05","West","Fashion","Shirt",5,600],
    [1005,"2026-01-06","North","Home","Chair",1,2500],
    [1006,"2026-01-07","South","Fashion","Shoes",2,1800],
    [1007,"2026-01-08","East","Home","Bottle",4,300],
    [1008,"2026-01-09","West","Electronics","Headphones",1,2200],
    [1009,"2026-01-10","North","Fashion","Jacket",1,3000],
    [1010,"2026-01-11","South","Electronics","Webcam",2,1500],
    [1011,"2026-01-12","East","Fashion","Cap",None,400],
    [1012,"2026-01-13","West","Home","Table",1,None],
    [1013,"2026-01-14","North","Electronics","Speaker",2,1700],
    [1014,"2026-01-15","South","Home","Cushion",3,450],
    [1015,"2026-01-16","East","Fashion","Jeans",2,1100],
]
columns = ["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)  # two intentional duplicate rows
df.to_csv(folder / "sales_raw.csv", index=False)

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
df["Date"] = pd.to_datetime(df["Date"])
print("Cleaned data:")
print(df.to_string(index=False))
print("\\nUsing loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID","Product","Total_Sales"]])
print("\\nUsing iloc (first five rows):")
print(df.iloc[:5])
print("\\nGrouped by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
print("\\nGrouped by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))
print("\\nDescription:")
print(df[["Units_Sold","Unit_Price","Total_Sales"]].describe())
df.to_csv(folder / "sales_cleaned.csv", index=False)
(df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"])
 .to_csv(folder / "region_summary.csv"))
print("Created sales_raw.csv, sales_cleaned.csv and region_summary.csv")
