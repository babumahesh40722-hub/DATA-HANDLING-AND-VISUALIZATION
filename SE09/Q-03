
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Dataset
data = {
    'Light_Lux': [340, 820, 150, 20, 410, 760],
    'CO2_ppm': [620, 480, 750, 910, 680, 450],
    'Occupancy': [1, 0, 1, 1, 1, 0]
}

df = pd.DataFrame(data)

# Scatter plot
sns.scatterplot(
    data=df,
    x='Light_Lux',
    y='CO2_ppm',
    hue='Occupancy',
    palette='colorblind',
    s=100
)

plt.title('Light Lux vs CO2 PPM')
plt.xlabel('Light (Lux)')
plt.ylabel('CO2 (ppm)')
plt.legend(title='Occupancy')
plt.grid(True, linestyle='--', alpha=0.5)

plt.show()
