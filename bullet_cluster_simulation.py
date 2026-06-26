import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 1000)

# Normal Baryonic Gas Profile (Centralized Concentration)
baryonic_gas = 1.0 / (1 + (x / 0.6)**2)

# Superfluid Soliton Shock Fronts (Advancing Wave Crests)
superfluid_shocks = 0.9 * (np.exp(-(x - 1.5)**2 / 0.3) + np.exp(-(x + 2.5)**2 / 0.3))

plt.figure(figsize=(10, 5))
plt.plot(x, baryonic_gas, label='Normal Baryonic Gas')
plt.plot(x, superfluid_shocks, label='Superfluid Shock Fronts', linestyle='--')
plt.title("Bullet Cluster: Two-Phase Superfluid Decoupling")
plt.xlabel('Spatial Coordinate')
plt.ylabel('Relative Density / Amplitude')
plt.legend()
plt.show()