
import numpy as np
import matplotlib.pyplot as plt

# Simulation settings
fs = 100
duration = 10

time = np.arange(0, duration, 1/fs)

# True acceleration
true_accel = np.ones(len(time)) * 2.0

# Constant sensor bias
bias = 0.15

# Measured acceleration
measured_accel = true_accel + bias

plt.figure(figsize=(10, 5))

plt.plot(time, true_accel, label="True acceleration")
plt.plot(time, measured_accel, label="Biased measurement")

plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s²)")
plt.title("IMU Bias Simulation")

plt.legend()
plt.grid(True)
plt.show()

print("True acceleration:", true_accel[0])
print("Measured acceleration:", measured_accel[0])
print("Bias:", bias)

initial_bias = 0.05
drift_rate = 0.002

bias = initial_bias + drift_rate * time

measured_accel = true_accel + bias

plt.figure(figsize=(10, 5))

plt.plot(time, true_accel, label="True acceleration")
plt.plot(time, measured_accel, label="Time-varying bias")

plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s²)")
plt.title("IMU Bias Drift")

plt.legend()
plt.grid(True)
plt.show()
