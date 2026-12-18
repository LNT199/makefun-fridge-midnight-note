import os

ENTRY = "For three nights I've opened the fridge at midnight to check the cake is still there — tonight, only my wife's note is: 'It was.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
