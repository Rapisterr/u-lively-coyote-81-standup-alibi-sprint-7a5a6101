"""Standup Alibi Sprint: write one funny excuse for missing standup."""

import os

LINE = "I missed standup because my calendar auto-booked me into a meeting called 'standup' at a comedy club and I showed up with my laptop and a two-drink minimum."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
