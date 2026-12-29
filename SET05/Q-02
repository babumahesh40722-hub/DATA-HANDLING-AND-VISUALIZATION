
import matplotlib.pyplot as plt

# Dataset
distance_km = [5.2, 14.8, 3.5, 22.0, 10.4, 6.8]
fare_rs = [110, 420, 55, 780, 290, 170]

# Create side-by-side subplots
fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# Linear Scale
ax[0].scatter(distance_km, fare_rs, color='blue')
ax[0].set_title('Linear Scale')
ax[0].set_xlabel('Distance (km)')
ax[0].set_ylabel('Fare (Rs)')
ax[0].grid(True)

# Logarithmic Scale
ax[1].scatter(distance_km, fare_rs, color='green')
ax[1].set_xscale('log')
ax[1].set_yscale('log')
ax[1].set_title('Logarithmic Scale')
ax[1].set_xlabel('Distance (km)')
ax[1].set_ylabel('Fare (Rs)')
ax[1].grid(True, which='both')

plt.suptitle('Ride-Hailing Trip: Distance vs Fare')
plt.tight_layout()
plt.show()
