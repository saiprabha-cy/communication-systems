
clc;
clear;

G = 9.80665;
sensitivity = 16384;

% Raw IMU measurements
raw = [8192; -4096; 16384];

% Convert to g
accel_g = double(raw) / sensitivity;

% Convert to m/s^2
accel_ms2 = accel_g * G;

disp("Raw measurements:");
disp(raw);

disp("Acceleration in g:");
disp(accel_g);

disp("Acceleration in m/s^2:");
disp(accel_ms2);
