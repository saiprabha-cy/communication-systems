
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# Simulation
fs = 100
duration = 10

time = np.arange(0, duration, 1/fs)

# Actual acceleration
true_accel = 2.0 + 0.5*np.sin(2*np.pi*0.5*time)

# Noisy measurements
measurement_noise_std = 0.3

measurements = (
    true_accel
    + np.random.normal(
        0,
        measurement_noise_std,
        len(time)
    )
)

# Kalman filter initialization
x_est = 0.0

P = 1.0

Q = 0.001

R = measurement_noise_std**2

estimates = []

for z in measurements:

    # Prediction
    x_pred = x_est

    P_pred = P + Q

    # Kalman gain
    K = P_pred / (P_pred + R)

    # Measurement update
    x_est = x_pred + K*(z - x_pred)

    # Update uncertainty
    P = (1-K)*P_pred

    estimates.append(x_est)

estimates = np.array(estimates)

# Plot
plt.figure(figsize=(11, 5))

plt.plot(time, true_accel, label="True")
plt.plot(time, measurements, alpha=0.35,
         label="Measurements")
plt.plot(time, estimates, linewidth=2,
         label="Kalman estimate")

plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s²)")
plt.title("1D Kalman Filter")

plt.legend()
plt.grid(True)
plt.show()

print("Final estimate:", estimates[-1])
print("Final uncertainty:", P)
