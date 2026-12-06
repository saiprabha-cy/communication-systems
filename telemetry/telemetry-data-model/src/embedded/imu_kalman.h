
#ifndef IMU_KALMAN_H
#define IMU_KALMAN_H

#include <stdbool.h>

typedef struct
{
    float position;
    float velocity;

    // State covariance matrix
    float P00;
    float P01;
    float P11;

    bool initialized;

} IMU_Kalman_t;


// Initialize filter
void IMU_Kalman_Init(
    IMU_Kalman_t *filter,
    float initial_position,
    float initial_velocity
);


// Predict using IMU acceleration
bool IMU_Kalman_Predict(
    IMU_Kalman_t *filter,
    float acceleration,
    float dt,
    float acceleration_noise_std
);


// Correct using GPS position
bool IMU_Kalman_UpdateGPS(
    IMU_Kalman_t *filter,
    float gps_position,
    float gps_noise_std
);

#endif
