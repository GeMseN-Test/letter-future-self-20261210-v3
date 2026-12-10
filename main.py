import os

LETTER = (
    "Dear future me, when Dad called from the hospital, I let it ring twice "
    "to watch one candle close. The coin recovered by morning; his voice "
    "never sounded the same. Answer people. Charts wait fine in the dark."
)


def main():
    assert 1 <= len(LETTER) <= 500
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
