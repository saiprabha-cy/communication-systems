
clc;
clear;
close all;

fs = 100;
duration = 10;

t = (0:1/fs:duration-1/fs)';

% True acceleration
true_accel = 2 + 0.5*sin(2*pi*1*t);

% Add noise
rng(42);
noise = 0.3*randn(size(t));

raw_accel = true_accel + noise;

% Filter configuration
fc = 5;

alpha = exp(-2*pi*fc/fs);

filtered = zeros(size(raw_accel));

filtered(1) = raw_accel(1);

% Low-pass filtering
for k = 2:length(raw_accel)

    filtered(k) = ...
        alpha*filtered(k-1) + ...
        (1-alpha)*raw_accel(k);

end

figure;

plot(t,true_accel,'LineWidth',2);
hold on;

plot(t,raw_accel);
plot(t,filtered,'LineWidth',2);

xlabel("Time (s)");
ylabel("Acceleration (m/s^2)");

title("IMU Low-Pass Filter");

legend("True","Raw","Filtered");
grid on;
