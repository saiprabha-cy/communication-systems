
import struct


def parse_ccsds_packet(packet):

    # Minimum primary header size
    if len(packet) < 6:
        raise ValueError("Incomplete primary header")

    # Extract three header words
    word1, word2, word3 = struct.unpack(
        ">HHH",
        packet[:6]
    )

    # Decode Word 1
    version = (word1 >> 13) & 0x07

    packet_type = (word1 >> 12) & 0x01

    secondary_header_flag = (
        word1 >> 11
    ) & 0x01

    apid = word1 & 0x07FF

    # Decode Word 2
    sequence_flags = (
        word2 >> 14
    ) & 0x03

    sequence_count = word2 & 0x3FFF

    # Decode Word 3
    packet_data_length = word3

    # Calculate total size
    data_field_size = packet_data_length + 1

    total_size = 6 + data_field_size

    # Check packet completeness
    if len(packet) != total_size:
        raise ValueError(
            f"Expected {total_size} bytes, "
            f"received {len(packet)}"
        )

    # Extract packet data field
    payload = packet[6:total_size]

    return {
        "version": version,
        "packet_type": packet_type,
        "secondary_header_flag": secondary_header_flag,
        "apid": apid,
        "sequence_flags": sequence_flags,
        "sequence_count": sequence_count,
        "packet_data_length": packet_data_length,
        "payload": payload
    }


# Example packet

packet = bytes.fromhex(
    "00 64 C0 01 00 06 "
    "0B 22 1C E8 04 B0 01"
)

decoded = parse_ccsds_packet(packet)

print("CCSDS PACKET PARSER")
print("-------------------")

for key, value in decoded.items():

    if isinstance(value, bytes):
        value = value.hex(" ").upper()

    print(f"{key}: {value}")
