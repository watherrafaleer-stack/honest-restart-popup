import os

LINE = (
    "We fixed some bugs, introduced some new ones, "
    "and need a restart to find out which is which."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry line must be 1-199 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
