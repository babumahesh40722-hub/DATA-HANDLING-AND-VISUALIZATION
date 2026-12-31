
import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    'Trip_ID': ['T01', 'T02', 'T03', 'T04', 'T05', 'T06'],
    'Pickup_Hour': [9, 18, 13, 21, 8, 19],
    'Surge_Multiplier': [1.0, 1.6, 1.0, 1.8, 1.2, 1.5]
}

# Create DataFrame
df = pd.DataFrame(data)

# Sort by pickup hour
df = df.sort_values('Pickup_Hour')

# Assign colours
colors = ['red' if x > 1.4 else 'grey'
          for x in df['Surge_Multiplier']]

# Draw line chart
plt.figure(figsize=(9, 5))

plt.plot(df['Pickup_Hour'], df['Surge_Multiplier'],
         color='grey', linewidth=2)

# Highlight surge values above 1.4
plt.scatter(df['Pickup_Hour'], df['Surge_Multiplier'],
            color=colors, s=100, zorder=3)

# Find highest surge
max_row = df.loc[df['Surge_Multiplier'].idxmax()]

# Annotate highest surge
plt.annotate('Highest Surge',
             (max_row['Pickup_Hour'], max_row['Surge_Multiplier']),
             xytext=(10, 10),
             textcoords='offset points',
             arrowprops=dict(arrowstyle='->', color='red'))

plt.xlabel('Pickup Hour')
plt.ylabel('Surge Multiplier')
plt.title('Surge Multiplier by Pickup Hour')
plt.grid(True)

plt.show()
