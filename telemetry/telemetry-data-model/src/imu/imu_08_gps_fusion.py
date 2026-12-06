
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# Simulation configuration
dt = 0.01
duration = 20

time = np.arange(0, duration, dt)
N = len(time)

gps_interval = 10

# True motion
true_accel = np.ones(N) * 1.0

true_velocity = 5 + true_accel*time

true_position = (
    0.5*true_accel*time**2
    + 5*time
)

# IMU acceleration measurements
imu_noise_std = 0.05

imu_accel = (
    true_accel
    + np.random.normal(0, imu_noise_std, N)
)

# GPS position measurements at 10 Hz
gps_position = np.full(N, np.nan)

gps_noise_std = 2.0

for k in range(0, N, gps_interval):

    gps_position[k] = (
        true_position[k]
        + np.random.normal(0, gps_noise_std)
    )

# State vector: [position, velocity]
x = np.array([[0.0], [5.0]])

# Initial covariance
P = np.diag([10.0, 5.0])

# Process noise model
sigma_a = 0.15

Q = sigma_a**2 * np.array([
    [dt**4/4, dt**3/2],
    [dt**3/2, dt**2]
])

# GPS position measurement matrix
H = np.array([[1.0, 0.0]])

# GPS measurement variance
R = np.array([[gps_noise_std**2]])

# Store estimates
estimated_position = np.zeros(N)
estimated_velocity = np.zeros(N)

for k in range(N):

    # State transition matrix
    F = np.array([
        [1.0, dt],
        [0.0, 1.0]
    ])

    # Acceleration input matrix
    B = np.array([
        [0.5*dt**2],
        [dt]
    ])

    # IMU prediction
    x_pred = F @ x + B * imu_accel[k]

    P_pred = F @ P @ F.T + Q

    x = x_pred
    P = P_pred

    # GPS measurement update
    if np.isfinite(gps_position[k]):

        z = np.array([[gps_position[k]]])

        innovation = z - H @ x

        S = H @ P @ H.T + R

        K = P @ H.T @ np.linalg.inv(S)

        x = x + K @ innovation

        # Joseph covariance update
        I = np.eye(2)

        P = (
            (I-K@H) @ P @ (I-K@H).T
            + K@R@K.T
        )

    estimated_position[k] = x[0, 0]
    estimated_velocity[k] = x[1, 0]

# Plot position
plt.figure(figsize=(11, 5))

plt.plot(
    time,
    true_position,
    label="True position"
)

plt.plot(
    time,
    estimated_position,
    label="Fused position"
)

plt.scatter(
    time[::gps_interval],
    gps_position[::gps_interval],
    label="GPS measurements",
    s=12
)

plt.xlabel("Time (seconds)")
plt.ylabel("Position (m)")
plt.title("GPS + IMU Position Fusion")

plt.legend()
plt.grid(True)
plt.show()

# Plot velocity
plt.figure(figsize=(11, 5))

plt.plot(
    time,
    true_velocity,
    label="True velocity"
)

plt.plot(
    time,
    estimated_velocity,
    label="Estimated velocity"
)

plt.xlabel("Time (seconds)")
plt.ylabel("Velocity (m/s)")
plt.title("GPS + IMU Velocity Estimation")

plt.legend()
plt.grid(True)
plt.show()

print(
    "Final position estimate:",
    estimated_position[-1]
)

print(
    "Final velocity estimate:",
    estimated_velocity[-1]
)
