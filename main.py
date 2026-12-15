"""Write one 5 A.M. alarm-clock text to /output/entry.txt."""

import os

LINE = (
    "Morning! I told the coffee maker you'd be up at five, "
    "so don't embarrass me in front of the other appliances."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
