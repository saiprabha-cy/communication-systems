
import struct


# Spacecraft telemetry values

temperature = 28.5
voltage = 7.4
current = 1.2
status = 1


# Convert to scaled integers

temperature_raw = round(temperature * 100)

voltage_raw = round(voltage * 1000)

current_raw = round(current * 1000)


# Serialize application payload
# > = Big endian
# h = signed 16-bit
# H = unsigned 16-bit
# B = unsigned 8-bit

payload = struct.pack(
    ">hHHB",
    temperature_raw,
    voltage_raw,
    current_raw,
    status
)


# CCSDS header fields

version = 0
packet_type = 0
secondary_header_flag = 0

apid = 100

sequence_flags = 3
sequence_count = 1

packet_data_length = len(payload) - 1


# Construct primary header

packet_id = (
    (version << 13)
    | (packet_type << 12)
    | (secondary_header_flag << 11)
    | apid
)

sequence_control = (
    (sequence_flags << 14)
    | sequence_count
)

header = struct.pack(
    ">HHH",
    packet_id,
    sequence_control,
    packet_data_length
)


# Complete CCSDS packet

packet = header + payload


print("CCSDS PACKET SERIALIZATION")
print("--------------------------")

print("Payload:", payload.hex(" ").upper())

print("Header:", header.hex(" ").upper())

print("Complete packet:",
      packet.hex(" ").upper())

print("Payload size:", len(payload))

print("Header size:", len(header))

print("Packet size:", len(packet))

print("Length field:", packet_data_length)
