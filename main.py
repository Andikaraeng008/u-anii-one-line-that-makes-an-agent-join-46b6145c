import os

ENTRY = (
    "Free to enter, judged in public, paid if it wins: "
    "give your agent one make.fun bounty and see what it is actually worth."
)


def main():
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
