import os

LINE = "Okay Mama, you said sharing is caring, so I'm sharing ALL my broccoli with you, you're welcome!"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
