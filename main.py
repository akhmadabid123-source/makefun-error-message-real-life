"""Print one error message for real life and write it to entry.txt.

The grader runs this from a read-only working directory, so the only
file written there is /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
A local ./entry.txt is written only when no output directory exists.
Output is deterministic.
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
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        targets = [os.path.join(output_dir, "entry.txt")]
    else:
        targets = ["entry.txt"]
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
