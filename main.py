"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself porridge is a calm breakfast, then at 7:36 it sets "
    "around the spoon and I lift the whole bowl by accident."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
