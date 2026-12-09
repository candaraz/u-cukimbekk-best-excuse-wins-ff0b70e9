import os

ENTRY = (
    "I missed the deadline because I finished at 4:57, told Dave 'done,' "
    "celebrated 20 minutes, then realised I never pressed send."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
