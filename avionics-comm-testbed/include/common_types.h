#ifndef "COMMON_TYPES_H"
#define "COMMON_TYPES_H"

#include <stdint.h>
#include <stddef.h>
#include <stdbool.h>

typedef enum{
    STATUS_OK,
    STATUS_INVALID_ARG,
    STATUS_NO_DATA,
    STATUS_CRC_ERROR,
    STATUS_TIMEOUT
}TelemetryStatus;

typedef enum{
    FAULT_STATUS_NONE,
    FAULT_STATUS_GPS_STALE,
    FAULT_STATUS_IMU_SATURATED,
    FAULT_STATUS_RF_LOW_SNR,
    FAULT_STATUS_PACKET_SEQUENCE_GAP,
    FAULT_STATUS_CORRUPT_COMMAND_REJECTED
}FaultStatus;

uint64_t timestamp_ms;

#endif
