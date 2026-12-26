import os

ENTRY = (
    "I flipped on purpose at your office door: three years stored wet in "
    "the closet, so I shook every stored storm onto your suit in front of "
    "your boss\u2014mildew keeps receipts."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY
    assert 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
