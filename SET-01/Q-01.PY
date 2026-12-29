
import matplotlib.pyplot as plt
import numpy as np

# Dataset
session_id = ['E01', 'E02', 'E03', 'E04', 'E05', 'E06']
start_hour = [8, 14, 19, 22, 18, 7]
energy_kwh = [32.5, 18.2, 40.1, 15.6, 36.8, 28.4]

# Radial Bar Chart
angles = np.array(start_hour) * 2 * np.pi / 24
width = 0.35

fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})

bars = ax.bar(angles, energy_kwh, width=width, alpha=0.8)

ax.set_title('EV Charging Energy - Radial Bar Chart')
ax.set_theta_zero_location('N')
ax.set_theta_direction(-1)
ax.set_xticks(np.arange(0, 2*np.pi, np.pi/6))
ax.set_xticklabels(['0','2','4','6','8','10','12','14','16','18','20','22'])

plt.show()

# Cartesian Bar Chart
plt.figure(figsize=(9, 5))
plt.bar(start_hour, energy_kwh, color='skyblue', edgecolor='black')

plt.xlabel('Start Hour')
plt.ylabel('Energy (kWh)')
plt.title('EV Charging Energy - Cartesian Bar Chart')
plt.xticks(start_hour)
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.show()
