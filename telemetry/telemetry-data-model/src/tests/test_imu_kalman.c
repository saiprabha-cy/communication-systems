
#include <stdio.h>
#include <math.h>

#include "../embedded/imu_kalman.h"

int main(void)
{
    IMU_Kalman_t filter;

    // Initialize
    IMU_Kalman_Init(
        &filter,
        0.0f,
        5.0f
    );

    printf("IMU KALMAN TEST\n");
    printf("====================\n");

    const float dt = 0.01f;

    const float acceleration = 1.0f;

    const float noise_std = 0.15f;

    for (int i = 0; i < 1000; i++)
    {
        // IMU prediction
        if (!IMU_Kalman_Predict(
            &filter,
            acceleration,
            dt,
            noise_std))
        {
            printf("Prediction failed\n");
            return 1;
        }

        // GPS update every 10 samples
        if (i % 10 == 0)
        {
            float elapsed = (i + 1) * dt;

            float true_position =
                0.5f * acceleration *
                elapsed * elapsed +
                5.0f * elapsed;

            // Deterministic illustrative GPS error
            float gps_position =
                true_position + 0.5f;

            if (!IMU_Kalman_UpdateGPS(
                &filter,
                gps_position,
                2.0f))
            {
                printf("GPS update failed\n");
                return 1;
            }
        }
    }

    printf("Estimated position: %.4f m\n",
           filter.position);

    printf("Estimated velocity: %.4f m/s\n",
           filter.velocity);

    printf("Position variance: %.6f\n",
           filter.P00);

    printf("Velocity variance: %.6f\n",
           filter.P11);

    if (!isfinite(filter.position) ||
        !isfinite(filter.velocity))
    {
        printf("FAIL: Non-finite state\n");
        return 1;
    }

    printf("\nPASS: Kalman execution completed\n");

    return 0;
}
