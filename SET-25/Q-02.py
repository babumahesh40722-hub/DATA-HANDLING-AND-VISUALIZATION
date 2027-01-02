import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (or create directly from the sample data)
data = {
    'Shipment_ID': ['SH1', 'SH2', 'SH3', 'SH4', 'SH5', 'SH6'],
    'Origin_Hub': ['Chennai', 'Mumbai', 'Chennai', 'Delhi', 'Mumbai', 'Delhi'],
    'Destination': ['Delhi', 'Kolkata', 'Bengaluru', 'Guwahati', 'Delhi', 'Chennai'],
    'Mode': ['Rail', 'Road', 'Road', 'Air', 'Rail', 'Road'],
    'Weight_kg': [1200, 800, 450, 150, 1500, 950],
    'Distance_km': [2180, 1960, 350, 1900, 1400, 2180],
    'Transit_Days': [4, 6, 1, 1, 3, 7],
    'On_Time': ['Yes', 'No', 'Yes', 'Yes', 'Yes', 'No']
}
df = pd.DataFrame(data)
# df = pd.read_csv('Logistics_Shipments.csv')  # Uncomment if loading from CSV

# Scatter plot with hue='Mode' and style='On_Time'
plt.figure(figsize=(9, 5))
ax = sns.scatterplot(
    data=df,
    x='Distance_km',
    y='Transit_Days',
    hue='Mode',
    style='On_Time',
    s=180,
    palette='Set1'
)

# Annotate each point with its Shipment_ID
for _, row in df.iterrows():
    ax.annotate(
        row['Shipment_ID'],
        (row['Distance_km'], row['Transit_Days']),
        textcoords='offset points',
        xytext=(6, 6),
        fontsize=9
    )

plt.title('Shipment Distance vs. Transit Days by Mode and On-Time Status', fontsize=12, fontweight='bold')
plt.xlabel('Distance (km)')
plt.ylabel('Transit Time (Days)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
plt.tight_layout()
plt.show()
