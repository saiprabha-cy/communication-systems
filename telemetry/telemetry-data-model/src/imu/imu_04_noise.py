
# import numpy as np
# import matplotlib.pyplot as plt

# np.random.seed(42)

# # Sampling configuration
# fs = 100
# duration = 10

# time = np.arange(0, duration, 1/fs)

# # True acceleration
# true_accel = np.ones(len(time)) * 2.0

# # Noise configuration
# noise_std = 0.05

# # Generate Gaussian noise
# noise = np.random.normal(
#     loc=0,
#     scale=noise_std,
#     size=len(time)
# )

# # Noisy sensor measurement
# measured_accel = true_accel + noise

# plt.figure(figsize=(11, 5))

# plt.plot(
#     time,
#     true_accel,
#     label="True acceleration"
# )

# plt.plot(
#     time,
#     measured_accel,
#     label="Noisy measurement",
#     alpha=0.7
# )

# plt.xlabel("Time (seconds)")
# plt.ylabel("Acceleration (m/s²)")
# plt.title("IMU Noise Simulation")

# plt.legend()
# plt.grid(True)
# plt.show()

# print("Noise mean:", np.mean(noise))
# print("Noise standard deviation:", np.std(noise))


import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

fs = 100
duration = 10

time = np.arange(0, duration, 1/fs)

true_accel = np.ones(len(time)) * 2.0

# Sensor error parameters
bias = 0.15
noise_std = 0.05

noise = np.random.normal(
    0,
    noise_std,
    len(time)
)

# Complete sensor model
measured_accel = true_accel + bias + noise

plt.figure(figsize=(11, 5))

plt.plot(time, true_accel, label="True")
plt.plot(time, measured_accel, label="Measured")

plt.xlabel("Time (s)")
plt.ylabel("Acceleration (m/s²)")
plt.title("IMU Bias + Noise")

plt.legend()
plt.grid(True)
plt.show()
