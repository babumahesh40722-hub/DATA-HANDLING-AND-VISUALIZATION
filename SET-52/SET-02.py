
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Air_Quality_Index.csv")

# Calculate average PM2.5
avg_pm25 = df['PM2_5'].mean()

# Calculate percentage of readings above 60
above_60 = (df['PM2_5'] > 60).sum()
percentage = (above_60 / len(df)) * 100

# Display results
print("Average PM2.5:", round(avg_pm25, 2))
print("Readings above 60:", above_60)
print("Percentage above 60:", round(percentage, 2), "%")

# Create station and month matrix
matrix = df.pivot_table(
    index='Station',
    columns='Month',
    values='PM2_5',
    aggfunc='mean'
)

# Draw heatmap
plt.figure(figsize=(10, 6))

sns.heatmap(
    matrix,
    annot=True,
    cmap='RdYlGn_r',
    linewidths=0.5,
    fmt='.1f'
)

plt.title("Average PM2.5 Levels by Station and Month")
plt.xlabel("Month")
plt.ylabel("Station")

plt.tight_layout()
plt.show()
