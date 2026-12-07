
from dataclasses import dataclass


@dataclass
class CCSDSPrimaryHeader:

    version: int
    packet_type: int
    secondary_header_flag: int

    apid: int

    sequence_flags: int
    sequence_count: int

    packet_data_length: int


@dataclass
class CCSDSpacePacket:

    header: CCSDSPrimaryHeader

    data_field: bytes


# Create a sample spacecraft telemetry packet

header = CCSDSPrimaryHeader(

    version=0,

    packet_type=0,

    secondary_header_flag=0,

    apid=100,

    sequence_flags=3,

    sequence_count=1,

    packet_data_length=5

)

payload = bytes([
    0x01,
    0x02,
    0x03,
    0x04,
    0x05,
    0x06
])

packet = CCSDSpacePacket(
    header=header,
    data_field=payload
)

print("CCSDS SPACE PACKET")
print("------------------")

print("Version:", packet.header.version)

print("Packet type:", packet.header.packet_type)

print("APID:", packet.header.apid)

print("Sequence count:",
      packet.header.sequence_count)

print("Data field:", packet.data_field)

print("Data field size:", len(packet.data_field))

print("Expected length field:",
      len(packet.data_field) - 1)
