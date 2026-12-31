
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import zscore

# Create dataset
data = {
    'User_ID': ['W01', 'W02', 'W03', 'W04', 'W05', 'W06'],
    'Age': [24, 31, 45, 27, 38, 52],
    'Daily_Steps': [9500, 6200, 11200, 4300, 8100, 7400],
    'Active_Minutes': [62, 35, 80, 20, 55, 48],
    'Calories_Burned': [2150, 2400, 2300, 2050, 2000, 2250],
    'Sleep_Hours': [7.2, 6.1, 7.8, 5.5, 6.9, 6.4],
    'Resting_HR': [64, 72, 60, 78, 66, 70]
}

# Create DataFrame
df = pd.DataFrame(data)

# Select numeric columns
numeric = df.drop(columns=['User_ID'])

# Standardise using Z-score
scaled = numeric.apply(zscore)

# Add User_ID
scaled['User_ID'] = df['User_ID']

# Set User_ID as index
scaled.set_index('User_ID', inplace=True)

# Draw heatmap
plt.figure(figsize=(10, 6))

sns.heatmap(scaled, annot=True, cmap='RdBu_r',
            center=0, fmt='.2f', linewidths=0.5)

plt.title('Standardised Fitness Tracker Data')
plt.xlabel('Variables')
plt.ylabel('Users')

plt.show()
