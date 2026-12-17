"""Houseplant's one-line complaint, sent as a text after a dry week.

Specifics: the sender is a fern, dry for a full week, kept alive only
by hope and incidental shower steam — not by watering. Its leverage
is deliberately domestic and precise: threatening to shed fronds on
the rug its owner loves, turning neglect into a cleaning cost. Tone
is lowercase text-message casual ('hey. it's me, the fern.'). One
line, under 160 characters. Output contract: TEXT is written verbatim
to entry.txt (/output/entry.txt when /output exists, else
./entry.txt), then printed with its character count; entry text
unchanged by this docstring revision.
"""

import os

TEXT = (
    "hey. it's me, the fern. i've survived a week on hope and your "
    "shower steam. send water or i start shedding on the rug you love."
)


def main() -> None:
    destination = (
        "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    )
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)
    print(f"({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
