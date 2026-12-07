avionics-comms-testbed/
├── README.md                        # Overview, architecture summary, build/test/sim commands, sample results
├── Makefile                         # Repeatable build, test, and simulation targets
├── include/                         # Public .h interfaces (start here)
│   ├── common_types.h               # Timestamps, status/error codes, fault flags, constants
│   ├── nav_imu_fusion.h             # GPS, IMU, and sensor-fusion structs & functions
│   ├── telemetry.h                  # Flight telemetry record, init, validation, formatting
│   ├── ccsds_adapter.h              # CCSDS primary header, framing, validation, parsing
│   ├── mavlink_adapter.h            # MAVLink message/command/telemetry/CRC interfaces
│   ├── rf_channel_sim.h             # Link budget, LoRa/sat channel model, SNR/loss/delay
│   ├── ground_station.h             # Receiver state, seq/dup/gap tracking, CSV logger/summary
│   └── fault_manager.h              # Fault detection, timing/latency metrics, recovery FSM
├── src/                             # Module .c implementations
│   ├── nav_imu_fusion.c
│   ├── telemetry.c
│   ├── ccsds_adapter.c
│   ├── mavlink_adapter.c
│   ├── rf_channel_sim.c
│   ├── ground_station.c
│   ├── fault_manager.c
│   └── main.c                       # End-to-end testbed runner & metrics reporter
├── tests/                           # Unit, integration, and 5-scenario fault-injection tests
│   ├── test_nav_fusion.c
│   ├── test_protocols.c
│   ├── test_rf_channel.c
│   └── test_fault_scenarios.c
├── logs/                            # Generated CSV telemetry & fault/latency outputs (gitignored or sample)
└── docs/                            # Architecture notes, timing/unit assumptions, verification report
    ├── architecture.md
    └── verification_report.md