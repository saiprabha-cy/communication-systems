
import struct


def validate_ccsds_packet(packet):

    errors = []

    # Check primary header size
    if len(packet) < 6:

        return {
            "valid": False,
            "errors": ["Incomplete primary header"]
        }

    # Extract header words
    word1, word2, word3 = struct.unpack(
        ">HHH",
        packet[:6]
    )

    # Decode fields
    version = (word1 >> 13) & 0x07

    packet_type = (word1 >> 12) & 0x01

    secondary_header_flag = (
        word1 >> 11
    ) & 0x01

    apid = word1 & 0x07FF

    sequence_flags = (
        word2 >> 14
    ) & 0x03

    sequence_count = word2 & 0x3FFF

    packet_data_length = word3

    expected_size = 6 + packet_data_length + 1

    # Version validation
    if version != 0:
        errors.append("Unsupported CCSDS version")

    # Application configuration
    if apid > 2046:
        errors.append("Reserved APID for this example")

    # Packet type validation
    if packet_type != 0:
        errors.append("Only telemetry packets supported")

    # Sequence validation
    if not 0 <= sequence_count <= 16383:
        errors.append("Invalid sequence count")

    # Secondary header flag validation
    if secondary_header_flag not in (0, 1):
        errors.append("Invalid secondary header flag")

    # Packet length validation
    if len(packet) != expected_size:
        errors.append("Packet size mismatch")

    # Example application requires 7-byte payload
    if len(packet) == expected_size:

        payload = packet[6:]

        if len(payload) != 7:
            errors.append("Invalid telemetry payload size")

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }


# Valid packet
valid_packet = bytes.fromhex(
    "00 64 C0 01 00 06 "
    "0B 22 1C E8 04 B0 01"
)

result = validate_ccsds_packet(valid_packet)

print("VALIDATION RESULT")
print("-----------------")

print("Valid:", result["valid"])

print("Errors:", result["errors"])
