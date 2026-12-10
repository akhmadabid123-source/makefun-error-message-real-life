"""Print one error message for real life and write it to entry.txt.

The program writes /output/entry.txt when that directory is available
(the make.fun harness), and always writes ./entry.txt beside the working
directory for local runs. Output is deterministic.
"""

import os

ENTRY = (
    "Error 416 (Range Not Satisfiable): you held the door for somebody "
    "forty metres away; a stranger jogs in polished business shoes to "
    "protect your feelings."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.endswith("feelings."), ENTRY
    targets = ["entry.txt"]
    if os.path.isdir("/output"):
        targets.append("/output/entry.txt")
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
