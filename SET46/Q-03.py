import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (or create directly from the sample data)
data = {
    'Incident_ID': ['FF1', 'FF2', 'FF3', 'FF4', 'FF5', 'FF6'],
    'State': ['Uttarakhand', 'Odisha', 'Madhya Pradesh', 'Himachal Pradesh', 'Telangana', 'Chhattisgarh'],
    'Month': ['Apr', 'Mar', 'May', 'Jun', 'Feb', 'Apr'],
    'Temperature_C': [34, 36, 41, 30, 33, 39],
    'Humidity_pct': [22, 18, 12, 30, 28, 15],
    'Wind_kmh': [18, 15, 20, 12, 10, 22],
    'Area_Burned_ha': [450, 820, 1250, 120, 60, 980],
    'Fire_Weather_Index': [62, 70, 85, 40, 35, 78]
}
df = pd.DataFrame(data)
# df = pd.read_csv('Forest_Fire_Incidents.csv')  # Uncomment if loading from CSV

# Define calendar order for Month
month_order = ['Feb', 'Mar', 'Apr', 'May', 'Jun']
df['Month'] = pd.Categorical(df['Month'], categories=month_order, ordered=True)

# Map each month to its corresponding season in India
season_map = {
    'Feb': 'Winter',
    'Mar': 'Pre-Monsoon / Summer',
    'Apr': 'Pre-Monsoon / Summer',
    'May': 'Pre-Monsoon / Summer',
    'Jun': 'Monsoon Onset'
}
df['Season'] = df['Month'].map(season_map)

# Aggregate total Area Burned by Month and Season
monthly_burned = df.groupby(['Month', 'Season'], observed=True)['Area_Burned_ha'].sum().reset_index()

# Plot bar chart in calendar order coloured by season
plt.figure(figsize=(9, 5))
ax = sns.barplot(
    data=monthly_burned,
    x='Month',
    y='Area_Burned_ha',
    hue='Season',
    dodge=False,
    palette={'Winter': '#4C72B0', 'Pre-Monsoon / Summer': '#DD5129', 'Monsoon Onset': '#55A868'}
)

# Add value labels on top of bars
for container in ax.containers:
    ax.bar_label(container, fmt='%.0f ha', padding=3)

plt.title('Total Forest Area Burned by Month (Calendar Order)', fontsize=13, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Total Area Burned (ha)')
plt.legend(title='Season', loc='upper left')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()
