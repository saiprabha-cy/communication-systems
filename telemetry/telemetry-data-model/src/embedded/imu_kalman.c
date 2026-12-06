
#include "imu_kalman.h"

#include <math.h>
#include <stddef.h>


// Initialize Kalman filter
void IMU_Kalman_Init(
    IMU_Kalman_t *filter,
    float initial_position,
    float initial_velocity)
{
    if (filter == NULL)
    {
        return;
    }

    filter->position = initial_position;
    filter->velocity = initial_velocity;

    // Initial uncertainty
    filter->P00 = 10.0f;
    filter->P01 = 0.0f;
    filter->P11 = 5.0f;

    filter->initialized = true;
}


// Prediction using IMU acceleration
bool IMU_Kalman_Predict(
    IMU_Kalman_t *filter,
    float acceleration,
    float dt,
    float acceleration_noise_std)
{
    if (filter == NULL ||
        !filter->initialized ||
        !isfinite(acceleration) ||
        !isfinite(dt) ||
        !isfinite(acceleration_noise_std) ||
        dt <= 0.0f ||
        acceleration_noise_std < 0.0f)
    {
        return false;
    }

    float p = filter->position;
    float v = filter->velocity;

    float p00 = filter->P00;
    float p01 = filter->P01;
    float p11 = filter->P11;

    float dt2 = dt * dt;
    float dt3 = dt2 * dt;
    float dt4 = dt2 * dt2;

    // State prediction
    float new_position =
        p + v * dt + 0.5f * acceleration * dt2;

    float new_velocity =
        v + acceleration * dt;

    // Process noise covariance
    float q = acceleration_noise_std *
              acceleration_noise_std;

    float q00 = 0.25f * dt4 * q;
    float q01 = 0.5f * dt3 * q;
    float q11 = dt2 * q;

    // Covariance prediction
    float new_p00 =
        p00 + 2.0f * dt * p01
        + dt2 * p11 + q00;

    float new_p01 =
        p01 + dt * p11 + q01;

    float new_p11 =
        p11 + q11;

    if (!isfinite(new_position) ||
        !isfinite(new_velocity) ||
        !isfinite(new_p00) ||
        !isfinite(new_p01) ||
        !isfinite(new_p11))
    {
        return false;
    }

    // Commit updated state
    filter->position = new_position;
    filter->velocity = new_velocity;

    filter->P00 = new_p00;
    filter->P01 = new_p01;
    filter->P11 = new_p11;

    return true;
}


// GPS measurement update
bool IMU_Kalman_UpdateGPS(
    IMU_Kalman_t *filter,
    float gps_position,
    float gps_noise_std)
{
    if (filter == NULL ||
        !filter->initialized ||
        !isfinite(gps_position) ||
        !isfinite(gps_noise_std) ||
        gps_noise_std <= 0.0f)
    {
        return false;
    }

    float R = gps_noise_std * gps_noise_std;

    float S = filter->P00 + R;

    if (!isfinite(S) || S <= 0.0f)
    {
        return false;
    }

    // Innovation
    float innovation =
        gps_position - filter->position;

    // Kalman gain
    float K0 = filter->P00 / S;
    float K1 = filter->P01 / S;

    // State correction
    float new_position =
        filter->position + K0 * innovation;

    float new_velocity =
        filter->velocity + K1 * innovation;

    // Joseph covariance update
    float A00 = 1.0f - K0;

    float p00 = filter->P00;
    float p01 = filter->P01;
    float p11 = filter->P11;

    float new_p00 =
        A00 * A00 * p00 + K0 * K0 * R;

    float new_p01 =
        A00 * (-K1 * p00 + p01)
        + K0 * K1 * R;

    float new_p11 =
        K1 * K1 * p00
        - 2.0f * K1 * p01
        + p11
        + K1 * K1 * R;

    if (!isfinite(new_position) ||
        !isfinite(new_velocity) ||
        !isfinite(new_p00) ||
        !isfinite(new_p01) ||
        !isfinite(new_p11) ||
        new_p00 < 0.0f ||
        new_p11 < 0.0f)
    {
        return false;
    }

    // Commit update
    filter->position = new_position;
    filter->velocity = new_velocity;

    filter->P00 = new_p00;
    filter->P01 = new_p01;
    filter->P11 = new_p11;

    return true;
}
