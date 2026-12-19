# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 5
# Question Number: 5.1

import pandas as pd


def main():
    data = [
        [1001, "2026-01-01", "North", "Electronics", "Mouse", 3, 500],
        [1002, "2026-01-02", "South", "Stationery", "Notebook", 10, 60],
        [1003, "2026-01-03", "East", "Electronics", "Keyboard", 2, 1200],
        [1004, "2026-01-04", "West", "Furniture", "Chair", 1, 3500],
        [1005, "2026-01-05", "North", "Stationery", "Pen", 20, 15],
        [1006, "2026-01-06", "South", "Electronics", "Headphones", 2, 1800],
        [1007, "2026-01-07", "East", "Furniture", "Desk", 1, 6000],
        [1008, "2026-01-08", "West", "Stationery", "Notebook", None, 60],
        [1009, "2026-01-09", "North", "Electronics", "Mouse", 5, None],
        [1010, "2026-01-10", "South", "Furniture", "Chair", 2, 3500],
        [1011, "2026-01-11", "East", "Stationery", "Pen", 15, 15],
        [1012, "2026-01-12", "West", "Electronics", "Keyboard", 3, 1200],
        [1013, "2026-01-13", "North", "Furniture", "Desk", 1, 6000],
        [1014, "2026-01-14", "South", "Stationery", "Notebook", 8, 60],
        [1015, "2026-01-15", "East", "Electronics", "Headphones", 4, 1800],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product",
               "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)

    # Add exactly two duplicate rows as required by the practical.
    df = pd.concat([df, df.iloc[[1, 5]]], ignore_index=True)
    df.to_csv("sales_raw.csv", index=False)

    print("--- ORIGINAL DATA ---")
    print(df)
    print("\nMissing values before cleaning:")
    print(df.isna().sum())

    df = df.drop_duplicates()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\n--- CLEANED DATA ---")
    print(df)
    print("\nRows selected with loc (first three):")
    print(df.loc[0:2, ["Order_ID", "Product", "Total_Sales"]])
    print("\nRows selected with iloc (first three):")
    print(df.iloc[0:3, 0:4])

    print("\n--- SUMMARY BY REGION ---")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- SUMMARY BY CATEGORY ---")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df.describe(include="all"))

    df.to_csv("sales_cleaned.csv", index=False)
    print("\nSaved sales_raw.csv and sales_cleaned.csv")


if __name__ == "__main__":
    main()
