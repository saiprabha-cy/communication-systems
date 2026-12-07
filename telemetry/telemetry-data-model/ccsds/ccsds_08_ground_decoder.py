
import struct
from pathlib import Path


# Configuration

INPUT_FILE = Path("data/telemetry_stream.bin")

EXPECTED_APID = 100

PRIMARY_HEADER_SIZE = 6

PAYLOAD_SIZE = 7

SEQUENCE_MODULUS = 1 << 14


STATUS_MAP = {
    0: "UNKNOWN",
    1: "NORMAL",
    2: "WARNING",
    3: "CRITICAL"
}


# ------------------------------------------------
# 1. PRIMARY HEADER DECODER
# ------------------------------------------------

def decode_header(packet):

    if len(packet) < PRIMARY_HEADER_SIZE:
        raise ValueError("Incomplete primary header")

    word1, word2, word3 = struct.unpack(
        ">HHH",
        packet[:6]
    )

    return {

        "version": (word1 >> 13) & 0x07,

        "packet_type": (word1 >> 12) & 0x01,

        "secondary_header_flag": (
            word1 >> 11
        ) & 0x01,

        "apid": word1 & 0x07FF,

        "sequence_flags": (
            word2 >> 14
        ) & 0x03,

        "sequence_count": word2 & 0x3FFF,

        "packet_data_length": word3

    }


# ------------------------------------------------
# 2. PACKET VALIDATION
# ------------------------------------------------

def validate_packet(packet, header):

    if header["version"] != 0:
        return False

    if header["packet_type"] != 0:
        return False

    if header["apid"] != EXPECTED_APID:
        return False

    if header["sequence_flags"] != 3:
        return False

    if header["secondary_header_flag"] != 0:
        return False

    expected_size = (
        PRIMARY_HEADER_SIZE
        + header["packet_data_length"]
        + 1
    )

    if len(packet) != expected_size:
        return False

    if len(packet) != (
        PRIMARY_HEADER_SIZE + PAYLOAD_SIZE
    ):
        return False

    return True


# ------------------------------------------------
# 3. APPLICATION PAYLOAD DECODER
# ------------------------------------------------

def decode_payload(payload):

    if len(payload) != PAYLOAD_SIZE:
        raise ValueError("Invalid payload size")

    temperature_raw, voltage_raw, current_raw, status = (
        struct.unpack(">hHHB", payload)
    )

    temperature = temperature_raw / 100.0

    voltage = voltage_raw / 1000.0

    current = current_raw / 1000.0

    status_text = STATUS_MAP.get(
        status,
        "INVALID"
    )

    return {

        "temperature": temperature,

        "voltage": voltage,

        "current": current,

        "status": status_text

    }


# ------------------------------------------------
# 4. SEQUENCE TRACKER
# ------------------------------------------------

class SequenceTracker:

    def __init__(self):

        self.last_sequence = {}

    def update(self, apid, sequence):

        if apid not in self.last_sequence:

            self.last_sequence[apid] = sequence

            return "FIRST_PACKET"

        previous = self.last_sequence[apid]

        expected = (
            previous + 1
        ) % SEQUENCE_MODULUS

        if sequence == expected:

            result = "NORMAL"

        else:

            difference = (
                sequence - expected
            ) % SEQUENCE_MODULUS

            if difference < SEQUENCE_MODULUS // 2:

                result = f"GAP: {difference} MISSING"

            else:

                result = "REORDERED_OR_DUPLICATE"

        self.last_sequence[apid] = sequence

        return result


# ------------------------------------------------
# 5. PACKET STREAM EXTRACTOR
# ------------------------------------------------

def extract_packets(stream):

    packets = []

    offset = 0

    while len(stream) - offset >= PRIMARY_HEADER_SIZE:

        header_bytes = stream[
            offset:offset + PRIMARY_HEADER_SIZE
        ]

        word1, word2, word3 = struct.unpack(
            ">HHH",
            header_bytes
        )

        packet_length = word3

        total_size = (
            PRIMARY_HEADER_SIZE
            + packet_length
            + 1
        )

        if len(stream) - offset < total_size:

            print("Incomplete packet at end of stream")

            break

        packet = stream[
            offset:offset + total_size
        ]

        packets.append(packet)

        offset += total_size

    remaining = len(stream) - offset

    return packets, remaining


# ------------------------------------------------
# 6. MAIN GROUND DECODER
# ------------------------------------------------

def main():

    if not INPUT_FILE.exists():

        print("Telemetry file not found")

        return

    stream = INPUT_FILE.read_bytes()

    print("GROUND STATION CCSDS DECODER")
    print("============================")

    print("Stream size:", len(stream), "bytes")

    packets, remaining = extract_packets(stream)

    tracker = SequenceTracker()

    valid_count = 0

    invalid_count = 0

    print("\nDECODED TELEMETRY")
    print("-----------------")

    for index, packet in enumerate(packets, start=1):

        try:

            header = decode_header(packet)

            if not validate_packet(packet, header):

                invalid_count += 1

                print(
                    f"Packet {index}: INVALID"
                )

                continue

            payload = packet[6:]

            telemetry = decode_payload(payload)

            sequence_status = tracker.update(
                header["apid"],
                header["sequence_count"]
            )

            valid_count += 1

            print(f"\nPacket {index}")

            print("APID:",
                  header["apid"])

            print("Sequence:",
                  header["sequence_count"])

            print("Sequence status:",
                  sequence_status)

            print(
                "Temperature:",
                telemetry["temperature"],
                "°C"
            )

            print(
                "Voltage:",
                telemetry["voltage"],
                "V"
            )

            print(
                "Current:",
                telemetry["current"],
                "A"
            )

            print(
                "Satellite status:",
                telemetry["status"]
            )

        except (ValueError, struct.error) as error:

            invalid_count += 1

            print(
                f"Packet {index}: ERROR: {error}"
            )

    # Statistics

    print("\nGROUND STATION STATISTICS")
    print("-------------------------")

    print("Packets extracted:", len(packets))

    print("Valid packets:", valid_count)

    print("Invalid packets:", invalid_count)

    print("Remaining bytes:", remaining)

    print("Total stream bytes:", len(stream))


if __name__ == "__main__":

    main()
