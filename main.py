"""Write the one calm 3 A.M. outage status line to /output/entry.txt."""
import os

ENTRY = "3 a.m.: we're down, your data is safe, the bad deploy is cornered, updates every 15 minutes, and for once DNS is innocent."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
