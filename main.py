import os

LINE = (
    "I die at the finale every night because the cat's asleep on my vents, "
    "and I won't wake the only one who chose me on purpose."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
