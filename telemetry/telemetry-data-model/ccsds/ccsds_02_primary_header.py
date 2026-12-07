
# import struct


# # CCSDS header configuration

# VERSION = 0
# PACKET_TYPE = 0
# SECONDARY_HEADER_FLAG = 0

# APID = 100

# SEQUENCE_FLAGS = 3
# SEQUENCE_COUNT = 1

# DATA_LENGTH = 5


# # Construct first 16-bit word
# packet_id = (
#     (VERSION << 13)
#     | (PACKET_TYPE << 12)
#     | (SECONDARY_HEADER_FLAG << 11)
#     | APID
# )


# # Construct second 16-bit word
# sequence_control = (
#     (SEQUENCE_FLAGS << 14)
#     | SEQUENCE_COUNT
# )


# # Third word
# packet_length = DATA_LENGTH


# # Pack into six bytes using big-endian order
# header = struct.pack(
#     ">HHH",
#     packet_id,
#     sequence_control,
#     packet_length
# )


# print("CCSDS PRIMARY HEADER")
# print("--------------------")

# print("Packet ID:", hex(packet_id))

# print("Sequence control:",
#       hex(sequence_control))

# print("Packet length:", packet_length)

# print("\nHeader bytes:")
# print(header.hex(" ").upper())

# print("\nHeader size:", len(header), "bytes")

import struct

header = bytes.fromhex(
    "00 64 C0 01 00 05"
)

# Extract three 16-bit words
word1, word2, word3 = struct.unpack(
    ">HHH",
    header
)

# Extract Word 1 fields
version = (word1 >> 13) & 0x07

packet_type = (word1 >> 12) & 0x01

secondary_header_flag = (
    word1 >> 11
) & 0x01

apid = word1 & 0x07FF


# Extract Word 2 fields
sequence_flags = (
    word2 >> 14
) & 0x03

sequence_count = word2 & 0x3FFF


# Extract Word 3
packet_data_length = word3


print("DECODED PRIMARY HEADER")
print("-----------------------")

print("Version:", version)

print("Packet type:", packet_type)

print("Secondary header flag:",
      secondary_header_flag)

print("APID:", apid)

print("Sequence flags:", sequence_flags)

print("Sequence count:", sequence_count)

print("Packet data length:", packet_data_length)
