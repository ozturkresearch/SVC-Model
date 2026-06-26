import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

# SVM Velocity Profile: V(r) = sqrt(V_b^2 + (alpha * f(r))^2)
def svm_rotation_model(r, alpha, v_b_const):
    """
    SVT Velocity Model representing fluid viscosity distribution.
    f(r) approximates the spatial gradient of the vacuum density.
    """
    f_r = np.sqrt(r) 
    return np.sqrt(v_b_const**2 + (alpha * f_r)**2)

# Observational Data Points (r: radius in kpc, v: velocity in km/s)
r_obs = np.array([1, 5, 10, 20, 50, 100])
v_obs = np.array([150, 180, 200, 210, 215, 220])

# Algorithm Optimization
popt, _ = curve_fit(svm_rotation_model, r_obs, v_obs)
print(f"Optimized Superfluid Coefficient (alpha): {popt[0]}")

# Plotting Configuration
plt.plot(r_obs, v_obs, 'ro', label='Observational Data')
plt.plot(r_obs, svm_rotation_model(r_obs, *popt), label='SVM Hydrodynamic Fit')
plt.xlabel('Radius (r)')
plt.ylabel('Velocity (V)')
plt.legend()
plt.show()