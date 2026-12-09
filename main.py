import os

ENTRY = (
    "I missed the deadline because my toddler hid my laptop charger "
    "in the cereal box and charged me two biscuits for its location."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
