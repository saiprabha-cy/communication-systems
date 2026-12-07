SYNC = b"\xAA\x55"
from dataclasses import dataclass

@dataclass
class TelemetryData:
    spacecraft_id: int
    timestamp: int
    temperature_c: float
    voltage_v: float
    current_a: float
    battery_percent: float
    sequence: int

def create_telemetry() ->TelemetryData:
    return TelemetryData(
        spacecraft_id= 1,
        timestamp= 1425142026,
        temperature_c= 25.0,
        voltage_v= 3.71,
        current_a= 12.2,
        battery_percent= 87.5,
        sequence= 1001,
    )
def print_telemetry(data: TelemetryData) ->None:
    print("====SpaceCraft Telemetry===")
    print(f"spacecraft id:{data.spacecraft_id}")
    print(f"timestamp:{data.timestamp}")
    print(f"temperature:{data.temperature_c}")
    print(f"voltage:{data.voltage_v}")
    print(f"current:{data.current_a}")
    print(f"battery:{data.battery_percent}")
    print(f"sequence:{data.sequence}")

def frame_packet(payload:bytes) -> bytes:
    length = len(payload)

    if length > 255:
        raise ValueError ("Payload is too large")
    
    return SYNC + bytes([length]) + payload
    
# if __name__ == "__main__":
#     telemetry = create_telemetry()
#     print_telemetry(telemetry)