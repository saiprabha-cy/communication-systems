
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# Sampling configuration
fs = 100
duration = 10

time = np.arange(0, duration, 1/fs)

# True acceleration signal
true_accel = 2.0 + 0.5 * np.sin(2*np.pi*1*time)

# Add measurement noise
noise = np.random.normal(
    0,
    0.3,
    len(time)
)

raw_accel = true_accel + noise

# Low-pass filter configuration
fc = 5

alpha = np.exp(
    -2 * np.pi * fc / fs
)

filtered = np.zeros(len(raw_accel))

# Initialize filter
filtered[0] = raw_accel[0]

# Filtering loop
for k in range(1, len(raw_accel)):

    filtered[k] = (
        alpha * filtered[k-1]
        + (1-alpha) * raw_accel[k]
    )

# Plot
plt.figure(figsize=(12, 5))

plt.plot(
    time,
    true_accel,
    label="True acceleration"
)

plt.plot(
    time,
    raw_accel,
    label="Raw noisy data",
    alpha=0.4
)

plt.plot(
    time,
    filtered,
    label="Filtered data",
    linewidth=2
)

plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s²)")
plt.title("IMU Low-Pass Filtering")

plt.legend()
plt.grid(True)
plt.show()

print("Cutoff frequency:", fc)
print("Sampling frequency:", fs)
print("Alpha:", alpha)
