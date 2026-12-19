# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 4
# Question Number: 4.3

import numpy as np


def main():
    np.random.seed(42)

    # Simulate 30 days of values for four stores/cities (120 values total).
    raw_values = np.random.randint(100, 1000, size=120).astype(float)
    matrix = raw_values.reshape(30, 4)
    weekly_view = matrix.reshape(3, 10, 4)

    # Add a few invalid values to demonstrate masked-median replacement.
    matrix[2, 1] = np.nan
    matrix[14, 3] = np.nan

    print("--- 30-DAY STORE/CITY MATRIX ---")
    print(matrix)
    print("\nWeekly view shape:", weekly_view.shape)

    print("\nRow-wise daily totals (ignoring invalid values):")
    print(np.nansum(matrix, axis=1))
    print("\nRow-wise daily means:")
    print(np.nanmean(matrix, axis=1))
    print("\nColumn-wise store/city totals:")
    print(np.nansum(matrix, axis=0))
    print("\nColumn-wise store/city means:")
    print(np.nanmean(matrix, axis=0))
    print("\nColumn-wise standard deviations:")
    print(np.nanstd(matrix, axis=0))
    print("\nStore/city with maximum overall total (index):",
          int(np.nanargmax(np.nansum(matrix, axis=0))))

    # Extract the second 10-day block and the third store/city.
    print("\nSecond 10-day block (days 11-20):")
    print(weekly_view[1])
    print("\nValues for store/city 3:")
    print(matrix[:, 2])

    valid_values = matrix[~np.isnan(matrix)]
    threshold = np.percentile(valid_values, 90)
    outliers = matrix[matrix > threshold]
    print(f"\n90th percentile threshold: {threshold:.2f}")
    print("Values above 90th percentile:", outliers)

    # Broadcasting: calculate each store's share of the daily total.
    daily_totals = np.nansum(matrix, axis=1, keepdims=True)
    shares = np.divide(matrix, daily_totals,
                       out=np.zeros_like(matrix), where=daily_totals != 0) * 100
    print("\nDaily percentage share matrix:")
    print(np.round(shares, 2))

    # Replace each missing value with the median of its column.
    for column in range(matrix.shape[1]):
        column_median = np.nanmedian(matrix[:, column])
        missing_rows = np.isnan(matrix[:, column])
        matrix[missing_rows, column] = column_median

    print("\nMatrix after replacing invalid values with column medians:")
    print(matrix)
    np.savetxt("weather_sales_matrix.csv", matrix, delimiter=",", fmt="%.2f")
    print("\nSaved weather_sales_matrix.csv")


if __name__ == "__main__":
    main()
