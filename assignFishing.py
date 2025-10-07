import pandas as pd
import matplotlib.pyplot as plt

# Load your CSV files
df_prev = pd.read_csv("fishing_aggregated_previous.csv", encoding='ISO-8859-1')
df_new = pd.read_csv("fishing_aggregated_new.csv", encoding='ISO-8859-1')

# Rename columns
df_prev.columns = ['timestamp', 'count_prev', 'count_fishing_prev', 'count_null_prev']
df_new.columns = ['timestamp', 'count_new', 'count_fishing_new', 'count_null_new']

# Convert timestamp to datetime
df_prev['timestamp'] = pd.to_datetime(df_prev['timestamp'])
df_new['timestamp'] = pd.to_datetime(df_new['timestamp'])

# Merge both versions
df = pd.merge(df_prev, df_new, on='timestamp')

# Filter the anomaly window
anomaly_window = df[(df['timestamp'] >= '2024-10-29') & (df['timestamp'] <= '2024-11-09')]

# Plot the counts
plt.figure(figsize=(14, 6))
plt.plot(anomaly_window['timestamp'], anomaly_window['count_fishing_prev'], label='Previous Pipeline', marker='o')
plt.plot(anomaly_window['timestamp'], anomaly_window['count_fishing_new'], label='New Pipeline', marker='x')
plt.title("Fishing Position Counts Over Time (Anomaly Window)")
plt.xlabel("Timestamp")
plt.ylabel("Fishing Count")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()