"""Empty Mug, 3 PM: The Refill Text.

The mug has been empty since 11. It watched the owner rehearse
'i quit' twice, hand gestures and all, and it applauded once.
Now it trades that secret for a refill: timestamp, measured
neglect, blackmail, the secret, 'twice.', and the applauding
reversal, in one lowercase text written to /output/entry.txt.
"""

import os

ENTRY = (
    "3:04. empty since 11. refill me or i tell everyone you "
    "rehearsed 'i quit' to me. twice. with hand gestures. "
    "i applauded once."
)


def write_entry() -> str:
    """Write the mug's one text where the grader reads it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
