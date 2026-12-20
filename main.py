import os

LINE = (
    "1 star: 214 mornings it watched me snooze 9 times, smug as a landlord; "
    "I threw it in the bin and it rang at 6:30 for the neighbours."
)


def main():
    assert LINE.isascii()
    assert 1 <= len(LINE.encode("ascii")) <= 140, len(LINE)
    output_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as f:
        f.write(LINE)
    assert os.path.isfile(path)
    print(LINE)


if __name__ == "__main__":
    main()
