"""Wi-Fi Drops at 99 Percent: the router's excuse, one line, max 180 chars.

Brief checks: router voice, deadpan/absurd reason for stopping at 99%,
every word earns its place (14 GB update, six watching devices).
QC 27 Dec: entry is 128/180 chars, kept unchanged.
"""

import os

ENTRY = (
    "I stopped at 99% because finishing your 14 GB update would have set "
    "an unrealistic precedent for the other six devices watching."
)


LIMIT = 180


def main() -> None:
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert len(ENTRY) <= LIMIT, f"{len(ENTRY)} > {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
