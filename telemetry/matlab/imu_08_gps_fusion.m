
clc;
clear;
close all;

rng(42);

dt = 0.01;
duration = 20;

t = (0:dt:duration-dt)';
N = length(t);

gps_interval = 10;

% True motion
true_accel = ones(N,1);

true_velocity = 5 + true_accel.*t;

true_position = ...
    0.5*true_accel.*t.^2 + 5*t;

% IMU acceleration
imu_noise_std = 0.05;

imu_accel = true_accel + ...
    imu_noise_std*randn(N,1);

% GPS measurements
gps_position = nan(N,1);

gps_noise_std = 2;

gps_indices = 1:gps_interval:N;

gps_position(gps_indices) = ...
    true_position(gps_indices) + ...
    gps_noise_std*randn(length(gps_indices),1);

% State: position, velocity
x = [0; 5];

P = diag([10, 5]);

F = [1 dt;
     0 1];

B = [0.5*dt^2;
     dt];

H = [1 0];

sigma_a = 0.15;

Q = sigma_a^2 * ...
    [dt^4/4 dt^3/2;
     dt^3/2 dt^2];

R = gps_noise_std^2;

estimated_position = zeros(N,1);
estimated_velocity = zeros(N,1);

for k = 1:N

    % Prediction
    x_pred = F*x + B*imu_accel(k);

    P_pred = F*P*F' + Q;

    x = x_pred;
    P = P_pred;

    % GPS update
    if isfinite(gps_position(k))

        z = gps_position(k);

        innovation = z - H*x;

        S = H*P*H' + R;

        K = P*H'/S;

        x = x + K*innovation;

        I = eye(2);

        % Joseph covariance update
        P = (I-K*H)*P*(I-K*H)' + K*R*K';

    end

    estimated_position(k) = x(1);
    estimated_velocity(k) = x(2);

end

% Position plot
figure;

plot(t,true_position,'LineWidth',2);
hold on;

plot(t,estimated_position,'LineWidth',2);

plot(t(gps_indices),gps_position(gps_indices),'o');

xlabel("Time (s)");
ylabel("Position (m)");

title("GPS + IMU Fusion");

legend("True","Estimated","GPS");
grid on;

% Velocity plot
figure;

plot(t,true_velocity,'LineWidth',2);
hold on;

plot(t,estimated_velocity,'LineWidth',2);

xlabel("Time (s)");
ylabel("Velocity (m/s)");

title("Velocity Estimation");

legend("True","Estimated");
grid on;
