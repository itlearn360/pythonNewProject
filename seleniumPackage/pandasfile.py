import pandas as pd

# Create a DataFrame manually for demonstration. In practice, this might be loaded from a CSV file.
data = {
    'Date': ['2021-01-01', '2021-01-01', '2021-01-02', '2021-01-02', '2021-01-03'],
    'Category': ['Electronics', 'Clothing', 'Electronics', 'Groceries', 'Clothing'],
    'Items Sold': [27, 15, 30, 22, 13],
    'Revenue': [5400, 2250, 6000, 440, 1950]
}

df = pd.DataFrame(data)

# Show the original DataFrame
print("Original Data:")
print(df)

# Group by 'Category' and sum up the items sold and revenue
summary = df.groupby('Category').agg({'Items Sold': 'sum', 'Revenue': 'sum'})

# Show the summarized data
print("\nSummarized Data by Category:")
print(summary)
