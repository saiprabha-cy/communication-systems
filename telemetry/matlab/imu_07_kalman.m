
clc;
clear;
close all;

fs = 100;
duration = 10;

t = (0:1/fs:duration-1/fs)';

% Actual acceleration
true_accel = 2 + 0.5*sin(2*pi*0.5*t);

% Measurement noise
rng(42);
noise_std = 0.3;

measurements = true_accel + ...
    noise_std*randn(size(t));

% Kalman initialization
x_est = 0;
P = 1;

Q = 0.001;
R = noise_std^2;

estimates = zeros(size(t));

for k = 1:length(t)

    % Prediction
    x_pred = x_est;
    P_pred = P + Q;

    % Kalman gain
    K = P_pred/(P_pred + R);

    % Measurement update
    x_est = x_pred + K*(measurements(k)-x_pred);

    % Covariance update
    P = (1-K)*P_pred;

    estimates(k) = x_est;

end

figure;

plot(t,true_accel,'LineWidth',2);
hold on;

plot(t,measurements);
plot(t,estimates,'LineWidth',2);

xlabel("Time (seconds)");
ylabel("Acceleration (m/s^2)");

title("1D Kalman Filter");

legend("True","Measurements","Kalman estimate");
grid on;
