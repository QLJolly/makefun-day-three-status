import os

LINE = (
    "Day three of your five-minute task: I've promoted myself to manager, "
    "so at least the delay has leadership to blame."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
