"""Write the five-minute high-protein bowl entry to /output/entry.txt."""

import os

BASE = "Greek yogurt, cottage cheese, a chopped boiled egg"
FRESH = "cucumber, cherry tomatoes"
FINISH = "olive oil, chili flakes and lemon"
VERDICT = "creamy, crunchy, salty, bright, 40g protein, no cooking."


def build_line() -> str:
    return f"{BASE}, {FRESH}, {FINISH}: {VERDICT}"


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 180, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
