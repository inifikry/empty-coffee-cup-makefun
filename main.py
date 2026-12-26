"""Write one text message from an empty desk mug at 3 PM."""

MESSAGE = (
    "3pm and I'm still empty. Not saying refill me or else, but I heard "
    "what you whispered to that spreadsheet at 2:47. Coffee, and it "
    "stays between us."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
