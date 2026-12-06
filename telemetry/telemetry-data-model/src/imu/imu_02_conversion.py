
import numpy as np

G = 9.80665

# Example accelerometer configuration
SENSITIVITY = 16384  # counts per g

# Raw readings from IMU
raw = np.array(
    [8192, -4096, 16384],
    dtype=np.int16
)

# Convert raw counts to g
accel_g = raw.astype(np.float64) / SENSITIVITY

# Convert g to m/s^2
accel_ms2 = accel_g * G

print("RAW DATA:", raw)

print("\nACCELERATION IN g:")
print(accel_g)

print("\nACCELERATION IN m/s^2:")
print(accel_ms2)
