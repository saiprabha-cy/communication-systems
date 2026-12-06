# import numpy as np

# # Simulated raw accelerometer readings
# # Signed 16-bit representation

# accel_x = np.int16(1200)
# accel_y = np.int16(-450)
# accel_z = np.int16(16384)

# print("RAW ACCELEROMETER DATA")
# print("----------------------")

# print("X-axis:", accel_x)
# print("Y-axis:", accel_y)
# print("Z-axis:", accel_z)

# # Combine the three axes into one sample
# raw_sample = np.array(
#     [accel_x, accel_y, accel_z],
#     dtype=np.int16
# )

# print("\nComplete IMU sample:")
# print(raw_sample)

# print("\nData type:", raw_sample.dtype)
# print("Minimum:", np.iinfo(np.int16).min)
# print("Maximum:", np.iinfo(np.int16).max)


import numpy as np

# Generate 10 simulated IMU samples
np.random.seed(42)

samples = np.random.randint(
    -2000,
    2000,
    size=(10, 3),
    dtype=np.int16
)

print("IMU DATA STREAM")
print("----------------")

for index, sample in enumerate(samples):
    print(
        f"Sample {index}: "
        f"X={sample[0]}, "
        f"Y={sample[1]}, "
        f"Z={sample[2]}"
    )
#- 10 represents the number of samples. 3 represents the three accelerometer axes. np.int16 represents the digital sensor format. This resembles the data stream that an embedded flight computer would receive.