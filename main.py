"""Status line for the quick-fix bounty."""
import os

PARTS = [
    "Status: the five-minute fix is done.",
    "It took three days, renamed 214 files, and replaced the config format twice,",
    "and the original bug is gone because the feature it lived in no longer exists.",
    "All 412 tests pass, mostly because I deleted 38 of them. Shipping now.",
]


def compose():
    return " ".join(PARTS)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(compose())


if __name__ == "__main__":
    main()
