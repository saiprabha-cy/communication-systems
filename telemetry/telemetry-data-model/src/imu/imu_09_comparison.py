
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# Sampling
fs = 100
duration = 10

t = np.arange(0, duration, 1/fs)
N = len(t)

# True acceleration
true_accel = (
    2.0
    + 0.5*np.sin(2*np.pi*1*t)
)

# Simulate noise and bias
bias = 0.1
noise_std = 0.3

noise = np.random.normal(
    0,
    noise_std,
    N
)

raw = true_accel + bias + noise

# Low-pass filter
fc = 5

alpha = np.exp(-2*np.pi*fc/fs)

lowpass = np.zeros(N)

lowpass[0] = raw[0]

for k in range(1, N):

    lowpass[k] = (
        alpha*lowpass[k-1]
        + (1-alpha)*raw[k]
    )

# Scalar Kalman filter
x_est = raw[0]
P = 1.0

Q = 0.001
R = noise_std**2

kalman = np.zeros(N)

for k in range(N):

    P_pred = P + Q

    K = P_pred/(P_pred+R)

    x_est = x_est + K*(raw[k]-x_est)

    P = (1-K)*P_pred

    kalman[k] = x_est

# Error metrics
def calculate_rmse(reference, estimate):
    return np.sqrt(
        np.mean((reference-estimate)**2)
    )

def calculate_mae(reference, estimate):
    return np.mean(
        np.abs(reference-estimate)
    )

print("PERFORMANCE COMPARISON")
print("----------------------")

print("Raw RMSE:",
      calculate_rmse(true_accel, raw))

print("Low-pass RMSE:",
      calculate_rmse(true_accel, lowpass))

print("Kalman RMSE:",
      calculate_rmse(true_accel, kalman))

print("\nRaw MAE:",
      calculate_mae(true_accel, raw))

print("Low-pass MAE:",
      calculate_mae(true_accel, lowpass))

print("Kalman MAE:",
      calculate_mae(true_accel, kalman))

# Visualization
plt.figure(figsize=(12, 6))

plt.plot(t, true_accel, label="True")
plt.plot(t, raw, alpha=0.3, label="Raw")
plt.plot(t, lowpass, label="Low-pass")
plt.plot(t, kalman, label="Kalman")

plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s²)")

plt.title("IMU Signal Comparison")

plt.legend()
plt.grid(True)
plt.show()
