# import ace_tools as tools
import pandas as pd
from openpyxl import load_workbook
# Load only a limited number of rows from both datasets to prevent timeout
prev_df = pd.read_excel("fishing_aggregated_previous.xlsx", engine="openpyxl", nrows=1000)
new_df = pd.read_excel("fishing_aggregated_new.xlsx", engine="openpyxl", nrows=1000)

# Convert timestamp to datetime for easier comparison
prev_df["timestamp"] = pd.to_datetime(prev_df["timestamp"])
new_df["timestamp"] = pd.to_datetime(new_df["timestamp"])

# Merge datasets on timestamp
merged_df = pd.merge(prev_df, new_df, on="timestamp", suffixes=("_prev", "_new"))

# Calculate deltas for each metric
merged_df["delta_count"] = merged_df["count_new"] - merged_df["count_prev"]
merged_df["delta_fishing"] = merged_df["count_fishing_new"] - merged_df["count_fishing_prev"]
merged_df["delta_nulls"] = merged_df["count_fishing_position_null_new"] - merged_df["count_fishing_position_null_prev"]

# Add % difference in count_fishing (primary metric for fishing_hours)
merged_df["percent_diff_fishing"] = (
    (merged_df["count_fishing_new"] - merged_df["count_fishing_prev"]) / merged_df["count_fishing_prev"]
) * 100

print(merged_df)

# tools.display_dataframe_to_user(name="Fishing Pipeline Comparison (Sampled)", dataframe=merged_df)
