import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('../data/website_traffic.csv.csv')

# Show first rows
print(df.head())

# Dataset info
print(df.info())

# Missing values
print(df.isnull().sum())

# Basic statistics
print(df.describe())

# Average bounce rate
print("Average Bounce Rate:", df['Bounce Rate'].mean())

# Average session duration
print("Average Session Duration:", df['Session Duration'].mean())

# Traffic source analysis
traffic = df.groupby('Traffic Source')['Page Views'].sum()

print("\nTraffic Source Performance:")
print(traffic)

# Conversion analysis
conversion = df.groupby('Traffic Source')['Conversion Rate'].mean()

print("\nConversion Rate by Traffic Source:")
print(conversion)

# Previous visits analysis
previous = df['Previous Visits'].mean()

print("\nAverage Previous Visits:", previous)

# Plot traffic sources
traffic.plot(kind='bar')

plt.title("Traffic Sources vs Page Views")
plt.xlabel("Traffic Source")
plt.ylabel("Total Page Views")

plt.show()