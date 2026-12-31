
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Create dataset
data = {
    'Station': ['Anand Vihar', 'RK Puram', 'Bandra',
                'Colaba', 'Ballygunge', 'Jadavpur'],
    'PM2_5': [245, 42, 98, 28, 160, 35],
    'PM10': [410, 95, 180, 60, 260, 80],
    'NO2': [68, 30, 45, 22, 55, 25]
}

# Create DataFrame
df = pd.DataFrame(data)

# Set Station as index
df.set_index('Station', inplace=True)

# Create heatmap
plt.figure(figsize=(8, 5))

sns.heatmap(df, annot=True, cmap='viridis',
            linewidths=0.5, fmt='d')

plt.title('Heatmap of Pollutant Levels')
plt.xlabel('Pollutants')
plt.ylabel('Stations')

plt.show()
