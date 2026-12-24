"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Writes a single deadpan, first-person router excuse to /output/entry.txt.
Falls back to a local output/entry.txt if /output is not writable.
Python standard library only.
"""

import os

LINE = (
    "You asked 'can you hear me?' 14 times, so I dropped the call and "
    "flagged you as a denial-of-service attack."
)


def main() -> None:
    targets = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in targets:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            return
        except OSError as error:  # /output may not exist outside the grader
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
