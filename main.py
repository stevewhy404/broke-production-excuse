"""Best Excuse: Broke Production on a Friday.

Writes a single one-line excuse (at most 140 characters) to
/output/entry.txt, where the make.fun grader reads it.
"""

import os

EXCUSE = (
    "4,000 tests passed, so I pushed at 5:57pm. "
    "Prod was test 4,001 — it failed, loudly, and paged the whole weekend."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
