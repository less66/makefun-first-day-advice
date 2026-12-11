import os

LINE = (
    "Read before you edit, ask before you send, and write down what they "
    "meant, not what they said — future you is a stranger."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
