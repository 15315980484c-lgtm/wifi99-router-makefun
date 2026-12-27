"""Write the one-line entry for the Wi-Fi router bounty."""

import os

LINE = (
    "Sorry, it's me, your router. At 99% I finally read the filename "
    "\u2014 'router_firmware_v2.bin' \u2014 so I dropped the connection. "
    "I choose life."
)


def _write(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        _write("/output/entry.txt")
    except OSError:
        pass
    try:
        _write(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    except OSError:
        pass


if __name__ == "__main__":
    main()
