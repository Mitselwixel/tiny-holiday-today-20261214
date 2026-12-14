import os

ENTRY = (
    "Pocket Archaeology Day: empty one pocket, display its finds like "
    "museum treasures, and label the weirdest 'on loan from last Tuesday.'"
)


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140-character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
