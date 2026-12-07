#ifndef TELEMETRY_H
#define TELEMETRY_H

#include <stdint.h>
#include <stddef.h>

typedef struct {
    gps_latitude;
    gps_longitude;
    gps_altitude;
    gps_ground_speed;
}GPSData;

typedef struct{
    float x;
    float y;
    float z;
}AccelData;

typedef struct{
    float x;
    float y;
    float z;
}GyroData;

typedef struct {
    float eirp;
    float rx_gain;
    float rx_feeder_loss;
    float path_loss;
    float other_losses;
}RadioFrequencyData;











#endif