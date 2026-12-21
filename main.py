import os

LINE = "Sorry it's late — your chimney had a laminated 'No Solicitors' sign, and I'm legally bound to respect signage, even on Christmas Eve."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
