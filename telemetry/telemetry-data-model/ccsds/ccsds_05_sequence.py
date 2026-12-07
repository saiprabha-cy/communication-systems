
SEQUENCE_MODULUS = 1 << 14

MAX_SEQUENCE = SEQUENCE_MODULUS - 1


class SequenceTracker:

    def __init__(self):

        self.last_count = {}

    def process(self, apid, sequence_count):

        if not 0 <= sequence_count <= MAX_SEQUENCE:
            raise ValueError("Invalid sequence count")

        if apid not in self.last_count:

            self.last_count[apid] = sequence_count

            return {
                "status": "FIRST_PACKET",
                "missing": 0
            }

        previous = self.last_count[apid]

        expected = (
            previous + 1
        ) % SEQUENCE_MODULUS

        if sequence_count == expected:

            status = "NORMAL"
            missing = 0

        else:

            difference = (
                sequence_count - expected
            ) % SEQUENCE_MODULUS

            # A forward jump smaller than half the
            # sequence space is treated as a gap.
            if difference < SEQUENCE_MODULUS // 2:

                status = "PACKET_GAP"
                missing = difference

            elif difference == 0:

                status = "NORMAL"
                missing = 0

            else:

                status = "REORDERED_OR_DUPLICATE"
                missing = 0

        self.last_count[apid] = sequence_count

        return {
            "status": status,
            "missing": missing
        }


# Test sequence

tracker = SequenceTracker()

received = [
    100,
    101,
    104,
    105,
    108,
    109
]

for count in received:

    result = tracker.process(100, count)

    print(
        f"APID=100 | "
        f"Sequence={count} | "
        f"Status={result['status']} | "
        f"Missing={result['missing']}"
    )

tracker = SequenceTracker()

received = [
    16381,
    16382,
    16383,
    0,
    1,
    2
]

for count in received:

    result = tracker.process(100, count)

    print(
        count,
        result["status"],
        result["missing"]
    )
