
import numpy as np

# IMU measurements
imu_data = {
    "timestamp": 1.00,
    "accel_x": 2.1,
    "accel_y": 0.4,
    "accel_z": 9.7,
    "gyro_x": 0.01,
    "gyro_y": 0.02,
    "gyro_z": 0.03
}

# GPS measurements
gps_data = {
    "timestamp": 1.03,
    "position": 105.2,
    "velocity": 12.5,
    "valid": True
}

# Validate IMU data
imu_valid = np.all(
    np.isfinite([
        imu_data["accel_x"],
        imu_data["accel_y"],
        imu_data["accel_z"],
        imu_data["gyro_x"],
        imu_data["gyro_y"],
        imu_data["gyro_z"]
    ])
)

# Validate GPS
gps_valid = (
    gps_data["valid"]
    and np.isfinite(gps_data["position"])
    and np.isfinite(gps_data["velocity"])
)

# Timestamp difference
time_difference = abs(
    imu_data["timestamp"]
    - gps_data["timestamp"]
)

print("IMU valid:", imu_valid)
print("GPS valid:", gps_valid)

print(
    "Timestamp difference:",
    time_difference
)

if imu_valid and gps_valid:

    print("\nSensor inputs ready for fusion")

else:

    print("\nInvalid sensor input")

gps_age = 0.5

MAX_GPS_AGE = 0.2

if gps_age > MAX_GPS_AGE:
    print("GPS measurement is stale")
else:
    print("GPS measurement is fresh")