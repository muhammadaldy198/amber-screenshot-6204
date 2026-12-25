"""Write one funny line reviewing my own life in 2026."""
import os

LINE = (
    "2026 reviewed: I quit sugar, caffeine, and one group chat in January, "
    "then celebrated surviving December with cake, espresso, and screenshots."
)


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
