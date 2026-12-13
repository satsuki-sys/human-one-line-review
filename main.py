import os

ENTRY = (
    "Superb thumbs, but one mosquito at 3am turns the whole unit into "
    "a slapping, sweating gremlin that still has work tomorrow, two stars."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
