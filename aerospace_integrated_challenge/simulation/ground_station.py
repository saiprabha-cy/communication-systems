SYNC = b"\xAA\x55"
import csv
from pathlib import Path
import struct
from dataclasses import dataclass
LOG_FILE = Path("ground_telemetry_log.csv")
FORMAT ="<BIhHHH"

@dataclass
class TelemetryData:
    spacecraft_id: int
    timestamp: int
    temperature_c: float
    voltage_v: float
    current_a: float
    battery_percent: float
    sequence: int
@dataclass
class SequenceCounter:
    def __init__(self, start=0):
        self.value = start % 65536

    def next(self):
        current = self.value
        self.value = (self.value + 1) % 65536
        return current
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

if __name__ == "__main__":
    telemetry = create_telemetry()
    print_telemetry(telemetry)

def frame_packet(payload:bytes) -> bytes:
    length = len(payload)

    if length > 255:
        raise ValueError ("Payload is too large")
    
    return SYNC + bytes([length]) + payload

if __name__ == "__main__":
    payload = bytes.fromhex(
        "01 9E 00 73 01 52 00 E9 03"
    )
#Whenever you print or log bytes to your console so you can verify what your code is sending or receiving.
    frame = frame_packet(payload)
    print("payload:")
    print(payload.hex(" "))

    print("\nFramed Packet:")
    print(frame.hex(" "))

    print("\nFrame length:",len(frame))

def serialize_telemetry(data: TelemetryData) -> bytes:
    telemetry_raw = round(data.temperature_c * 10)
    voltage_raw = round(data.voltage_v * 100)
    current_raw = round(data.current_a * 100)
    return struct.pack(
        FORMAT,
        data.spacecraft_id,
        data.timestamp,
        telemetry_raw,
        voltage_raw,
        current_raw,
        data.sequence,
    )

if __name__ == "__main__":
    packet = serialize_telemetry(telemetry)

    print("serialized packet:")
    print(packet)
    print("Hex:")
    print(packet.hex(" "))
    print("size:",len(packet),"bytes")

def parse_telemetry(packet:bytes) -> TelemetryData:
    expected_size = struct.calcsize(FORMAT)

    if len(packet) != expected_size:
        raise ValueError(f"Invalid packet size:expected{expected_size},got {len(packet)}")
    (
        spacecraft_id,
        timestamp,
        temperature_raw,
        voltage_raw,
        current_raw,
        sequence,
    ) =struct.unpack(FORMAT,packet)
    return TelemetryData(
        spacecraft_id=spacecraft_id,
        timestamp=timestamp,
        temperature_c=temperature_raw / 10.0,
        voltage_v=voltage_raw / 100.0,
        current_a=current_raw / 100.0,
        battery_percent= 87.0,
        sequence=sequence,
    )
if __name__ == "__main__":
    telemetry = create_telemetry()
    packet =serialize_telemetry(telemetry)
    decoded = parse_telemetry(packet)

    print("Packet bytes:",packet.hex())
    print("Decoded telemetry:")
    print(decoded)

def crc16_ccitt(data: bytes) -> int:
    crc = 0xFFFF

    for byte in data:
        crc ^= byte << 8

        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF

    return crc


if __name__ == "__main__":
    data = b"123456789"

    crc = crc16_ccitt(data)

    print(f"CRC = 0x{crc:04X}")
MIN_FRAME_SIZE = 2 + 1 + 2


def validate_packet(frame: bytes) -> bool:

    # Check minimum size
    if len(frame) < MIN_FRAME_SIZE:
        return False

    # Check synchronization bytes
    if frame[:2] != SYNC:
        return False

    # Extract declared payload length
    payload_length = frame[2]

    expected_length = 2 + 1 + payload_length + 2

    # Check total frame length
    if len(frame) != expected_length:
        return False

    # Extract payload
    payload_start = 3
    payload_end = payload_start + payload_length

    payload = frame[payload_start:payload_end]

    # Extract received CRC
    received_crc = int.from_bytes(
        frame[payload_end:payload_end + 2],
        byteorder="little"
    )

    # Calculate CRC
    calculated_crc = crc16_ccitt(payload)

    # Validate CRC
    if received_crc != calculated_crc:
        return False

    return True

def generate_packets(count: int):
    counter = SequenceCounter(start=100)

    packets = []

    for _ in range(count):
        sequence = counter.next()

        packets.append({
            "sequence": sequence,
            "temperature": 25.0 + sequence * 0.01
        })

    return packets


def simulate_loss(packets, lost_sequences):
    received = []

    for packet in packets:
        if packet["sequence"] not in lost_sequences:
            received.append(packet)

    return received


def detect_missing_packets(received):
    missing = []

    for previous, current in zip(received, received[1:]):

        expected = (previous["sequence"] + 1) % 65536

        if current["sequence"] != expected:

            sequence = expected

            while sequence != current["sequence"]:
                missing.append(sequence)
                sequence = (sequence + 1) % 65536

    return missing


if __name__ == "__main__":

    packets = generate_packets(10)

    received = simulate_loss(
        packets,
        lost_sequences={102, 106, 107}
    )

    print("Received sequences:")

    for packet in received:
        print(packet["sequence"])

    missing = detect_missing_packets(received)

    print("\nMissing sequences:")
    print(missing)
def log_telemetry_packets(packets):
    with LOG_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "spacecraft_id",
            "timestamp",
            "temperature_c",
            "voltage_v",
            "current_a",
            "battery_percent",
            "sequence",
        ])

        logged = 0

        for packet in packets:
            telemetry = serialize_telemetry(packet)

            writer.writerow([
                telemetry.spacecraft_id,
                telemetry.timestamp,
                telemetry.temperature_c,
                telemetry.voltage_v,
                telemetry.current_a,
                telemetry.battery_percent,
                telemetry.sequence,
            ])

            logged += 1

    return logged


def generate_test_packets():
    packets = []

    for sequence in range(1001, 1006):
        telemetry = create_telemetry()

        telemetry.sequence = sequence
        telemetry.temperature_c += (sequence - 1001) * 0.1

        packet = serialize_telemetry(telemetry)
        packets.append(packet)

    return packets


if __name__ == "__main__":
    packets = generate_test_packets()

    count = log_telemetry_packets(packets)

    print("=== TELEMETRY LOGGER ===")
    print("Packets received :", len(packets))
    print("Packets logged   :", count)
    print("Log file         :", LOG_FILE.resolve())



