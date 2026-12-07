
import struct
import random
from pathlib import Path


# Configuration

APID = 100

SEQUENCE_MODULUS = 1 << 14

PACKET_COUNT = 20

OUTPUT_FILE = Path("data/telemetry_stream.bin")


def create_telemetry_payload():

    temperature = random.uniform(20.0, 35.0)

    voltage = random.uniform(7.0, 8.0)

    current = random.uniform(0.5, 2.0)

    status = 1

    # Fixed-point conversion
    temperature_raw = round(temperature * 100)

    voltage_raw = round(voltage * 1000)

    current_raw = round(current * 1000)

    # 7-byte application payload
    return struct.pack(
        ">hHHB",
        temperature_raw,
        voltage_raw,
        current_raw,
        status
    )


def create_ccsds_packet(payload, sequence_count):

    version = 0

    packet_type = 0

    secondary_header_flag = 0

    sequence_flags = 3

    packet_data_length = len(payload) - 1

    word1 = (
        (version << 13)
        | (packet_type << 12)
        | (secondary_header_flag << 11)
        | APID
    )

    word2 = (
        (sequence_flags << 14)
        | sequence_count
    )

    header = struct.pack(
        ">HHH",
        word1,
        word2,
        packet_data_length
    )

    return header + payload


def main():

    random.seed(42)

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    sequence_count = 0

    packet_sizes = []

    with OUTPUT_FILE.open("wb") as file:

        for index in range(PACKET_COUNT):

            payload = create_telemetry_payload()

            packet = create_ccsds_packet(
                payload,
                sequence_count
            )

            file.write(packet)

            packet_sizes.append(len(packet))

            print(
                f"Packet {index + 1:02d} | "
                f"APID={APID} | "
                f"Sequence={sequence_count} | "
                f"Size={len(packet)} bytes"
            )

            sequence_count = (
                sequence_count + 1
            ) % SEQUENCE_MODULUS

    print("\nSTREAM GENERATION COMPLETE")

    print("Packets generated:", PACKET_COUNT)

    print("Total bytes:", sum(packet_sizes))

    print("Output:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
